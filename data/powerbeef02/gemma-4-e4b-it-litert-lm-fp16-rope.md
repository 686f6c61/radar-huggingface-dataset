# PowerBeef02/gemma-4-E4B-it-litert-lm-fp16-rope

## Resumen

Gemma 4 E4B (LiteRT-LM) con posiciones rotatorias exactas en float16 es una variante del modelo Gemma 4 E4B publicado por Google en formato LiteRT-LM para inferencia en dispositivo, redistribuido por el usuario PowerBeef02. No se trata de un reentrenamiento ni de un ajuste fino: los pesos son byte a byte idénticos al modelo base `litert-community/gemma-4-E4B-it-litert-lm`. La modificación es puramente a nivel de grafo: se reescribe el subgrafo que convierte las posiciones de token en fases rotatorias (RoPE) para eliminar la pérdida de precisión que sufre la implementación original cuando las activaciones se calculan en 16 bits.

El problema que resuelve es concreto y documentado en el issue #3913 de LiteRT-LM: con activaciones de 16 bits, el grafo original convierte la posición entera INT32 a float y aplica seno y coseno; por encima de la posición 2.048 ese float no puede representar todos los enteros, de modo que tokens vecinos comparten fases rotatorias y el modelo corrompe secuencias literales (dígitos, identificadores, citas). Este repositorio ofrece dos builds: uno estándar con ventana de 32K exacta hasta la posición 32.767 y compatible con LiteRT-LM v0.18.0 o superior, y otro extendido (agello v2) con ventana de 128K, anillos KV locales de 1.536 ranuras y verificación especulativa de 8 posiciones, que requiere el runtime `agello-litert-lm`.

Es relevante ahora porque permite ejecutar Gemma 4 E4B en GPUs de clase móvil y consumer (M1, M4, A19 Pro, Pixel 8a) manteniendo fidelidad literal en contextos largos, algo crítico para tareas de extracción, agentes con tool calling y generación de código donde un solo dígito alterado invalida el resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B) con atención de ventana deslizante local y capas globales; grafo LiteRT-LM con RoPE reescrito |
| Parametros totales | no disponible (el modelo base es E4B; el repo pesa 14,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (build estándar, exacto hasta 32.767); 131.072 tokens (build agello v2, probado a 65.536) |
| Tipos de cuantizacion | fp16 (activaciones de 16 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); pesos sin modificar respecto al original |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E4B, un transformer de la familia Gemma 4 de Google, y este repositorio no altera ni el entrenamiento ni los pesos: solo modifica el grafo de inferencia. La edición principal sustituye el cálculo en tiempo de ejecución de las fases rotatorias (`CAST → MUL(frecuencias inversas) → SIN/COS`) por un esquema de descomposición de la posición como `512·h + l`. El bloque bajo `l` (0–511) pasa por el camino original, la fase de `512·h` se obtiene de una tabla precalculada de 64 entradas seleccionada con `onehot(h)`, y ambas se combinan mediante suma de ángulos usando solo valores en [−1, 1]. Se eligió 512 y no 2.048 porque en GPUs de clase M1 el propio MUL/SIN/COS pierde precisión cuando el ángulo supera aproximadamente 1.650.

El build agello v2 añade tres ediciones adicionales solo de grafo: anillos KV locales de 1.536 ranuras para las 20 cachés de ventana deslizante, extensión de la caché global y la máscara a 131.072 posiciones con tablas GATHER analíticas en FP64 (`[257, F]` alta y `[512, F]` baja, con error de fase binario16 inferior a 0,001 rad en 0..131.072), y una firma especulativa `verify_8` de 8 posiciones para rondas de 7 borradores. No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (modelo instruct, sufijo `-it`).
- Copia y reproducción literal de secuencias de dígitos, identificadores y citas en contextos largos, que es precisamente el fallo que corrige esta variante.
- Decodificación especulativa: el build estándar incluye un drafter con verificación de 4 posiciones; el build agello v2 añade verificación de 8 posiciones.
- Recuperación de información en contexto largo (needle recall) hasta 59K tokens en el build v2.
- Inferencia en dispositivo en GPUs móviles y de clase consumer mediante LiteRT-LM.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling, modo thinking o visión: no disponible en la información proporcionada.

## Casos de uso

- Extracción literal de datos en documentos largos: el modelo puede copiar identificadores, importes, referencias y citas sin alterar dígitos en ventanas de hasta 32K (o 128K en el build v2), lo que lo hace apto para pipelines de facturación, contratos o registros médicos donde un carácter erróneo invalida el resultado.
- Agentes con contexto largo en móvil: con el build agello v2 y `verify_8` se pueden mantener conversaciones de agente de decenas de miles de tokens en un iPhone 17 Pro, con recuperación fiable de información intermedia.
- Asistentes offline en dispositivo: al ejecutarse sobre LiteRT-LM en Metal, WebGPU u OpenCL, permite desplegar un asistente sin conexión en portátiles Mac y teléfonos Android de gama alta.
- Verificación y auditoría de pipelines de IA: sirve como referencia de fidelidad para comparar otras implementaciones de RoPE en 16 bits, ya que documenta el fallo y su corrección con reproducibilidad por sha256.
- Generación de código asistida en local: útil en entornos de desarrollo sin acceso a la nube, donde la exactitud de nombres de variables y literales numéricos es crítica.
- Procesamiento de documentación técnica con citas: para resumir o responder preguntas sobre manuales extensos manteniendo referencias exactas a secciones y números de página.
- Pruebas de regresión de runtimes de inferencia: los scripts de verificación y los hashes permiten validar que una actualización de LiteRT-LM no reintroduce la corrupción de posiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son pruebas de fidelidad específicas del autor:

| Prueba | Entorno | Resultado |
|---|---|---|
| Copia de 48 dígitos, ventana 32K | iPhone 17 Pro, Metal, 0,7K–30K tokens | 14/14 exactas; 6/6 con decodificación especulativa |
| Copia de 48 dígitos, ventana 32K | Mac M6, runtime iOS de LiteRT-LM v0.18.0 (Metal) | 14/14 exactas; 6/6 con decodificación especulativa |
| Copia de 48 dígitos, ventana 32K | Mac M6, WebGPU, 237–29.960 tokens | 88/88 exactas |
| Copia de 48 dígitos, ventana 32K | Mac M6, Metal, 237–29.960 tokens | 88/88 exactas |
| Copia de 48 dígitos, kernels de iPhone A17/A18 | Mac M6, Metal, 237–4.449 tokens | 70/70 exactas |
| Copia de 48 dígitos, build v2 a 65.536 | iPhone 17 Pro, A19 Pro, Metal 4 | 12/12 bit-exactas hasta posición 65.535 |
| Needle recall 21K–59K, build v2 con `verify_8` | iPhone 17 Pro, `agello-one-20261127` | 90/90 (18/18 en cada tamaño objetivo) |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo estándar ocupa 3.660.726.272 bytes (unos 3,66 GB) y el build v2 3.685.449.728 bytes (unos 3,69 GB); el repositorio completo pesa 14,7 GB.
- GPU validadas: Apple M1 Max, M4 Max, M6, iPhone 17 Pro (A19 Pro, 12 GB, Metal 4), Pixel 8a vía OpenCL, y kernels de A17/A18 en Mac.
- Cabe en GPUs consumer y móviles; no se documentan requisitos para A100 o H100 porque el objetivo es inferencia en dispositivo.
- Despliegue: LiteRT-LM v0.18.0 o superior para el build estándar; `PowerBeef/agello-litert-lm` release `agello-one-20261122` o posterior para el build v2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que el build estándar mantiene "velocidad completa de 16 bits" y que el build v2 reduce operaciones por firma en 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (estándar) | no disponible (E4B) | 32K exacto | `.litertlm` | Apache 2.0 | RoPE corregido, pesos idénticos al base |
| Este modelo (agello v2) | no disponible (E4B) | 128K (probado a 65K) | `.litertlm` | Apache 2.0 | Requiere runtime agello |
| `litert-community/gemma-4-E4B-it-litert-lm` | no disponible (E4B) | no disponible | `.litertlm` | Apache 2.0 | Original con corrupción de posiciones >2.048 en 16 bits |
| Otros modelos de la familia Gemma 4 | no disponible | no disponible | no disponible | Apache 2.0 | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Solo corrige el grafo de RoPE; no mejora el conocimiento, el razonamiento ni el multilingüismo del modelo base.
- El build estándar está validado hasta 32.767 posiciones; el build v2 se probó a 65.536 aunque su ventana declarada es 131.072.
- El build v2 depende de un runtime no oficial (`agello-litert-lm`) y de una release concreta; no funciona en LiteRT-LM estándar.
- La decodificación especulativa y las firmas `verify_4`/`verify_8` requieren soporte específico del runtime; sin él se pierde la aceleración.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible, pero inherentes a un modelo de lenguaje de su escala.
- Idiomas soportados no declarados; conviene validar el comportamiento en castellano antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de runtime deben verificarse por separado.
- Repositorio con 152 descargas y 0 likes: ecosistema pequeño, sin garantías de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PowerBeef02/gemma-4-E4B-it-litert-lm-fp16-rope
- Modelo base: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Issue de LiteRT-LM #3913: https://github.com/google-ai-edge/LiteRT-LM/issues/3913
- Análisis de la causa: https://github.com/google-ai-edge/LiteRT-LM/issues/3913#issuecomment-6157362598
- Hallazgo en M1 Max: https://github.com/google-ai-edge/LiteRT-LM/issues/3913#issuecomment-6166055004
- Validación en M4 Max y Pixel 8a: https://github.com/google-ai-edge/LiteRT-LM/issues/3913#issuecomment-6182753931
- Runtime agello-litert-lm: https://github.com/PowerBeef/agello-litert-lm
- Herramientas de edición de grafo: https://github.com/PowerBeef/agello-litert-lm/tree/main/tools/model-surgery
- Revisión inicial con bloques de 2.048: https://huggingface.co/PowerBeef02/gemma-4-E4B-it-litert-lm-fp16-rope/tree/13d5aa4cc27f986fe469267da96f177408d98b69

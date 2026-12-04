# teimurjan/infer-lfm3-omni

## Resumen

infer-lfm3-omni es una redistribución cuantizada del modelo LiquidAI/LFM3-Omni-2B, publicada por el usuario teimurjan. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a un formato propietario denominado "infer", diseñado para ejecutar el modelo en el navegador Safari de un iPhone mediante WebGPU. El modelo base es un modelo omnicanal de 2.000 millones de parámetros desarrollado por Liquid AI, capaz de procesar y generar texto y audio.

La relevancia de esta publicación es fundamentalmente práctica: demuestra que un modelo multimodal de 2B puede ejecutarse íntegramente en un dispositivo móvil de consumo sin conexión a servidores. Para lograrlo, el autor aplica cuantización agresiva: las 24 capas del modelo de lenguaje y la tabla de embeddings se redondean a 4 bits con una escala float16 por cada 32 valores, mientras que el decodificador de profundidad, el codebook de embeddings y la mitad decodificadora del códec de audio se cuantizan a 8 bits.

El repositorio ocupa 1,2 GB y no registra descargas ni interacciones en el momento de la consulta. La licencia es la LFM Open License v1.0, heredada del modelo base, lo que impone restricciones específicas para uso comercial que deben revisarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto y audio) del modelo base LiquidAI/LFM3-Omni-2B; pesos convertidos al formato plano de "infer" |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (capas del LM y embeddings, escala float16 cada 32 valores); 8 bits (decodificador de profundidad, codebook y decodificador del codec de audio) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | formato plano propietario de "infer" (layers_q4, embed_q4, speech_out_q8, tokenizer_*); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-Omni-2B, un modelo multimodal de la familia LFM3 de Liquid AI que combina procesamiento de lenguaje con entrada y salida de audio. La model card de esta redistribución no detalla la arquitectura interna del modelo base (tipo de atención, capas, dimensión oculta) ni los datos de entrenamiento, el número de tokens, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Toda esa información corresponde al modelo original y no se reproduce aquí.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la conversión: el autor toma el commit c01718a568e53ae936e6b5e1ff5ab2de7d7f388b del modelo original y reempaqueta los pesos en el formato plano de "infer". Las 24 capas del modelo de lenguaje se almacenan en `layers_q4` con cuantización de 4 bits y una escala float16 por cada bloque de 32 valores; la tabla de tokens se guarda igual en `embed_q4`. El decodificador de profundidad, el codebook de embeddings y la mitad decodificadora del códec de audio se guardan en `speech_out_q8` a 8 bits, y el autor añade dos filas de ceros a `decoder.lin`. El tokenizador se descompone en tres ficheros (`tokenizer_*`) con vocabulario, merges y tokens añadidos. El resultado es un paquete de 1,2 GB optimizado para ejecución en WebGPU dentro de Safari en iPhone.

## Capacidades

- Generación de texto: el modelo base es un modelo de lenguaje de 2B parámetros, por lo que puede producir texto coherente en tareas generales.
- Procesamiento y generación de audio: el modelo base es omnicanal; esta conversión conserva el decodificador de audio (`speech_out_q8`), lo que sugiere soporte de salida de voz.
- Ejecución en dispositivo: el formato "infer" está pensado para correr en Safari con WebGPU en iPhone, sin servidor.
- Cuantización extrema: permite cargar el modelo en memoria de un móvil gracias a los 4 y 8 bits.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz sin conexión en móvil: al ejecutarse en Safari con WebGPU, el modelo puede gestionar entrada y salida de audio directamente en el iPhone, sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Demostraciones de IA en el navegador: desarrolladores que quieran mostrar un modelo multimodal de 2B funcionando en un dispositivo de consumo pueden usar este paquete como referencia de despliegue en web.
- Prototipado de interfaces conversacionales por voz: la conservación del decodificador de audio permite construir prototipos de diálogo hablado en el propio terminal.
- Investigación sobre cuantización en el borde: el esquema de 4 bits con escala float16 cada 32 valores y 8 bits para el audio sirve como caso de estudio para medir la pérdida de calidad en modelos multimodales pequeños.
- Aplicaciones de accesibilidad: un asistente de voz local en el móvil puede ayudar a usuarios con dificultades visuales o motoras sin depender de conectividad.
- Educación y experimentación: al ser un paquete ligero (1,2 GB) y de acceso libre en Hugging Face, es útil para cursos y talleres sobre despliegue de modelos en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está pensado para ejecutarse en la memoria unificada de un iPhone mediante WebGPU. El repositorio pesa 1,2 GB, pero el consumo en tiempo de ejecución no se detalla.
- GPU recomendadas: el destino declarado es un iPhone con Safari y WebGPU; no se especifican GPU de escritorio ni de servidor.
- ¿Cabe en GPU de consumo? El formato está diseñado para un dispositivo móvil, por lo que en principio cabe en hardware muy limitado; no se confirma compatibilidad con GPU de escritorio.
- Opciones de despliegue: el runtime propietario "infer" sobre WebGPU en Safari. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infer-lfm3-omni (esta ficha) | 2B | no disponible | Texto y audio | LFM Open License v1.0 | Hugging Face, formato "infer" |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | Texto y audio | LFM Open License v1.0 | Hugging Face, pesos originales |
| Alternativas de 2B para dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo base del que deriva: misma arquitectura y mismos parámetros, pero distinto formato y cuantización. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits de las capas del lenguaje y de los embeddings puede degradar la calidad respecto al modelo original; no se documenta la pérdida medida.
- El decodificador de audio se cuantiza a 8 bits y se añaden dos filas de ceros a `decoder.lin`, lo que puede afectar a la fidelidad de la salida de voz.
- El formato de pesos es propietario ("infer") y no es compatible con ecosistemas estándar como safetensors, GGUF, vLLM o llama.cpp, lo que limita su reutilización fuera del runtime previsto.
- La licencia LFM Open License v1.0 impone condiciones específicas; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del modelo base en esta publicación.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia comunitaria de su funcionamiento en distintos dispositivos.
- La fecha de creación indicada (2026-12-02) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teimurjan/infer-lfm3-omni
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Commit de referencia del modelo base: c01718a568e53ae936e6b5e1ff5ab2de7d7f388b
- Licencia LFM Open License v1.0: fichero LICENSE del repositorio

# rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality

## Resumen

Este repositorio contiene una cuantización de precisión mixta del modelo Qwen4-35B-A3B en su variante "Uncensored", empaquetada por el usuario rororova para ejecutarse en hardware NVIDIA DGX Spark con chip GB10. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, al que se le ha aplicado un proceso de "abliteration" para eliminar los rechazos ante prompts sensibles. La build combina expertos en NVFP4 de 4 bits con capas densas en 8 bits, buscando mantener la calidad del modelo original mientras se acelera la inferencia.

La relevancia de esta ficha radica en su enfoque de despliegue: no es un modelo nuevo, sino un artefacto de inferencia optimizado que incluye un motor propio (Infernix) con decodificación especulativa mediante la cabeza MTP del propio Qwen4 y n-gram drafting. El resultado declarado es de 112 tokens por segundo en generación de código en un único DGX Spark, frente a los aproximadamente 50 tok/s de llama.cpp con cuantización Q8_0. El paquete incluye scripts de instalación y servicio que levantan un servidor compatible con la API de OpenAI en unos 25 minutos.

El modelo soporta entrada multimodal (image-text-to-text) y tool calling, está licenciado bajo Apache 2.0 y declara únicamente el inglés como idioma. Con cero descargas y cero likes en el momento de la consulta, se trata de un artefacto reciente y de nicho, orientado a quienes dispongan de hardware GB10 y quieran ejecutar localmente un modelo sin censura con rendimiento alto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal y cabeza MTP para decodificación especulativa |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 4 bits en expertos enrutados; 8 bits (grupos de 32) en capas densas; caché KV de 8 bits |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | motor propietario Infernix (no safetensors ni GGUF estándar); descarga de 44 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que incorpora atención lineal además de atención estándar y una cabeza de borrador MTP (multi-token prediction) utilizada para decodificación especulativa. La variante Uncensored procede de OpenUncensored/Qwen4-35B-A3B-Uncensored, que aplicó abliteration sobre 26 capas y modificó 78 tensores para eliminar comportamientos de rechazo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La contribución técnica de esta build es la cuantización de precisión mixta: los expertos enrutados (la mayor parte de los pesos) se mantienen en NVFP4 de 4 bits con los pesos de RadixArk sin modificar, mientras que las capas densas (atención, atención lineal, experto compartido y cabeza de salida) se cuantizan a 8 bits en grupos de 32, ya que cada token las lee íntegramente. El motor Infernix añade decodificación especulativa con la cabeza MTP de Qwen4 más n-gram drafting, caché KV de 8 bits y kernels ajustados para GB10. Según la model card, las 26 capas de expertos recuantificadas presentan el mismo error que las de RadixArk (0,086).

## Capacidades

- Generación de texto y prosa en inglés con calidad cercana al modelo de referencia (perplejidad 4,716 frente a 4,712 del reference).
- Generación de código: 12 de 12 tareas de programación superan sus tests unitarios a temperatura 0.
- Tool calling / function calling: 4 de 4 llamadas correctas en las pruebas declaradas.
- Razonamiento multi-paso y uso como agente, gracias a la ventana de contexto (longitud no especificada).
- Capacidades multimodales: pipeline image-text-to-text, admite entrada de imagen y texto.
- Modo sin censura: 0 de 8 rechazos en prompts límite que el Qwen original rechaza.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1` con nombre de modelo `qwen4-35b-a3b-uncensored`.
- Soporte multiusuario: hasta 6 usuarios concurrentes con 228 tok/s agregados.
- No se declaran capacidades de audio ni modo thinking explícito.

## Casos de uso

- Asistencia de código en local: el modelo genera código que supera tests unitarios en el 100% de las pruebas declaradas, con 112 tok/s en código, lo que permite integrarlo en un flujo de edición y verificación sin salir de la máquina.
- Atención al cliente automatizada: el servidor compatible con OpenAI permite conectar frameworks existentes; el soporte multiusuario (hasta 6 concurrentes) lo hace viable para equipos pequeños.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados y responder sobre ellos.
- Agentes autónomos con tool calling: las 4 de 4 llamadas correctas y la decodificación especulativa reducen la latencia en bucles de razonamiento multi-paso.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar comportamientos sin rechazos en entornos controlados, comparando con el modelo original.
- Generación de contenido creativo sin restricciones: útil para escritura de ficción o guiones donde el modelo base rechazaría ciertos temas.
- Despliegue en hardware de borde: un único DGX Spark (GB10, 128 GB de memoria unificada) sirve el modelo con ~70 GB de memoria libre en ejecución, sin necesidad de clúster.

## Benchmarks y rendimiento

Datos declarados en la model card (no verificados de forma independiente):

| Métrica | Este repo | Fastest build | llama.cpp Q8_0 |
|---|---:|---:|---:|
| Tokens/s en código (1 usuario) | 112 | 138 | ~50 |
| Tokens/s en prosa (1 usuario) | 96 | 115 | ~50 |
| Tokens/s tras documento de 8K | 96 | 121 | no disponible |
| Tokens/s total con 4 usuarios | 189 | no disponible | no disponible |
| Tokens/s total con 6 usuarios | 228 | no disponible | no disponible |
| Perplejidad (corpus 261K tokens) | 4,716 | 4,759 / 4,794 | no disponible |
| KL medio vs referencia 16-bit | 0,0136 | 0,0415 / 0,0657 | no disponible |
| Coincidencia top-1 | 95,6% | 92,1% / 90,2% | no disponible |

Pruebas funcionales a temperatura 0: 12/12 tareas de código, 4/4 tool calls, 0/8 rechazos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: DGX Spark u otra máquina GB10 (ASUS Ascent GX10, Dell Pro Max GB10) con DGX OS / Ubuntu 24.04 y driver CUDA 13.0 o superior.
- Memoria: ~70 GB libres durante la ejecución (memoria unificada del GB10, 128 GB totales).
- Disco: ~49 GB libres; la descarga son 44 GB.
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el motor está compilado para GB10 y el modelo en BF16 original requiere 114 GB.
- Despliegue: exclusivamente mediante el motor Infernix incluido (scripts `install.sh` y `serve.sh`), con Docker y el usuario en el grupo `docker`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Instalación: ~20 minutos de compilación del motor en Docker; arranque del servidor en 1-3 minutos.
- Latencia y throughput: 112 tok/s en código y 96 tok/s en prosa con un usuario; 228 tok/s agregados con 6 usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B Uncensored NVFP4) | 35B | 3B | no disponible | Apache 2.0 | Solo GB10 / Infernix |
| Qwen4-35B-A3B Uncensored (BF16 original) | 35B | 3B | no disponible | Apache 2.0 | Cualquier GPU con 114 GB+ |
| Qwen4-35B-A3B Uncensored Q8_0 (llama.cpp) | 35B | 3B | no disponible | Apache 2.0 | Amplio (llama.cpp) |
| Build "Fastest" del mismo autor | 35B | 3B | no disponible | Apache 2.0 | Solo GB10 / Infernix |

La comparativa se limita al ecosistema del propio modelo base, ya que la información proporcionada no incluye alternativas de otros fabricantes con especificaciones verificables.

## Limitaciones y advertencias

- Modelo sin censura: elimina los rechazos ante prompts sensibles, lo que puede producir contenido inapropiado, dañino o ilegal. No apto para aplicaciones orientadas al público sin filtros adicionales.
- Solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no especificada en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización a 4 bits en expertos introduce una deriva adicional (KL 0,0136 frente a la referencia de 16 bits, 95,6% de coincidencia top-1).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base uncensored puede conllevar riesgos legales y reputacionales según el contexto de uso.
- Dependencia total de hardware GB10 y del motor Infernix: no es portable a otras GPU ni a stacks estándar como vLLM o llama.cpp.
- Artefacto con cero descargas y cero likes; sin validación comunitaria ni mantenimiento garantizado.
- La model card está truncada en la información proporcionada; pueden existir detalles adicionales no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Build "Fastest": https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release previo del mismo autor (Qwen3.8 DGX): https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference

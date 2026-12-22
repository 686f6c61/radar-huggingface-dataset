# riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-oQ5e es una cuantizacion mixta de 5/8 bits en formato MLX del modelo multimodal NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, publicada por riatlabs en el contexto del proyecto RECOMPUTE-AI. No se trata de un lanzamiento oficial de NVIDIA, sino de una conversion derivada pensada para ejecutar el modelo en Apple Silicon con memoria unificada, generada con el cuantizador oQ de oMLX 0.8.5.

El modelo emplea el tipo de arquitectura `nemotron_h_omni`, con torre de vision incluida sin cuantizar y un lenguaje de 120B parametros totales y 12B activos segun el nombre del modelo base (dato no verificado en la model card de esta cuantizacion). La cuantizacion reduce el peso en disco a 87,7 GB (81,7 GiB) repartidos en 16 shards de safetensors, lo que permite cargarlo en equipos con 256 GB de memoria unificada.

Su relevancia radica en que demuestra que un modelo multimodal de 120B puede servirse en hardware de consumo profesional de Apple con velocidades de decodificacion de unos 60 tok/s, a costa de eliminar la cabeza MTP (multi-token prediction) que permitiria decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_omni` (transformer hibrido con componentes SSM y torre de vision; detalles completos en la model card del base) |
| Parametros totales | 120B (segun nombre del modelo base; no verificado en esta ficha) |
| Parametros activos | 12B (segun nombre del modelo base; no verificado en esta ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta 5/8 bits: 5-bit afin con group size 64 en el modelo de lenguaje, con 274 capas retenidas a 8 bits (embeddings, `lm_head`, proyecciones q/k/v/o de atencion, `in_proj`/`out_proj` del SSM, proyecciones de expertos compartidos y latentes); torre de vision sin cuantizar |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW License Agreement, version 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors MLX (16 shards, 87,7 GB / 81,7 GiB) |

## Arquitectura y entrenamiento

El modelo base es un `nemotron_h_omni` de NVIDIA, con arquitectura hibrida que combina capas de atencion con capas SSM (state space model) y una torre de vision para entrada image-text-to-text. Esta cuantizacion conserva la torre de vision sin cuantizar y aplica cuantizacion afin de 5 bits con group size 64 al modelo de lenguaje, manteniendo 274 capas en 8 bits para preservar sensibilidad numerica en embeddings, `lm_head`, proyecciones de atencion, proyecciones SSM y proyecciones de expertos compartidos.

La matriz de importancia se genero con el conjunto de calibracion `oqe_code_multilingual` a longitud de secuencia 512, con recoleccion adaptativa (128 muestras solicitadas, 352 procesadas) y 353 de 353 entradas aplicadas sin discrepancias. El refinamiento se omitio y la recoleccion se hizo a traves de un modelo proxy. No se incluyen los tensores de la cabeza MTP del modelo BF16 original (0 tensores MTP en el indice de pesos), por lo que no es posible usar decodificacion especulativa con MTP con estos pesos. Los datos de entrenamiento, composicion del dataset y si hubo RLHF/DPO no estan disponibles en esta ficha; deben consultarse en la model card del modelo base.

## Capacidades

- Generacion de texto conversacional multilingue en en, es, fr, de, it y ja.
- Comprension de imagenes (pipeline image-text-to-text): la prueba de humo verifico correctamente la identificacion de una imagen con mitad izquierda roja y mitad derecha azul.
- Razonamiento aritmetico: la prueba con 347 × 29 devolvio 10063 correctamente.
- Generacion de codigo: la prueba con una funcion Python `is_prime` paso 8 de 8 casos de prueba.
- Tool calling / function calling: la prueba devolvio `get_weather({"city": "Graz"})` con finish reason `tool_calls`.
- Modo de razonamiento (thinking): todas las peticiones de la prueba de humo generaron tokens de razonamiento (entre 39 y 512); la model card menciona etiquetas think.
- Razonamiento multiturno y prompts largos: se proceso un prompt de 9.514 tokens con prefill de 864,0 tok/s.
- Capacidades de agente y multi-step reasoning: implicitas en el soporte de tool calling y modo thinking, aunque no se detallan en la informacion disponible.
- Capacidades especiales de vision, audio o SSM: la arquitectura `nemotron_h_omni` los sugiere, pero los detalles no estan disponibles en esta ficha.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo puede desplegarse con oMLX en un M5 Ultra de 256 GB y servir una API compatible con OpenAI, gestionando peticiones de imagen y texto con latencia de primer token de 0,24 a 1,28 s en peticiones cortas.
- Atencion al cliente automatizada: soporta conversaciones multi-turno y tool calling (verificado con `get_weather`), lo que permite integrar consultas a sistemas externos en flujos de atencion.
- Generacion de codigo asistida: la prueba `is_prime` con 8 de 8 casos superados y el conjunto de calibracion `oqe_code_multilingual` indican uso viable en tareas de programacion, aunque sin benchmarks publicados de HumanEval o similares.
- Analisis de imagenes en local: la torre de vision sin cuantizar permite clasificar o describir imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Razonamiento matematico y resolucion de problemas: el modelo resuelve operaciones aritmeticas correctamente y genera tokens de razonamiento, adecuado para asistencia en calculos y problemas estructurados.
- Procesamiento de prompts largos: con 9.514 tokens procesados a 864 tok/s de prefill, es adecuado para resumir o analizar documentos extensos en local.
- Prototipado de agentes con tool calling: el finish reason `tool_calls` y el modo thinking permiten construir agentes de varios pasos sobre la API de oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba de humo (smoke test) con una peticion por comprobacion, sin comparacion con el modelo BF16 y sin metricas de calidad:

| Comprobacion | Resultado | Tiempo al primer token | Decodificacion |
|---|---|---|---|
| Carga + primera respuesta | ok (carga 8,49 s incluida) | 10,44 s | 60,35 tok/s |
| Imagen (mitad roja, mitad azul) | correcto | 1,28 s | 60,70 tok/s |
| Aritmetica (347 × 29) | correcto: 10063 | 0,24 s | 60,25 tok/s |
| Codigo Python (`is_prime`) | 8 de 8 casos pasan | 0,26 s | 60,49 tok/s |
| Respuesta en aleman | texto en aleman, sin caracteres CJK | 0,26 s | 60,59 tok/s |
| Tool call | `get_weather({"city": "Graz"})`, `tool_calls` | 0,54 s | 59,22 tok/s |
| Prompt largo (9.514 tokens, cache fria) | prefill 864,0 tok/s; salida limitada a 512 tokens | 11,01 s | 59,55 tok/s |

Mediana de decodificacion: 60,35 tok/s (rango 59,22 a 60,70). Mediciones unicas en maquina ociosa; no se midieron otras longitudes de contexto.

## Requisitos de hardware

- VRAM/memoria estimada: oMLX reporta 82,21 GB de memoria de modelo cargado; huella pico del proceso de 92 GB sin swap en un M5 Ultra de 256 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con al menos 128 GB de memoria unificada para margen operativo; probado en Apple M5 Ultra con 256 GB. No se han probado GPUs NVIDIA con estos pesos MLX.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales (24-48 GB); requiere Apple Silicon de gama alta con memoria unificada grande.
- Opciones de despliegue: oMLX 0.8.6 (unico runtime probado), con servidor compatible con la API de chat completions de OpenAI; imagenes como partes `image_url`. Otros runtimes MLX no se probaron.
- Latencia y throughput: decodificacion mediana de 60,35 tok/s; prefill de 864,0 tok/s en prompt de 9.514 tokens; tiempo al primer token de 0,24 a 1,28 s en peticiones cortas y 10,44 s en la primera peticion tras carga.
- Nota: la cabeza MTP no esta incluida; la decodificacion especulativa con MTP no esta disponible y no mejora la velocidad (oMLX registra incompatibilidad `mtp_heads=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-oQ5e (esta ficha) | 120B totales / 12B activos (segun nombre) | no disponible | Smoke test: 60,35 tok/s decodificacion, 864 tok/s prefill en M5 Ultra | OpenMDW 1.1 | Hugging Face, MLX |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B totales / 12B activos (segun nombre) | no disponible | No disponible en esta ficha; incluye cabeza MTP para decodificacion especulativa | OpenMDW 1.1 | Hugging Face, BF16 |
| Otros modelos multimodales de ~100B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparaciones con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La prueba de humo no es una evaluacion de calidad: una peticion por comprobacion, sin puntuaciones de benchmark y sin comparacion contra el modelo BF16.
- No incluye la cabeza MTP; la decodificacion especulativa con MTP no esta disponible con estos pesos.
- Solo se ha probado con oMLX 0.8.6; otros runtimes MLX no han sido validados.
- La cuantizacion mixta 5/8 bits puede introducir degradacion respecto al BF16 en tareas sensibles, aunque no se ha medido.
- La torre de vision no esta cuantizada, lo que incrementa el tamano en disco (87,7 GB) y la memoria necesaria (82,21 GB reportados).
- La matriz de importancia se genero con un modelo proxy y sin paso de refinamiento, lo que puede afectar la fidelidad de la cuantizacion.
- Requiere hardware Apple Silicon con memoria unificada muy alta (probado en M5 Ultra de 256 GB); no es desplegable en GPUs de consumo convencionales.
- Los sesgos, riesgos de alucinacion y notas de seguridad, privacidad y explicabilidad no se detallan en esta ficha; la model card remite a los archivos `bias.md`, `explainability.md`, `privacy.md` y `safety.md` del modelo base.
- La licencia OpenMDW 1.1 permite uso comercial segun sus terminos, pero debe revisarse el texto completo en el enlace de licencia antes de uso en produccion.
- La informacion de parametros (120B/12B) proviene del nombre del modelo y no esta verificada en la model card de esta cuantizacion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio oMLX: https://github.com/jundot/omlx

# yuanhau/vortexq-qwen4-bundle

## Resumen

VortexQ es un motor de inferencia y un formato de cuantización propietario (`.vxq`) empaquetado junto con pesos cuantizados de un supuesto modelo Qwen4-35B-A3B de arquitectura MoE (35.000 millones de parámetros totales, 3.000 millones activos). El paquete lo publica el usuario `yuanhau` en Hugging Face y su objetivo declarado es ejecutar dicho modelo en una única GPU NVIDIA de 12 GB de VRAM, algo imposible con los formatos y motores convencionales para un modelo de ese tamaño. Incluye además una torre de visión, una tabla n-gram para decodificación especulativa, un servidor Python con API compatible con OpenAI y una interfaz web con dashboard.

El interés del bundle no reside en el modelo en sí (del que no se aportan datos de entrenamiento, dataset ni evaluación), sino en la propuesta de ingeniería: un motor CUDA propio que combina cuantización agresiva, decodificación especulativa mediante tabla n-gram mapeada en memoria y gestión de KV cache con *spilling* a disco. El autor reporta unos 105-115 tokens por segundo en una RTX 3060 de 12 GB para una petición individual.

Conviene tratarlo con cautela: el repositorio no tiene descargas ni *likes*, no declara licencia, no publica benchmarks reproducibles y el modelo base "Qwen4-35B-A3B" no está identificado con un enlace al modelo original. La ficha describe lo que el autor declara; los datos no verificables se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, según tags del autor; detalles de capas y atención no disponibles |
| Parametros totales | 35.000 millones (35B) según el nombre del modelo |
| Parametros activos | 3.000 millones (3B) según el nombre del modelo |
| Longitud de contexto | 131.072 tokens configurados en el servidor (`--ctx 131072`); presupuesto de KV cache de 524.288 tokens con *spill* a disco |
| Tipos de cuantizacion | Formato propietario `.vxq` (pesos de 9,9 GB); tabla n-gram en `int4` (10,9 GB); no compatible con GGUF, AWQ, GPTQ ni bitsandbytes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.vxq` (pesos), `.vxv` (torre de visión), `.int4` (tabla n-gram), tokenizer binario propio |
| Tamano del repositorio | 21,3 GB |
| Requisitos de sistema | Linux x86_64 o WSL2, GPU NVIDIA sm_75 o superior con 12 GB de VRAM, CUDA 13.1, ~22 GB de disco en ext4 |
| API expuesta | Compatible con OpenAI (`/v1/chat/completions`, `/v1/models`), `/health`, `/dashboard` |

## Arquitectura y entrenamiento

El autor no documenta el entrenamiento del modelo base: no hay número de tokens, composición del dataset, ni referencia a RLHF, DPO o ajuste por preferencias. Tampoco se indica qué variante de Qwen4-35B-A3B se ha cuantizado ni se enlaza al modelo original. Todo lo que se sabe de la arquitectura proviene del nombre y de los tags: se trata de un transformer con mezcla de expertos, 35B totales y 3B activos por token.

La innovación técnica documentada está en el motor, no en el modelo. VortexQ implementa en CUDA (`vortexq_qwen4.cu`) un runtime que carga pesos `.vxq` con E/S directa (`O_DIRECT`, `preadv2`, `mmap`), aplica decodificación especulativa con una tabla n-gram de 10,9 GB mapeada en memoria y mantiene estadísticas de frecuencia de expertos (`hot_freq_v5.bin`, 40 KB) para precargar los expertos más usados vía el flag `--hot`. El servidor gestiona la KV cache con un presupuesto configurable y *spilling* a disco (`--spill-dir`, `--spill-cap-mb`), lo que permite anunciar 131k de contexto pese a los 12 GB de VRAM. Los kernels "fast small-batch" (`[SFX2]`) se activan al arrancar. El binario precompilado cubre sm_75 y sm_86 con CUDA 13.1 y el código fuente permite recompilar con `nvcc`.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B (sin evaluación publicada en este bundle).
- Tool calling / function calling, con una prueba incluida (`tests/bench_tools.py`, 20 peticiones, resultado esperado 20/20).
- Capacidades de visión mediante torre separada (`Qwen4-35B-A3B-vision.vxv`, 450 MB).
- Decodificación especulativa con tabla n-gram para acelerar la generación.
- Servidor con API compatible con OpenAI, lo que facilita integración con clientes existentes.
- Interfaz web de chat y dashboard de métricas (`metrics.py`).
- Soporte multilingüe: no disponible (no se declara lista de idiomas).
- Modo *thinking* explícito: no disponible en la documentación.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de gama media: el bundle está pensado para ejecutar un MoE de 35B en una RTX 3060 de 12 GB, lo que permite tener un modelo grande en local sin infraestructura de centro de datos.
- Asistente de código en local: la API compatible con OpenAI permite conectarlo a extensiones de editor o scripts CLI que ya hablan el protocolo de OpenAI, manteniendo el código en la máquina del desarrollador.
- Automatización con tool calling: el servidor expone function calling y el paquete incluye un test específico, útil para pipelines de agentes que invocan herramientas externas.
- Procesamiento de documentos largos: con `--ctx 131072` y *spill* de KV cache a disco, se pueden enviar conversaciones o documentos extensos aunque la VRAM sea limitada, a costa de latencia adicional.
- Análisis de imágenes con la torre de visión: tareas de descripción, extracción de texto o preguntas sobre capturas, integráveis vía la misma API.
- Laboratorio de experimentación en cuantización: al incluir el código fuente CUDA del motor, sirve para estudiar técnicas de cuantización extrema, decodificación especulativa y offloading de KV cache.
- Despliegue doméstico con systemd: el ejemplo `vortexq.service.example` permite dejarlo como servicio de usuario persistente en un equipo personal o en WSL2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (ni MMLU, ni HumanEval, ni GSM8K, ni comparativas con otros modelos). El único dato de rendimiento es la velocidad de decodificación reportada por el autor:

| Metrica | Valor declarado | Contexto |
|---|---|---|
| Decodificación (1 petición) | ~105-115 tok/s | RTX 3060 12 GB, sm_86, longitud de salida 300 tokens, contexto 4096 |
| Tool calling | 20/20 esperado | `tests/bench_tools.py` con `tests/oc_fixture.json` |
| Contexto máximo configurado | 131.072 tokens | Con `--kv-budget-tokens 524288` y *spill* a disco |
| Slots concurrentes | 8 | `--slots 8` en el ejemplo de servicio |

Estos valores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM: 12 GB mínimos (probado en RTX 3060 12 GB); el flag `--vram-cap-mb 11264` reserva ~11 GB y deja margen para el escritorio.
- GPU compatibles: sm_75 o superior (Turing, Ampere, Ada, Hopper). El binario precompilado cubre sm_75 y sm_86; para otras arquitecturas hay que recompilar con `nvcc`.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores. No cabe en GPUs de 8 GB.
- RAM: 8 GB mínimo con los ajustes de bajo consumo (`--kv-budget-tokens 262144`, `--rb-keep 2`, `VQ_RAM_KEEP_MB=512`); 16 GB o más recomendable.
- Disco: ~22 GB en sistema de ficheros Linux local (ext4). En WSL2 debe residir dentro del sistema de ficheros de la distro, no en `/mnt/c`.
- Software: Linux x86_64 o WSL2 (Ubuntu 24.04), CUDA 13.1 para recompilar, Python 3.12 (solo biblioteca estándar en el servidor).
- Motores de despliegue: exclusivamente el motor propio VortexQ (`engine/vq_sfx2_rel`) más `server/server_ms.py`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Throughput: ~105-115 tok/s por petición según el autor; no se documenta throughput agregado con 8 slots.

## Comparativa con modelos similares

No hay datos públicos del modelo base Qwen4-35B-A3B en este bundle, por lo que la comparación se limita a la propuesta de despliegue. Se comparan alternativas habituales para ejecutar MoE de ~30-40B en local:

| Modelo / solucion | Parametros | Contexto | Formato | Licencia | Despliegue en 12 GB |
|---|---|---|---|---|---|
| VortexQ + Qwen4-35B-A3B (este bundle) | 35B totales / 3B activos | 131.072 (con spill) | `.vxq` propietario | no disponible | Sí, motor propio |
| Qwen3-30B-A3B (referencia de la familia Qwen) | 30B totales / 3B activos | 32.768 nativo (extensible) | safetensors, GGUF | Apache 2.0 | Parcial con cuantización agresiva y offloading |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32.768 | safetensors, GGUF | Apache 2.0 | No en 12 GB sin offloading severo |
| Llama 3.1 8B | 8B densos | 131.072 | safetensors, GGUF | Llama 3.1 Community | Sí, holgado |

La ventaja declarada de VortexQ es la combinación de contexto largo y MoE de 35B en 12 GB; la desventaja es la ausencia total de ecosistema, licencia y verificación independiente frente a las alternativas estándar.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Modelo base no identificado: no se enlaza al Qwen4-35B-A3B original ni se indica su procedencia, lo que impide verificar la cadena de licencias y la integridad de los pesos.
- Formato y motor cerrados: `.vxq` no carga en transformers, llama.cpp ni vLLM; migrar a otro stack requeriría reconvertir desde el modelo original, que no se distribuye aquí.
- Sin benchmarks ni evaluación independiente: no hay datos de calidad (MMLU, HumanEval, GSM8K) que permitan comparar con alternativas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; riesgo de abandono y de falta de soporte.
- Dependencia de Linux: usa APIs exclusivas de Linux (`mmap`, `preadv2`, `O_DIRECT`); no compila de forma nativa en Windows.
- Riesgo de alucinación y sesgos: inherente a cualquier LLM; no hay model card del modelo base que documente sesgos conocidos ni filtros de seguridad. La tabla n-gram se etiqueta como "Uncensored", lo que sugiere ausencia de moderación.
- Rendimiento con contexto largo: los 131k tokens dependen de *spill* de KV cache a disco, con latencia adicional no cuantificada.
- Cuantización agresiva: pasar de 35B a 9,9 GB implica una compresión muy alta cuyas pérdidas de calidad no se documentan.
- Sin garantías de reproducibilidad: el binario precompilado solo cubre sm_75 y sm_86; en otras GPUs hay que recompilar y validar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuanhau/vortexq-qwen4-bundle
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a VortexQ o a este bundle.

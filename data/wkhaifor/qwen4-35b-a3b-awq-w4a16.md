# wkhaifor/Qwen4-35B-A3B-AWQ-W4A16

## Resumen

Qwen4-35B-A3B-AWQ-W4A16 es una cuantización comunitaria en AWQ de 4 bits del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del modelo base. La publica el usuario wkhaifor y emplea el formato compressed-tensors con pesos INT4 en los expertos enrutados y activaciones en BF16, orientada a inferencia con vLLM. El repositorio es autocontenido (incluye la tabla de embeddings PLE en BF16) y pesa 65,84 GB.

La tecnología subyacente es una búsqueda de escalas de canal AWQ ejecutada por separado para los expertos enrutados observados durante la calibración (10.233 expertos registrados en el log; 10.240 expertos enrutados empaquetados en INT4 en la exportación). Solo tres proyecciones por experto enrutado usan INT4; el resto de componentes permanece en BF16, lo que explica el tamaño final.

El interés del modelo ahora mismo reside en su estrategia de despliegue: el repositorio incluye soporte de decodificación especulativa con multi-token prediction (MTP) y un lanzador de vLLM con cuatro modos, e informa de rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell de 96 GB. El punto de entrada recomendado es el modo `bf16-2`, que alcanzó 44,52 tokens/s por flujo y 770,94 tokens/s agregados con 32 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), clase `Qwen4MoeForConditionalGeneration`; Transformer disperso con expertos enrutados |
| Parametros totales | 35B segun la nomenclatura del modelo base (recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B segun la nomenclatura del modelo base (recuento no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ W4A16: pesos INT4 en proyecciones de expertos enrutados, activaciones BF16; esquema compressed-tensors (`pack-quantized` detectado desde `config.json`) |
| Idiomas soportados | No disponibles (la model card indica pruebas de chat en texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors + compressed-tensors; siete shards numerados, `model_mtp.safetensors` e indice `model.safetensors.index.json` |

Detalle adicional de pesos: 8 ficheros de `.safetensors` suman 65.844.882.488 bytes (unos 61,32 GiB), frente a los 33 ficheros y 113,65 GB del repositorio upstream, una reducción del 42,06 %. La tabla de embeddings n-gram PLE en BF16 ocupa aproximadamente 40,96 GB dentro del primer shard.

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales y 3B activos por token según la nomenclatura del identificador. La cuantización AWQ se aplicó solo a las proyecciones de los expertos enrutados: AWQ buscó escalas de canal específicas por experto observado en calibración (log con 10.233 búsquedas), y la exportación empaqueta los 10.240 expertos enrutados en INT4. Las activaciones se mantienen en BF16, de modo que el patrón es W4A16 en lugar de W4A8 o W4A4.

El repositorio incorpora además un componente de multi-token prediction (MTP) en un fichero separado, `model_mtp.safetensors`, utilizado para decodificación especulativa en vLLM mediante `--speculative-config`. La model card documenta que heredar la configuración INT4 del backbone en la capa MTP provoca un error de `w2_weight` ausente al cargar `mtp.layers.40.mlp.experts`, por lo que la configuración del borrador debe pasarse al margen. No se informan datos sobre tokens de preentrenamiento, composición del dataset ni fases de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generación de texto conversacional; la model card indica "text chat tested" sobre una única GPU Blackwell.
- Razonamiento y generación de texto autoregresiva como modelo base de la familia Qwen4.
- Decodificación especulativa con MTP del propio modelo: modos `bf16-2` y `bf16-3` con 2 y 3 tokens borrador, y modo `nvfp4-3` con cabeza de borrador en NVFP4 para kernels compatibles con Blackwell.
- Modo de cabecera de borrador desactivado (`off`) para comprobaciones de compatibilidad y comparativa de latencias.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de pensamiento: no disponibles en la información proporcionada.
- Capacidades multilingües explícitas: no disponibles; el etiquetado de idiomas del repositorio está vacío.

## Casos de uso

- Servicio de chat de texto con vLLM: el repositorio incluye un lanzador listo para `vllm serve` con configuración de decodificación especulativa validada a 44,52 tokens/s por flujo y 770,94 tokens/s agregados con 32 peticiones concurrentes en RTX PRO 6000 Blackwell de 96 GB, escenario típico de API interna con alta concurrencia.
- Inferencia en nodos con una sola GPU de 96 GB: al ser un repositorio autocontenido de 65,84 GB con el PLE incluido, permite servir el MoE cuantizado sin descargar el modelo base de 113,65 GB ni un fichero PLE aparte.
- Ajuste de latencia de primer token frente a decodificación: los modos `off`, `bf16-2` y `bf16-3` permiten elegir entre menor latencia de primer token y mayor velocidad de decodificación (hasta 48,07 tokens/s con `bf16-3` en respuestas largas de un solo usuario).
- Evaluación comparativa de cuantizaciones comunitarias: el formato compressed-tensors con `pack-quantized` permitido a vLLM facilita sustituir checkpoints INT4 en un pipeline de benchmarking existente y repetir las pruebas de decodificación estándar y especulativa.
- Despliegue con verificación de integridad de pesos: el repositorio publica `SHA256SUMS` y un índice de pesos con MTP incluido, adecuado para pipelines de CI/CD que validen artefactos antes de arrancar el servidor.
- Investigación sobre cuantización por experto en MoE: el log de calibración de 10.233 expertos enrutados documenta cómo se completan los pesos empaquetados hasta 10.240 expertos, útil para estudiar cobertura de calibración en arquitecturas MoE dispersas.

## Benchmarks y rendimiento

Datos publicados en la model card (rendimiento de inferencia, no calidad de tareas):

| Metrica | Valor |
|---|---|
| Throughput, modo `off` (MTP desactivado) | No disponible |
| Throughput por flujo, modo `bf16-2` | 44,52 tokens/s |
| Throughput agregado, modo `bf16-2`, 32 peticiones concurrentes | 770,94 tokens/s |
| Decodificación en respuestas largas, modo `bf16-3` | 48,07 tokens/s |
| Latencia de primer token por modo | Medida y publicada en la model card del autor ("first-token latency measurements"), no reproducida aquí |
| MMLU, HumanEval, GSM8K u otras tareas de calidad | No se han publicado resultados de benchmarks en la informacion disponible |

Hardware y software de la prueba: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB, un solo flujo y hasta 32 peticiones concurrentes; Ubuntu 22.06 x86_64, Python 3.12, PyTorch 2.14.0, Transformers 5.27.1, vLLM 0.36.0rc1.dev419+ge57cd7a03 (prerelease) y driver NVIDIA 590.44.01 con bibliotecas de compatibilidad CUDA 13.2 cargadas por el servidor.

## Requisitos de hardware

- Peso total en disco: 65,84 GB en 8 ficheros safetensors; el PLE en BF16 ocupa unos 40,96 GB del primer shard.
- VRAM mínima: no medida por el autor. Como referencia, los pesos ocupan 65,84 GB, a los que hay que sumar la caché KV, la longitud de contexto y la concurrencia; la configuración probada usó una GPU de 96 GB.
- GPU probada: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB). No se han probado otras GPU.
- Cabe en GPU de consumo: no disponible; el estado de pesos de 65,84 GB impide, con lo publicado, afirmar compatibilidad con GPU de consumo (24 GB o 48 GB) sin cuantización adicional.
- Despliegue: vLLM es el backend probado, con soporte de `compressed-tensors` y `Qwen4MoeForConditionalGeneration`; debe dejarse que vLLM detecte `pack-quantized` desde `config.json` y no forzar el formato heredado `--quantization awq`.
- Modo `nvfp4-3` de la cabecera MTP: requiere kernels compatibles en Blackwell.
- llama.cpp, Ollama, TGI: no disponible en la información proporcionada; el repositorio no publica GGUF.
- Latencia y throughput: 44,52 tokens/s por flujo y hasta 770,94 tokens/s agregados con 32 peticiones concurrentes en modo `bf16-2`; 48,07 tokens/s de decodificación en modo `bf16-3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-W4A16 (este) | 35B totales / 3B activos (nomenclatura, no verificado) | No disponible | 44,52 tok/s por flujo; 770,94 tok/s agregado a 32 peticiones (RTX PRO 6000 96 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos (nomenclatura, no verificado) | No disponible | No disponible | Apache-2.0 (heredada por el derivado) | Repositorio upstream enlazado a ModelScope |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de terceros comparables en la información proporcionada; la única referencia cuantitativa es la reducción de tamaño del 42,06 % frente a los 113,65 GB del upstream, lograda al mantener en BF16 el PLE y las proyecciones no enrutadas.

## Limitaciones y advertencias

- Es una cuantización comunitaria con 0 descargas y 0 likes en el momento de la consulta; no hay validación de calidad de tareas (benchmarks de razonamiento, código o matemáticas) publicada por el autor.
- La cuantización W4A16 en expertos enrutados puede degradar la precisión respecto al modelo BF16; no se publican evaluaciones de divergencia.
- La calibración cubrió 10.233 de los 10.240 expertos enrutados: 7 expertos quedan empaquetados en INT4 sin búsqueda registrada.
- La VRAM mínima no está medida; el repositorio requiere más de 65,84 GB solo para pesos, lo que descarta, con lo publicado, ejecución en GPU de consumo.
- El entorno probado usa una build prerelease de vLLM (0.36.0rc1.dev419), PyTorch 2.14.0 y Transformers 5.27.1; otras GPU, drivers y versiones de vLLM no han sido probadas.
- La verificación requiere ejecutar `sha256sum -c SHA256SUMS` sobre todo el conjunto de pesos; archivos faltantes o corruptos deben reemplazarse antes de arrancar.
- No se deben renombrar ni mover ficheros: el índice de pesos incluye MTP y el lanzador crea un enlace simbólico al shard original en un directorio temporal.
- Heredar la configuración INT4 del backbone para la capa MTP provoca un error de carga de `w2_weight`; hay que pasar la configuración del borrador por separado con `--speculative-config`.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de licencia y atribución); no hay datos sobre licencias adicionales del upstream en la model card.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles.
- El modo `nvfp4-3` depende de kernels compatibles con Blackwell; en otras arquitecturas no está garantizado.
- La etiqueta de parámetros (35B/3B) procede del nombre del modelo base y no está verificada; no se ha inferido tamaño de pesos ni VRAM a partir de ella.

## Enlaces

- Hugging Face: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-AWQ-W4A16
- Modelo base (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-AWQ-W4A16/blob/main/README_zh.md
- Índice de pesos: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-AWQ-W4A16/blob/main/model.safetensors.index.json
- Wheel de vLLM probada: https://wheels.vllm.ai/e57cd7a03415ef27e5d8728ee89682550d66e970/vllm-0.36.0rc1.dev419%2Bge57cd7a03-cp311-abi3-manylinux_2_28_x86_64.whl
- Commit de vLLM: https://github.com/vllm-project/vllm/tree/e57cd7a03415ef27e5d8728ee89682550d66e970

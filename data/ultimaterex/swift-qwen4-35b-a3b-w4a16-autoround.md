# ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Swift-Qwen4-35B-A3B-W4A16-AutoRound es una cuantizacion INT4 del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de razonamiento eficiente sobre Qwen/Qwen4-35B-A3B. El autor de la cuantizacion es ultimaterex, que aplica la receta AutoRound (W4A16, grupo 128, simetrica, 200 iteraciones) para reducir el modelo hasta que quepa en una unica GPU de 24 GB, en concreto una RTX 3090, ejecutandose con vLLM y decodificacion especulativa MTP. La arquitectura de origen es un transformer MoE (mezcla de expertos) con atencion hibrida que incluye proyecciones DeltaNet y un indexador QSA, ademas de un tower de vision, por lo que el pipeline declarado es image-text-to-text.

El modelo base Qwen4-35B-A3B combina expertos enrutados con atencion y un mecanismo de hyper-connections; Swift es la variante de UkisAI que reduce el numero de tokens de razonamiento manteniendo la misma arquitectura. Esta cuantizacion conserva el tower de vision en BF16 sin cambios y mantiene los routers, gates, expertos compartidos y normas en BF16, dejando en INT4 unicamente los expertos enrutados, la atencion y las proyecciones DeltaNet. La tabla N-gram (PLE/Engram) se toma directamente del modelo FP8 oficial de Qwen al ser byte-identica.

La relevancia practica es clara: permite desplegar un MoE de 35B con vision y contexto de hasta 128K tokens en hardware de consumo, con un rendimiento medido de aproximadamente 187 tok/s en decodificacion de codigo y 7,5K tok/s en prefill sobre una RTX 3090. La licencia Apache-2.0 y la compatibilidad con vLLM lo hacen adecuado para prototipado e inferencia en produccion de baja escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + QSA), hyper-connections y tower de vision |
| Parametros totales | 6.440.814.743 (segun safetensors del repo; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (indicado en el nombre del modelo base) |
| Longitud de contexto | Hasta 128K tokens con KV en FP8; 64K con KV BF16 maximo; 32K con KV BF16 por defecto |
| Tipos de cuantizacion | W4A16 INT4 (grupo 128, simetrica, AutoRound 200 iteraciones, calibracion 128 x 2048); MTP en INT4 grupo 32; routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, expertos compartidos y normas en BF16; tabla N-gram en FP8; vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con innovaciones estructurales: proyecciones DeltaNet para atencion eficiente, un indexador QSA, hyper-connections y expertos compartidos ademas de los enrutados. Incluye un tower de vision que lo habilita para tareas image-text-to-text. La variante Swift de UkisAI es un fine-tune orientado a eficiencia de razonamiento: reduce el numero de tokens de pensamiento frente al Qwen4 base manteniendo la misma arquitectura y pesos de vision.

La cuantizacion aplicada por ultimaterex sigue la receta AutoRound con 200 iteraciones y calibracion de 128 muestras de 2048 tokens. Los expertos enrutados, la atencion y las proyecciones DeltaNet se cuantizan a INT4 con grupo 128 y escalas simetricas; routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, expertos compartidos y normas permanecen en BF16. La capa MTP se cuantiza por separado (expertos enrutados INT4 con grupo 32 y escalas con recorte MSE) y el resto en BF16. La tabla N-gram PLE/Engram se importa del modelo Qwen4-35B-A3B-FP8 oficial, ya que es byte-identica a la de Swift, y vLLM la mantiene en NVMe. El tower de vision se conserva en BF16 sin modificaciones. El entrenamiento especifico de Swift (datos, tokens, RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante effort (por defecto `xhigh`, ajustable a `low` por peticion).
- Generacion de codigo y matematicas, con decodificacion especulativa MTP que acelera estos dominios (hasta 3 tokens de borrador con `MTP_N=3`).
- Vision image-text-to-text: descripcion de imagenes (probado con una imagen sintetica con formas y un numero).
- Tool calling / function calling: verificado como funcional en las pruebas del autor.
- Razonamiento multi-paso y uso como agente, favorecido por el modo de pensamiento y el contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contexto largo de hasta 128K tokens con KV en FP8 en una sola GPU.
- Compatible con la API OpenAI de vLLM.

## Casos de uso

- Despliegue de un MoE de 35B en una unica RTX 3090: la cuantizacion W4A16 permite ejecutar el modelo completo con contexto de 128K en 24 GB, ideal para laboratorios con hardware de consumo.
- Generacion de codigo en produccion: con ~187 tok/s de decodificacion y 88% de aceptacion de borradores MTP, es adecuado para asistentes de codigo interactivos y pipelines de CI/CD que requieran tool calling.
- Razonamiento matematico con control de coste: el modo de pensamiento con effort ajustable permite reducir tokens de salida (10-25% de ahorro observado en prompts faciles) sin perder calidad.
- Agentes multi-paso: el contexto de 128K y el soporte de tool calling habilitan flujos agenticos con historial largo y multiples llamadas a herramientas.
- Analisis de imagenes y documentos: el tower de vision en BF16 permite tareas image-text-to-text como descripcion, extraccion o respuesta sobre capturas y diagramas.
- Prototipado e investigacion: al ser Apache-2.0 y compatible con vLLM, sirve para experimentar con tecnicas de cuantizacion, decodificacion especulativa y atencion hibrida sin coste de licencia.
- Servicio de API compatible con OpenAI: `launch.sh` expone un endpoint en el puerto 8017 con el nombre de modelo `swift-qwen4`, integrable en aplicaciones existentes.

## Benchmarks y rendimiento

| Metrica | Swift (este repo) | Qwen4 base, misma receta |
|---|---|---|
| Perplejidad (docs de 32K tokens + codigo) | 3.462 | 3.515 |
| Decodificacion, codigo | ~187 tok/s, 88% aceptacion de borrador | no disponible |
| Prefill (prompts de 15K-28K) | ~7.5K tok/s | no disponible |
| Pool KV | 172K tokens | 172K tokens |
| Tool calls | OK | OK |
| Tokens de pensamiento (8 prompts cortos, temp 0) | 4.519 y 5.378 en dos ejecuciones | 6.038 |
| Mediana de tokens de pensamiento por prompt | 517-522 | 698 |

Las mediciones se realizaron en 1 x RTX 3090 con KV en FP8, contexto de 128K y `MTP_N=1`. El autor advierte que la muestra de tokens de pensamiento es pequena y que los conteos varian entre ejecuciones incluso a temperatura 0; una de las ejecuciones de Swift fallo una de las 8 respuestas (una suma de digitos). UkisAI reporta mayores ahorros en benchmarks agenticos y de codigo mas dificiles, pero esos datos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM: cabe en una GPU de 24 GB (probado en RTX 3090) con KV en FP8 y contexto de 128K; con KV BF16 por defecto se limita a 32K y deja espacio para un escritorio.
- GPU recomendadas: RTX 3090 (probada), Ampere o superior. Turing (2080 Ti) no es compatible porque Marlin MoE requiere FP16 y QSA de Qwen4 requiere BF16.
- Consumer GPU: si, en RTX 3090 y previsiblemente en RTX 4090 (24 GB) y A10/A5000 de 24 GB; no se han probado otras.
- Despliegue: vLLM con la imagen Docker `vllm/vllm-openai:qwen4` y runtime NVIDIA. Se incluye un parche `vllm-patch/mtp.py` necesario para evitar OOM en 24 GB.
- Opciones de contexto: `KV=default` (BF16, 32K), `KV=bf16max` (64K), `KV=fp8` (128K en tarjeta headless).
- Offload: `OFFLOAD_GIB=8` anade un nivel de prefijo en RAM de host.
- Vision: requiere `--limit-mm-per-prompt '{"image":1,"video":0}'` y reducir memoria, por ejemplo `--kv-cache-memory 1800000000 --max-model-len 65536` con FP8 KV (pool de 95K tokens).
- Rendimiento medido: ~187 tok/s en decodificacion de codigo y ~7.5K tok/s en prefill sobre RTX 3090.
- Almacenamiento: el repo ocupa 42,3 GB; la tabla N-gram FP8 se mantiene en NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-W4A16-AutoRound (este) | 35B totales / 3B activos | 128K (KV FP8) | INT4 W4A16 AutoRound | Apache-2.0 | 1 x 24 GB (RTX 3090) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 / FP8 oficial | Apache-2.0 | Multi-GPU o mayor VRAM |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Multi-GPU o mayor VRAM |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | 35B totales / 3B activos | 128K (KV FP8) | INT4 W4A16 AutoRound | Apache-2.0 | 1 x 24 GB (RTX 3090) |

La comparativa se limita a las variantes del mismo linaje Qwen4-35B-A3B, ya que no se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. La diferencia clave frente al base y al Swift en BF16 es la viabilidad en una sola GPU de 24 GB; frente a la cuantizacion del Qwen4 base, la ventaja es el menor consumo de tokens de pensamiento (perplejidad 3.462 frente a 3.515).

## Limitaciones y advertencias

- La muestra de benchmarks de tokens de pensamiento es muy pequena (8 prompts) y los conteos varian entre ejecuciones; una de las ejecuciones fallo una respuesta.
- No funciona en GPUs Turing (2080 Ti) por incompatibilidad de Marlin MoE (FP16) y QSA (BF16).
- El uso de vision requiere reducir el contexto o la memoria KV y ajustar flags de vLLM; el modo texto es el probado por defecto.
- El parche `vllm-patch/mtp.py` es necesario para evitar OOM en 24 GB; sin el, el borrador MTP construye su propio embedding y lm_head (1,9 GiB) antes de compartir los del objetivo.
- La tabla N-gram se mantiene en NVMe, lo que introduce dependencia de almacenamiento local rapido.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones de los modelos upstream (Qwen y UkisAI), ambos Apache-2.0.
- El ID del repo indica 35B-A3B, pero el recuento real de safetensors es de 6.440.814.743 parametros; conviene verificar el inventario de pesos antes de asumir el tamano nominal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base (Swift de UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial de Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantizacion equivalente del Qwen4 base: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Licencia Apache-2.0 de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE

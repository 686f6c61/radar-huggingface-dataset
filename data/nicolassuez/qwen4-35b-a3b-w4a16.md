# Nicolassuez/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantizacion de solo pesos (weight-only) en 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Nicolassuez. El objetivo es permitir el despliegue de un modelo MoE multimodal de gran tamano en una unica GPU Hopper (H100) mediante SGLang, reduciendo la huella de memoria de los expertos enrutados sin tocar el resto de componentes. No hay destilacion ni fine-tuning: el tokenizador, el procesador, la plantilla de chat y los ficheros de codigo son los originales de Qwen.

La particularidad del build es su estrategia de cuantizacion mixta: los expertos enrutados (33.000 millones de parametros) se comprimen a INT4 con grupos de 32 y escalas en BF16, mientras que la tabla de embeddings n-gram (20.500 millones de parametros) se conserva en FP8 E4M3 exactamente como la publica Qwen en su release FP8. El resto de pesos (Gated DeltaNet, atencion dispersa, expertos compartidos, routers, torre de vision, lm_head y pesos no-expertos del MTP) permanecen en BF16 sin modificar.

El resultado ocupa 45,7 GB en disco, de los cuales 25,2 GB van a la GPU (18,6 GB de expertos INT4 mas 6,7 GB en BF16) y los 20,5 GB de la tabla n-gram permanecen en memoria de host, ya que se trata de una operacion de lookup y no de multiplicacion matricial. Es relevante porque demuestra una ruta practica para servir modelos MoE multimodales de esta escala en hardware de una sola tarjeta, con soporte de decodificacion especulativa MTP y DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet, atencion dispersa con indexer, hyper-connections y torre de vision (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (indicado en el nombre del modelo base; no se detalla en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (grupo 32, simetrico, escalas BF16) en expertos enrutados; FP8 E4M3 en tabla n-gram; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors pack-quantized |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal que combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal), atencion dispersa con un indexer dedicado, expertos compartidos, routers, hyper-connections y una torre de vision para entrada image-text-to-text. Incluye ademas una capa MTP (multi-token prediction) que se usa para decodificacion especulativa. Los 40 layers del modelo contienen 256 expertos enrutados cada uno, con proyecciones gate, up y down.

Esta version no reentrena ni ajusta el modelo: aplica una cuantizacion data-free round-to-nearest sobre los expertos enrutados. Para cada grupo de 32 pesos se calcula la escala como `absmax * r / 7`, con `r` buscado sobre 11 ratios entre 1,0 y 0,75, y se conserva la escala redondeada a BF16 con el menor error cuadratico. El error relativo RMSE de los expertos INT4 frente a BF16 es de 0,090 de media y 0,126 maximo sobre 31.488 matrices. La separacion de los expertos fusionados (`experts.gate_up_proj` con forma [256, 1024, 2048]) se valido contra los pesos FP8 por experto de Qwen en la capa 0, con coseno 0,9996 en el emparejamiento correcto y proximo a 0 en el invertido.

La tabla n-gram se copia byte a byte desde el release FP8 de Qwen y se declara mediante `text_config.ple_embedding_dtype: float8_e4m3fn`. El formato de cuantizacion es compressed-tensors `pack-quantized`, con los expertos enrutados como `targets` y el resto de capas lineales en `ignore`.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagenes y texto combinados gracias a la torre de vision incluida en BF16.
- Tool calling y function calling, con parser dedicado `qwen4` en SGLang.
- Razonamiento multi-paso y modo de razonamiento, con `--reasoning-parser qwen4`.
- Decodificacion especulativa mediante MTP (NEXTN) o mediante el draft model DFlash2.
- Soporte de contexto largo (longitud exacta no disponible en la informacion proporcionada).
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Servicio de inferencia multimodal en una sola H100: el build cabe en 25,2 GB de VRAM (expertos INT4 mas pesos BF16) y mantiene la tabla n-gram en host, lo que permite atender peticiones image-text-to-text sin un cluster multi-GPU.
- Asistentes con tool calling en produccion: el parser `qwen4` de SGLang y el soporte de function calling permiten integrar el modelo en pipelines de agentes que consultan APIs externas o bases de datos.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 sin cuantizar conserva la calidad de extraccion sobre capturas, formularios o graficos, mientras los expertos INT4 reducen el coste por token.
- Razonamiento multi-paso con decodificacion especulativa: el uso de MTP o DFlash2 acelera la generacion en cargas de trabajo de cadena de pensamiento, donde el numero de tokens generados es alto.
- Despliegue en GPUs con memoria de host paginable: la opcion `--ple-offload-backend file` mapea la tabla n-gram desde NVMe en GPUs con HMM o GB10, habilitando escenarios donde la VRAM es el recurso critico.
- Experimentacion e investigacion sobre cuantizacion MoE: el fichero `requant.json` documenta ficheros, tensores, errores y bytes por tipo, y el proceso se reproduce en menos de dos minutos en 14 workers de CPU sin GPU ni datos de calibracion.
- Evaluacion comparativa de tecnicas de compresion: al mantener el resto del modelo en BF16 y la tabla en FP8 original, sirve como referencia controlada para medir el impacto aislado de la cuantizacion INT4 en los expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las tasas de decodificacion en una sola H100 (sin especulacion, con MTP y con DFlash2) y una puerta de calidad estan pendientes de anadir.

## Requisitos de hardware

- VRAM estimada: 25,2 GB en GPU (18,6 GB de expertos INT4 mas 6,7 GB en BF16). La tabla n-gram de 20,5 GB permanece en memoria de host (aproximadamente 21 GB en RAM fijada) o mapeada desde NVMe.
- Disco: 45,7 GB para el repositorio completo.
- GPU recomendadas: una H100 (Hopper) es el objetivo declarado. Para el modo de offload por fichero se requieren GPUs que lean memoria de host paginable (HMM en los modulos de kernel abiertos, o GB10).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer en la informacion disponible; el build esta pensado para SGLang con el build `qwen4` (PR 55182, imagen `lmsysorg/sglang:qwen4`).
- Opciones de despliegue: SGLang con `--tp 1`, `--ple-offload-embedding`, `--qsa-indexer-dtype fp8_e4m3`, `--mamba-ssm-dtype bfloat16`, backends flashinfer para prefill y decode de atencion lineal. Tambien se documenta el uso de DFlash2 como alternativa a MTP.
- Latencia y throughput: no disponibles; pendientes de publicacion por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nicolassuez/Qwen4-35B-A3B-W4A16 | 56,8 B totales, 3 B activos | no disponible | INT4 expertos + FP8 n-gram + BF16 resto | Apache 2.0 | Hugging Face, SGLang |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8 B totales, 3 B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B totales, 3 B activos | no disponible | FP8 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion INT4 de los expertos introduce un error relativo RMSE medio de 0,090 y maximo de 0,126; no se ha publicado una puerta de calidad que valide el impacto en tareas downstream.
- El proceso es data-free, sin calibracion, por lo que no se ha optimizado para dominios concretos.
- No se han publicado benchmarks ni tasas de decodificacion; el rendimiento real en produccion esta sin verificar.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Requiere el build especifico `qwen4` de SGLang (PR 55182); no es compatible con versiones genericas ni con llama.cpp u Ollama segun la informacion disponible.
- El offload de la tabla n-gram depende de caracteristicas de hardware concretas (HMM o GB10) para el modo por fichero.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este build; se heredan los del modelo base, sobre los que no hay informacion en la model card.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B en su repositorio original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nicolassuez/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build de SGLang para Qwen4 (PR 55182, imagen `lmsysorg/sglang:qwen4`): no disponible el enlace directo en la informacion proporcionada.

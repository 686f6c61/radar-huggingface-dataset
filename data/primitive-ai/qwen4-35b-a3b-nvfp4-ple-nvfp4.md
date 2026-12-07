# primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4-PLE-NVFP4 es una compilacion cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por primitive-ai. Se trata de una version en formato NVFP4 (4 bits) que reduce el peso del modelo de 113,65 GB en BF16 a 37,92 GB, manteniendo en BF16 el codificador de vision, la atencion, los expertos compartidos, los routers, las hiperconexiones, la capa MTP, los embeddings y la cabeza LM. El objetivo es permitir servir un modelo MoE multimodal de gran tamano en una unica GPU de 96 GB (RTX PRO 6000 Blackwell) con una ventana de contexto de 32.768 tokens.

La particularidad de esta variante frente a la version NVFP4 estandar del mismo autor es que la tabla de embeddings n-grama de 20.000 millones de parametros tambien se cuantiza a NVFP4 (en lugar de mantener la tabla FP8 original de Qwen). Esto reduce el peso del repositorio pero introduce una deriva adicional respecto a la referencia BF16: +34,01e-3 nats por token y un 93,5% de acuerdo en top-1.

El modelo esta pensado para despliegue en produccion con vLLM (imagen `vllm/vllm-openai:qwen4`) y soporta tool calling, razonamiento separado y decodificacion especulativa MTP con 3 tokens de borrador. Es relevante porque demuestra que un MoE multimodal de 46.500 millones de parametros totales puede servirse con latencia de un solo flujo cercana a la version BF16 (148,2 frente a 139,0 tok/s) y con throughput agregado notablemente superior (1.073 frente a 700 tok/s a concurrencia 32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion, hiperconexiones y capa MTP; 40 capas con 256 expertos enrutados por capa |
| Parametros totales | 46.583.032.467 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio medida; el modelo base puede soportar mas, no disponible en la informacion |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados, NVFP4 en tabla n-grama (E2M1 con escala E4M3 por 16 valores y escala global FP32); resto en BF16; KV cache NVFP4; indice KV FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal. Cada una de las 40 capas contiene 256 expertos enrutados mas expertos compartidos, con routers que seleccionan los expertos activos (3B parametros activos sobre 46,5B totales). Incorpora hiperconexiones, una capa MTP (multi-token prediction) para decodificacion especulativa y un codificador de vision que permite la entrada image-text-to-text. La tabla de embeddings n-grama de 20.000 millones de parametros actua como memoria de conocimiento explicita.

Esta compilacion concreta no reentrena el modelo: parte de los pesos de Qwen y aplica cuantizacion post-entrenamiento. Los expertos enrutados se almacenan en NVFP4 (E2M1 con escala E4M3 por cada 16 valores y una escala global FP32) y las activaciones que entran en ellos se cuantizan a NVFP4 en tiempo de ejecucion (W4A4). La tabla n-grama de 20B se cuantiza de BF16 a NVFP4. El resto de componentes (atencion, expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, cabeza LM y codificador de vision) permanece en BF16 y es byte-identico a la release original. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) y modo sin razonamiento separado.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador de vision se mantiene en BF16.
- Tool calling y function calling nativos, con parser `qwen4` en vLLM y SGLang.
- Razonamiento multi-paso y uso como agente, con soporte de decodificacion especulativa MTP (3 tokens de borrador).
- Capacidad de abstenerse ante preguntas sin respuesta (metrica abstain de 68,3 en la suite del autor).
- Capacidades multilingues: no disponible en la informacion.
- Memoria de conocimiento explicita mediante tabla n-grama de 20B parametros.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto de hasta 32.768 tokens, adecuado para historiales largos de soporte.
- Generacion de codigo en produccion: con tool calling nativo y parser `qwen4`, se integra en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas (ejecutar tests, consultar repositorios).
- Agentes autonomos multi-paso: la capa MTP y el soporte de razonamiento separado permiten cadenas de razonamiento y llamadas a herramientas con latencia reducida gracias a la decodificacion especulativa.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando vision y texto en una sola pasada.
- Despliegue en una unica GPU de 96 GB: el peso de 37,92 GB deja espacio para una KV cache NVFP4 de 4.436.614 tokens a 32.768 de ventana, lo que permite alta concurrencia en un solo nodo.
- Servicio de alto throughput: con 1.073 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, es apto para APIs con muchos usuarios simultaneos y respuestas cortas (8K entrada / 512 salida).
- Moderacion o clasificacion con abstenccion: la metrica abstain (68,3) sugiere uso en tareas donde el modelo debe reconocer cuando no sabe, como verificacion de afirmaciones.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), suite de conocimiento de 1.170 items y suite de tool calling de 200 items, temperature 0.6 / top_p 0.95 / top_k 20 con thinking, presupuesto de 16.384 tokens y concurrencia 32. Throughput a 8K entrada / 512 salida sin prefix cache.

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Acuerdo top-1 | Conocimiento | Tool calls | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| Este repo | NVFP4 W4A4 expertos, tabla NVFP4, resto BF16 | 37,92 GB | +34,01 | 93,5% | 92,6 | 82,1 | 68,3 | 99,7% | 148,2 | 1.073 |
| NVFP4A16, tabla NVFP4 | NVFP4 W4A16 expertos, tabla NVFP4, resto BF16 | 37,91 GB | +21,00 | 94,5% | 92,1 | 81,7 | 67,5 | 99,6% | 157,9 | 1.002 |

## Requisitos de hardware

- VRAM estimada: 37,92 GB de pesos mas KV cache. En una GPU de 96 GB con ventana de 32.768 tokens, la KV cache NVFP4 admite 4.436.614 tokens; la release BF16 solo 1.331.415.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) validada por el autor; A100 80 GB y H100 80 GB son candidatas por capacidad, aunque no estan medidas en la informacion disponible.
- Cabe en GPU de consumo: no con 37,92 GB en una sola tarjeta de 24 GB; requeriria multiples GPUs o cuantizacion adicional no disponible en este repo.
- Despliegue: vLLM con imagen `vllm/vllm-openai:qwen4` (recomendado, soporta NVFP4 nativo); SGLang con imagen `lmsysorg/sglang:qwen4` requiere montar `sglang/qwen4_exp.py` o aplicar el PR sgl-project/sglang#41624. La tabla n-grama se mantiene en memoria de host por defecto (unos 11,5 GB).
- Latencia y throughput: 148,2 tok/s en un solo flujo y 1.073 tok/s a concurrencia 32 en RTX PRO 6000 Blackwell (8K entrada / 512 salida, sin prefix cache).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, Qwen) | 46,5B totales / 3B activos | no disponible (32.768 en la configuracion medida) | BF16 | Apache 2.0 | Referencia de calidad; 113,65 GB, 700 tok/s @32 |
| Este repo (NVFP4 W4A4 + tabla NVFP4) | 46,5B totales / 3B activos | 32.768 | NVFP4 + BF16 | Apache 2.0 | 37,92 GB, 1.073 tok/s @32, deriva +34,01e-3 |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 | 46,5B totales / 3B activos | 32.768 | NVFP4 W4A16 + BF16 | Apache 2.0 | 37,91 GB, 1.002 tok/s @32, deriva +21,00e-3, mayor fidelidad |
| primitive-ai/Qwen4-35B-A3B-NVFP4 (tabla FP8) | 46,5B totales / 3B activos | 32.768 | NVFP4 + tabla FP8 | Apache 2.0 | Carga directa en SGLang sin parche |

## Limitaciones y advertencias

- Deriva respecto a BF16 de +34,01e-3 nats por token y 93,5% de acuerdo top-1; superior a la variante W4A16 (+21,00e-3), por lo que esta build prioriza tamano y throughput sobre fidelidad.
- La cuantizacion W4A4 de activaciones puede degradar tareas sensibles a precision numerica (matematicas exactas, calculo financiero) mas alla de lo que reflejan las suites del autor.
- La tabla n-grama en NVFP4 es una modificacion no presente en la release de Qwen; su impacto en dominios de conocimiento especificos no esta medido en la informacion disponible.
- SGLang no carga este repositorio tal cual sin el parche o el archivo `sglang/qwen4_exp.py`; en produccion con SGLang hay que verificar la version de la imagen.
- La tabla n-grama ocupa unos 11,5 GB de memoria de host por defecto en vLLM; hay que planificar RAM del nodo, no solo VRAM.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion inherente a modelos generativos; la metrica abstain de 68,3 indica que aun se equivoca en un tercio de los casos de abstenccion.
- Los benchmarks son del autor (primitive-ai) y no han sido verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Variante NVFP4A16 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- PR de SGLang para tablas NVFP4: https://github.com/sgl-project/sglang/pull/41624
- Web del autor: https://primitive.com

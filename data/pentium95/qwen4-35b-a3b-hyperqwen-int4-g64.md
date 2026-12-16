# Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64

## Resumen

Qwen4-35B-A3B-HyperQwen-int4-g64 es una cuantizacion comunitaria del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Pentium95. Se trata de una conversion realizada con la herramienta HyperQwen (desarrollada por syv-ai) que sustituye la cuantizacion NVFP4 original de los expertos enrutados del bloque MoE por GPTQ int4 simetrico con grupo de 64, con el objetivo de reducir el peso en VRAM y permitir la ejecucion del modelo en una unica GPU consumer de 24 GB como la RTX 3090 o la RTX 4090.

El modelo base es un MoE de 35 000 millones de parametros totales con aproximadamente 3000 millones activos por token (segun la nomenclatura A3B), con capacidad de procesamiento imagen-texto (pipeline image-text-to-text) y una torre de vision mantenida en bf16. La cuantizacion afecta solo a los expertos enrutados, mientras que las capas densas y la cabeza LM quedan en int8, los embeddings en NVFP4 y las proyecciones GDN disponen de un sidecar int4 opcional.

Su relevancia radica en que demuestra que un modelo MoE multimodal de este tamano puede servirse en hardware de consumo con una degradacion medible y pequena (NLL de 1.9049 frente a 1.8986 del original NVFP4), lo que abre la puerta a despliegues locales de modelos de gama alta sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de vision, tipo qwen4_moe, con capa MTP y tabla PLE n-gram en FP8 |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: GPTQ int4 simetrico, sin act-order, grupo 64; capas densas y LM head: int8; embeddings: NVFP4; torre de vision: bf16; proyecciones GDN: sidecar int4 GPTQ opcional (o int8 por defecto); tabla PLE n-gram: FP8 |
| Idiomas soportados | no disponible (calibracion con ~14% de italiano y ~10% de function calling, pero sin lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ), con sidecar `w4_gptq.safetensors` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de tipo mixture of experts con expertos enrutados, torre de vision para entrada imagen-texto, una capa MTP (multi-token prediction) y una tabla PLE (probablemente positional/lookup embedding) en formato n-gram cuantizada en FP8. La cuantizacion se ha realizado con GPTQModel 7.14 en modo 4-bit simetrico sin act-order y con grupo de 64, calibrada con enrutamiento real sobre aproximadamente 600 000 tokens. La composicion de la calibracion es un 63% de peticiones de procesamiento de documentos con imagenes de pagina, un 27% de texto generico (prosa, Wikipedia, Python, documentacion Markdown) y un 10% de function calling.

El sidecar GDN (`w4_gptq.safetensors`) se calibro por separado sobre unos 194 000 tokens de texto generico (con aproximadamente un 14% de italiano) y contiene las proyecciones GDN en GPTQ int4; el script de servicio lo carga por nombre, y la variable de entorno `HQ_W4=` permite mantener esas proyecciones en int8. La capa MTP usa los pesos de Qwen del 7 de diciembre de 2026 con expertos en NVFP4. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE multimodal.
- Procesamiento de imagen y texto (image-text-to-text): la torre de vision se mantiene en bf16 y se activa con `VISION=1` o con `--no-language-model-only`.
- Procesamiento de documentos con imagenes de pagina, escenario para el que se calibro mayoritariamente (63% de los tokens de calibracion).
- Function calling y tool calling, presentes en el 10% de la calibracion.
- Generacion de codigo (Python aparece en la mezcla de calibracion de texto generico).
- Decodificacion con capa MTP (multi-token prediction), activada mediante `MODE=mtp`.
- Capacidades multilingues: no se detalla la lista oficial de idiomas, aunque la calibracion incluye texto en italiano e ingles.
- No se mencionan capacidades de audio ni modo thinking.

## Casos de uso

- Procesamiento local de documentos con imagenes de pagina: el modelo esta calibrado mayoritariamente para peticiones de este tipo (63% de los tokens de calibracion), por lo que es adecuado para extraer texto, tablas o resumenes de PDFs escaneados en una estacion de trabajo con una RTX 3090 o 4090.
- Atencion al cliente automatizada con entrada multimodal: puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, facturas, formularios) gracias a la torre de vision en bf16 y a la ventana de contexto del modelo base (longitud no disponible).
- Asistente de codigo en local: la mezcla de calibracion incluye Python y documentacion Markdown, y el modelo soporta function calling, por lo que puede integrarse en editores o pipelines de CI/CD para generacion y revision de codigo sin salida a la nube.
- Agentes con tool calling: el 10% de la calibracion cubre function calling, lo que permite construir agentes que invoquen APIs o herramientas externas en un despliegue local con una sola GPU.
- Evaluacion e investigacion de cuantizacion: el repositorio publica metricas comparativas (NLL, KL top-5, arithmetic QA) frente a NVFP4 e int4 g128, lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantizacion de expertos MoE.
- Despliegue en entornos con restricciones de privacidad: al caber en 24 GB y tener licencia Apache-2.0, permite servir un modelo multimodal de 35B en hardware propio sin enviar datos a terceros.
- Generacion de texto multilingue en local: la calibracion incluye italiano e ingles, por lo que es util para tareas de prosa y documentacion en esos idiomas, aunque no hay lista oficial de idiomas soportados.

## Benchmarks y rendimiento

El autor publica mediciones realizadas en una unica RTX 3090 Ti con la misma build para las tres variantes:

| Metrica | NVFP4 experts | int4 g128 | int4 g64 (este) |
|---|---|---|---|
| Peso en la GPU | 19.34 GiB | 17.94 GiB | 18.40 GiB |
| NLL por token (conjunto mixto) | 1.8986 | 1.9105 | 1.9049 |
| Arithmetic QA | 65/65 | 65/65 | 65/65 |
| KL top-5 frente a NVFP4 (codigo, 76k-97k tokens) | – | 0.022 | 0.020 |
| KL top-5 frente a NVFP4 (ingles, 76k-97k tokens) | – | 0.50 | 0.47 |
| KL top-5 frente a NVFP4 (italiano, 76k-97k tokens) | – | 0.074 | 0.067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18.40 GiB de pesos en la GPU medidos en una RTX 3090 Ti, lo que deja margen para KV cache y activaciones en una tarjeta de 24 GB.
- GPU recomendadas: RTX 3090, RTX 3090 Ti y RTX 4090 (24 GB); el autor indica explicitamente que esta pensado para "one 24 GB card".
- Cabe en GPU consumer: si, en tarjetas de 24 GB; no se indica viabilidad en tarjetas de 16 GB o menos.
- Opciones de despliegue: HyperQwen con soporte de expertos int4 (disponible en `main` desde el PR syv-ai/HyperQwen#521). El comando es `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`; para imagenes, anadir `VISION=1` o `--no-language-model-only`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, NVFP4) | 35B totales / ~3B activos | no disponible | NLL 1.8986; 19.34 GiB en GPU | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-HyperQwen-int4-g128 | 35B totales / ~3B activos | no disponible | NLL 1.9105; 17.94 GiB en GPU; KL top-5 0.022/0.50/0.074 | Apache-2.0 | Hugging Face (Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128) |
| Qwen4-35B-A3B-HyperQwen-int4-g64 (este) | 35B totales / ~3B activos | no disponible | NLL 1.9049; 18.40 GiB en GPU; KL top-5 0.020/0.47/0.067 | Apache-2.0 | Hugging Face (Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64) |

La variante g64 ocupa 0.46 GiB mas que la g128 pero obtiene un NLL ligeramente mejor (1.9049 frente a 1.9105) y un KL top-5 menor en los tres idiomas evaluados. Frente al original NVFP4, la perdida de calidad es pequena (diferencia de NLL de 0.0063) a cambio de 0.94 GiB menos de peso. No se dispone de datos de benchmarks estandar para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion GPTQ int4 introduce una degradacion medible: NLL de 1.9049 frente a 1.8986 del NVFP4 original, y KL top-5 de hasta 0.47 en ingles en documentos largos (76k-97k tokens).
- El KL top-5 en ingles (0.47) es notablemente mayor que en codigo (0.020) e italiano (0.067), lo que sugiere mayor deriva en prosa inglesa de contexto largo.
- El sidecar GDN int4 se calibro solo con texto generico (con ~14% de italiano) y no con el conjunto mixto de documentos e imagenes, por lo que su comportamiento en otros dominios no esta validado.
- Requiere HyperQwen con soporte de expertos int4 (PR #521); no es compatible con servidores de inferencia estandar como vLLM o llama.cpp segun la informacion disponible.
- La torre de vision se omite por defecto si no se activa `VISION=1` o `--no-language-model-only`, lo que puede provocar resultados incorrectos en tareas imagen-texto si se olvida el flag.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- No hay lista oficial de idiomas soportados ni datos de sesgos conocidos.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos generativos; la cuantizacion int4 puede amplificarlo en dominios fuera de la calibracion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es de Qwen y se recomienda revisar los terminos del modelo original.
- El repositorio tiene solo 53 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante g128: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- PR de soporte int4 en HyperQwen: https://github.com/syv-ai/HyperQwen/pull/521
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen

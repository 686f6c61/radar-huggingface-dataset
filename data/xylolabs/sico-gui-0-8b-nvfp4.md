# Xylolabs/Sico-GUI-0.8B-NVFP4

## Resumen

Sico-GUI-0.8B-NVFP4 es una cuantizacion de 4 bits (NVFP4) del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs. El modelo base es un transformer de 0,8B de parametros orientado a tareas de interfaz grafica (GUI) y a conversaciones con imagenes, segun la etiqueta de pipeline `image-text-to-text`. La version NVFP4 aplica grupos de 16 con formato FP4 E2M1 via ModelOpt y cuantizacion post-entrenamiento con GPTQ/OBS, manteniendo los pesos de vision y el proyector en BF16.

El resultado es un archivo de 0,99 GB pensado para inferencia en vLLM con `--quantization modelopt_fp4` y una ventana maxima de 32.768 tokens. Es relevante porque permite ejecutar un modelo de vision-lenguaje pequeno en una sola GPU NVIDIA (H200 o DGX Spark) con una degradacion medida en perplejidad de aproximadamente 0,2-1,9 puntos frente a BF16 segun el conjunto evaluado, y con un 85,68% de acuerdo top-1 respecto al modelo sin cuantizar.

La ficha se centra en el artefacto cuantizado; los datos de arquitectura interna, composicion del entrenamiento e idiomas del modelo original no estan detallados en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5 segun tags; detalles de capas no disponibles |
| Parametros totales | 0,8B (segun nombre del modelo); recuento de parametros sin verificar |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de vLLM `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 group-16 FP4 E2M1 (ModelOpt) con GPTQ/OBS; vision y proyector en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo base Microsoft); tambien aplica la licencia del modelo base Qwen |
| Formato de pesos | safetensors (tamano de repo 1,0 GB; archivo de pesos 0,99 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 0,8B de parametros etiquetado como `qwen3_5`, con pipeline `image-text-to-text`, lo que implica un codificador de vision y un proyector conectados a un modelo de lenguaje. La cuantizacion de Xylolabs se aplica solo a los pesos lineales del lenguaje: usa NVFP4 con escalas por grupo de 16 elementos (FP4 E2M1) y optimizacion OBS/GPTQ para elegir escalas y redondeos. Los pesos de vision y el proyector permanecen en BF16. En la revision del 22 de diciembre de 2026 el archivo `model.safetensors` se reemplazo para que las capas que vLLM fusiona compartan una unica escala y no incluir escalas de activacion.

La evaluacion de precision compara el artefacto NVFP4 con el modelo BF16 usando las escalas que aplica vLLM: divergencia KL media de 0,08357 y acuerdo top-1 del 85,68% sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 reservadas). La perplejidad servida en vLLM es 32,29 en WikiText-2 y 42,48 en reservadas en H200, frente a 31,70 y 40,53 en BF16; en DGX Spark los valores son 32,28 y 42,46 frente a 31,66 y 40,53. Si se activan tambien 4 bits en activaciones, la perplejidad sube a 34,8 y 49,3. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de imagen y texto (`image-text-to-text`).
- Comprension de capturas de pantalla y elementos de interfaz orientada a tareas GUI, segun el nombre y el pipeline del modelo.
- Conversacion multiturno con ventana de hasta 32.768 tokens.
- Modo de razonamiento con etiquetas think (mencionado en la evaluacion como "thinking off", desactivable en decodificacion).
- Respuestas a preguntas de hechos y aritmetica: 45 aciertos de 60 en el artefacto NVFP4 frente a 41 de 60 en BF16 (DGX Spark, decodificacion greedy, thinking off).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de automatizacion de GUI: el modelo recibe capturas de pantalla y texto para identificar controles y decidir la siguiente accion; sus 32.768 tokens de contexto permiten mantener el historial de pasos de una tarea multi-paso.
- Asistencia conversacional sobre imagenes: atencion al cliente o soporte tecnico que adjunta capturas de error; el modelo describe y responde en un unico turno multimodal con un archivo de 0,99 GB desplegable en una GPU.
- Integracion en pipelines de vLLM: el comando `vllm serve ... --quantization modelopt_fp4 --max-model-len 32768` lo habilita como endpoint compatible con la API de OpenAI, util para enrutar peticiones de imagen y texto desde aplicaciones existentes.
- Prototipado en hardware de borde NVIDIA: al estar validado en DGX Spark con perplejidad practicamente identica a H200 (32,28 frente a 32,29 en WikiText-2), sirve para demos locales de vision-lenguaje sin depender de un clúster.
- Evaluacion de cuantizacion: los datos de KL, acuerdo top-1 y perplejidad publicados permiten usarlo como referencia para comparar esquemas NVFP4 frente a BF16 en un caso real de modelo pequeno.
- Clasificacion y extraccion de informacion de documentos escaneados: al combinar vision y texto en un modelo de 0,8B, puede etiquetar campos o resumir contenidos en entornos con presupuesto de VRAM reducido.
- Generacion asistida de respuestas breves de hechos y calculo: el 75% de aciertos en 60 preguntas cortas lo hace apto para consultas simples en aplicaciones de baja latencia, no para calculo complejo.

## Benchmarks y rendimiento

Resultados de precision publicados por el autor de la cuantizacion (comparacion NVFP4 frente a BF16, ventanas de 512 tokens, escalas aplicadas por vLLM):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 0,99 GB |
| KL WikiText-2 | 0,06266 |
| KL chat | 0,09438 |
| KL reservadas | 0,09366 |
| KL media | 0,08357 |
| Acuerdo top-1 con BF16 | 85,68% |
| Respuestas correctas (5/7 en el conjunto indicado) | 5/7 (BF16: 5/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad reservadas |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 32,29 | 42,48 |
| BF16, NVIDIA H200 | - | 31,70 | 40,53 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 32,28 | 42,46 |
| BF16, NVIDIA DGX Spark | - | 31,66 | 40,53 |

Con activaciones tambien en 4 bits en DGX Spark, la perplejidad sube a 34,8 y 49,3. En 60 preguntas cortas de hechos y aritmetica (greedy, thinking off) el NVFP4 acierta 45 y BF16 acierta 41. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 0,99 GB; con vision y proyector en BF16 y la cache KV para 32.768 tokens el consumo real no esta detallado, pero el modelo cabe holgadamente en GPU de consumo. El repo completo ocupa 1,0 GB.
- GPU validadas por el autor: NVIDIA H200 (inicio con vLLM 0.35.0 en una sola GPU) y NVIDIA DGX Spark.
- GPU de consumo: no hay validacion publicada para RTX 4090 u otras; al ser un modelo de 0,8B cuantizado a 4 bits, deberia caber en cualquier GPU con mas de 4 GB de VRAM, pero no esta confirmado en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (soporte de NVFP4 de ModelOpt); llama.cpp, Ollama y TGI no estan mencionados como compatibles con este formato.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-NVFP4 | 0,8B | 32.768 tokens | NVFP4 W4A16 (0,99 GB) | MIT (mas licencia Qwen) | Hugging Face, vLLM |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | BF16 | MIT | Hugging Face |
| Otros modelos GUI de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original, ya que no se dispone de datos de otros modelos comparables en la informacion suministrada. Frente al BF16, el NVFP4 reduce el tamano del archivo a 0,99 GB con un incremento de perplejidad de 0,59 puntos en WikiText-2 y de 1,95 en reservadas en H200, y mejora ligeramente los aciertos en preguntas cortas (45 frente a 41).

## Limitaciones y advertencias

- El recuento de parametros de 0,8B procede del nombre del modelo y no esta verificado; no debe inferirse el tamano de la VRAM a partir de el sin medir.
- La cuantizacion introduce perdida medible: KL media de 0,08357 y acuerdo top-1 del 85,68% con BF16; con activaciones en 4 bits la perplejidad empeora notablemente (49,3 en reservadas).
- El archivo se reemplazo el 22 de diciembre de 2026 para compartir escalas en capas fusionadas por vLLM; las copias anteriores pueden dar resultados distintos y deben descargarse de nuevo.
- El modo de razonamiento con etiquetas think estaba desactivado en las mediciones de preguntas cortas; su comportamiento con thinking activado no esta documentado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible; al ser un modelo de 0,8B, la fiabilidad en tareas complejas de razonamiento o calculo es limitada (45/60 en preguntas de hechos y aritmetica).
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano sin evaluacion propia.
- Licencia: MIT del modelo base Microsoft, pero el autor indica que tambien aplica la licencia del modelo base Qwen; conviene revisar ambas antes de uso comercial.
- Compatibilidad restringida: el formato NVFP4 depende de vLLM con soporte ModelOpt; no esta confirmado su uso en otros motores de inferencia.
- Sin datos de latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4
- Modelo base Microsoft: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Revision del modelo base citada por el autor: https://huggingface.co/microsoft/Sico-GUI-0.8B/tree/38c4a817a311d8c823b45d3f3ef94050acdae9bd
- Model card del modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B/blob/38c4a817a311d8c823b45d3f3ef94050acdae9bd/README.md
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/accuracy-by-size.csv

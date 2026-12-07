# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx

## Resumen
DeepSeek-R1-Distill-Llama-70B-lecore-mlx es una cuantizacion de precision mixta en formato MLX del modelo deepseek-ai/DeepSeek-R1-Distill-Llama-70B, publicada por el usuario staccs dentro del conjunto de builds "lecore". El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre Llama-3.3-70B-Instruct, por lo que hereda la arquitectura transformer densa de Llama 3.3 con 70.553 millones de parametros y una ventana de contexto nativa de 128.000 tokens.

La relevancia de este repositorio no esta en el modelo en si, sino en el metodo de cuantizacion: cada tensor lineal del decoder recibe un ancho de bits distinto (2, 3 o 4 bits) elegido por medicion de dano KL sobre las distribuciones de siguiente token, en lugar de aplicar un esquema uniforme. El resultado son 26,77 GB de pesos (~3,03 bits por peso) que, segun el autor, preservan buena parte de la calidad del modelo en bf16, mientras que una cuantizacion MLX 3-bit estandar del mismo modelo colapsa en perplejidad y en tareas de razonamiento.

El objetivo practico es ejecutar un modelo de 70B con capacidades de razonamiento en hardware Apple Silicon de gama alta (Mac con 32-64 GB de memoria unificada), un escenario donde un 70B en bf16 (~140 GB) es inviable y un 3-bit uniforme degrada demasiado la calidad. La ficha se centra en esta build MLX; los datos de arquitectura y entrenamiento del modelo base se indican como derivados del modelo original de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama 3.3 (base DeepSeek-R1-Distill-Llama-70B) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el autor sugiere `--max-kv-size 8192` en el ejemplo de uso |
| Tipos de cuantizacion | Precision mixta MLX affine, group size 64; histograma de tensores lineales: 251 a 2 bits, 205 a 3 bits, 102 a 4 bits, 2 a 16 bits; embeddings 4 bits, lm_head 6 bits; ~3,03 bpw |
| Idiomas soportados | en (segun la model card); el modelo base soporta multilingue, pero esta build declara solo ingles |
| Licencia | MIT (modelo base DeepSeek); aplica ademas Llama 3.3 Community License Agreement por derivar de Llama-3.3-70B-Instruct |
| Formato de pesos | safetensors (5 shards, 26,77 GB), libreria mlx |

## Arquitectura y entrenamiento
La build no introduce cambios arquitectonicos: es el transformer denso de Llama 3.3 con 70B parametros, tal como lo publico DeepSeek en su destilado de R1. El autor indica explicitamente "0 base bits modified" y "solo se hizo cuantizacion: sin reentrenamiento". Por tanto, el entrenamiento corresponde al del modelo base: destilacion de trayectorias de razonamiento de DeepSeek-R1 sobre Llama-3.3-70B-Instruct, con las fases de ajuste supervisado y preferencias del pipeline original de DeepSeek; los detalles exactos de tokens y mezcla del dataset no se recogen en la informacion disponible de esta ficha.

La innovacion tecnica esta en el proceso de cuantizacion. Cada tensor lineal del decoder se cuantizo por separado (MLX affine, group 64 durante la medicion) a 2, 3 y 4 bits, y el dano se midio como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion de 3.066 tokens de WikiText-2 train, 1.022 tokens de codigo Python y un conjunto de sondas estructuradas (prosa, codigo, SQL, markdown). Los bits se asignaron de forma voraz: se parte de 4 bits en todo y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion final se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El repositorio incluye ademas shards laterales de "circuitos" (`model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`) asociados al ecosistema Qwencoin/Leanify del autor, un mecanismo de verificacion de integridad de pesos que no forma parte del modelo base.

## Capacidades
- Generacion de texto y razonamiento multi-paso: al ser un destilado de R1, esta entrenado para producir cadenas de razonamiento antes de la respuesta (etiquetas think en el modelo base).
- Razonamiento matematico: GSM8K con 83,0% estricto y 86,0% flexible en la evaluacion del autor sobre los pesos enviados.
- Conocimiento general y respuesta a preguntas: MMLU 5-shot de 69,8% en el subconjunto evaluado.
- Generacion de codigo: el autor mide perplejidad sobre codigo Python (6,90 frente a 3,85 en bf16), lo que indica capacidad de codigo preservada de forma razonable.
- Conversacional: pipeline text-generation con plantilla de chat incluida (`chat_template.jinja`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta build.
- Capacidades de agente y uso de herramientas: no documentadas en esta build.
- Multilingue: la model card declara solo `en`; el comportamiento en otros idiomas no esta verificado para estos pesos.
- Capacidades especiales: no se documentan vision ni audio; el modo de razonamiento extendido depende del prompt y de la plantilla del modelo base.

## Casos de uso
- Razonamiento local en Mac de gama alta: ejecutar un 70B con cadena de razonamiento en un Mac de 36-64 GB de memoria unificada usando mlx-lm, donde un bf16 (~140 GB) no cabe y un 3-bit uniforme degrada el modelo hasta hacerlo inutil para matematicas.
- Asistente de analisis de codigo en estacion de trabajo: con perplejidad de codigo Python de 6,90 frente a 3,85 en bf16, es adecuado para revision, explicacion y generacion de parches en un entorno local sin GPU dedicada, siempre validando la salida.
- Prototipado de pipelines de razonamiento: sirve para comparar estrategias de prompting (zero-shot, few-shot, cadenas largas) sobre un modelo R1 destilado antes de invertir en infraestructura GPU.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye mediciones reproducibles de perplejidad y benchmarks, por lo que es util como referencia para estudiar el impacto de la precision mixta frente a la cuantizacion uniforme.
- Procesamiento de documentos largos en local: con contexto nativo de 128.000 tokens en el modelo base (limitado en la practica por la memoria KV, el ejemplo usa 8.192), permite resumir o extraer informacion de contratos, informes o bases de codigo sin enviar datos a la nube.
- Educacion y experimentacion sin coste de API: al ser MIT y ejecutable con `mlx_lm.generate`, permite desplegar un tutor o asistente de estudio en hardware propio, con la advertencia de que el rendimiento en ingles es el unico declarado.
- Servicio local compatible con OpenAI: el autor documenta `vllm serve` sobre los safetensors (24,94 GiB de huella base, 33 GiB+ de RAM/VRAM), lo que permite montar un endpoint `/v1` en un servidor con GPU para pruebas internas.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre los pesos enviados desquantizados a bf16 en GPU (lm-eval-harness 0.4.9; MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de +-2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repositorio) | 69,8% | 83,0% | 86,0% |
| MLX 3-bit affine estandar, group 64 (simulado) | 25,3% | 0,0% | 0,0% |

Perplejidad sobre held-out (WikiText-2 test y un slice distinto de codigo Python, secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32.704 tok) | Codigo Python ppl (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | - | 16 | 8,2625 | 3,8528 |
| Este repositorio (leCore Unicron mix) | 26,77 | 3,033 | 14,1309 | 6,8978 |
| MLX 3-bit estandar, group 64 | 30,87 | 3,500 | 155,2344 | 11,5845 |

No se han publicado resultados de benchmarks del modelo base completo en la informacion disponible; los datos anteriores corresponden exclusivamente a esta build cuantizada y a la comparacion interna del autor.

## Requisitos de hardware
- VRAM/RAM estimada: 26,77 GB de pesos; el autor indica que en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`). Para servir los safetensors con vLLM, la huella base es de 24,94 GiB y el requisito minimo indicado es de 33 GiB+ de RAM/VRAM, sin contar la cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GB o mas (M2/M3/M4 Max y Ultra) para la ruta MLX. Para la ruta vLLM/SGLang sobre safetensors, una GPU con 40-48 GB o mas (A100 40/80 GB, H100, L40S) segun la longitud de contexto.
- Cabe en GPU de consumo: en el sentido estricto de GPU dedicada, no de forma holgada; 26,77 GB de pesos mas cache KV no caben en una RTX 4090 de 24 GB sin offload. En Mac con memoria unificada de 36 GB o mas si es viable.
- Opciones de despliegue: `mlx-lm` (ruta principal, `mlx_lm.generate`), `vllm serve` sobre los safetensors, y el envoltorio `qwencoin run` del autor con API compatible con OpenAI `/v1`. Tambien existe una build GGUF para llama.cpp en el repositorio hermano lecore-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del chip Apple, del ancho de banda de memoria y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-70B (base) | 70,55B | 128.000 | safetensors bf16 (~140 GB) | MIT + Llama 3.3 Community License | Hugging Face, oficial de DeepSeek |
| Esta build (lecore-mlx) | 70,55B | 128.000 (base) | MLX safetensors, precision mixta ~3,03 bpw, 26,77 GB | MIT + Llama 3.3 Community License | Hugging Face, 666 descargas |
| lecore-GGUF (misma base) | 70,55B | 128.000 (base) | GGUF para llama.cpp, 69,71 GB | MIT + Llama 3.3 Community License | Hugging Face, repositorio hermano del mismo autor |
| Cuantizacion MLX 3-bit uniforme (referencia del autor) | 70,55B | 128.000 (base) | MLX affine group 64, 30,87 GB | segun build | Referencia simulada en la model card |

La comparacion relevante es contra el modelo base en bf16 y contra la cuantizacion uniforme: esta build ocupa un 19% menos que el 3-bit uniforme (26,77 frente a 30,87 GB) y conserva MMLU en 69,8% y GSM8K en 83,0%, mientras que el 3-bit uniforme cae a 25,3% y 0,0% en las mismas pruebas. No se dispone de comparacion con otros destilados de 70B en la informacion proporcionada.

## Limitaciones y advertencias
- La evaluacion del autor usa subconjuntos pequenos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido estimado de +-2 a 4 puntos; no son cifras comparables con las del leaderboard completo.
- La perplejidad en WikiText-2 sube de 8,26 (bf16) a 14,13, y en codigo Python de 3,85 a 6,90; la degradacion es real y puede notarse en tareas de conocimiento factual y generacion larga.
- La model card declara solo ingles; el comportamiento en castellano no esta verificado para estos pesos y el modelo base ya muestra sesgo hacia el ingles.
- Riesgo de alucinacion heredado del modelo base, agravado por la cuantizacion agresiva en algunas capas (251 tensores lineales a 2 bits); conviene validar salidas en dominios factuales.
- La licencia no es solo MIT: al derivar de Llama-3.3-70B-Instruct, se aplica tambien el Llama 3.3 Community License Agreement y su Acceptable Use Policy, con las obligaciones de atribucion ("Built with Llama") y las restricciones de uso comercial de dicha licencia.
- El repositorio incluye shards de "circuitos" Qwencoin/Leanify y comandos de un ecosistema externo (`uvx qwencoin run`, `curl ... | sh`); son componentes del autor ajeno al modelo base y deben tratarse con cautela en entornos de produccion.
- El ejemplo de uso limita la cache KV a 8.192 tokens pese al contexto nativo de 128.000; contextos largos incrementan mucho el consumo de memoria y no estan validados en esta build.
- El rendimiento depende del soporte de MLX para precision mixta por capa; otras herramientas (llama.cpp, vLLM) pueden no interpretar el `quant_predicate` y requerir la build GGUF o los safetensors servidos tal cual.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Build GGUF del mismo autor: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF
- Build HRR del mismo autor: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-hrr
- Chat alojado del autor: https://aichat.fyi/?model=staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Plugin Buzz del autor: https://aichat.fyi/buzz?model=staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/

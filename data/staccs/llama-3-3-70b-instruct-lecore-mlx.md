# staccs/Llama-3.3-70B-Instruct-lecore-mlx

## Resumen

Llama-3.3-70B-Instruct-lecore-mlx es una cuantizacion de precision mixta en formato MLX del modelo meta-llama/Llama-3.3-70B-Instruct de Meta, publicada por el usuario staccs dentro de un conjunto de builds denominado QwenCoin y construida con una herramienta propia llamada TensorFold y un motor de seleccion de bits llamado leCore Unicron. No es un modelo nuevo ni ha sido reentrenado: solo se han cuantizado los pesos originales, eligiendo el numero de bits de cada capa lineal mediante medicion de dano en lugar de aplicar una precision uniforme.

El problema que aborda es practico: un modelo de 70.000 millones de parametros en bf16 ocupa unos 140 GB y no cabe en un equipo Apple Silicon de gama alta. Esta version reduce los pesos a 26,79 GB (3,038 bits por peso de media) manteniendo, segun el autor, un MMLU de 72,6 % y un GSM8K estricto de 82,0 %, muy por encima de lo que obtendria una cuantizacion affine de 3 bits uniforme (24,2 % y 0,0 % respectivamente en la simulacion reportada).

Es relevante ahora porque permite ejecutar un modelo de clase 70B en un Mac con 36 GB de memoria unificada mediante mlx-lm, un umbral que hasta hace poco quedaba reservado a modelos de 7B-13B o a cuantizaciones agresivas con perdida severa de calidad. La contrapartida es que el ecosistema de despliegue esta limitado a MLX sobre Apple Silicon: los cargadores para ROCm, MPS y otros entornos estan en pull requests abiertos y, segun la propia model card, todavia no se ha generado ningun token desde esos checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), pesos cuantizados en MLX affine con grupo 64 |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia del repo; el modelo base soporta 128.000 |
| Tipos de cuantizacion | MLX 3-bit affine de precision mixta: 2, 3, 4, 6 y 8 bits por tensor segun la capa (histograma de tensores lineales: 274 a 2 bits, 195 a 3 bits, 90 a 4 bits, 1 a 8 bits); embeddings a 4 bits, lm_head a 6 bits, grupo 64 |
| Idiomas soportados | en (segun metadatos del repo); el modelo base es multilingue |
| Licencia | llama3.3 (Llama 3.3 Community License Agreement de Meta) |
| Formato de pesos | safetensors MLX, 6 shards, 26,79 GB (tamano del repo 29,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.3 70B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta con un pipeline que incluye ajuste supervisado y optimizacion por preferencias. Este repositorio no aporta entrenamiento alguno; la model card lo declara explicitamente: "Only quantization was done here: no retraining".

La innovacion esta en el proceso de cuantizacion. Cada tensor lineal del decoder se cuantizo de forma aislada con MLX affine (grupo 64) a 2, 3 y 4 bits, y el dano se midio como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion de 3.066 tokens de WikiText-2 de entrenamiento, 1.022 tokens de codigo Python y una sonda estructurada de prosa, codigo, SQL y markdown. Despues se asignaron bits de forma codiciosa: se parte de 4 bits en todas las capas y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion final se hizo con mlx_lm.convert y un quant_predicate por capa. El resultado es una asignacion no uniforme que concentra la precision en las capas mas sensibles y la reduce en las mas tolerantes.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo Instruct base.
- Razonamiento y matematicas de varios pasos, con rendimiento medido en GSM8K (82,0 % estricto en el subconjunto evaluado).
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU 72,6 % en subconjunto).
- Generacion de codigo Python, con perplejidad medida especificamente sobre un slice de codigo fuente (4,9791 frente a 2,3760 del bf16).
- Soporte de plantilla de chat mediante chat_template.jinja, lo que habilita el formato conversacional de Llama 3.
- Capacidades multilingues del modelo base, aunque el repo declara unicamente ingles en sus metadatos.
- No se documenta soporte de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible; estas capacidades dependerian del modelo base y no han sido verificadas tras la cuantizacion.

## Casos de uso

- Asistente conversacional local en Mac: con 26,79 GB de pesos y una KV en fp16 de 2,50 GiB a 8.192 tokens, el modelo cabe en un equipo Apple Silicon de 36 GB o mas, lo que permite tener un asistente de clase 70B completamente offline sin enviar datos a terceros.
- Generacion de codigo en estaciones de trabajo Apple: la perplejidad sobre codigo Python (4,9791) se mantiene razonablemente cerca de la referencia bf16, por lo que es util para autocompletado, explicacion de funciones y refactorizacion en entornos de desarrollo locales.
- Procesamiento de documentacion tecnica por lotes: la ventana de 8.192 tokens permite resumir y extraer informacion de articulos, informes o ficheros de configuracion en una sola pasada, con el modelo ejecutandose en local.
- Prototipado e investigacion en eficiencia de cuantizacion: el repo publica la metodologia completa (calibracion, medicion KL, asignacion codiciosa de bits, histograma por capa), lo que lo convierte en una referencia reproducible para estudiar el impacto de la precision mixta en modelos grandes.
- Evaluacion comparativa de tecnicas de compresion: sirve como punto de comparacion frente a cuantizaciones uniformes de 3 y 4 bits, ya que la model card reporta perplejidad y benchmarks de ambas sobre los mismos conjuntos.
- Educacion y demostraciones: permite mostrar en un portatil el comportamiento de un modelo de 70B sin infraestructura de GPU, algo util en cursos y talleres sobre modelos de lenguaje.
- Inferencia con privacidad estricta en sectores regulados: al ejecutarse integramente en hardware local, encaja en flujos donde el texto no puede salir del dispositivo, siempre que se acepten las limitaciones de calidad descritas mas abajo.

## Benchmarks y rendimiento

Resultados reportados por el autor con lm-eval-harness 0.4.9 sobre los pesos publicados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias y GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2 a ±4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,6 % | 82,0 % | 84,0 % |
| 3-bit affine uniforme, grupo 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

Perplejidad medida sobre los pesos enviados, desquantizados con mx.dequantize y ejecutados en bf16 en GPU (WikiText-2 test, 32.704 tokens; codigo Python, 8.176 tokens; secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | Ppl WikiText-2 | Ppl codigo Python |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 5,4322 | 2,3760 |
| Este repo (leCore Unicron mix) | 26,79 | 3,038 | 10,3008 | 4,9791 |
| MLX 3-bit uniforme, grupo 64 | 30,87 | 3,500 | 9,4365 | 4,3447 |

Conviene notar la tension entre ambas tablas: la mezcla de leCore obtiene mejor MMLU y GSM8K que la cuantizacion uniforme simulada, pero peor perplejidad en WikiText-2 y en codigo que el 3-bit uniforme de referencia. El autor no ofrece una explicacion de esta discrepancia en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 26,79 GB de pesos mas 2,50 GiB de KV en fp16 a 8.192 tokens, lo que da unos 27,45 GiB totales segun la tabla de encaje del repo (sin contar el estado de atencion lineal).
- Equipos compatibles segun el autor: 36 GB de memoria unificada (si, con ajuste del limite de memoria cableada de la GPU) y 128 GB en Strix Halo (si, usando su pool HIP medido de 107,87 GiB). En un equipo de 24 GB no cabe.
- En Mac de 36 GB puede ser necesario ejecutar `sudo sysctl iogpu.wired_limit_mb=30000` para elevar el limite de memoria cableada.
- GPU dedicadas: no hay soporte verificado. Los cargadores para ROCm, MPS y otros entornos estan en pull requests abiertos del repositorio TensorFold y, segun la model card, no se ha generado ningun token desde esos checkpoints.
- Opciones de despliegue: mlx-lm sobre Apple Silicon es la unica via documentada. Ejemplo: `mlx_lm.generate --model staccs/Llama-3.3-70B-Instruct-lecore-mlx --prompt "Hello" --max-tokens 256 --max-kv-size 8192`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repo; existe una build GGUF separada del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Calidad reportada | Licencia |
|---|---|---|---|---|---|
| Este repo (leCore MLX) | 70,55 B | 8.192 en config de referencia | MLX safetensors, 26,79 GB, 3,038 bpw | MMLU 72,6 %; GSM8K 82,0 %; ppl WikiText-2 10,3008 | llama3.3 |
| Llama-3.3-70B-Instruct-lecore-GGUF (mismo autor) | 70,55 B | no disponible | GGUF, 69,72 GB | no disponible | llama3.3 |
| Llama-3.3-70B-Instruct original (Meta) | 70,55 B | 128.000 | bf16, aproximadamente 140 GB | ppl WikiText-2 5,4322 (referencia del autor) | llama3.3 |
| MLX 3-bit uniforme, grupo 64 (referencia del autor) | 70,55 B | no disponible | MLX, 30,87 GB, 3,500 bpw | MMLU 24,2 % (simulado); ppl WikiText-2 9,4365 | llama3.3 |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos de 70B con los que contrastar. El dato mas llamativo es que esta build ocupa menos espacio que la cuantizacion uniforme de 3 bits (26,79 frente a 30,87 GB) y obtiene mucho mejor resultado en MMLU y GSM8K, aunque peor perplejidad en texto y codigo.

## Limitaciones y advertencias

- Solo cuantizacion: no hay reentrenamiento ni ajuste fino, de modo que todos los sesgos y riesgos del Llama 3.3 Instruct original se heredan intactos.
- Riesgo de alucinacion: propio de un modelo de 70B sin verificación factual; la cuantizacion puede agravarlo en las capas degradadas a 2 bits (274 tensores lineales).
- Perplejidad degradada: 10,3008 frente a 5,4322 en WikiText-2 y 4,9791 frente a 2,3760 en codigo Python. La perdida es sustancial y puede notarse en tareas de generacion larga o de alta fidelidad estilistica.
- Benchmarks sobre subconjuntos: MMLU con 10 preguntas por materia y GSM8K con 100 problemas, con ruido estimado de ±2 a ±4 puntos. No hay evaluaciones de tareas downstream.
- Contexto: la configuracion de referencia usa 8.192 tokens, muy por debajo de los 128.000 del modelo base. No se documenta si la cuantizacion preserva el comportamiento en contextos largos.
- Idiomas: el repo declara solo ingles, aunque el modelo base es multilingue; el rendimiento en castellano no ha sido verificado.
- Ecosistema restringido: solo MLX sobre Apple Silicon. Los cargadores para ROCm y MPS estan en pull requests sin validacion de generacion, por lo que no es apto para produccion en GPU dedicadas.
- Estado del proyecto: la model card indica que el modo de circuitos esta en "pending bake", que no hay manifiesto qwencoin-circuits.json y que el repo incluye un fichero model-qwencoin-circuits.safetensors que ningun manifiesto cubre. Es un artefacto con elementos incompletos.
- Licencia: Llama 3.3 Community License Agreement y Acceptable Use Policy de Meta. El uso comercial esta permitido con condiciones (incluida la clausula de licencia de mejoras y la obligacion de atribucion "Built with Llama"), pero debe revisarse antes de desplegar en producto.
- Adopcion muy baja: 650 descargas y 1 like en el momento de la consulta, sin senales de validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Espejo publico usado para los pesos: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de cargadores ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Build GGUF del mismo autor: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
- Politica de uso aceptable: https://www.llama.com/llama3_3/use-policy/

# staccs/Llama-3.3-70B-Instruct-lecore-mlx

## Resumen

Llama-3.3-70B-Instruct-lecore-mlx es una cuantización de precisión mixta del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por el usuario staccs bajo el paraguas del conjunto de herramientas leCore. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos base son idénticos a los de Meta y solo se ha aplicado cuantización sobre las capas lineales del decodificador. El resultado ocupa 26,79 GB de pesos en formato safetensors MLX, lo que permite ejecutar un modelo de 70.553 millones de parámetros en equipos Apple Silicon de gama alta.

La propuesta diferencial es el algoritmo de asignación de bits. En lugar de aplicar una anchura uniforme (por ejemplo 3 bits en todas las capas), leCore Unicron `requantize` mide el daño de cuantizar cada tensor por separado a 2, 3 y 4 bits mediante la divergencia KL sobre las distribuciones de siguiente token, y después asigna los bits de forma codiciosa minimizando el daño por byte ahorrado hasta encajar en el presupuesto de tamaño. El histograma resultante mezcla 274 tensores a 2 bits, 195 a 3 bits, 90 a 4 bits y uno a 8 bits, con embeddings a 4 bits y lm_head a 6 bits.

Es relevante ahora porque demuestra que una cuantización bien diseñada a ~3,04 bits por peso puede conservar buena parte de la calidad del modelo original en MMLU y GSM8K, mientras que una cuantización uniforme a 3 bits colapsa en estas tareas. El repositorio incluye además artefactos denominados "Qwencoin" y "Leanify/1" que el autor presenta como circuitos de verificación embebidos en los pesos; conviene tratarlos con cautela, ya que no son componentes estándar del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), cuantizado en precisión mixta |
| Parametros totales | 70.553.706.496 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.3 soporta 128k; el ejemplo de uso limita KV a 8192) |
| Tipos de cuantizacion | 2, 3, 4 y 8 bits por tensor (afín MLX, grupo de 64); embeddings 4 bits, lm_head 6 bits; media ~3,038 bpw |
| Idiomas soportados | Ingles (segun model card; el modelo base es multilingue) |
| Licencia | Llama 3.3 Community License Agreement |
| Formato de pesos | safetensors (MLX), 6 shards, 26,79 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.3 70B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y las innovaciones habituales de la familia Llama 3. No hay reentrenamiento ni ajuste fino en este repositorio; el autor lo declara explícitamente ("only quantization was done here: no retraining"). Los pesos de partida se tomaron del espejo público unsloth/Llama-3.3-70B-Instruct, idéntico al original de Meta.

La innovación técnica está en el proceso de cuantización. Cada tensor lineal del decodificador se cuantiza de forma aislada a 2, 3 y 4 bits (afín MLX, grupo 64 durante la medición) y se mide el daño como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibración: 3066 tokens de train de WikiText-2, 1022 tokens de código Python y una sonda estructurada de leCore con prosa, código, SQL y markdown. Partiendo de 4 bits en todas las capas, se aplican degradaciones sucesivas eligiendo en cada paso la que menor daño por byte ahorrado produce, hasta ajustar el tamaño al presupuesto. La conversión final se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El repositorio incluye además shards laterales (`model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`) que el autor describe como circuitos de warrant Lean 4 y hashes SHA-256 residentes en pesos; no forman parte del pipeline estándar de MLX y su función práctica no está especificada con detalle.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo Instruct base.
- Razonamiento y matemáticas: el modelo base está entrenado para instrucciones y resolución de problemas; los benchmarks reportados incluyen GSM8K.
- Generación de código: evaluado con perplejidad sobre código Python y con el conjunto de calibración de código.
- Conocimiento general y respuesta a preguntas: evaluado con MMLU 5-shot.
- Soporte de tool calling y function calling: no documentado en la model card de esta cuantización; depende del modelo base y de la plantilla de chat incluida (`chat_template.jinja`).
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para esta versión.
- Capacidades multilingües: la model card declara solo inglés; el modelo base es multilingüe pero no se han medido resultados en otros idiomas tras la cuantización.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Inferencia local en Mac de gama alta: con 26,79 GB de pesos, un Mac con 36 GB o más de memoria unificada puede ejecutar el modelo con `mlx-lm`; útil para desarrollo y pruebas sin depender de la nube. El autor indica que puede ser necesario elevar el límite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`).
- Prototipado de asistentes conversacionales: la plantilla de chat y el pipeline de text-generation permiten montar un chatbot multi-turno con `mlx_lm.generate` y un límite de KV configurable, adecuado para validar prompts y flujos antes de pasar a producción.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible para comparar precisión mixta guiada por KL frente a cuantización uniforme, con perplejidad medida sobre los pesos exactos publicados.
- Generación y revisión de código en local: el modelo conserva perplejidad razonable en código Python (4,98 frente a 2,38 en bf16), por lo que puede usarse para autocompletado y explicación de fragmentos en entornos sin conexión.
- Investigación sobre degradación por cuantización: los datos de calibración y el histograma de bits por capa permiten estudiar qué tipos de tensor toleran 2 bits y cuáles necesitan 4 u 8.
- Despliegue con API compatible OpenAI: el autor documenta `uvx qwencoin run` y `vllm serve` sobre los safetensors, lo que permite exponer un endpoint `/v1` para integraciones internas; conviene validar que la herramienta de terceros funciona como se describe antes de confiar en ella.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos sobre los pesos publicados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,6% | 82,0% | 84,0% |
| 3-bit afín uniforme, grupo 64 (simulado) | 24,2% | 0,0% | 0,0% |

Perplejidad sobre los pesos publicados (secuencia 512):

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl | Python ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 5,4322 | 2,3760 |
| Este repo (leCore Unicron mix) | 26,79 | 3,038 | 10,3008 | 4,9791 |
| MLX 3-bit uniforme, grupo 64 | 30,87 | 3,500 | 9,4365 | 4,3447 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM/RAM estimada: 26,79 GB solo de pesos; el autor indica un mínimo de 33 GB de RAM/VRAM para servir los safetensors con vLLM/SGLang/Transformers.
- Apple Silicon: Mac con 36 GB de memoria unificada o más; puede requerir ajustar `iogpu.wired_limit_mb`. No se especifican modelos concretos de chip.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090. Con 33 GB mínimos, una RTX 4090 de 24 GB no cabe sin offload; una A100 40 GB o H100 80 GB serían suficientes en teoría, pero no hay datos medidos.
- Opciones de despliegue: `mlx-lm` (nativo), `vLLM`, `SGLang` y `Transformers` sobre los safetensors, y la herramienta `qwencoin` del autor para arranque automatizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (leCore MLX) | 70,55B | No disponible | Mixta 2/3/4/8 bits, 26,79 GB | Llama 3.3 Community | Hugging Face, 602 descargas |
| staccs/Llama-3.3-70B-Instruct-lecore-GGUF | 70,55B | No disponible | GGUF, 69,72 GB | Llama 3.3 Community | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct (bf16) | 70,55B | 128k | bf16 | Llama 3.3 Community | Hugging Face |
| MLX 3-bit uniforme (referencia del autor) | 70,55B | No disponible | 3 bits uniforme, 30,87 GB | Llama 3.3 Community | No publicado como repo |

La comparación relevante es frente a la cuantización uniforme: este repo ocupa menos espacio (26,79 frente a 30,87 GB) y obtiene mejores resultados en MMLU y GSM8K según las mediciones del autor, a costa de una perplejidad ligeramente peor en WikiText-2 (10,30 frente a 9,44). Frente al modelo bf16, la degradación en perplejidad es aproximadamente el doble, pero conserva un 72,6% en MMLU.

## Limitaciones y advertencias

- Solo se ha realizado cuantización; no hay ajuste fino ni alineación adicional. Los sesgos del modelo base de Meta persisten sin cambios.
- Riesgo de alucinación: inherente al modelo base; la cuantización agresiva a 2 bits en 274 tensores puede amplificarlo en dominios poco representados en la calibración.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está medido y podría degradarse más que en inglés.
- Contexto: no se especifica en la model card; el ejemplo de uso limita el KV a 8192, muy por debajo de los 128k del modelo base, lo que sugiere que no se ha validado contexto largo.
- Benchmarks sobre subconjuntos pequeños (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido de ±2–4 puntos; no son comparables directamente con cifras de conjuntos completos.
- La perplejidad en WikiText-2 empeora frente a la cuantización uniforme de 3 bits, pese a mejorar en tareas downstream; el equilibrio calidad/tamaño depende del caso de uso.
- Los artefactos "Qwencoin" y "Leanify/1" y las herramientas `uvx qwencoin` o el script `curl | sh` no forman parte del ecosistema estándar; deben auditarse antes de ejecutarse en producción.
- Licencia Llama 3.3 Community: restricciones de uso comercial, obligación de cumplir la Acceptable Use Policy y requisitos de atribución ("Built with Llama"). Revisar los términos antes de desplegar.
- El repositorio tiene 602 descargas y 1 like; es un artefacto de un autor individual, sin validación independiente de los resultados reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Espejo de pesos usado: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Variante GGUF: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Variante HRR: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-hrr
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
- Política de uso aceptable: https://www.llama.com/llama3_3/use-policy/
- Chat web del autor: https://aichat.fyi/?model=staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Script de arranque: https://aichat.fyi/run.sh

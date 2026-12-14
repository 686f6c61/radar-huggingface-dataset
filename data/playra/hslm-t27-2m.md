# playra/hslm-t27-2m

## Resumen

hslm_t27_2m es un modelo de lenguaje transformer ternario de tamano muy reducido (2 millones de parametros, segun el identificador) desarrollado por el usuario playra. Ha sido entrenado de extremo a extremo sobre el dataset TinyStories mediante programas escritos en t27, un lenguaje propio compilado con t27c que define tanto la arquitectura del modelo como el tokenizador, el bucle de entrenamiento, el formato del checkpoint y la evaluacion.

El modelo se presenta explicitamente como un checkpoint de investigacion, no como un generador de historias util. Segun la model card, en texto de validacion supera a un modelo de conteo de bigramas entrenado sobre los mismos tokens, pero pierde frente a un trigrama. Su relevancia es metodologica: demuestra un flujo completo de entrenamiento y evaluacion reproducible con un lenguaje de programacion dedicado, y sirve como banco de pruebas para experimentos de cuantizacion ternaria a escala minima.

La informacion disponible es escasa y procede casi toda de la model card; los datos numericos concretos (conteo de parametros, tamanos de fichero, aritmetica de entrenamiento) se remiten a `model_card.t27`, un modulo t27 verificable con `t27c test-report`, y no se reproducen en el README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (segun tags y descripcion; detalles internos en `model_card.t27`) |
| Parametros totales | 2 millones (segun el identificador del modelo; cifra exacta en `model_card.t27`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (pesos ternarios, segun tags `ternary` y `t27`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint propietario `ckpt_8000.state` (lectura por `eval_hslm` y `train_hslm`) y export MSLH parcial `ckpt_8000.bin` |

## Arquitectura y entrenamiento

El modelo es un transformer de pesos ternarios de unos 2 millones de parametros. Toda la definicion —forma del modelo, tokenizador, bucle de entrenamiento, formato de checkpoint y evaluacion— esta implementada como programas `.t27` compilados con `t27c`, cuyo repositorio fuente es gHashTag/t27. La model card no detalla el numero de capas, dimensiones de atencion, cabezas ni funcion de activacion; esos datos residen en `model_card.t27`.

El entrenamiento se realizo sobre el dataset TinyStories (roneneldan/TinyStories, licencia CDLA-Sharing-1.0). El checkpoint publicado corresponde al paso 8000 (`ckpt_8000`). No se indica en la informacion disponible el numero de tokens vistos, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La evaluacion se realizo sobre texto de validacion (`eval_8000_w19683.txt`) y se compara contra lineas base de modelos de conteo de unigramas, bigramas y trigramas (`ngram.txt`).

## Capacidades

- Generacion de texto en ingles a escala muy reducida, orientada a frases simples del dominio TinyStories.
- Modelado de lenguaje autoregresivo con pesos ternarios.
- Evaluacion reproducible mediante `t27c test-report`, que re-deriva conteo de parametros, tamanos de fichero, aritmetica de entrenamiento y ordenacion frente a las lineas base.
- Reanudacion de entrenamiento desde el checkpoint `ckpt_8000.state` con `train_hslm`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en cuantizacion ternaria: el modelo sirve como banco de pruebas a escala minima para estudiar el efecto de pesos ternarios en la perplejidad y la calidad de generacion, con un pipeline completamente reproducible en t27.
- Validacion de herramientas t27: permite verificar el compilador `t27c` y sus programas de entrenamiento, evaluacion y exportacion mediante `t27c test-report`, que re-deriva los numeros de la model card.
- Linea base para modelos de conteo de n-gramas: al publicarse junto a `ngram.txt` (unigramas, bigramas y trigramas), se usa como referencia para medir cuanto aporta un transformer ternario frente a modelos estadisticos simples sobre el mismo corpus.
- Docencia sobre pipelines de entrenamiento: el repositorio contiene el bucle de entrenamiento, el tokenizador y el formato de checkpoint como programas legibles, lo que lo hace adecuado para explicar de extremo a extremo como se entrena y evalua un LM.
- Estudio de reproducibilidad: el checkpoint, el log de entrenamiento (`run.log`) y la evaluacion (`eval_8000_w19683.txt`) permiten auditar la aritmetica de entrenamiento y comparar resultados en condiciones identicas.
- Pruebas de integracion de exportacion MSLH: el fichero `ckpt_8000.bin` (export parcial del trainer) permite validar herramientas de conversion y carga de checkpoints parciales.

## Benchmarks y rendimiento

La model card no publica cifras numericas de benchmarks; solo indica cualitativamente que, en texto de validacion, el modelo supera a un modelo de conteo de bigramas sobre los mismos tokens y pierde frente a un trigrama. Los resultados detallados estan en `eval_8000_w19683.txt` y `ngram.txt`, no reproducidos en la informacion disponible.

| Comparacion | Resultado |
|---|---|
| Frente a bigrama (mismos tokens) | Mejor |
| Frente a trigrama (mismos tokens) | Peor |
| MMLU, HumanEval, GSM8K u otros | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en pesos ternarios; el repositorio completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs de gama baja (por ejemplo, GTX 1650 o superiores).
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la evaluacion oficial se realiza con `eval_hslm` (programa t27). El formato de checkpoint es propietario (`ckpt_8000.state`) y el export MSLH (`ckpt_8000.bin`) es parcial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hslm_t27_2m | 2 M | no disponible | Transformer ternario, TinyStories | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Modelo de bigramas (linea base del propio repo) | no disponible | no aplica | Conteo estadistico | no disponible | Incluido en `ngram.txt` |
| Modelo de trigramas (linea base del propio repo) | no disponible | no aplica | Conteo estadistico | no disponible | Incluido en `ngram.txt` |

No se dispone de datos sobre otros modelos ternarios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un checkpoint de investigacion, no un generador de historias.
- Rendimiento inferior a un modelo de trigramas en texto de validacion; la calidad de generacion es muy limitada.
- Solo soporta ingles.
- No se documentan sesgos especificos, pero el entrenamiento en TinyStories implica un dominio muy restringido (cuentos infantiles sinteticos) y vocabulario acotado.
- Riesgo alto de alucinacion y de generar texto incoherente fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el dataset TinyStories tiene licencia CDLA-Sharing-1.0, cuyas condiciones deben revisarse para usos derivados.
- El checkpoint usa un formato propietario (`ckpt_8000.state`) y el export MSLH es parcial; no hay soporte documentado para runtimes estandar de inferencia.
- Los datos numericos clave (parametros exactos, contexto, aritmetica de entrenamiento) no estan en el README sino en `model_card.t27`, por lo que requieren ejecutar `t27c` para verificarlos.

## Enlaces

- Hugging Face: https://huggingface.co/playra/hslm-t27-2m
- Repositorio fuente de los programas t27: https://github.com/gHashTag/t27
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories

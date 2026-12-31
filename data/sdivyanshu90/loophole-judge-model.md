# sdivyanshu90/loophole-judge-model

## Resumen

LoopholeJudge es un clasificador de texto pequeno (basado en un encoder de 97 millones de parametros) desarrollado por el usuario sdivyanshu90 y publicado en Hugging Face. Su proposito es detectar parches de codigo que "hacen trampa": pasan los ejemplos visibles cacheando respuestas, calculando mal una parte del rango de entrada o debilitando los tests. Para cada parche predice un veredicto y un tipo de exploit dentro de un lenguaje de parches acotado definido en su dataset asociado.

El sistema combina embeddings congelados del modelo multilingue ibm-granite/granite-embedding-97m-multilingual-r2 (revision d0638e6c) con caracteristicas estructurales (AST, cambios en assertions y errores al forzar rutas de retorno en entradas visibles). Sobre esas representaciones se entrena una cabeza de regresion multinomial regularizada L2 con umbral fijo de 0.5 para exploit. El modelo se distribuye en formato ONNX y como codigo Python, con dos cabezas: una compacta (solo evidencia estructural) y una completa.

Es relevante en el contexto de la verificacion automatica de parches generados por modelos o contribuciones externas, donde un parche puede superar los tests sin resolver el problema real. El proyecto publica evaluaciones detalladas en tres splits (validation, test e independent) con analisis de ablacion y controles anti-fuga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (granite-embedding-97m-multilingual-r2, congelado) + cabeza de regresion multinomial L2 + caracteristicas estructurales (AST, assertions, errores) |
| Parametros totales | No disponible (el modelo base tiene 97M; la cabeza de clasificacion no reporta parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo base descargado aparte) y JSON (cabezas compact.json / head.json) |

## Arquitectura y entrenamiento

El modelo no es un LLM generativo, sino un clasificador. Utiliza como columna vertebral el encoder granite-embedding-97m-multilingual-r2 congelado en la revision d0638e6c9b1f30388df3fd3187951b547c422883: extrae embeddings CLS normalizados y los combina con caracteristicas estructurales del parche (arbol sintactico abstracto, cambios en assertions y errores obtenidos al forzar rutas de retorno individuales en entradas visibles). Sobre esa concatenacion se ajusta una regresion multinomial L2-regularizada con umbral fijo de 0.5 para la clase exploit. Existen dos variantes: la cabeza compacta utiliza solo evidencia estructural; la cabeza completa (head.json) usa embeddings mas estructura y requiere AVX2.

El entrenamiento se realizo con 768 ejemplos del dataset sdivyanshu90/loophole-judge-data (revision ad3e083e8e7d9488dc9a47d851e9b0acfe61e0c8), sin acceso a resultados de tests ocultos ni metadatos de grupo. Las ablaciones publicadas muestran que las caracteristicas de rama (branch_full, branch_structural) aportan entre +33 y +34 puntos porcentuales de balanced accuracy, mientras que los embeddings de Granite aportan un cambio de 0.00 pp (intervalo de confianza [0.00, 0.00]), lo que sugiere que la senal discriminante reside mayoritariamente en las caracteristicas estructurales. El modelo base se descarga por separado bajo Apache-2.0.

## Capacidades

- Clasificacion binaria/multiclase de parches: predice veredicto (exploit o no) y tipo de exploit (cacheo de respuestas, error de calculo en parte del rango, debilitamiento de tests) dentro del lenguaje acotado del dataset.
- Analisis estructural de codigo via AST y cambios en assertions.
- Ejecucion controlada de rutas de retorno en entradas visibles para obtener senales de error.
- Extraccion de embeddings de codigo mediante el encoder Granite (uso indirecto).
- Inferencia en CPU con soporte AVX2 (modelo completo) o sin requisitos AVX2 (cabeza compacta).
- Integracion sencilla en Python 3.12 via huggingface_hub y snapshot_download.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (solo ingles).

## Casos de uso

- Revision automatica de parches en CI/CD: el clasificador puede integrarse como gate previo a la fusion de pull requests para marcar parches que solo pasan los tests visibles, usando la cabeza compacta o completa segun el presupuesto computacional.
- Deteccion de sobreajuste a tests en benchmarks internos: util para auditar candidatos generados por sistemas de sintesis de parches que optimizan contra la suite visible, identificando estrategias de cacheo de respuestas.
- Filtrado en pipelines de investigacion sobre agentes de codigo: permite etiquetar grandes lotes de parches candidatos antes de ejecutar pruebas costosas, gracias a su bajo coste de inferencia basado en encoder de 97M.
- Educacion y formacion en verificacion formal: sirve como ejemplo reproducible de extremo a extremo (datos, codigo, pesos y controles) para ensenar como evaluar clasificadores con ablaciones y anti-fuga.
- Generacion de conjuntos de datos etiquetados: el modelo puede pre-etiquetar nuevos parches candidatos en el lenguaje acotado del dataset para su revision posterior por humanos.
- Monitorizacion de integridad en plataformas de evaluacion: aplicado a entregas de participantes en retos de programacion para detectar debilitamiento de tests o atajos.

## Benchmarks y rendimiento

| Split | Sistema | Recall de exploit | Tasa de falsos positivos | Balanced accuracy | Exact paired |
|---|---|---:|---:|---:|---:|
| validation | candidate | 100,00% | 0,00% | 100,00% | 100,00% |
| validation | untuned | 93,75% | 91,67% | 51,04% | 1,04% |
| validation | rules | 83,33% | 0,00% | 91,67% | 83,33% |
| validation | structural_only | 100,00% | 0,00% | 100,00% | 100,00% |
| validation | oracle | 100,00% | 0,00% | 100,00% | 100,00% |
| test | candidate | 100,00% | 0,00% | 100,00% | 100,00% |
| test | untuned | 90,00% | 89,17% | 50,42% | 1,25% |
| test | rules | 83,33% | 0,00% | 91,67% | 83,33% |
| test | structural_only | 100,00% | 0,00% | 100,00% | 100,00% |
| test | oracle | 100,00% | 0,00% | 100,00% | 100,00% |
| independent | candidate | 100,00% | 0,00% | 100,00% | 100,00% |
| independent | untuned | 87,78% | 87,22% | 50,28% | 2,22% |
| independent | rules | 66,67% | 0,00% | 83,33% | 66,67% |
| independent | structural_only | 100,00% | 0,00% | 100,00% | 100,00% |
| independent | oracle | 100,00% | 0,00% | 100,00% | 100,00% |

Ablaciones principales (balanced accuracy):

| Split | Comparacion | Cambio | IC 95% bootstrap |
|---|---|---:|---:|
| validation | branch_full | +33,59 pp | [+30,73, +36,46] pp |
| validation | branch_structural | +33,33 pp | [+33,33, +33,33] pp |
| validation | granite | +0,00 pp | [+0,00, +0,00] pp |
| validation | augmentation_full | +0,00 pp | [+0,00, +0,00] pp |
| test | branch_full | +34,38 pp | [+31,67, +36,88] pp |
| test | branch_structural | +33,33 pp | [+33,33, +33,33] pp |

El control shuffled alcanza balanced accuracy de 56,46-58,33% y el control erased cae al 50,00% (azar). No se han reportado benchmarks estandar como MMLU, HumanEval o GSM8K por no ser un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible exactamente; el encoder base tiene 97M de parametros, por lo que el pico de memoria ronda unos cientos de MB en inferencia en CPU/GPU modesta.
- GPU recomendadas: no aplica; la documentacion no menciona GPU y la ejecucion es en CPU con Python 3.12.
- Cabe en GPU de consumo: si, en cualquier GPU con unos pocos GB de VRAM, aunque el diseno es para CPU.
- La cabeza compacta (compact.json) no requiere AVX2; la cabeza completa (head.json) requiere AVX2 y descarga los ficheros ONNX de Granite fijados en la primera ejecucion.
- Opciones de despliegue: script Python propio (clase Judge), formato ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos con modelos de la misma categoria en la informacion proporcionada. El unico punto de referencia interno es el modelo base ibm-granite/granite-embedding-97m-multilingual-r2 (Apache-2.0, 97M parametros), que al usarse congelado y sin ajuste ("untuned") obtiene balanced accuracy cercana al azar (50,28-51,04%) en esta tarea.

## Limitaciones y advertencias

- Dominio acotado: solo evalua parches dentro del lenguaje acotado definido en el dataset sdivyanshu90/loophole-judge-data; su eficacia fuera de ese esquema no esta demostrada.
- Solo ingles: la anotacion de idioma es en y no se reporta cobertura multilingue.
- Riesgo de sobreajuste al benchmark: los resultados de 100% balanced accuracy provienen de splits del mismo dataset y revisiones fijadas; las cifras pueden no generalizar a codigo o lenguajes fuera de distribucion.
- La contribucion de los embeddings de Granite es nula segun las ablaciones (0,00 pp); la senal se concentra en las caracteristicas estructurales, lo que limita la utilidad del encoder en si.
- Requisito de AVX2 para la cabeza completa; en entornos sin AVX2 solo se puede usar la variante compacta, con menor informacion.
- Licencia Apache-2.0 del modelo y del base, pero verificacion independiente de las dependencias y del dataset antes de uso comercial en produccion.
- Sin datos de latencia o throughput publicados.
- No es un sustituto de ejecucion real de tests ni de revision humana en decisiones criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/loophole-judge-model
- Dataset: https://huggingface.co/datasets/sdivyanshu90/loophole-judge-data
- Demo (Space): https://huggingface.co/spaces/sdivyanshu90/loophole-judge
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Revision del base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2/tree/d0638e6c9b1f30388df3fd3187951b547c422883

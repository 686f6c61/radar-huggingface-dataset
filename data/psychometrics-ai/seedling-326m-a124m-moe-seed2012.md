# psychometrics-ai/seedling-326m-a124m-moe-seed2012

## Resumen

`seedling-326m-a124m-moe-seed2012` es un modelo de generacion de texto de arquitectura Mixture of Experts (MoE) publicado por el usuario `psychometrics-ai` en Hugging Face. Por el nombre se deduce una arquitectura con 326 millones de parametros totales y 124 millones activos por token, si bien la model card no confirma explicitamente estos datos. El modelo esta etiquetado como `text-generation`, es compatible con `transformers` y se distribuye bajo licencia MIT.

Se trata de una publicacion preliminar: la propia model card indica que el entrenamiento sigue en curso y que se completara cuando finalice. El repositorio ocupa 41,8 GB, un tamano muy superior al que corresponderia a un modelo de 326M en precision estandar, lo que sugiere la presencia de multiples checkpoints intermedios o pesos duplicados en distintos formatos. No consta ninguna descarga ni "like", y el modelo se creo el 25 de diciembre de 2026.

Su relevancia es limitada por ahora: se trata de un experimento de investigacion sobre arquitecturas MoE pequenas, sin resultados publicados, sin documentacion tecnica y con entrenamiento incompleto. Es util como referencia para quien quiera inspeccionar una MoE de escala reducida, pero no es un candidato razonable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, segun el nombre del modelo; no confirmado en la model card |
| Parametros totales | 326M (inferido del nombre, no confirmado) |
| Parametros activos | 124M (inferido del nombre, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `transformers` (formato de pesos concreto no disponible) |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura proviene del nombre del repositorio: `326m-a124m-moe`, que apunta a una Mixture of Experts con 326 millones de parametros totales y 124 millones activos por token, es decir, aproximadamente un 38 % de activacion. No se detalla el numero de expertos, el mecanismo de enrutamiento, el tipo de atencion ni si emplea caracteristicas adicionales como atencion lineal o decodificacion especulativa.

Tampoco hay datos sobre el corpus de entrenamiento: no se indican tokens vistos, composicion del dataset, ni si se aplico ajuste por instrucciones, RLHF o DPO. La model card indica literalmente que el entrenamiento esta en progreso y que la ficha se completara al terminar, por lo que incluso los hiperparametros basicos y el estado real del checkpoint son desconocidos.

## Capacidades

- Generacion de texto autoregresiva en ingles, segun la etiqueta `text-generation` del pipeline.
- Compatibilidad declarada con la libreria `transformers` y con la API de endpoints.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

Dado que el entrenamiento esta incompleto y no hay benchmarks ni documentacion tecnica, los casos de uso son hipoteticos y orientados a investigacion:

- Estudio de enrutamiento en MoE pequenas: inspeccionar el comportamiento de los expertos y la distribucion de activaciones en un modelo de 326M totales y 124M activos, adecuado por su bajo coste de inferencia comparado con MoE de mayor escala.
- Investigacion sobre eficiencia de parametros: analizar la relacion entre parametros totales y activos (aproximadamente 2,6:1) en tareas de generacion de texto en ingles.
- Pruebas de integracion con la libreria `transformers`: validar cargas de checkpoints MoE en pipelines de evaluacion internos.
- Analisis de checkpoints intermedios: el repositorio de 41,8 GB parece contener multiples estados de entrenamiento, lo que permite estudiar la evolucion de la perdida durante el entrenamiento.
- Experimentos de cuantizacion sobre MoE pequenas: evaluar el impacto de cuantizar un modelo de 124M parametros activos en tareas basicas de generacion.
- Reproduccion de semillas: el sufijo `seed2012` sugiere que el modelo forma parte de una suite de semillas, util para medir varianza entre inicializaciones en arquitecturas MoE pequenas.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion real hasta que existan evaluaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, pero un modelo con 326M parametros totales en FP16 ocuparia aproximadamente 0,7 GB de pesos, y alrededor de 0,35 GB en cuantizacion de 4 bits (estimacion propia, no confirmada).
- GPU recomendadas: no disponibles; por tamano cabria en cualquier GPU con 1-2 GB de VRAM libre.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar con alternativas: no se dispone de contexto, rendimiento ni configuracion de expertos, y el entrenamiento esta en curso. Cualquier comparacion con MoE de escala similar (por ejemplo, modelos tipo OLMoE o Mixtral en otras escalas) seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2012 | 326M / 124M activos (inferido) | no disponible | MIT | En entrenamiento |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento en curso: la model card aclara que el modelo no esta finalizado, por lo que la calidad de generacion puede ser pobre o inestable.
- Ausencia total de evaluaciones: no hay benchmarks, ni pruebas de perplexidad, ni comparaciones con configuraciones de control.
- Solo ingles: no hay soporte declarado de castellano ni otros idiomas.
- Sesgos: desconocidos, al no estar documentado el corpus de entrenamiento.
- Riesgo de alucinacion: no cuantificado; en un modelo sin alinear y de escala reducida es previsiblemente alto.
- Contexto desconocido: no se indica longitud de ventana, lo que impide planificar usos multi-turno o con documentos largos.
- Repositorio de 41,8 GB: un tamano desproporcionado para 326M parametros, probablemente por multiples checkpoints; conviene revisar los archivos antes de descargar.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no exime de las limitaciones tecnicas anteriores.
- No apto para produccion en su estado actual.

## Enlaces

- [psychometrics-ai/seedling-326m-a124m-moe-seed2012 en Hugging Face](https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

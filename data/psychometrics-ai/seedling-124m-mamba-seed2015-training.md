# psychometrics-ai/seedling-124m-mamba-seed2015-training

## Resumen

seedling-124m-mamba-seed2015-training es un modelo de generacion de texto en ingles desarrollado por psychometrics-ai, publicado en Hugging Face dentro de la denominada "Seedling suite". El nombre indica una arquitectura Mamba (space state model, SSM) con aproximadamente 124 millones de parametros y una semilla de entrenamiento concreta (seed 2015), lo que sugiere que forma parte de un barrido experimental de reproducibilidad o de comparacion de inicializaciones.

El modelo se distribuye bajo licencia MIT con pesos en formato compatible con la libreria transformers y pipeline de text-generation. El repositorio ocupa 1.6 GB, lo que es coherente con un checkpoint de ~124M de parametros en precision alta (fp32) junto con posibles estados auxiliares. Se encuentra en fase de entrenamiento activa: la model card indica explicitamente que el contenido tecnico se anadira cuando finalice el entrenamiento, por lo que no hay informacion sobre datos, hiperparametros ni resultados.

Su relevancia actual es limitada pero de interes para investigadores que sigan la familia de modelos Mamba en escala pequena y para estudios de reproducibilidad por semilla. No obstante, al no existir evaluaciones publicadas ni descripcion de arquitectura mas alla del nombre, debe tratarse como un artefacto experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM), segun el nombre del modelo; no detallada en la model card |
| Parametros totales | ~124M (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se han publicado variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | pesos compatibles con transformers; formato concreto de fichero no disponible |

## Arquitectura y entrenamiento

El nombre del modelo apunta a una arquitectura Mamba, es decir, un modelo de espacio de estados (SSM) de tipo selective state space con complejidad lineal en la longitud de secuencia, alternativa a los transformers clasicos. Sin embargo, la model card no describe la arquitectura, el numero de capas, la dimension del estado interno, el tamano de vocabulario ni la estrategia de tokenizacion. Tampoco se especifica si el checkpoint usa pesos en fp32, bf16 o fp16, aunque el tamano de 1.6 GB del repositorio es consistente con pesos de ~124M de parametros almacenados en fp32.

No hay informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineamiento como RLHF, DPO o instruccion supervisada. El sufijo "seed2015" sugiere que el entrenamiento se lanzo con la semilla 2015, probablemente como parte de un estudio de variabilidad entre semillas, pero este extremo no esta confirmado en la documentacion. La model card indica que el entrenamiento esta en curso.

## Capacidades

- Generacion de texto autoregresiva en ingles, segun el pipeline declarado (text-generation).
- No se documentan capacidades de razonamiento, matematicas, generacion de codigo ni vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no se detalla cobertura.
- Capacidades especiales (modo thinking, audio, vision): no disponible.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Estudio de reproducibilidad por semilla: el modelo puede usarse como uno de los puntos de comparacion en experimentos que midan la varianza de resultados entre inicializaciones aleatorias de un mismo modelo Mamba de ~124M de parametros.
- Investigacion sobre arquitecturas SSM en escala pequena: sirve como referencia para comparar curvas de perdida y comportamiento de generacion frente a transformers de tamano equivalente en entornos academicos.
- Fine-tuning experimental: con 124M de parametros y licencia MIT, es viable ajustarlo en una unica GPU consumer para tareas especificas de dominio en ingles, como clasificacion o generacion controlada.
- Benchmarking de eficiencia de inferencia: al tratarse de un SSM, puede emplearse para medir latencia y consumo de memoria frente a transformers del mismo orden de parametros en longitudes de secuencia crecientes.
- Base para pruebas de cuantizacion: el checkpoint puede convertirse a GGUF y compararse su degradacion de perplejidad en cuantizaciones de 8 y 4 bits, aunque el autor no publica estas variantes.
- Docencia y prototipado: adecuado en asignaturas o talleres sobre modelos de lenguaje para ilustrar el flujo completo de carga con transformers, generacion y evaluacion en un modelo pequeno.
- No es recomendable para aplicaciones de atencion al cliente, generacion de codigo en produccion ni agentes, dado que no hay evidencia de calidad ni de soporte de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de perplejidad, MMLU, HumanEval, GSM8K ni ninguna otra metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0.5 GB de pesos; en bf16/fp16, en torno a 0.25 GB; con overhead de activaciones y cache de estado, el consumo real depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (libreria declarada) y, previsiblemente, llama.cpp/Ollama si se convierte a GGUF, aunque no se han publicado ficheros GGUF; vLLM y TGI dependen de que exista soporte para la arquitectura Mamba en la version instalada, lo que no se confirma.
- Latencia y throughput estimados: no disponible. Para un SSM de ~124M, se esperaria una latencia por token muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2015-training | ~124M | Mamba (SSM) | no disponible | MIT | en entrenamiento |
| Mamba-130M (referencia oficial de la familia Mamba) | 130M | Mamba | 2048 (segun publicacion) | Apache 2.0 | publicado y evaluado |
| GPT-2 124M | 124M | Transformer decoder | 1024 | MIT | publicado y ampliamente evaluado |
| Pythia-160M | 160M | Transformer decoder | 2048 | Apache 2.0 | publicado con evaluaciones |

Nota: los datos de los modelos comparables proceden de conocimiento general de la familia y deben verificarse en sus respectivas model cards; para este modelo no hay benchmarks publicados que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo en entrenamiento: la model card advierte de que el entrenamiento esta en curso, por lo que el checkpoint actual puede estar incompleto o no convergido.
- Ausencia total de evaluaciones: no hay benchmarks, perplejidad ni pruebas cualitativas publicadas que permitan estimar su calidad.
- Sesgos conocidos: no disponible; al no documentarse el corpus de entrenamiento, no se pueden caracterizar sesgos de genero, raza u otros.
- Riesgo de alucinacion: alto en principio para un modelo de ~124M sin alineamiento documentado; no hay estudios que lo cuantifiquen.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Licencia MIT: permite uso comercial y modificacion con atribucion y sin garantia; sin embargo, la ausencia de informacion sobre datos de entrenamiento puede plantear dudas sobre la procedencia del corpus.
- Compatibilidad de arquitectura: el soporte de Mamba en herramientas de inferencia (vLLM, TGI, llama.cpp) depende de la version y no esta confirmado para este checkpoint.
- No usar en produccion: sin evaluaciones ni documentacion tecnica, no es adecuado para sistemas en produccion que requieran fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015-training
- No se han encontrado en la informacion disponible otros enlaces (paper, blog, repositorio de codigo o demo).

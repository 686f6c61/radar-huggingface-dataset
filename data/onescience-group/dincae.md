# OneScience-Group/DINCAE

## Resumen

DINCAE (Data Interpolating Convolutional Auto-Encoder) es un modelo de reconstruccion de temperatura superficial del mar (SST) basado en un autoencoder convolucional probabilistico. Fue propuesto originalmente por equipos de investigacion de la Universidad de Liega y el Instituto Nacional de Biologia de Eslovenia, y esta ficha corresponde a una reproduccion de ingenieria independiente publicada por OneScience-Group. El modelo aborda un problema clasico de teledeteccion oceanica: las nubes ocultan observaciones diarias de SST por satelite, generando huecos que dificultan el analisis climatico.

La innovacion principal es que el modelo no solo reconstruye el valor medio de SST en los pixeles faltantes, sino que estima conjuntamente la varianza del error de reconstruccion, proporcionando incertidumbre pixel a pixel. Esto lo diferencia de metodos de interpolacion deterministas como DINEOF. El modelo trabaja con tres pasos temporales (dia actual, anterior y siguiente) junto con coordenadas, precision de la observacion y variables estacionales como entradas.

Es relevante para investigadores en ciencias de la Tierra que necesitan rellenar series temporales de SST con cuantificacion de incertidumbre, y como referencia de reproduccion reproducible en entornos AI4S (ModelScope/OneCode). La arquitectura es un autoencoder convolucional con cuello de botella, entrenado con mascaras de nube aleatorias y una perdida gaussiana negativa (masked Gaussian NLL). No se distribuyen pesos preentrenados oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional probabilistico (CNN encoder-decoder con cuello de botella) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo espacial, no secuencial; entrada de 3 pasos temporales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion); el modelo no procesa texto |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`result/checkpoints/dincae.pt`); no se incluyen pesos oficiales en el repositorio |

## Arquitectura y entrenamiento

DINCAE es un autoencoder convolucional que recibe como entrada observaciones de SST en el dia actual, dia anterior y dia siguiente, junto con mapas de precision, coordenadas espaciales y variables estacionales. El encoder comprime la informacion a un cuello de botella de baja dimension y el decoder reconstruye el campo completo de SST, produciendo dos salidas: la media reconstruida y la varianza del error por pixel. El entrenamiento utiliza mascaras de nube generadas aleatoriamente y una perdida gaussiana negativa enmascarada (masked Gaussian NLL), lo que fuerza al modelo a aprender la distribucion del error en las zonas ocultas.

El paper original entrena y valida con datos AVHRR Pathfinder de SST diaria del periodo 1985-2009, con 5.266 pasos temporales de 112x112 pixeles. La reproduccion de OneScience incluye una configuracion `paper_model` con esas dimensiones y parametros registrados, pero por defecto ejecuta una validacion de ingenieria con datos sinteticos estructurados de 32x32 y ocho pasos temporales, pensada para CPU. Segun la model card, estos datos sinteticos no representan la distribucion real de AVHRR ni el rendimiento del paper. No se detalla el numero exacto de tokens ni la composicion completa del dataset mas alla de la fuente AVHRR.

## Capacidades

- Reconstruccion de SST diaria en pixeles ocultos por nubes, usando observaciones del dia actual, anterior y siguiente.
- Estimacion probabilistica de incertidumbre: salida conjunta de media y varianza del error por pixel.
- Evaluacion con metricas especificas: RMSE, CRMSE (centered RMSE), sesgo y calibracion de residuos estandarizados.
- Baseline iterativo tipo DINEOF con rango 13 para comparacion.
- Entrenamiento distribuido multi-GPU mediante `torchrun`.
- Ejecucion en entornos ModelScope/OneCode para validacion AI4S.
- Soporte de GPU, DCU (con DTK 25.04.2 o superior) y CPU para validacion de conectividad.
- No soporta generacion de texto, codigo, tool calling ni capacidades de agente; es un modelo cientifico de dominio especifico.

## Casos de uso

- Reconstruccion operativa de SST satelital: rellenar huecos por nubosidad en productos diarios AVHRR o similares, usando la ventana de tres dias para mantener coherencia temporal y obtener mapas completos listos para asimilacion o analisis climatico.
- Cuantificacion de incertidumbre en productos climaticos: la salida de varianza por pixel permite generar mapas de calidad y propagar incertidumbre en estudios de tendencias de SST o deteccion de anomalias termicas.
- Validacion de pipelines de datos oceanograficos: el script de evaluacion con RMSE, CRMSE, sesgo y calibracion de residuos sirve para verificar que un pipeline de preprocesado no introduce sesgos antes de escalar a produccion.
- Reproduccion cientifica y docencia: la configuracion `paper_model` y los datos sinteticos permiten reproducir el flujo completo de entrenamiento, inferencia y evaluacion en CPU, util para cursos de AI4S o revision de metodologia.
- Entrenamiento distribuido en clusters: el soporte de `torchrun` con 8 procesos por nodo facilita escalar el entrenamiento a datasets AVHRR completos en infraestructura HPC o DCU.
- Integracion en entornos ModelScope/OneCode: validacion de extremo a extremo (datos, entrenamiento, inferencia, metricas y visualizacion) en plataformas AI4S gestionadas, sin necesidad de configurar infraestructura propia.
- Benchmarking de metodos de interpolacion: comparacion directa contra el baseline DINEOF de rango 13 incluido en el repositorio para evaluar mejoras en reconstruccion de campos oceanicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas obtenidas con datos sinteticos demuestran solo conectividad y no constituyen resultados del paper. El paper original (DOI 10.5194/gmd-13-1609-2020) contiene los resultados de referencia, pero no se reproducen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo es una CNN de tamano moderado (entrada 112x112 en la configuracion del paper, 32x32 en la sintetica), por lo que la huella de memoria es baja en comparacion con LLMs, pero no se publican cifras concretas.
- GPU recomendadas: se recomienda GPU o DCU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la model card.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano reducido de la entrada y la arquitectura convolucional, aunque no se confirma en la documentacion.
- DCU: requiere DTK 25.04.2 o superior, o la version recomendada por OneScience para el cluster.
- CPU: soportada para validacion de conectividad con la configuracion sintetica por defecto (32x32, ocho pasos temporales).
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Incertidumbre | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DINCAE (esta ficha) | Autoencoder convolucional probabilistico | no disponible | 3 pasos temporales, 112x112 (paper) | Si, varianza por pixel | apache-2.0 | Codigo y scripts; sin pesos oficiales |
| DINEOF | Interpolacion iterativa por descomposicion en valores singulares | no aplica (metodo numerico) | Serie temporal completa | No (determinista) | no disponible | Implementaciones varias |
| DINCAE 1.0 (paper original) | Autoencoder convolucional probabilistico | no disponible | 3 pasos temporales, 112x112 | Si | no disponible | Resultados publicados; pesos no publicados segun esta model card |

La comparativa se limita a metodos de reconstruccion de SST; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se incluyen pesos preentrenados oficiales: el repositorio no contiene pesos bajo `weight/` y el checkpoint local (`result/checkpoints/dincae.pt`) no debe presentarse como peso oficial del paper.
- Los datos sinteticos por defecto (32x32, ocho pasos) solo validan la ingenieria; no representan la distribucion real de AVHRR ni el rendimiento del paper.
- Para resultados cientificos validos se requiere el dataset AVHRR completo y entrenamiento a escala del paper, no incluidos en el repositorio.
- El modelo esta especializado exclusivamente en SST; no es un modelo de lenguaje ni soporta texto, codigo, vision general, tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero la reconstruccion en zonas con alta nubosidad persistente puede ser poco fiable; la varianza estimada debe usarse como filtro de calidad.
- Limitacion idiomatica: documentacion y etiquetas en ingles; no hay soporte multilingue relevante.
- Licencia apache-2.0 para el codigo de esta reproduccion, pero el uso de datos AVHRR y de los terminos del paper original queda sujeto a sus propias licencias.
- Dependencia de hardware especifico para DCU (DTK 25.04.2 o superior); en otros aceleradores puede requerir adaptacion.
- El repositorio es una reproduccion independiente, no una publicacion oficial de los autores del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/DINCAE
- Paper DINCAE 1.0: https://doi.org/10.5194/gmd-13-1609-2020
- OneCode (entorno AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills

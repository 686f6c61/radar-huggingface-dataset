# soumickmj/MIRTO-cDDPM

## Resumen

MIRTO-cDDPM es un modelo de difusion condicionada (cDDPM) entrenado para la deteccion no supervisada de anomalias en resonancia magnetica cerebral (MRI) de cerebro, dentro del proyecto MIRTO. Lo desarrolla el autor soumickmj a partir del metodo publicado por Behrendt et al., aunque los pesos han sido entrenados por el propio autor del repositorio y no por los autores originales del articulo. Su proposito es generar, a partir de un corte axial de T2, una reconstruccion de una version sana del mismo corte condicionada por un codigo latente del propio corte; el mapa de anomalias se obtiene como la diferencia entre la imagen original y la reconstruida.

El modelo trabaja sobre MRI cerebral ponderada en T2, con craneo eliminado (skull-stripped) y en espacio SRI24, y solo procesa las 100 slices centrales del volumen. Se entrena con el dataset IXI (T2, escaneres de 1,5 T del Guy's y 3 T del Hammersmith) y produce como salida un mapa de anomalias, una segmentacion y una decision binaria (verdadero o falso) por slice y por volumen. La inferencia es reproducible mediante semilla de ruido, si bien CPU y GPU pueden dar resultados ligeramente distintos.

Su relevancia reside en que aplica difusion condicionada a un problema clinico real de segmentacion de anomalias sin etiquetas, con un peso total de unos 55,5 millones de parametros y un unico fichero de pesos de 222 MB en formato safetensors. La licencia de los pesos es CC BY-SA 4.0 y el uso declarado es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion condicionada (cDDPM, conditioned denoising diffusion probabilistic model), condicionado por un codigo latente de la propia slice |
| Parametros totales | 55.512.977 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de imagen; procesa las 100 slices centrales del volumen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision; no aplica procesamiento de lenguaje) |
| Licencia | CC BY-SA 4.0 (pesos); el codigo de los autores no declara licencia segun la model card |
| Formato de pesos | safetensors (`model.safetensors`, 222 MB, SHA-256 `d4a53b22e748270e8543fc510d944ef2cd107be488d7a0e8872413045da8eecc`) |

## Arquitectura y entrenamiento

La arquitectura es un cDDPM: un modelo de difusion denoising probabilistica condicionada por un codigo derivado de la propia slice de entrada. La tarea de entrenamiento consiste en reconstruir una version sana del corte condicionada por dicho codigo; en inferencia, la anomalia se localiza por la diferencia entre la reconstruccion y el corte original, lo que produce un mapa de anomalias, una segmentacion derivada y una puntuacion binaria por slice y por volumen.

El entrenamiento se realizo sobre el dataset IXI, en modalidad T2, con datos de 1,5 T (Guy's) y 3 T (Hammersmith). La model card no detalla el numero de tokens o iteraciones, la composicion exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplicable a un modelo de difusion). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; el metodo de referencia es el de Behrendt et al. (Computers in Biology and Medicine, 2025) y el articulo de MIRTO (arXiv:2610.02136).

## Capacidades

- Segmentacion de anomalias en MRI cerebral ponderada en T2, con craneo eliminado y en espacio SRI24.
- Generacion de un mapa de anomalias por corte y reconstruccion de una version "sana" del corte condicionada por su codigo latente.
- Salida de segmentacion derivada del mapa de anomalias.
- Clasificacion binaria (verdadero/falso) por slice y por volumen.
- Procesamiento restringido a las 100 slices centrales del volumen.
- Inferencia reproducible con semilla de ruido fija (a igualdad de tipo de dispositivo; CPU y GPU pueden diferir).
- Integracion en el pipeline MIRTO mediante comandos CLI (`mirto weights fetch`, `mirto infer`) y contenedor publicado por el autor.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion en deteccion no supervisada de anomalias cerebrales: el modelo permite obtener mapas de anomalia y segmentaciones sin necesidad de etiquetas de lesion, adecuado para estudios exploratorios sobre IXI u otros conjuntos T2 preprocesados igual que el entrenamiento.
- Validacion de pipelines de neuroimagen: como parte de MIRTO (con `mirto infer --method cddpm`), se puede emplear para comprobar el flujo completo desde `t2.nii.gz` hasta mapas de anomalia y clasificacion por slice y volumen.
- Reproducibilidad de experimentos: al fijar la semilla de ruido, las mismas exploraciones producen el mismo mapa en el mismo tipo de dispositivo, lo que facilita replicar resultados en estudios comparativos.
- Analisis por corte en revision clinica asistida por investigacion: la salida binaria por slice y por volumen sirve para priorizar secciones candidatas a inspeccion detallada dentro de las 100 slices centrales.
- Integracion en contenedores para despliegue reproducible: el contenedor MIRTO-containers agrupa pesos y codigo, util en entornos de investigacion con requisitos de aislamiento y trazabilidad.
- Evaluacion comparativa de metodos de difusion condicionada: los pesos permiten reproducir y comparar el enfoque cDDPM frente a otras tecnicas de deteccion de anomalias en el mismo espacio de entrada (T2, SRI24, skull-stripped).
- Experimentacion docente o de prototipado: el tamano (55,5 M de parametros, 222 MB) permite ejecutar la inferencia en maquinas modestas, lo que facilita demostraciones de segmentacion de anomalias en MRI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla de resultados del repositorio (`docs/results.md`), pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 55,5 millones de parametros (pesos de 222 MB en fp32), la huella de memoria del modelo es reducida y la carga dominante sera la de los volumenes MRI procesados.
- GPU recomendadas: no se indica ninguna en la model card. Por tamano, cualquier GPU con unos pocos GB de VRAM libre deberia ser suficiente; se recomienda GPU con al menos 8 GB para procesar volumenes completos con holgura.
- Compatibilidad con GPU de consumo: si, el modelo cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) dado su tamano de pesos.
- Opciones de despliegue: CLI de MIRTO (`mirto infer --method cddpm`), contenedor oficial `soumickmj/MIRTO-containers`, e inferencia directa con safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles; la model card indica que CPU y GPU pueden dar resultados diferentes, pero no aporta tiempos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencias metodologicas se citan el repositorio original de Behrendt et al. (`FinnBehrendt/Conditioned-Diffusion-Models-UAD`) y el propio proyecto MIRTO, pero no se incluyen cifras que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-cDDPM | 55.512.977 | no aplica (100 slices centrales) | no disponible | CC BY-SA 4.0 | Hugging Face |
| Metodo original de Behrendt et al. | no disponible | no aplica | no disponible | codigo sin licencia declarada | GitHub |
| Otros metodos de MIRTO | no disponible | no aplica | no disponible | no disponible | Hugging Face (organizacion soumickmj) |

## Limitaciones y advertencias

- Uso declarado unicamente de investigacion; no apto para diagnostico clinico ni uso sanitario directo.
- La licencia CC BY-SA 4.0 de los pesos obliga a atribucion y a compartir adaptaciones bajo la misma licencia; el codigo original de los autores no declara licencia, lo que puede complicar el cumplimiento si se redistribuye.
- Entrada muy restringida: solo MRI T2, cerebro con craneo eliminado y en espacio SRI24; las exploraciones brutas deben preprocesarse con MIRTO.
- Solo se procesan las 100 slices centrales del volumen; anomalias fuera de ese rango no seran detectadas por el modelo.
- Entrenado unicamente con IXI (1,5 T Guy's y 3 T Hammersmith); el rendimiento puede degradarse con otros escaneres, protocolos o intensidades de campo.
- Riesgo de alucinacion en el sentido de reconstrucciones que no representen la anatomia real del paciente: un mapa de anomalias puede producir falsos positivos o negativos.
- Reproducibilidad condicionada al dispositivo: la misma semilla puede dar resultados distintos entre CPU y GPU.
- No se ha publicado informacion sobre sesgos por poblacion, edad o patologia en los datos de entrenamiento.
- Sin datos de benchmarks publicados en la model card; la evaluacion debe hacerse en el repositorio de resultados del autor.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-cDDPM
- Repositorio de codigo y documentacion MIRTO: https://github.com/soumickmj/MIRTO
- Resultados del proyecto MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Codigo original de los autores del metodo: https://github.com/FinnBehrendt/Conditioned-Diffusion-Models-UAD
- Articulo MIRTO: https://arxiv.org/abs/2610.02136
- Articulo de referencia del metodo (Behrendt et al., Computers in Biology and Medicine 2025): doi:10.1016/j.compbiomed.2025.109660
- Fichero de pesos: `model.safetensors` (222 MB, SHA-256 `d4a53b22e748270e8543fc510d944ef2cd107be488d7a0e8872413045da8eecc`)

# soumickmj/MIRTO-IterMask3D

## Resumen

MIRTO-IterMask3D es el conjunto de pesos del metodo IterMask3D entrenado por el autor soumickmj para el marco MIRTO, orientado a la deteccion y segmentacion no supervisada de anomalias en resonancia magnetica cerebral 3D. El modelo recibe volumenes de RM cerebral ponderada en T2, sin craneo y en espacio SRI24, y devuelve como salida un mapa de anomalia, una segmentacion y una prediccion booleana por corte y por volumen. La aproximacion se basa en rellenar el cerebro a partir de ruido y medir, de forma iterativa, que regiones no consigue reconstruir correctamente, lo que constituye la senal de anomalia.

Es relevante porque propone una alternativa no supervisada a la segmentacion de lesiones, que normalmente requiere anotaciones densas dificiles de obtener en neuroimagen, y lo hace con un modelo 3D pequeno (unos 8,9 millones de parametros) que puede ejecutarse en equipos modestos. Los pesos fueron entrenados sobre IXI, en T2 a 1,5 T y 3 T, y estan integrados en la herramienta MIRTO, que prepara los escaneos y ejecuta la inferencia.

Se trata de un modelo estrictamente de investigacion, no de uso clinico, con licencia CC BY-SA 4.0 en los pesos y MIT en el codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal 3D de segmentacion basada en el metodo IterMask3D, con refinamiento iterativo de mascaras en tiempo de prueba; tipo exacto de capas no disponible |
| Parametros totales | 8.906.050 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; trabaja sobre volumenes 3D completos en espacio SRI24 |
| Tipos de cuantizacion | no disponible; pesos en safetensors de precision no especificada |
| Idiomas soportados | no disponible; no aplica (entrada de imagen 3D) |
| Licencia | CC BY-SA 4.0 para los pesos; MIT para el codigo |
| Formato de pesos | safetensors (`model.safetensors`, 36 MB) |

## Arquitectura y entrenamiento

El modelo implementa IterMask3D, un metodo de deteccion y segmentacion no supervisada de anomalias en RM cerebral 3D mediante refinamiento iterativo de mascaras en tiempo de prueba. El principio de funcionamiento es reconstructivo: la red rellena el cerebro a partir de ruido de forma iterativa y la region que no se reconstruye correctamente se interpreta como anomalia. La salida comprende un mapa de anomalia, una segmentacion y predicciones booleanas por corte y por volumen.

Segun la model card, estos pesos fueron entrenados por el autor del repositorio, no por los autores originales del metodo (Liang et al., arXiv:2504.04911). El entrenamiento se realizo sobre el conjunto IXI, con imagenes T2 de cerebro a 1,5 T (Guys) y 3 T (Hammersmith), en espacio SRI24 y con el craneo eliminado. El ruido empleado en la reconstruccion es de semilla fija, por lo que el mismo escaneo produce el mismo mapa en el mismo tipo de dispositivo, aunque CPU y GPU pueden diferir. En el estudio original, los mapas se normalizaban dividiendo por el valor maximo de toda la ejecucion de test; al no existir esa ejecucion en inferencia aislada, aqui se usa un valor constante.

## Capacidades

- Segmentacion y deteccion no supervisada de anomalias en RM cerebral 3D.
- Generacion de un mapa de anomalia por vóxel para cada escaneo.
- Produccion de una segmentacion binaria de la anomalia.
- Clasificacion booleana de anomalia por corte (verdadero o falso) y por volumen.
- Refinamiento iterativo de mascaras en tiempo de prueba.
- Inferencia reproducible mediante semilla de ruido fija.
- Integracion con el CLI de MIRTO para preparacion de imagenes y ejecucion de inferencia.
- No dispone de capacidades de texto, vision general, tool calling ni agentes.

## Casos de uso

- Investigacion en neuroimagen: evaluacion de metodos no supervisados de deteccion de lesiones en estudios comparativos sobre RM T2, gracias a que el modelo no needs anotaciones durante el entrenamiento.
- Analisis exploratorio de cohorts de RM cerebral: seleccion de escaneos candidatos a revision mediante la prediccion booleana por volumen.
- Priorizacion de lecturas en investigacion clinica: el modelo ordena cortes por anomalia y focaliza la revision sobre las regiones anómalas.
- Desarrollos de pipelines de imagen medica: integracion via CLI de MIRTO en flujos de procesamiento de NIfTI (`.nii.gz`) en espacio SRI24.
- Investigacion de metodos reconstrucivos: comparacion de mapas de anomalia obtenidos con distintas semillas o dispositivos.
- Educacion y prototipado: uso en entornos academicos con recursos limitados, dado que el modelo tiene 8,9 millones de parametros y un unico archivo de 36 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del repositorio MIRTO ([docs/results.md](https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md)) y a los articulos arXiv:2610.02136 y arXiv:2504.04911, pero las metricas no se detallan en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 8,9 millones de parametros y pesos de 36 MB, la inferencia de un volumen 3D completo debe caber holgadamente en GPUs consumer, aunque el consumo depende del tamano del volumen de entrada.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo puede ejecutarse en CPU y GPU, con resultados potencialmente distintos entre dispositivos.
- GPU consumer: es previsible que quepa en GPUs con 4-8 GB de VRAM, dado el tamano de los pesos, aunque no hay mediciones publicadas.
- Opciones de despliegue: CLI de MIRTO (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`) y contenedor en [soumickmj/MIRTO-containers](https://huggingface.co/soumickmj/MIRTO-containers).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| MIRTO-IterMask3D | 8.906.050 | RM cerebral 3D T2, anomalia no supervisada | CC BY-SA 4.0 (pesos), MIT (codigo) | Hugging Face y GitHub (MIRTO) |
| IterMask3D original (Liang et al.) | no disponible | RM cerebral 3D, anomalia no supervisada | no disponible | codigo en github.com/ZiyunLiang/IterMask3D |
| Otras tecnicas de deteccion no supervisada de anomalias en RM | no disponible | RM cerebral | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; no es un producto medico ni debe emplearse para diagnostico clinico.
- Entrenado solo con IXI T2 a 1,5 T y 3 T, craneo eliminado y en espacio SRI24; otras modalidades, secuencias o preprocesados pueden degradar el rendimiento.
- La reproducibilidad esta garantizada por semilla, pero los resultados en CPU y GPU pueden diferir.
- La normalizacion de los mapas de anomalia utiliza una constante tomada del estudio original, lo que puede afectar a la interpretacion de los valores absolutos.
- Riesgo de falsos positivos y falsos negativos no cuantificado en la informacion disponible.
- Los pesos estan bajo CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir-igual; revisar compatibilidad para usos derivados.
- No se especifican sesgos demograficos del conjunto IXI ni la composicion demografica de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-IterMask3D
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Resultados MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedores MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Codigo original IterMask3D: https://github.com/ZiyunLiang/IterMask3D
- Articulo IterMask3D: https://arxiv.org/abs/2504.04911
- Articulo MIRTO: https://arxiv.org/abs/2610.02136

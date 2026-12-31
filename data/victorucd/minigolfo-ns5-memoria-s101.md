# victorucd/minigolfo-ns5-memoria-s101

## Resumen

minigolfo-ns5-memoria-s101 es un checkpoint experimental de la familia Minigolfo, un modelo de lenguaje en desarrollo coordinado por cervanteslabs dentro del proyecto parametro-golfo. Lo publica el usuario victorucd y combina los pesos de la red moe128g-ns5 (desarrollada por Neorichi) con las tablas de memoria de n-gramas 3-7 de moe128-memoria (desarrolladas por Pablosc528), todo bajo licencia Apache 2.0 y con soporte declarado para espanol, catalan, gallego y euskera.

El modelo no introduce una red nueva: reutiliza pesos ya existentes y anade una interpolacion de cortes en el ultimo checkpoint (`ck_100`), donde los parametros aprendidos son una mezcla 0,8·W(ck_100) + 0,2·W(ck_075). La memoria de n-gramas se mantiene sin cambios respecto a su origen, pero su compuerta de 4.744 parametros se ha reajustado sobre esta red en las mismas filas de entrenamiento usadas por el modelo de memoria original.

Su relevancia es acotada y experimental: se trata de un repositorio de investigacion con 0 descargas y 0 likes en el momento de la ficha, pensado para cargarse con `trust_remote_code=True` y evaluar la combinacion de red MoE dispersa con memoria estadistica de n-gramas en lenguas ibericas. No hay informacion sobre tamano de parametros totales, ventana de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red MoE (moe128g-ns5) con modulo de memoria de n-gramas 3-7 y compuerta de 4.744 parametros |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; tamano del repo 25,1 GB) |
| Idiomas soportados | Espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Por un lado, la red moe128g-ns5 de Neorichi, un modelo de mezcla de expertos cuyos pesos se mantienen sin tocar en los cortes `ck_010` a `ck_075`; en `ck_100`, los parametros aprendidos se obtienen interpolando 0,8·W(ck_100) + 0,2·W(ck_075), una idea atribuida a fj-blanco. Por otro lado, las tablas de conteos de n-gramas de orden 3 a 7 de moe128-memoria, que actuan como memoria estadistica y se conservan intactas. La compuerta que pondera esa memoria (4.744 parametros) se reajusto sobre la red moe128g-ns5 usando las mismas filas de entrenamiento que empleo el PR #246.

No se entreno ninguna red nueva. El autor indica que el conjunto de examen no se utilizo ni para ajustar ni para seleccionar hiperparametros. El desarrollo conto con asistencia de IA. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante una red MoE con decodificacion asistida por memoria de n-gramas 3-7.
- Memoria estadistica de contexto: las tablas de n-gramas pueden sesgar la prediccion hacia secuencias observadas en entrenamiento.
- Soporte multilingue declarado para espanol, catalan, gallego y euskera.
- Carga mediante codigo remoto (`trust_remote_code=True`), lo que implica ejecucion de codigo del autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte de function calling ni de multi-step reasoning.

## Casos de uso

- Investigacion sobre hibridacion de MoE y memoria de n-gramas: el checkpoint permite reproducir y comparar la combinacion de red moe128g-ns5 con tablas de n-gramas 3-7 frente a los modelos base originales.
- Estudio de interpolacion de checkpoints: el corte `ck_100` con mezcla 0,8/0,2 permite analizar el efecto de promediar pesos entre dos estadios de entrenamiento sobre la perplejidad o la calidad generativa.
- Evaluacion de lenguas ibericas de bajos recursos: el soporte declarado de catalan, gallego y euskera lo hace candidato para pruebas academicas de generacion en estas lenguas, siempre que se valide empiricamente.
- Experimentos de ablacion de la compuerta de memoria: con 4.744 parametros reajustados sobre la red, se puede aislar el impacto de la memoria estadistica frente a los pesos neuronales.
- Reproduccion de resultados de PRs del proyecto parametro-golfo: el codigo y el registro de ejecucion se encuentran en la carpeta `experimentos/apilado-ns5/`, lo que facilita repetir el pipeline.
- Docencia y formacion en tecnicas de memoria neuronal: el modelo ilustra como acoplar tablas de conteos a un transformer/MoE mediante una compuerta pequena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repo pesa 25,1 GB en safetensors, por lo que en precision nativa (fp16/bf16) se requeririan del orden de 25 GB o mas de VRAM, y en cuantizacion a 4 bits aproximadamente 12-14 GB, cifra estimada a partir del tamano del repositorio y no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamano del repo, serian necesarias GPU de 24 GB o superiores en precision nativa (RTX 4090, A100 40/80 GB, H100) o GPU de 16 GB en cuantizacion agresiva.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en cuantizacion 8 bits o inferior, aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documentan. Requiere `trust_remote_code=True` en la libreria de transformers; no hay referencias a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| victorucd/minigolfo-ns5-memoria-s101 | no disponible (repo 25,1 GB) | no disponible | Apache 2.0 | Red moe128g-ns5 + memoria n-gramas, con interpolacion en ck_100 |
| neorichi/minigolfo-moe128g-ns5-s101 | no disponible | no disponible | no disponible en la informacion | Red base sin memoria de n-gramas |
| neorichi/minigolfo-moe128g-ns5-memoria-s101 | no disponible | no disponible | no disponible en la informacion | Misma combinacion red+memoria sin la interpolacion de ck_100 (PR #255) |
| Pablosc528/minigolfo-moe128-memoria-s101 | no disponible | no disponible | no disponible en la informacion | Modelo de memoria de n-gramas 3-7 con compuerta de 4.744 parametros (PR #246) |

## Limitaciones y advertencias

- Repositorio experimental con 0 descargas y 0 likes: no hay evidencia publica de calidad ni de validacion externa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor; conviene auditar el codigo antes de cargarlo en entornos de produccion.
- No se dispone de datos sobre parametros, contexto, cuantizaciones soportadas ni benchmarks; cualquier uso en produccion exigiria una evaluacion propia.
- Riesgo de alucinacion no cuantificado; la memoria de n-gramas puede reforzar secuencias frecuentes del entrenamiento y producir repeticiones.
- Idiomas declarados (es, ca, gl, eu), pero sin datos de rendimiento por idioma; el euskera, al ser una lengua aislada, suele quedar por debajo en modelos multilingues.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de codigo remoto y los modelos base de terceros pueden imponer condiciones adicionales no detalladas aqui.
- El modelo se publica como parte de un flujo de PRs del proyecto parametro-golfo; puede quedar obsoleto rapidamente a medida que avance el proyecto.
- Desarrollo asistido por IA, segun declara el autor.

## Enlaces

- Hugging Face: https://huggingface.co/victorucd/minigolfo-ns5-memoria-s101
- Proyecto parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- Red base moe128g-ns5: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-s101
- Memoria de n-gramas: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-s101
- Version sin interpolacion (PR #255): https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-s101
- Codigo y registro de la ejecucion: carpeta `experimentos/apilado-ns5/` de la PR de codigo enlazada en el envio

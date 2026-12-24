# vamskrish/shamverse-cineflow-native

## Resumen
ShamVerse Kinesis (identificador en Hugging Face: `vamskrish/shamverse-cineflow-native`) es un prototipo de investigacion de generacion de video nativa presentado por el autor `vamskrish` bajo la etiqueta de marca "ShamVerse Kinesis". Segun la model card, se trata de un campo de velocidad (velocity field) condicionado por clase, inicializado aleatoriamente, que opera sobre videos de 128x128 pixeles y 8 fotogramas mediante factorizacion en tubelets y atencion temporal y espacial. CineFlow corresponde a una linea de investigacion anterior basada en modelos externos, mientras que Kinesis es la rama nativa.

El modelo es de tamano minimo: el unico resultado medido y archivado corresponde a una ejecucion procedimental en CPU con 67.712 parametros. La model card indica explicitamente que no hay pesos entrenados (`trained_checkpoint=false`) ni resultados publicables (`publishable=false`), y que el entrenamiento en GPU no se llego a lanzar. El repositorio ocupa 0.0 GB, por lo que no contiene artefactos de pesos relevantes.

Su relevancia es exclusivamente como artefacto de investigacion reproducible: documenta una tuberia experimental (codigo, cuaderno, manifiesto de licencias de fuentes, contrato de generacion y auditorias de datos) mas que un modelo utilizable en produccion. No debe evaluarse como alternativa a modelos de video generativo comerciales o academicos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campo de velocidad sobre tubelets factorizados con atencion temporal y espacial (variante bidireccional de tipo difusion/flow matching) |
| Parametros totales | 67.712 (segun la ejecucion de referencia en CPU archivada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; la geometria de entrada es 128x128x8 fotogramas y el tensor de salida registrado es 1x3x4x16x16 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada condicionada por texto en ingles segun ejemplos de la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible en el repositorio; la libreria declarada es `pytorch` |

## Arquitectura y entrenamiento
La model card describe un campo de velocidad condicionado por clase que recibe tres entradas: una leyenda de texto (caption), ruido gaussiano de video y la geometria del clip. La salida es un clip RGB silencioso. La representacion se factoriza en tubelets (parches espacio-temporales) con atencion temporal y espacial, y se compara en el diseno experimental con una variante solo espacial y una referencia de velocidad cero. El muestreo de referencia usa el integrador de Heun con 3 pasos, 6 llamadas al campo de velocidad, semilla 81 y guia 1.

En cuanto al entrenamiento, la unica actualizacion registrada corresponde a una ejecucion procedimental en CPU con inicializacion aleatoria: 1 actualizacion sintetica del optimizador, perdida de 1,7466822 y norma de gradiente de 0,5778052. Las sensibilidades condicionales medidas fueron 1,6002150 para texto, 0,6288034 para tiempo y 0,7017266 para la relacion entre tubelets. La model card advierte que estos valores solo demuestran conectividad y que se ejecuto un paso de optimizacion, no direccionalidad temporal, realismo de movimiento ni generalizacion.

El proyecto documenta ademas auditorias de fuentes: el 22 de diciembre de 2026 se identificaron 15 grupos candidatos de peliculas abiertas de Blender, de los cuales 10 tenian evidencia de licencia permisiva, pero no se alcanzo el minimo de 12 grupos verificados, las 11 sondas de acceso a medios expiraron y no se lanzo ningun entrenamiento. La model card cita el uso de grabaciones CC0/BY con separacion por fuente, pero sin pesos derivados disponibles.

## Capacidades
- Generacion de video RGB silencioso a partir de una leyenda de texto, ruido gaussiano y geometria del clip (128x128, hasta 8 fotogramas en el diseno descrito).
- Condicionamiento por texto y por variable temporal, ambos verificados como sensibles en el paso de referencia.
- Atencion espacio-temporal factorizada sobre tubelets, con comparativa prevista frente a variantes solo espaciales.
- Muestreo iterativo de tipo flow matching (integrador de Heun, 3 pasos en la ejecucion archivada).
- Tuberia reproducible: codigo fuente PyTorch, cuaderno ejecutable en Colab/Jupyter, registro de ejecucion y archivo de reproducibilidad.
- No soporta: tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio, analisis de video existente, streaming ni tiempo real. La model card excluye explicitamente estas funciones y separa CineFlow de otros productos del autor ("Motion + Sound", "Streaming AV Agent").

## Casos de uso
- Reproduccion de experimentos de investigacion: extraer `REPRODUCIBILITY.zip` y ejecutar `run-reference.ipynb` para validar el paso de optimizacion de 67.712 parametros con perdida 1,7466822, sirviendo como prueba de conectividad del pipeline antes de escalar a GPU.
- Prototipado de arquitecturas de video factorizadas: el codigo `kinesis_video.py` sirve como base para variantes con atencion temporal y espacial frente a solo espacial en condiciones equivalentes de datos, semillas y presupuesto computacional.
- Auditoria de licencias de datos: el manifiesto `source-license-manifest.json` y el informe de audit de peliculas de Blender permiten evaluar la viabilidad legal de futuros entrenamientos con material CC0/BY.
- Estudio de protocolos de evaluacion de video silencioso: el contrato `KINESIS-REPLAY-CONTRACT.md` describe como verificar duplicados estaticos, clips invertidos y barajados, orden de eventos, parpadeo y fidelidad al caption con denominadores por clip.
- Linea base negativa para comparativas academicas: la referencia de velocidad cero y la ejecucion CPU documentada permiten calibrar metricas de diversidad por semilla y sensibilidad condicional antes de lanzar entrenamientos reales.
- Diseno de tuberias creativas con separacion de derechos: la model card propone que un arnes creativo solicite borradores RGB silenciosos a "AFilm Director" o "ShamCut", manteniendo fuentes y audio versionados por separado; el modelo actual no cubre esta funcionalidad, pero el diseno documenta la interfaz prevista.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos valores reportados son de una ejecucion procedimental en CPU con 67.712 parametros, no comparable con modelos de generacion de video de produccion:

| Metrica | Valor archivado |
|---|---|
| Parametros | 67.712 |
| Actualizaciones del optimizador | 1 |
| Perdida sintetica | 1,7466822 |
| Norma de gradiente | 0,5778052 |
| Delta texto / tiempo | 1,6002150 / 0,6288034 |
| Delta entre tubelets | 0,7017266 |
| Tensor de salida | 1 x 3 x 4 x 16 x 16 |
| Muestreo Heun | 3 pasos, 6 llamadas al campo, semilla 81, guia 1 |
| Estado publicado | `publishable=false`, `trained_checkpoint=false` |

Las sondas de acceso a medios del 22 de diciembre de 2026 (11 intentos) expiraron por tiempo de espera y no generaron resultados utilizables.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con pesos reales; el modelo de referencia tiene 67.712 parametros y se ejecuto en CPU, por lo que cabria en cualquier GPU consumer con minimo cuadruple-doble de memoria (menos de 1 GB).
- GPU recomendadas: la model card menciona un borrador privado de Kaggle configurado para "T4 x2", sin ejecucion completada. Para cualquier extension basada en video 128x128x8 con atencion espacio-temporal, se esperaria necesitar al menos una RTX 3060 o superior, pero no hay mediciones.
- Cabe en consumer GPU: si, en teoria por el tamano actual (67.712 parametros), aunque no hay checkpoint publicado para confirmarlo.
- Opciones de despliegue: ejecucion directa en PyTorch via Colab/Jupyter (`run-reference.ipynb` y `restore_source.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; no hay formato GGUF.
- Latencia y throughput: no disponibles. La ejecucion archivada en CPU no reporta tiempos.

## Comparativa con modelos similares
No disponible. No hay informacion sobre modelos comparables en el mismo rango de parametros o con la misma arquitectura de campo de velocidad factorizada. La model card no ofrece comparaciones cuantitativas con otros sistemas de generacion de video y el propio autor lo etiqueta como artefacto de investigacion con `publishable=false`.

## Limitaciones y advertencias
- No existen pesos entrenados (`trained_checkpoint=false`); el modelo actual es una inicializacion aleatoria con una unica actualizacion sintetica de optimizador.
- La model card advierte que una perdida no nula y sensibilidades condicionales no nulas no demuestran direccionalidad temporal, realismo de movimiento, generalizacion ni fidelidad comercial.
- Licencia no declarada en Hugging Face; el uso comercial y la redistribucion de pesos son ambiguos.
- No hay pipeline declarado, ni idiomas soportados, ni formato de pesos mas alla de la referencia a PyTorch.
- La auditoria de fuentes (22 de diciembre de 2026) no alcanzo el minimo de 12 grupos de peliculas verificados; las sondas de acceso a medios expiraron y no se establecieron hashes exactos ni revisiones de segmentos.
- La demo externa en Kaggle (CineFlow, base externa) no constituye evidencia de entrenamiento nativo ni de fine-tuning de este repositorio.
- Riesgo de confundir el nombre del repositorio (`shamverse-cineflow-native`) con la marca "ShamVerse Kinesis" descrita en la model card; deben distinguirse de otros proyectos del mismo autor ("Motion + Sound", "Streaming AV Agent").
- No se ha establecido endpoint de produccion, flujo de observacion en directo ni generacion de audio.
- La model card contiene afirmaciones cualitativas sobre "native real-media benchmark" que no estan respaldadas por resultados cuantitativos en el repositorio (tamano 0.0 GB).

## Enlaces
- Hugging Face: https://huggingface.co/vamskrish/shamverse-cineflow-native
- Borrador de cuaderno (Kaggle, privado): https://www.kaggle.com/code/vams2krish/shamverse-kinesis-native-video/edit
- Documentos citados en la model card (rutas relativas del repositorio, sin URL resuelta): `KINESIS-PENDING-EXPERIMENT.md`, `kinesis_video.py`, `ShamVerse_Kinesis_Native_Video.ipynb`, `source-license-manifest.json`, `KINESIS-REPLAY-CONTRACT.md`, `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `REPRODUCIBILITY.zip`, `reference-run.json`, `GENESIS-BLENDER-FILM-SOURCE-AUDIT.md`
- Resultado de busqueda web no relevante: https://www.sustainablejungle.com/non-toxic-dish-soap/ (articulo sobre jabon lavavajillas, sin relacion con el modelo)

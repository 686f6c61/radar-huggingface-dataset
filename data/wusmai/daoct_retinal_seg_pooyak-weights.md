# wusmai/daoct_retinal_seg_pooyak-weights

## Resumen

`daoct_retinal_seg_pooyak-weights` es un repositorio de espejo que aloja los pesos del bundle MONAI Model Zoo `daoct_retinal_seg_pooyak`, una red de segmentacion de capas retinianas en imagenes de tomografia de coherencia optica (OCT) desarrollada en el marco del DA-OCT Challenge por el equipo Pooyak, con copyright de la Washington University in St. Louis. El paquete incluye el checkpoint principal `model.pt` (6 MB) y un checkpoint de anclaje pequeno `unet_maestro2_anchor.pth`, ambos integrados en el arbol del bundle.

Tecnicamente se trata de una red de segmentacion estilo nnU-Net con un mapa de etiquetas de 10 clases, orientada a la delineacion automatica de capas retinianas en volumenes OCT. El bundle completo pesa 13 MB, por debajo del limite de 25 MB del zoo, de modo que este repositorio funciona como espejo de conveniencia y las copias autoritativas residen en el propio bundle.

Su relevancia es acotada pero util: permite reproducir de forma determinista el pipeline base del challenge, con una puntuacion de referencia registrada de 0,80380 sobre un conjunto de 658 imagenes y una reproducion byte a byte verificada en la ronda Y4. La licencia BSD 2-Clause se acompania de una restriccion explicita de uso exclusivamente en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentacion estilo nnU-Net (MONAI Bundle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | BSD 2-Clause, uso exclusivamente en investigacion |
| Formato de pesos | PyTorch (`model.pt`, `unet_maestro2_anchor.pth`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a una red de segmentacion de tipo nnU-Net, el framework de referencia para segmentacion medica que ajusta automaticamente preprocesado, arquitectura y estrategia de entrenamiento al dataset. El modelo produce un mapa de etiquetas de 10 clases sobre imagenes OCT, orientado a la delineacion de capas retinianas. Se acompana de un checkpoint de anclaje denominado Maestro2, lo que sugiere un esquema de inicializacion o regularizacion sobre un dominio de dispositivo concreto.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino o el detalle de las funciones de perdida. La validacion publicada se limita a la puntuacion de referencia de 0,80380 obtenida sobre 658 imagenes, con una reproduccion determinista byte a byte tanto del pipeline original como de la ruta de consumo del bundle MONAI. El bundle declara la cadena de procedencia completa en su propia documentacion.

## Capacidades

- Segmentacion de capas retinianas en imagenes OCT con un mapa de 10 clases.
- Inferencia determinista: la ejecucion repetida reproduce las mascaras byte a byte.
- Integracion nativa con el ecosistema MONAI Model Zoo mediante `large_files.yml`.
- Ejecucion como bundle autocontenido, sin dependencias de descarga externa.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision general.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No hay soporte multilingue ni modalidades adicionales (audio, video).

## Casos de uso

- Investigacion en segmentacion retiniana: el modelo se carga como bundle MONAI y se aplica sobre volumenes OCT para obtener mascaras de 10 clases, sirviendo como linea base reproducible frente a la que comparar nuevos metodos.
- Reproduccion de resultados del DA-OCT Challenge: al ser un espejo de los bytes autoritativos, permite verificar la puntuacion de referencia de 0,80380 sobre las 658 imagenes del conjunto de validacion.
- Auditoria de determinismo en pipelines clinicos: la reproducibilidad byte a byte de las mascaras facilita pruebas de regresion en entornos de investigacion donde se exige trazabilidad.
- Preetiquetado asistido para anotacion: las mascaras generadas pueden emplearse como propuesta inicial que un especialista revisa y corrige, reduciendo el tiempo de etiquetado manual de capas retinianas.
- Extraccion de biomarcadores morfometricos: a partir de las 10 clases segmentadas se pueden calcular espesores y areas de capa como variables de entrada en estudios observacionales.
- Validacion de infraestructura MONAI: el bundle sirve como caso de prueba ligero (13 MB) para verificar el flujo de descarga, carga y ejecucion del Model Zoo en un entorno nuevo.
- Docencia y formacion en imagen medica: su tamano reducido y su licencia de investigacion lo hacen adecuado para practicas de segmentacion con nnU-Net en entornos academicos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Puntuacion de referencia | 0,80380 | Entrada del equipo en el DA-OCT Challenge (pipeline base, sin entrada separada en el leaderboard de plataforma) |
| Reproduccion Y4 | 0,80380 | Reevaluacion fiel del pipeline sin modificar en el laboratorio |
| Reproduccion por ruta de bundle | Coincidencia byte a byte (658/658) | Misma ruta de bytes por construccion |
| Determinismo | Mascaras identicas byte a byte | Servicio determinista |

No se han publicado resultados de benchmarks adicionales (Dice por clase, IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint principal ocupa 6 MB en disco y el bundle completo 13 MB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU con soporte CUDA es suficiente en principio, aunque no se especifica un minimo.
- Cabe en GPU de consumo: si, con alta probabilidad, dado el tamano de los pesos, aunque no hay confirmacion explicita en la informacion disponible.
- Opciones de despliegue: MONAI Bundle / MONAI Model Zoo como via principal; al ser un checkpoint PyTorch (`model.pt`), puede cargarse directamente con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: la licencia BSD 2-Clause se acompana de la restriccion explicita "Research use only", lo que impide el uso comercial sin autorizacion adicional.
- Sin datos de sesgo: no se documenta la composicion demografica ni la distribucion de dispositivos del conjunto de entrenamiento, por lo que se desconoce su generalizacion fuera del dominio del challenge.
- Riesgo de sobreajuste al dominio: el modelo se entrena y evalua en el marco del DA-OCT Challenge y con un ancla Maestro2, de modo que su comportamiento en otros dispositivos o poblaciones no esta caracterizado.
- Ausencia de metricas por clase: solo se publica una puntuacion agregada de 0,80380, sin desglose de Dice o IoU por cada una de las 10 clases, lo que dificulta evaluar el rendimiento en capas concretas.
- Repositorio espejo: las copias autoritativas residen en el bundle MONAI, por lo que este repositorio puede quedar desactualizado respecto a aquel.
- Sin informacion de parametros ni arquitectura detallada: no se publican el numero de parametros, la configuracion de la red ni los hiperparametros de entrenamiento.
- No es un modelo de lenguaje: no debe utilizarse para tareas de generacion de texto, razonamiento o agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_pooyak-weights
- Bundle MONAI Model Zoo `daoct_retinal_seg_pooyak`: no disponible (referenciado en la model card sin URL explicita)
- DA-OCT Challenge: no disponible (referenciado en la model card sin URL explicita)
- Paper, blog o demo: no disponibles

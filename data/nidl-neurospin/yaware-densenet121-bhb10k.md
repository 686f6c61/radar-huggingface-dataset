# nidl-neurospin/yaware-densenet121-bhb10k

## Resumen

y-Aware DenseNet-121 es un modelo fundacional auto-supervisado para neuroimagen estructural, desarrollado por el equipo de NeuroSpin (CEA) y distribuido en Hugging Face por la organizacion nidl-neurospin. No es un modelo de lenguaje: es un extractor de caracteristicas 3D entrenado con aprendizaje contrastivo sobre mapas de materia gris derivados de resonancia magnetica. Su proposito es producir representaciones de 1024 dimensiones de alta calidad para volumenes cerebrales, que luego se usan como entrada congelada en tareas posteriores como regresion de edad, clasificacion de patologias o analisis morfometrico.

La innovacion clave es la extension "y-Aware" de SimCLR: en lugar de tratar cada imagen como una clase discreta, utiliza una meta-variable continua (la edad del participante) como proxy, de modo que dos cerebros de edades similares se atraen en el espacio latente. El modelo se preentreno sobre BHB-10K, aproximadamente 10.000 resonancias de cohortes publicas de sujetos sanos.

Con 11,2 millones de parametros en el encoder, un checkpoint de apenas 0,1 GB y una interfaz integrada en la libreria nidl, es un componente ligero y reutilizable para pipelines de investigacion en neuroimagen. Su relevancia actual radica en que demuestra que el aprendizaje auto-supervisado con metadatos continuos produce features transferibles sin necesidad de grandes presupuestos de anotacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 3D (encoder convolucional denso) |
| Parametros totales | 11.912.640 (encoder 11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada volumetrica 1 x 121 x 145 x 121) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | other (sin fichero de licencia; contacto con autores para uso mas alla de investigacion) |
| Formato de pesos | safetensors |
| Dimension de features | 1024 |
| Preprocesado | ZNormalization por volumen |
| Espacio de entrada | MNI 1,5 mm, mapas VBM de CAT12 |

## Arquitectura y entrenamiento

El encoder es una DenseNet-121 tridimensional con conexiones densas entre bloques convolucionales, adaptada para procesar volumenes de forma (1, 121, 145, 121). Sobre el encoder se anade una cabeza de proyeccion, ambas incluidas en el checkpoint. El modelo se entrena con una variante contrastiva de SimCLR denominada y-Aware: la funcion de perdida incorpora la edad como variable continua, de forma que el parecido en el espacio de representacion decrece suavemente con la distancia de edad entre sujetos en lugar de ser binario.

El preentrenamiento se realizo sobre BHB-10K, un conjunto de aproximadamente 10.000 resonancias cerebrales de sujetos sanos procedentes de cohortes publicas, con la edad como proxy. La entrada son mapas de materia gris obtenidos mediante morfometria basada en voxeles (VBM) con CAT12 en espacio MNI a 1,5 mm. El unico preprocesado aplicado es una normalizacion Z por volumen. No se documentan fases de RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades

- Extraccion de caracteristicas de volumenes de RM cerebral: produce vectores de 1024 dimensiones por sujeto.
- Aprendizaje de representaciones sensibles a la edad y a la morfologia cortical y subcortical.
- Transferencia a tareas posteriores mediante ajuste fino con el metodo `fit` del estimador.
- Uso como backbone congelado en regresion ridge, SVM o clasificadores lineales.
- Integracion nativa con la libreria nidl (estimadores, transforms y carga desde el Hub).
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.
- No dispone de modo thinking ni de procesamiento de audio o video.

## Casos de uso

- Regresion de edad cerebral: extraer features congeladas y ajustar una ridge regression; el propio autor reporta un MAE de 3,08 anos sobre OpenBHB, lo que lo hace util como linea base en estudios de envejecimiento.
- Clasificacion de trastornos neurologicos: usar las features como entrada a un clasificador supervisado para discriminar sujetos sanos de pacientes con esquizofrenia, bipolaridad o Alzheimer en cohortes etiquetadas.
- Control de calidad de pipelines de VBM: detectar volumenes atipicos comparando distancias en el espacio latente frente a la distribucion de referencia de BHB-10K.
- Preentrenamiento de modelos mas pequenos: inicializar un encoder 3D con estos pesos y ajustarlo con pocos datos etiquetados en lugar de entrenar desde cero.
- Analisis de similitud entre cohortes: agrupar sujetos por similitud de representacion para estudios de subtipos o clustering no supervisado.
- Armonizacion de datos multi-centro: usar las representaciones como espacio comun para comparar escaneres adquiridos con protocolos distintos, reduciendo el efecto del sitio.
- Investigacion en neuroimagen computacional: reproducir los experimentos del paper original de MICCAI 2021 sobre OpenBHB con pesos ya renombrados para nidl.

## Benchmarks y rendimiento

| Tarea | Metrica | Valor | Conjunto |
|---|---|---|---|
| Regresion de edad (ridge sobre features congeladas) | MAE | 3,08 anos | OpenBHB test (757 sujetos) |
| Regresion de edad (ridge sobre features congeladas) | R² | 0,89 | OpenBHB test (757 sujetos) |

El propio autor advierte que esta cifra es optimista: BHB-10K incluye participantes de OpenBHB y la edad fue la variable proxy del preentrenamiento. No se publican resultados adicionales de clasificacion ni comparativas con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para un volumen individual; alrededor de 4-6 GB con lotes de 4 a 8 volumenes.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4070, RTX 4090); A100 o H100 solo necesarias para ajuste fino a gran escala.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: la libreria nidl sobre PyTorch es la via oficial; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por volumen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| y-Aware DenseNet-121 (este) | 11,2 M (encoder) | VBM 1 x 121 x 145 x 121 | BHB-10K, contrastivo con edad | other (contacto) | Hugging Face, nidl |
| SimCLR 3D DenseNet-121 (base del paper) | ~11 M | VBM 3D | BHB-10K, contrastivo binario | no disponible | GitHub del autor |
| Modelos fundacionales de RM tipo BrainSegFounder / SwinUNETR SSL | decenas de millones | RM 3D | diversas cohortes | varian | Hugging Face, MONAI |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta mapas de materia gris VBM preprocesados con CAT12 en MNI 1,5 mm con forma exacta (1, 121, 145, 121); no procesa imagenes T1 crudas ni otras modalidades sin preprocesado propio.
- El MAE reportado es optimista por fuga de datos: BHB-10K contiene los sujetos de OpenBHB y la edad fue el proxy de preentrenamiento.
- No hay fichero de licencia; el autor indica explicitamente que cualquier uso mas alla de investigacion requiere contactar con los autores, lo que bloquea su uso comercial sin permiso.
- Riesgo de sesgo demografico: las cohortes publicas de BHB-10K no estan balanceadas por sexo, etnia ni rango de edad, lo que puede degradar el rendimiento en poblaciones subrepresentadas.
- No es un modelo generativo ni de texto; no debe emplearse para tareas de NLP ni de razonamiento simbolico.
- La cabeza de proyeccion esta incluida en el checkpoint, pero para tareas supervisadas conviene usar solo el encoder.
- No se han publicado evaluaciones de robustez frente a artefactos de adquisicion, movimiento o diferencias de escaner.

## Enlaces

- Hugging Face: https://huggingface.co/nidl-neurospin/yaware-densenet121-bhb10k
- Paper (arXiv): https://arxiv.org/abs/2106.08808
- Codigo y pesos originales: https://github.com/Duplums/yAwareContrastiveLearning
- Documentacion de nidl: https://neurospin-deepinsight.github.io/nidl
- Ejemplo OpenBHB en nidl: https://neurospin-deepinsight.github.io/nidl/auto_examples/plot_pretrained_openbhb.html
- Repositorio nidl: https://github.com/neurospin-deepinsight/nidl

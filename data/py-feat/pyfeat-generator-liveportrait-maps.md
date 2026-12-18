# py-feat/pyfeat-generator-liveportrait-maps

## Resumen

`py-feat/pyfeat-generator-liveportrait-maps` no es un modelo de aprendizaje profundo al uso, sino un paquete de mapas lineales que traducen unidades de accion facial (AUs) y blendshapes de ARKit a desplazamientos sobre los 21 keypoints implicitos que utiliza LivePortrait para controlar la expresion facial. Lo desarrolla el proyecto py-feat (cosanlab) y se integra en `pyfeat-generator` y en la pestana Generate de `pyfeat-live` para editar rostros a partir de deslizadores de AUs o blendshapes.

El repositorio contiene cuatro ficheros `.npz` con matrices `W` de forma `(filas, 21, 3)`: dos mapas por defecto (uno de AUs y otro de blendshapes, ambos restringidos por region facial) y dos alternativas (una simetrica con division izquierda/derecha y otra de AUs con el componente de pose y mirada eliminado). Al ser transformaciones lineales independientes del backend de computo, los mismos ficheros sirven para Core ML, MPS y CUDA.

Su relevancia es practica: permite controlar la generacion de expresiones de LivePortrait mediante senales interpretables y estandarizadas (AUs de FACS y blendshapes de ARKit) en lugar de vectores latentes opacos, lo que facilita interfaces de usuario, pipelines de animacion y estudios conductuales. El repo ocupa 0.0 GB y no incluye los pesos de LivePortrait, que deben obtenerse del repositorio upstream con su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales (regresion ridge calibrada) sobre keypoints implicitos de LivePortrait; no es una red neuronal |
| Parametros totales | No aplica: matrices `W` de forma `(filas, 21, 3)` almacenadas en `.npz` |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (ficheros `.npz` con arrays de punto flotante) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) con claves `au_names` y `W` |

## Arquitectura y entrenamiento

Cada fichero contiene una matriz lineal `W` de forma `(filas, 21, 3)` que define el desplazamiento anadido a los 21 keypoints implicitos de LivePortrait por unidad de control de cada fila. Las filas corresponden a 20 AUs de py-feat (escala de deslizador de py-feat; la sesion divide los valores del mapa de AUs por 3) o a 52 blendshapes de ARKit (42 con fila no nula, valores 0-1). Los cuatro ficheros disponibles son `au_ridge_cal_region.npz` (mapa de AUs por defecto, con cada AU restringida a los keypoints de su region facial), `bs_sym_region.npz` (mapa de blendshapes por defecto, simetrico y restringido por region), `bs_sym_split.npz` (simetrico con division izquierda/derecha por lado del keypoint, sin restriccion por region) y `au_ridge_cal_proj.npz` (AUs con el componente que mueve pose de cabeza y mirada eliminado).

El ajuste se realizo sobre fotogramas de video de CelebV-HQ (aproximadamente 150.000 para AUs y 77.000 para blendshapes). El extractor de movimiento de LivePortrait proporciona el vector de expresion y el Detectorv2 de py-feat proporciona AUs y blendshapes. Se entrena una regresion ridge dentro de cada clip usando la pose de cabeza como covariable para obtener el mapa inicial, que despues se calibra en bucle cerrado renderizando ediciones y volviendo a detectarlas.

## Capacidades

- Traduccion lineal de 20 AUs de py-feat a desplazamientos de keypoints de LivePortrait.
- Traduccion lineal de 52 blendshapes de ARKit (42 con fila no nula) a desplazamientos de keypoints.
- Restriccion por region facial (ceja, ojo, mejilla, nariz, boca) en los mapas por defecto para reducir cambios en la forma de la cabeza.
- Independencia del backend de computo: los mismos ficheros sirven para Core ML, MPS y CUDA.
- Integracion directa con `LivePortraitSession` de `pyfeat-generator` y con la pestana Generate de `pyfeat-live`.
- Seleccion de mapa alternativo mediante la variable de entorno `LIVEPORTRAIT_AU_MAP`.
- No es un modelo generativo de texto ni de imagen: no hay generacion de lenguaje, codigo, matematicas, vision general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Edicion interactiva de expresiones faciales en interfaces: los deslizadores de AUs o blendshapes del usuario se traducen directamente a offsets sobre los keypoints de LivePortrait, permitiendo animar un rostro en tiempo real sin exponer vectores latentes.
- Animacion de avatares en aplicaciones de videollamada o videojuegos: los mapas por defecto restringen cada unidad a su region facial, lo que reduce la deformacion de la forma de la cabeza y preserva mejor la identidad del hablante.
- Investigacion conductual con py-feat: al usar la misma escala de AUs que el detector, se pueden generar estimulos faciales controlados en estudios de percepcion y re-detectar la expresion resultante para validar el estimulo.
- Pipelines de doblaje o reenactment facial: los offsets lineales se aplican sobre el renderizador de LivePortrait para transferir expresiones de un actor a un rostro objetivo, manteniendo la independencia del backend (Core ML en Apple Silicon, CUDA en GPU NVIDIA).
- Generacion de datasets sinteticos de expresiones: combinando filas de la matriz `W` se pueden producir variaciones controladas de AUs o blendshapes para aumentar datos de entrenamiento de clasificadores faciales.
- Control por blendshapes en motores de captura facial: el mapa `bs_sym_region.npz` acepta valores 0-1 compatibles con salidas de ARKit, lo que permite conectar una fuente de captura facial a LivePortrait con una transformacion lineal.
- Prototipado de interfaces de accesibilidad: la API basada en sliders de AUs permite construir controles faciales para personas con movilidad reducida sin necesidad de un modelo de captura completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas de fidelidad de la edicion en clips reservados, que se recogen como datos de rendimiento cualitativo:

| Metrica | Valor reportado |
|---|---|
| Cambio de AU solicitado de +0.5, detectado | Aproximadamente un tercio del tamano solicitado de media |
| Edicion de blendshape a deslizador completo, detectada | Aproximadamente 22 % del nivel objetivo (`bs_sym_region.npz`, clips reservados) |
| Desplazamiento de mirada al solicitar AU05 y AU07 juntas | Aproximadamente 10 grados |
| Cambio en contorno facial con `bs_sym_region.npz` frente a `bs_sym_split.npz` | Aproximadamente un tercio |

## Requisitos de hardware

- VRAM: no aplica a los mapas en si (ficheros `.npz` de tamano reducido); el consumo depende del renderizador LivePortrait y del backend elegido.
- GPU recomendadas: cualquiera compatible con el backend de LivePortrait (CUDA en GPU NVIDIA, MPS en Apple Silicon, Core ML en dispositivos Apple).
- GPU de consumo: los mapas no imponen requisitos; la viabilidad en GPU de consumo depende exclusivamente de LivePortrait.
- Opciones de despliegue: `pyfeat-generator` (`LivePortraitSession`), `pyfeat-live`, y carga directa de los `.npz` con NumPy para integrarlos en otros pipelines.
- Latencia y throughput: no disponibles; dependen del renderizador LivePortrait, no de los mapas lineales.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada alternativas equivalentes de mapas lineales de AUs o blendshapes a keypoints de LivePortrait. Como referencia de categoria, el propio LivePortrait (KwaiVGI) es el renderizador subyacente, pero no es un sustituto de estos mapas sino su consumidor.

## Limitaciones y advertencias

- Las ediciones son en bucle abierto y solo se entregan parcialmente: una solicitud de +0.5 en una AU se detecta aproximadamente a un tercio de su tamano de media, y menos aun en solicitudes mayores.
- Las AUs AU06, AU09, AU11, AU14, AU17 y AU24 responden debilmente o no responden.
- AU05 (elevacion de parpado) y AU07 (tension de parpado) mueven los mismos keypoints oculares en direcciones opuestas; solicitadas juntas desplazan la mirada unos 10 grados.
- Diez blendshapes no tienen fila utilizable porque el detector nunca los reporta en los datos de ajuste: cheekPuff, cheekSquint (izquierda/derecha), noseSneer (izquierda/derecha), jawForward, jawLeft, jawRight, mouthClose y tongueOut.
- Los blendshapes de boca son casi bilaterales porque los keypoints de boca de LivePortrait estan sobre la linea media.
- Las ediciones de blendshape a deslizador completo se detectan aproximadamente al 22 % del nivel objetivo; eyeWide, eyeLookUp, mouthFunnel, mouthShrugUpper y mouthLeft/Right apenas responden, y los pares izquierda/derecha son desiguales (por ejemplo, mouthSmileLeft responde mucho mas que mouthSmileRight).
- Las ediciones grandes cambian la forma de la cara y reducen la similitud de identidad.
- Los pesos de LivePortrait no estan incluidos en el repositorio; deben obtenerse del repositorio upstream y estan sujetos a su propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- Licencia MIT para los mapas, sin restricciones conocidas para uso comercial de los propios ficheros; la licencia del renderizador LivePortrait es independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/py-feat/pyfeat-generator-liveportrait-maps
- LivePortrait (upstream): https://github.com/KwaiVGI/LivePortrait
- pyfeat-generator: https://github.com/cosanlab/pyfeat-generator
- pyfeat-live: https://github.com/cosanlab/pyfeat-live

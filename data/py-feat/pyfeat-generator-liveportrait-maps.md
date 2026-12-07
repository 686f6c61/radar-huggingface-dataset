# py-feat/pyfeat-generator-liveportrait-maps

## Resumen

`py-feat/pyfeat-generator-liveportrait-maps` no es un modelo de lenguaje ni una red neuronal generativa completa, sino un conjunto de tres ficheros de coeficientes lineales (mapas de expresión) que traducen unidades de acción facial (AUs) y blendshapes de ARKit a desplazamientos de los 21 keypoints implícitos que utiliza LivePortrait para animar rostros. Lo desarrolla el proyecto py-feat (cosanlab) y se integra en `pyfeat_generator.liveportrait.LivePortraitSession` y en la pestaña Generate de `pyfeat-live`, de modo que un usuario puede editar una cara moviendo sliders de AU o de blendshape en lugar de manipular directamente el espacio latente del renderizador.

La relevancia es práctica: LivePortrait es un motor de reenactment facial por keypoints, pero su espacio de expresión no es interpretable. Estos mapas aportan una capa de interpretabilidad alineada con el sistema de codificación facial de py-feat (20 AUs), lo que permite controlar el render con vocabulario estándar en investigación de emoción y comportamiento no verbal.

El repositorio tiene un tamaño de 0.0 GB (contiene únicamente ficheros `.npz` de coeficientes), no declara pipeline, no registra descargas ni likes y no incluye los pesos de LivePortrait. La licencia es MIT para los mapas; los pesos del renderizador subyacente se rigen por la licencia del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales (ridge regression calibrada) sobre los 21 keypoints implícitos de LivePortrait |
| Parametros totales | no disponible (no es una red neuronal; tensor `W` de forma `(filas, 21, 3)` por fichero) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica (coeficientes en punto flotante dentro de `.npz`) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT (los pesos de LivePortrait no se incluyen y tienen licencia propia) |
| Formato de pesos | `.npz` (NumPy), con arrays `au_names` y `W` |

## Arquitectura y entrenamiento

Cada fichero contiene una matriz `W` de forma `(filas, 21, 3)`: para cada unidad de control (AU o blendshape) define el desplazamiento tridimensional que se suma a cada uno de los 21 keypoints implícitos de LivePortrait por unidad de valor del control. Se ofrecen tres variantes: `au_ridge_cal_proj.npz` (20 AUs de py-feat, mapa ridge calibrado con la componente de pose de cabeza y mirada eliminada), `au_ridge_cal_region.npz` (20 AUs, cada una restringida a los keypoints de su región facial: ceja, ojo, mejilla, nariz, boca, con menor alteración de la forma de la cabeza) y `bs_sym_split.npz` (52 blendshapes de ARKit, 42 no nulos, ajuste simétrico especular con separación izquierda/derecha por lado del keypoint).

El ajuste se realizó sobre fotogramas de vídeo de CelebV-HQ (aproximadamente 150.000 para AUs y 77.000 para blendshapes). El extractor de movimiento de LivePortrait proporciona el vector de expresión y el Detectorv2 de py-feat proporciona AUs y blendshapes; una regresión ridge intra-clip con la pose de cabeza como covariable genera el mapa inicial, que después se calibra en bucle cerrado renderizando ediciones y volviendo a detectarlas. Los mapas son independientes del backend de cómputo: los mismos ficheros sirven para Core ML, MPS y CUDA. Los valores de AU se expresan en la escala de slider de py-feat (la sesión divide por 3 los valores de AU del mapa) y los de blendshape en rango 0–1.

## Capacidades

- Traducción de 20 unidades de acción facial (AUs) de py-feat a desplazamientos de keypoints de LivePortrait.
- Traducción de hasta 42 blendshapes de ARKit no nulos (de 52 declarados) al mismo espacio de keypoints.
- Control interpretable de la edición facial mediante sliders de AU o de blendshape en la interfaz de pyfeat-live.
- Tres modos de mapa: proyección global con pose y mirada eliminadas, versión restringida por región facial y versión de blendshapes con separación izquierda/derecha.
- Independencia del backend de cómputo (Core ML, MPS, CUDA) sin reentrenamiento.
- Integración directa vía variables de entorno `LIVEPORTRAIT_AU_MAP` y `LIVEPORTRAIT_BS_MAP`.
- No soporta generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Edición facial interactiva en investigación: un investigador ajusta AUs con sliders y observa el resultado renderizado en tiempo real, usando `au_ridge_cal_region.npz` para limitar el cambio a la región facial deseada y preservar la forma de la cabeza.
- Estímulos controlados para estudios de percepción de emociones: se generan caras con activaciones graduadas de AU06 o AU12 para experimentos psicofísicos, sabiendo que la entrega real es aproximadamente un tercio de la solicitada.
- Animación de avatares con vocabulario ARKit: integración en pipelines de captura facial que ya emiten blendshapes, usando `bs_sym_split.npz` para mapearlos a un renderizador LivePortrait.
- Docencia y demostraciones de codificación facial: la pestaña Generate de pyfeat-live permite mostrar la relación entre AUs y movimiento facial sin escribir código.
- Prototipado de interfaces de accesibilidad: control de un avatar mediante señales de expresión detectadas y mapeadas a AUs, con la advertencia de que las ediciones son en bucle abierto.
- Comparación de sistemas de codificación: contrastar la respuesta de LivePortrait a AUs frente a blendshapes usando los tres mapas sobre el mismo clip de entrada.
- Previsualización de datos anotados: renderizar una secuencia de AUs detectadas por py-feat sobre un rostro para validar anotaciones antes de un análisis estadístico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una métrica de fidelidad en bucle abierto: sobre clips reservados, un cambio de AU solicitado de +0,5 se detecta de media en torno a un tercio de su magnitud, y menos aún para solicitudes mayores. El mapa de blendshapes no dispone todavía de puntuación en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: los mapas en sí ocupan del orden de kilobytes (repositorio de 0.0 GB); el consumo real lo determina el modelo LivePortrait sobre el que se aplican.
- GPU recomendadas: no disponible para los mapas; para LivePortrait, cualquier GPU compatible con CUDA, MPS (Apple Silicon) o Core ML según el backend elegido.
- Cabe en GPU de consumo: sí, los mapas son triviales; la viabilidad depende de LivePortrait, que está diseñado para inferencia ligera.
- Opciones de despliegue: `pyfeat-generator` (sesión `LivePortraitSession`), `pyfeat-live` (pestaña Generate) y el repositorio upstream de LivePortrait.
- Latencia y throughput: no disponibles para los mapas; dependen íntegramente del renderizador.

## Comparativa con modelos similares

| Modelo | Tipo | Control interpretable | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyfeat-generator-liveportrait-maps | Mapas lineales AU/blendshape a keypoints | Sí (20 AUs, 42 blendshapes) | Core ML, MPS, CUDA | MIT (mapas) | Hugging Face |
| LivePortrait (upstream) | Red de reenactment por keypoints implícitos | No (espacio latente) | PyTorch, Core ML | Licencia propia del repositorio upstream | GitHub KwaiVGI |
| py-feat Detectorv2 | Detección de AUs y blendshapes | No aplica (es detector) | PyTorch | No disponible en la información | Repositorio cosanlab |

No se dispone de información sobre otros conjuntos de mapas de control interpretable para LivePortrait con los que comparar directamente.

## Limitaciones y advertencias

- Las ediciones son en bucle abierto y solo se entregan parcialmente: una solicitud de +0,5 en una AU se detecta de media en torno a un tercio de esa magnitud, y menos para solicitudes mayores.
- Las AUs AU06, AU09, AU11, AU14, AU17 y AU24 responden débilmente o nada.
- Diez blendshapes carecen de fila utilizable porque el detector nunca los reporta en los datos de ajuste: cheekPuff, cheekSquint (izquierda/derecha), noseSneer (izquierda/derecha), jawForward, jawLeft, jawRight, mouthClose y tongueOut.
- Los blendshapes de boca son prácticamente bilaterales, ya que los keypoints de boca de LivePortrait se sitúan en la línea media.
- `au_ridge_cal_region.npz` y `bs_sym_split.npz` se validaron sobre caras renderizadas, pero el mapa de blendshapes no tiene aún puntuación en bucle cerrado.
- Las ediciones grandes alteran la forma de la cara y reducen la similitud de identidad.
- No se incluyen los pesos de LivePortrait; su uso comercial queda sujeto a la licencia del repositorio upstream, distinta de la MIT de los mapas.
- No apto para generación de texto, razonamiento, código ni tareas multimodales generales.

## Enlaces

- Hugging Face: https://huggingface.co/py-feat/pyfeat-generator-liveportrait-maps
- Repositorio pyfeat-generator: https://github.com/cosanlab/pyfeat-generator
- Repositorio pyfeat-live: https://github.com/cosanlab/pyfeat-live
- LivePortrait upstream: https://github.com/KwaiVGI/LivePortrait

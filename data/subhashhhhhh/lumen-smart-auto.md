# subhashhhhhh/lumen-smart-auto

## Resumen

Lumen Smart Auto es un modelo de mejora de imagen basado en HDRNet (Deep Bilateral Learning for Real-Time Image Enhancement, SIGGRAPH 2017), concretamente la variante `HDRNetCurves` entrenada para imitar el retoque de un experto humano identificado como "expert C". Lo publica el desarrollador subhashhhhhh como parte de la aplicación Lumen, un editor de fotos para movil, y su funcion es alimentar el boton "Auto" del editor: la app descarga este fichero la primera vez que el usuario pulsa Auto, tras pedirle permiso.

No es un modelo de lenguaje ni un transformer: es una red neuronal convolucional pequena (unos 482.000 parametros) que opera sobre la imagen a 256 × 256 y produce una rejilla de 16 × 16 × 8 formulas de color (matrices afines de 3 × 4), que despues se aplican a resolucion completa en la GPU del telefono mediante el operador de filtrado bilateral guiado. Los pesos son el checkpoint preentrenado de Google de 2017 del repositorio `google/hdrnet`, sin modificar, reempaquetados en un fichero plano binario para que la app pueda leerlos sin depender de TensorFlow.

Su relevancia es practica: demuestra un patron de despliegue de retoque fotografico de calidad profesional en el dispositivo, sin enviar imagenes a la nube y con una huella de memoria minima. La licencia Apache 2.0 permite uso comercial, aunque el modelo hereda las limitaciones de un entrenamiento de 2017 sobre un unico estilo de retoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDRNet, variante `HDRNetCurves` (CNN con filtrado bilateral guiado) |
| Parametros totales | aproximadamente 482.000 numeros (pesos float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 256 × 256) |
| Tipos de cuantizacion | no disponible (pesos float32 en fichero plano; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | fichero plano binario `smart-auto-hdrnet.bin` (cabecera `"LHN1"`, contador int32 de tensores, luego cada tensor con conteo int32 y valores float32 little endian; layouts TF: conv HWIO, fully connected [in, out]) |

## Arquitectura y entrenamiento

HDRNet es una red de mejora de imagen en tiempo real presentada por Gharbi, Chen, Barron, Hasinoff y Durand en SIGGRAPH 2017. La variante `HDRNetCurves` procesa la imagen de entrada a baja resolucion (256 × 256) mediante una CNN ligera que predice una rejilla de coeficientes de 16 × 16 × 8 celdas, cada una con una matriz afin de 3 × 4 (12 valores) que define una transformacion de color local. Ademas, la red aprende un mapa de guia de un canal que, en la GPU, asigna a cada pixel de la imagen a resolucion completa el nivel de luminosidad correspondiente y aplica la formula interpolada entre celdas vecinas. El resultado es independiente de la resolucion, de modo que la previsualizacion y la foto guardada coinciden.

Los pesos son el checkpoint preentrenado de Google de 2017 del repositorio `google/hdrnet`, sin reentrenamiento por parte del autor de esta ficha. Segun la model card, el modelo fue entrenado para retocar "como el experto C", es decir, sobre un conjunto de pares imagen original / imagen retocada por un unico estilista, con el objetivo de aprender una funcion de mejora fotografica. No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino adicionales.

La innovacion tecnica clave es la separacion entre el calculo de coeficientes (barato, a baja resolucion, en CPU) y la aplicacion de la rejilla (en GPU, a resolucion completa), lo que permite retoque en tiempo real en dispositivos moviles. El autor reempaqueto los pesos en un fichero plano para eliminar la dependencia de TensorFlow en el telefono y verifico la exportacion contra los operadores de TensorFlow con una tolerancia de 3 × 10⁻⁷ en las rejillas de coeficientes.

## Capacidades

- Mejora automatica de fotografia: aplica un retoque de color y tono global aprendido de un experto, con un control de intensidad de 0 a 100 % que mezcla el resultado con la imagen original.
- Prediccion de coeficientes de color locales: genera una rejilla de 16 × 16 × 8 matrices afines de 3 × 4, una por region de la imagen y nivel de luminosidad.
- Filtrado bilateral guiado en GPU: aplica la rejilla a la imagen a resolucion completa mediante un mapa de guia aprendido, de forma independiente de la resolucion.
- Inferencia en el dispositivo: funciona en CPU del telefono en Kotlin puro para la parte de coeficientes y en GPU para la aplicacion, sin conexion a red ni envio de datos.
- Composicion con controles manuales: el resultado se puede mezclar con la imagen original y los deslizadores propios de la app siguen operando por encima.
- Verificacion de portabilidad: incluye un fichero `check-hdrnet.json` con la rejilla de coeficientes de una imagen sintetica de prueba para validar implementaciones alternativas.
- No soporta generacion de texto, codigo, matematicas, vision semantica, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Boton "Auto" en editores de fotos moviles: el modelo calcula la rejilla de coeficientes en CPU y la app la aplica en GPU, ofreciendo un retoque instantaneo de un toque sin subir la foto a ningun servidor. Es adecuado porque su huella de 482.000 parametros cabe en cualquier telefono y la inferencia es de baja latencia.
- Procesado por lotes de fotos en aplicaciones de galeria: al ser independiente de la resolucion, se puede aplicar la misma rejilla a miniaturas y a originales con resultados coherentes, lo que simplifica pipelines de generacion de previews.
- Retoque offline en dispositivos sin conectividad: al no requerir red, encaja en apps de camara o edicion para entornos sin cobertura, viajes o escenarios de privacidad estricta.
- Preprocesado de imagenes para vision por computador: como paso de normalizacion de color y contraste antes de alimentar modelos de deteccion o segmentacion, aunque no hay evidencia publicada de mejora en tareas posteriores.
- Prototipado de investigacion en mejora de imagen: el fichero plano y el script `export_hdrnet.py` permiten reimplementar HDRNet en otros lenguajes o frameworks sin TensorFlow y comparar contra la rejilla de referencia.
- Educacion y demostracion de tecnicas de bajo coste: sirve como ejemplo didactico de separacion entre prediccion de coeficientes a baja resolucion y aplicacion bilateral a resolucion completa en GPU.
- Personalizacion de estilos de revelado: el patron de mezcla 0-100 % y la composicion con controles manuales permiten integrarlo en flujos de edicion no destructiva junto a ajustes del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta que la exportacion de pesos se verifico contra los operadores de TensorFlow con una coincidencia de las rejillas de coeficientes dentro de 3 × 10⁻⁷, lo que es una comprobacion de correccion numerica, no una metrica de calidad de imagen (PSNR, SSIM, LPIPS) ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos ocupan aproximadamente 482.000 × 4 bytes ≈ 1,9 MB en float32, mas las activaciones intermedias de la red a 256 × 256, que son pequenas.
- GPU recomendadas: no se especifican. El diseno apunta a GPU integradas de telefonos moviles; en escritorio, cualquier GPU con soporte de shaders de computo (OpenGL ES, Vulkan, Metal) es suficiente.
- Cabe en GPU de consumo: si, con enorme margen; tambien en CPU de movil para la fase de coeficientes.
- Opciones de despliegue: la app Lumen lo ejecuta con CPU en Kotlin para la prediccion de coeficientes y GPU para la aplicacion bilateral. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El paper original de HDRNet reporta procesamiento en tiempo real en moviles, pero no se ofrecen cifras concretas para este empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumen Smart Auto (HDRNetCurves, expert C) | ~482.000 | Imagen 256 × 256, salida de rejilla 16 × 16 × 8 | Apache 2.0 | Hugging Face (subhashhhhhh/lumen-smart-auto) |
| HDRNet original de Google | no disponible en la informacion | Imagen 256 × 256 | Apache 2.0 | Repositorio google/hdrnet (checkpoint de 2017) |
| Alternativas de mejora de imagen aprendidas (por ejemplo, modelos tipo U-Net de retoque) | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el checkpoint original de Google, del que este modelo es una copia reempaquetada sin cambios en los pesos. No se dispone de datos de benchmarks para comparar calidad de retoque con otras alternativas.

## Limitaciones y advertencias

- Es un modelo de vision especializado en mejora de imagen; no procesa texto, codigo ni lenguaje natural.
- Los pesos son un checkpoint de 2017 entrenado para imitar a un unico experto ("expert C"); el estilo de retoque esta sesgado hacia las preferencias de ese estilista y puede no encajar con otros gustos o generos fotograficos.
- No se documentan sesgos demograficos, etnicos o de contenido; al operar solo sobre color y tono, el riesgo principal es un revelado poco natural en escenas con iluminacion extrema o dominantes de color fuertes.
- Riesgo de artefactos o sobreprocesado al aplicar la rejilla a resolucion completa en imagenes con mucho detalle o ruido; la mezcla 0-100 % es el mecanismo previsto para mitigarlo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo y la app debe respetar la atribucion del paper original (BibTeX incluido en la model card).
- El fichero de pesos usa un formato plano propietario con cabecera `"LHN1"`; cualquier integracion fuera de la app Lumen requiere implementar el parser y respetar los layouts de TensorFlow (conv HWIO, fully connected [in, out]).
- No se dispone de informacion sobre el dataset de entrenamiento, la composicion demografica de las imagenes ni evaluaciones de robustez.
- La model card no documenta soporte para imagenes de entrada de otras resoluciones ni comportamiento fuera de la ventana de 256 × 256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subhashhhhhh/lumen-smart-auto
- Repositorio de la app Lumen: https://github.com/subhashhhhhh/Lumen
- Checkpoint original de Google: https://github.com/google/hdrnet
- Paper de referencia (Gharbi et al., 2017): Deep Bilateral Learning for Real-Time Image Enhancement, ACM Transactions on Graphics (TOG), vol. 36, no. 4.

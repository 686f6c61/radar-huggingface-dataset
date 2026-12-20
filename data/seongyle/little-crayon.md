# seongyle/little-crayon

## Resumen

Little Crayon (꼬마손) es un sistema de estilización de imagen a imagen desarrollado por el usuario seongyle que transforma fotografías en dibujos con apariencia de haber sido hechos por un niño con ceras. El componente central, denominado KCF2, son dos redes neuronales de flow matching condicional que generan coordenadas de boceto y ajustes de pincel a partir de características extraídas de la foto y un parámetro de "silliness" (하찮음) que controla la exageración de proporciones y la simplificación de contornos.

El modelo está diseñado para ejecutarse íntegramente en el navegador mediante WebGPU, con respaldo en CPU, sin servidor de inferencia ni claves de API. Los pesos se distribuyen en binarios int8 específicos para navegador (sketch.bin de 322 KB, deeplab.bin de 754 KB y saliency.bin de 1,16 MB) que JavaScript convierte a float32 para la inferencia. El pipeline combina KCF2 con MediaPipe DeepLab v3 para reconocimiento de sujetos comunes y U²-NetP para estimación de regiones salientes.

Es relevante por su enfoque de despliegue totalmente local y ligero: un pipeline de estilización con flow matching que cabe en pocos cientos de kilobytes y funciona sin conexión, con soporte para coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes de flow matching condicional (KCF2) más MediaPipe DeepLab v3 y U²-NetP para segmentación |
| Parametros totales | No disponible (pesos: sketch.bin 322.588 B, deeplab.bin 753.596 B, saliency.bin 1.156.064 B, en int8) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | int8 en los binarios distribuidos; inferencia en float32 en JavaScript |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | No disponible para KCF2; los dos modelos de reconocimiento (DeepLab v3 y U²-NetP) están bajo Apache 2.0 |
| Formato de pesos | Binarios propios para navegador (.bin) con inferencia en JavaScript |

## Arquitectura y entrenamiento

KCF2 está formado por dos redes de flow matching condicional que reciben características de la foto y el valor de "silliness" y generan, en 12 pasos, desplazamientos de puntos: 108 puntos para animales de cuerpo entero y 32 puntos para contornos cerrados en el resto de imágenes. El navegador une esos puntos en curvas y superpone trazos de cera texturizados sobre un canvas. El pipeline se complementa con MediaPipe DeepLab v3 para reconocer personas, animales y otros sujetos principales, y con U²-NetP para estimar regiones salientes de sujetos no reconocidos.

Las dos redes de KCF2 se entrenaron cada una con 98.304 pares de bocetos sintéticos que difieren únicamente en el valor de "silliness", durante 10.000 pasos. No se usaron fotos de usuario ni fotos de la demo en el entrenamiento. Los dos modelos de reconocimiento son conversiones de los originales sin entrenamiento adicional. Se realizó una verificación con semilla fija 27001 sobre 72 condiciones de animal y 72 de contorno cerrado con valores de "silliness" 0, 25, 50, 75 y 100, comprobando que la anchura de la cabeza respecto al torso y el desplazamiento cuadrático medio de los puntos aumentaban con el valor del deslizador; esta prueba mide geometría, no precisión de reconocimiento ni preferencia estética.

## Capacidades

- Estilización de imagen a imagen: convierte fotos en dibujos con apariencia de cera infantil.
- Control de exageración mediante el parámetro "silliness" (하찮음): agranda cabezas y acorta patas en animales, engrosa líneas y simplifica contornos en otras imágenes.
- Control de color mediante el parámetro "colorfulness" (색감): ajusta la intensidad del coloreado manteniendo el mismo boceto.
- Detección de sujetos comunes (personas, animales) con MediaPipe DeepLab v3 y de regiones salientes con U²-NetP.
- Generación de expresiones faciales sobre objetos (por ejemplo, añadir una sonrisa a una tarta).
- Comparación interactiva con la imagen original mediante deslizador.
- Exportación del resultado a PNG.
- Ejecución local en navegador con WebGPU y respaldo en CPU; modo offline mediante HTML autocontenido.
- Renderizado por lotes en local mediante Node.js, Playwright y Chromium (script `render.cjs`).
- Integración en aplicaciones web mediante la documentación `SKILL.md` y `sketch.js`.
- Soporte de coreano e inglés en la interfaz y la documentación.

## Casos de uso

- Aplicación web de estilización para usuarios finales: el modelo se ejecuta en el navegador con WebGPU, sin backend, por lo que puede integrarse en una página estática para que cualquier usuario convierta sus fotos en dibujos de cera sin enviar imágenes a un servidor.
- Generación de avatares y material para redes sociales: el control de "silliness" permite producir variantes exageradas de mascotas o retratos con cabezas grandes y rasgos simplificados, útiles para avatares y stickers.
- Herramienta educativa infantil: al funcionar offline en un único HTML, puede distribuirse en aulas o entornos sin conexión para que niños experimenten con la transformación de fotos en dibujos.
- Renderizado por lotes en pipelines de contenido: el script `render.cjs` con Playwright permite procesar carpetas de imágenes en local, adecuado para generar ilustraciones de forma masiva sin depender de APIs externas.
- Personalización de productos impresos: la exportación a PNG con proporción preservada y lado largo de 1.600 píxeles facilita generar ilustraciones para tarjetas, tazas o láminas a partir de fotos de mascotas o familiares.
- Integración en editores o apps de diseño: mediante `sketch.js` y `SKILL.md` puede incrustarse como módulo de estilización dentro de una aplicación web existente, ofreciendo el efecto de cera como filtro interactivo.
- Animación de objetos cotidianos: la capacidad de añadir expresiones faciales (por ejemplo, una sonrisa a una tarta) permite crear imágenes divertidas para campañas o contenido promocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única verificación reportada es geométrica: con semilla fija 27001, sobre 72 condiciones de animal y 72 de contorno cerrado, se comprobó que la anchura de la cabeza respecto al torso y el desplazamiento cuadrático medio de los puntos aumentaban monótonamente con el valor de "silliness" (0, 25, 50, 75, 100). No se midió precisión de reconocimiento en fotos reales ni preferencia estética.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos ocupan alrededor de 2,2 MB en int8 y la inferencia se ejecuta en float32 en el navegador, por lo que el consumo de memoria es reducido.
- GPU recomendadas: cualquier GPU con soporte WebGPU (por ejemplo, integradas modernas o dedicadas recientes); en su defecto, ejecución en CPU.
- Cabe en GPU de consumo: sí, al ser un modelo de pocos cientos de kilobytes por componente y pensado para navegador.
- Opciones de despliegue: navegador con WebGPU o CPU (demo en Hugging Face Spaces), HTML autocontenido offline, y renderizado local con Node.js, Playwright y Chromium mediante `scripts/render.cjs`.
- Latencia y throughput: no disponibles. El modelo indica 12 pasos de flow matching para generar los puntos, pero no se publican tiempos medidos.
- Límites de entrada: 25 MB y 48 megapíxeles; salida con proporción original y lado largo de 1.600 píxeles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, se puede comparar con otros enfoques de estilización:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Little Crayon (KCF2) | Flow matching condicional + segmentación | No disponible (pesos ~2,2 MB int8) | No aplica | KCF2: no disponible; reconocimiento: Apache 2.0 | Hugging Face (Space y repo) |
| Alternativas de image-to-image | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Con varios animales en la imagen, pueden fusionarse en uno o inventarse patas y cuerpos fuera del encuadre; para preservar la composición hay que seleccionar el modo "사진대로" (Follow photo).
- Objetos finos, dedos, caras pequeñas y texto pueden alterarse.
- En fotos en blanco y negro, el modelo añade colores imaginados según el contraste.
- La entrada está limitada a 25 MB y 48 megapíxeles; las zonas transparentes se rellenan con color de papel.
- La licencia de KCF2 no está especificada, por lo que el uso comercial del componente principal no puede confirmarse; los modelos de reconocimiento sí están bajo Apache 2.0.
- Riesgo de alucinación visual: el modelo puede generar partes del cuerpo o expresiones no presentes en la foto original.
- La verificación publicada mide solo geometría; no hay datos de precisión de reconocimiento ni de calidad percibida en fotos reales.
- El modelo está orientado a navegador; el rendimiento depende de la disponibilidad de WebGPU y de la CPU del dispositivo.
- Solo se documentan coreano e inglés como idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seongyle/little-crayon
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/seongyle/little-crayon
- HTML offline: https://huggingface.co/spaces/seongyle/little-crayon/resolve/main/index.html?download=true
- Pesos KCF2 (sketch.bin): https://huggingface.co/seongyle/little-crayon/resolve/main/assets/sketch.bin?download=true
- Notas del modelo KCF2: ./assets/SKETCH.txt (en el repositorio)
- Origen y cambios de DeepLab v3: ./assets/MODEL.txt (en el repositorio)
- Origen y cambios de U²-NetP: ./assets/SALIENCY.txt (en el repositorio)
- Licencia Apache 2.0 de los modelos de reconocimiento: ./assets/Apache-2.0.txt (en el repositorio)
- Guía de integración: ./SKILL.md (en el repositorio)
- Fotos de ejemplo (Pexels): https://www.pexels.com/photo/close-up-of-a-dog-12778035/, https://www.pexels.com/photo/strawberry-on-pink-cake-on-plate-18160775/, https://www.pexels.com/photo/red-barn-house-2893177/

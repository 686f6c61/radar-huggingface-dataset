# seongyle/little-crayon

## Resumen

Little Crayon (꼬마손) es un sistema de estilización de imagen a imagen desarrollado por el usuario de Hugging Face seongyle que convierte fotografías en dibujos con apariencia de trazo infantil a lápiz de cera. El componente central es KCF2, una pareja de redes neuronales de flow matching condicional entrenadas desde cero que generan coordenadas de boceto y parámetros de pincel a partir de las características extraídas de la foto y de un ajuste de "silliness" (하찮음) que controla la exageración de proporciones y la simplificación de contornos.

El sistema se complementa con dos modelos de visión preentrenados y no reentrenados: MediaPipe DeepLab v3, para reconocer sujetos habituales (personas, animales), y U²-NetP, para estimar regiones salientes de sujetos no cubiertos por el primero. La particularidad más relevante es su despliegue: toda la inferencia, desde la selección de la foto hasta la exportación del PNG, ocurre en el dispositivo, primero intentando WebGPU y recurriendo a CPU si no está disponible, sin servidor de inferencia ni claves de API.

El modelo es relevante como ejemplo de arquitectura minúscula (310.176 parámetros entrenados en total, unos 0,31 M) orientada a ejecución en navegador, empaquetada en binarios int8 personalizados de unos cientos de kilobytes. El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes de flow matching condicional (KCF2: red animal y red de contorno), complementadas con MediaPipe DeepLab v3 y U²-NetP para extracción de características |
| Parametros totales | 310.176 parámetros entrenados en KCF2 (249.820 en la red animal y 60.356 en la red de contorno); no se indica el total de los modelos de visión |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Pesos empaquetados en binario int8 para navegador; se inferencia en float32 mediante JavaScript |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | no disponible en los metadatos del repositorio; los modelos de visión aplican Apache 2.0 según la model card |
| Formato de pesos | Binarios personalizados: sketch.bin (322.588 B), deeplab.bin (753.596 B), saliency.bin (1.156.064 B); no son safetensors ni GGUF |

## Arquitectura y entrenamiento

KCF2 consta de dos redes de flow matching condicional. La red animal recibe características de la foto y el valor de "silliness" y genera, en 12 pasos de integración, desplazamientos para 108 puntos de boceto correspondientes a un animal de cuerpo entero (con predicción de grosor de línea y anchura de coloreado). La red de contorno genera, también en 12 pasos, desplazamientos para 32 puntos de un contorno cerrado, empleado para sujetos que no son animales. El navegador une esos puntos en curvas y superpone trazos de cera texturizados sobre un lienzo. La extracción previa de características la realizan MediaPipe DeepLab v3 (detección de personas y animales y otros sujetos principales) y U²-NetP (estimación de regiones salientes para sujetos genéricos); ambos son conversiones de modelos preexistentes sin entrenamiento adicional.

Cada una de las dos redes de KCF2 se entrenó durante 10.000 pasos sobre 98.304 pares de bocetos sintéticos que difieren únicamente en el valor de "silliness". Las fotos de usuario y las fotos de demostración no se usaron en el entrenamiento. La verificación publicada usa semilla fija 27001 con 72 condiciones de animal sintético y 72 de contorno cerrado, evaluando "silliness" en 0, 25, 50, 75 y 100: se observó que la anchura de la cabeza respecto al cuerpo crecía monótonamente en todas las condiciones de animal y que el error cuadrático medio de desplazamiento de puntos crecía en todas las de contorno. Esta comprobación mide geometría, no precisión de reconocimiento sobre fotos reales ni preferencia de los usuarios por el dibujo.

## Capacidades

- Estilización de imagen a imagen: convierte una foto en un dibujo con trazo infantil de lápiz de cera.
- Modulación de exageración mediante el ajuste "silliness" (하찮음): hasta el 50% los objetos se vuelven cortos, rechonchos y redondeados; por encima, el resultado pasa a formas más disparatadas con cabeza agrandada. El valor por defecto es 50%.
- Control de color independiente del boceto mediante el ajuste "colorfulness" (색감): 0% mantiene el color de cera base, 60% es el valor por defecto y 100% es el más colorido.
- Generación de expresiones sobre el sujeto principal: el ejemplo documentado añade una cara sonriente a un pastel cambiando el objetivo de dibujo a "smile" en los ajustes.
- Comparación interactiva con la foto original mediante cortinilla deslizante y comparación de dos intensidades de exageración.
- Detección automática de sujetos principales (DeepLab v3) y de regiones salientes (U²-NetP), sin necesidad de anotaciones manuales.
- Salida en PNG manteniendo la relación de aspecto original, con lado largo ajustado a 1.600 píxeles.
- Ejecución completamente local en navegador con WebGPU y "fallback" a CPU; el HTML descargable funciona sin conexión.
- Renderizado por lotes en local mediante el script `scripts/render.cjs` con Node.js, Playwright y Chromium.
- Interfaz documentada únicamente en coreano e inglés.

## Casos de uso

- Aplicaciones web creativas de retoque rápido: la integración en una página se hace cargando `sketch.js` y `sketch.bin` de la misma versión, y el modelo ejecuta la estilización en WebGPU sin enviar la imagen a un servidor, lo que resulta adecuado para casos donde la privacidad del usuario impide subir fotos.
- Libros personalizados infantiles: un servicio de autoedición puede pedir al usuario una foto y generar una ilustración a lápiz de cera de su mascota o su hijo en la página del libro, con el ajuste "silliness" controlado por el editor para mantener un estilo coherente en todas las páginas.
- Herramientas educativas de arte: en una aplicación didáctica el estudiante sube una foto, compara el boceto con el original mediante la cortinilla y estudia qué rasgos se simplifican o exageran; el modelo es lo bastante pequeño (unos 322 kB para `sketch.bin`) para cargarse sin penalizar la experiencia.
- Marketing de producto: la opción de añadir una expresión al sujeto principal (como la cara sonriente sobre un pastel) permite generar variaciones lúdicas de fotos de producto de forma automática, partiendo de las regiones salientes detectadas por U²-NetP.
- Procesado por lotes offline: con `node scripts/render.cjs` se pueden generar ilustraciones de una carpeta de fotos en un equipo sin conexión, por ejemplo para preparar avatares personalizados de un evento o de un aula antes de una publicación.
- Accesibilidad y edición para redes sociales: la exportación a PNG con lado largo de 1.600 píxeles sirve directamente para publicaciones y para ilustrar artículos de blog sin pasar por un editor de imagen adicional.
- Integración en flujos de trabajo con agentes o aplicaciones de escritorio: el HTML autónomo y el script de renderizado permiten automatizar la generación a partir de carpetas o listas sin servidor ni clave de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe una comprobación interna de geometría con 72 condiciones de animal y 72 de contorno y semilla fija 27001, que confirma que la exageración crece con el ajuste "silliness"; no se reportan métricas de precisión de reconocimiento ni de preferencia sobre dibujos.

## Requisitos de hardware

- VRAM estimada: mínima; el componente KCF2 empaquetado en int8 ocupa 322.588 B (`sketch.bin`), y los dos modelos de visión suman 753.596 B (`deeplab.bin`) y 1.156.064 B (`saliency.bin`). En inferencia los tensores se manejan en float32, por lo que el requisito de memoria está dominado por los modelos de visión y no por KCF2. No se facilita una cifra de VRAM publicada.
- GPU recomendadas: no disponible; la model card solo indica que se usa WebGPU cuando el dispositivo lo soporta y CPU en caso contrario.
- Cabe en GPU de consumo: sí, por la ausencia de requisitos de VRAM publicados y por el tamaño de los binarios; no se especifican modelos de tarjeta concretos.
- Opciones de despliegue: navegador con WebGPU o CPU (demo en Spaces y HTML autónomo offline), y renderizado local por lotes con Node.js, Playwright y Chromium mediante `scripts/render.cjs`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni tiene sentido para este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card no publica tiempos de generación ni cifras de procesado por segundo.

## Comparativa con modelos similares

La información disponible no identifica modelos comparables de estilización a lápiz de cera con ejecución en navegador ni publica métricas que permitan una comparación cuantitativa. Se indica a continuación lo que sí se conoce del propio modelo y no disponible en el resto.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Little Crayon (KCF2) | 310.176 (KCF2); total con modelos de visión no disponible | no disponible (modelo de imagen) | Sin benchmarks publicados; solo validación geométrica de la exageración | Licencia no disponible; los modelos de visión aplican Apache 2.0 | Hugging Face: seongyle/little-crayon, 0 descargas y 0 "likes" |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con varios animales en la foto el modelo puede fusionarlos en uno solo o inventar cuerpos y patas que no aparecían en la imagen; la opción "사진대로" (seguir la foto) está pensada para conservar la composición original.
- Objetos finos, dedos, caras pequeñas y texto pueden alterarse; en fotos en blanco y negro el sistema añade colores imaginados según el contraste.
- Límite de entrada de 25 MB y 48 megapíxeles; la salida mantiene la relación de aspecto con lado largo de 1.600 píxeles. Las zonas transparentes se rellenan con color papel.
- La comprobación publicada mide geometría y no precisión de reconocimiento sobre fotos reales ni preferencia de los usuarios, por lo que no hay evidencia publicada del rendimiento perceptivo.
- La licencia del repositorio figura como no disponible en los metadatos, lo que debe resolverse antes de cualquier uso comercial; solo se documenta Apache 2.0 para los dos modelos de visión.
- El despliegue depende de WebGPU o, en su defecto, de CPU; no se publican tiempos de ejecución, y si el generador no puede ejecutarse se muestra un dibujo de cera predeterminado.
- Es un modelo de dominio estrecho (estilización a cera) con interfaz en coreano e inglés; no es válido para generación de imágenes general ni para tareas de texto.
- El repositorio tiene 0 descargas y 0 "likes" y un tamaño de 0,0 GB, lo que sugiere una publicación reciente (creada el 2026-12-20) sin adopción ni validación externa conocida.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/seongyle/little-crayon
- Demo en Spaces: https://huggingface.co/spaces/seongyle/little-crayon
- HTML offline: https://huggingface.co/spaces/seongyle/little-crayon/resolve/main/index.html?download=true
- Pesos KCF2: https://huggingface.co/seongyle/little-crayon/resolve/main/assets/sketch.bin?download=true
- Documentación de la habilidad: SKILL.md, en el repositorio
- Notas del modelo: assets/SKETCH.txt, en el repositorio
- Fuente y cambios de DeepLab v3: assets/MODEL.txt, en el repositorio
- Fuente y cambios de U²-NetP: assets/SALIENCY.txt, en el repositorio
- Licencia Apache 2.0 de los modelos de visión: assets/Apache-2.0.txt, en el repositorio
- Fotos de ejemplo: Pexels, Karen F (https://www.pexels.com/photo/close-up-of-a-dog-12778035/), René Roa (https://www.pexels.com/photo/strawberry-on-pink-cake-on-plate-18160775/), Trygve Finkelsen (https://www.pexels.com/photo/red-barn-house-2893177/)

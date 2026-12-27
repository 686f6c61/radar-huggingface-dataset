# SkyWorldAI/Sky-Image-Base

## Resumen

Sky-Image-Base es un modelo de generación de imágenes de tipo diffusion, desarrollado desde cero por SkyWorldAI (sin recurrir a pesos de otros modelos de imagen) y publicado en Hugging Face bajo licencia MIT. Se trata de una versión muy temprana (etiquetada como v3 en la model card, pero con solo 14,7 millones de parámetros y resolución de 64×64 píxeles), pensada como experimento base para una futura generación "Sky Image Gen1", cuyo lanzamiento está anunciado para 2029 y cuyo entrenamiento habría comenzado el 25 de diciembre de 2026.

El modelo resuelve, en el estado actual, un problema académico o de prototipado: generar imágenes sintéticas simples de 24 categorías (avión, pájaro, coche, gato, ciervo, perro, caballo, mono, barco, camión, cielo, texto, manzana, naranja, pera, árbol, espacio, esqueleto, Egipto, estrellas, rocas, colores, números y modo incondicional) a partir de un entrenamiento propio. Es relevante ahora únicamente como referencia de entrenamiento "from scratch" y como banco de pruebas de mecanismos propietarios anunciados (Rechecker, ObjectGravity, SeedParliament y MistakeBank), no como alternativa de producción a modelos de difusión de mayor escala.

La información disponible es escasa: el repositorio ocupa 0,1 GB, no consta pipeline declarado en Hugging Face, no se especifican idiomas soportados ni cuantizaciones, y la propia model card reconoce límites honestos (imágenes borrosas, formas simples, texto y números ilegibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion (modelo de generación de imágenes construido desde cero; detalles internos del backbone no disponibles) |
| Parametros totales | 14,7 millones (versión v3, archivo `sky_image_base_v3.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; resolución de imagen de 64×64 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la categoría "text" aparece como sujeto visual, pero no se documenta generación de texto coherente) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe un modelo de difusión entrenado desde cero con pesos propios, sin componentes heredados de otros modelos de imagen. El tamaño es de 14,7 millones de parámetros en la versión v3, con resolución de salida de 64×64 píxeles y 24 categorías etiquetadas (incluyendo una clase incondicional). La versión v1, correspondiente al archivo `sky_image_base.pt`, se limitaba a 12 sujetos de dibujo animado. No se especifican detalles del backbone (U-Net, DiT u otro), del número de pasos de difusión, del dataset ni de la composición de tokens o imágenes de entrenamiento.

El entrenamiento del proyecto "Sky Image Gen1" se anuncia para tres años (un fragmento por día con datos limpios nuevos cada vez, enfocado en formas claras, texto legible e imágenes realistas), con cuatro mecanismos propietarios en pruebas: Rechecker, ObjectGravity, SeedParliament y MistakeBank. El único descrito con cierto detalle es Rechecker, que según la model card revisa la imagen tres veces y la edita para eliminar manchas y ruido. No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias humanas, lo que es coherente con un modelo de generación de imágenes.

## Capacidades

- Generación de imágenes a partir de etiquetas de clase (condicional) o sin condición (clase "unconditional"), con salida de 64×64 píxeles.
- Cobertura de 24 sujetos: airplane, bird, car, cat, deer, dog, horse, monkey, ship, truck, sky, text, apple, orange, pear, tree, space, skeleton, Egypt, stars, rocks, colours, numbers y unconditional.
- Mecanismo Rechecker en fase de pruebas: revisión iterativa de la imagen generada para reducir manchas y ruido.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada (image-to-image), audio ni otras modalidades.
- Capacidad multilingüe: no disponible (el modelo no es de texto; las etiquetas son en inglés).
- Capacidad especial de "pensamiento" o modo extendido: no disponible.

## Casos de uso

- Educación y demostración de difusión desde cero: el modelo permite explicar los conceptos básicos de un modelo diffusion de 14,7 M de parámetros en talleres y asignaturas, ejecutándose en un portátil sin GPU dedicada.
- Prototipado de pipelines de generación de imágenes por etiqueta: útil como banco de pruebas para validar la infraestructura de inferencia (carga de `.pt`, muestreo, guardado de PNG) antes de sustituir el modelo por uno de mayor escala.
- Investigación sobre control de calidad de salida: el mecanismo Rechecker (triple revisión y edición para eliminar ruido y manchas) puede estudiarse como aproximación a la selección o filtrado iterativo de muestras.
- Experimentación con clases de baja ambición visual: los sujetos "skeleton", "Egypt", "space" y "stars" son, según la propia model card, los más nítidos, lo que permite usarlos como referencia en tareas de generación de iconos o ilustraciones esquemáticas de baja resolución.
- Evaluación comparativa de calidad frente a modelos de difusión comerciales o de gran tamaño: sirve como línea base cuantitativa de un modelo entrenado desde cero a pequeña escala.
- Generación de miniaturas o placeholders para maquetas de interfaz: a 64×64 píxeles, las salidas pueden escalarse para su uso como imágenes provisionales en pruebas de layout.
- Investigación sobre sesgos y colapso en conjuntos de datos categorizados: las 24 etiquetas permiten analizar cómo se comporta un modelo pequeño ante clases visualmente muy distintas (manzana frente a Egipto, por ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como FID, IS, CLIP score ni comparaciones cuantitativas con otros modelos; únicamente describe cualitativamente las limitaciones (imágenes borrosas, formas simples, texto y números ilegibles).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 14,7 millones de parámetros en precisión FP32 se requieren aproximadamente 60 MB de memoria para los pesos; en FP16, unos 30 MB. Incluso con estados intermedios de muestreo, la generación cabe holgadamente en CPU y en cualquier GPU (el dato exacto de consumo pico no está disponible).
- GPU recomendadas: el modelo no necesita GPU para funcionar; funciona en CPU con tiempos de generación bajos dada su resolución de 64×64. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, y prácticamente en cualquier dispositivo (incluidos iGPU y ejecución íntegra en CPU).
- Opciones de despliegue: al distribuirse en formato PyTorch (`.pt`) y no en ONNX, GGUF ni safetensors, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI. La vía natural es cargar el archivo con PyTorch localmente; no se documentan otros métodos de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Entrenado desde cero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sky-Image-Base (SkyWorldAI) | 14,7 M | 64×64 | Sí (pesos propios) | MIT | Hugging Face (0 descargas, 0 likes en la fecha del dato) |
| Stable Diffusion 1.5 | ~860 M (U-Net) + codificador y decodificador | 512×512 | No (preentrenado extensamente sobre LAION) | CreativeML Open RAIL-M | Ampliamente disponible |
| SDXL-Turbo | ~3,5 B | 512×512–1024×1024 | No | Stability AI Community | Ampliamente disponible |
| DALL·E Mini / Craiyon | ~1,5 B | 256×256 | Sí, sobre datos propios | Apache 2.0 / MIT según versión | Hugging Face |

La comparación no es directa en calidad: todos los modelos de la tabla superior operan a resoluciones muy superiores y cuentan con entrenamiento masivo; Sky-Image-Base destaca únicamente por su carácter "from scratch" y su licencia MIT, sin resultados de calidad publicados que permitan un ranking objetivo.

## Limitaciones y advertencias

- El modelo es muy pequeño (14,7 M de parámetros) y sus salidas son de 64×64 píxeles; no es fotorrealista.
- La propia model card reconoce imágenes borrosas y simples; las formas de "car" y "tree" son débiles y los números y el texto aparecen distorsionados ("garbled").
- No hay resultados de benchmarks publicados; no se puede estimar su calidad frente a modelos establecidos.
- El proyecto está en fase temprana: el entrenamiento de Gen1 habría comenzado el 25 de diciembre de 2026 y su lanzamiento está anunciado para 2029, por lo que la versión actual (v3) puede cambiar de forma sustancial.
- Riesgo de alucinación o artefactos: intrínseco a un modelo de difusión de baja capacidad; el mecanismo Rechecker se anuncia en fase de pruebas y no está demostrado en producción.
- El número de idiomas y el carácter multilingüe no están documentados; la generación de texto legible no funciona actualmente.
- Licencia MIT: permite uso comercial sin restricciones conocidas, si bien no se documentan condiciones adicionales ni responsables de seguridad.
- Para producción, no se recomienda usarlo como generador de imágenes de calidad final; su uso natural es experimental.
- El repositorio tiene 0 descargas y 0 likes en los datos proporcionados, lo que refleja un bajo nivel de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Image-Base
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.

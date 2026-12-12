# rokuz7/lvk-skin-denoiser

## Resumen

lvk-skin-denoiser es una red neuronal de eliminación de ruido (denoising) especializada en iluminación subsuperficial de piel, desarrollada por Roman Kuznetsov (rokuz7) como componente del ejemplo `ARM_006_NeuralSkin` del framework de renderizado LightweightVK. El modelo resuelve un problema concreto de renderizado en tiempo real: reconstruir la componente difusa de la luz subsuperficial (subsurface scattering) de la piel a partir de una única muestra por bloque de 2x2 píxeles, evitando el coste computacional de un trazado de caminos completo.

Arquitectónicamente es una U-Net que opera a media resolución. Sus entradas combinan un random walk por bloque de 2x2, las caminatas de fotogramas anteriores acumuladas por bloque, el perfil de difusión de Burley y el G-buffer de la escena. El modelo se distribuye en dos variantes: una red en coma flotante (f16) para rutas con cooperative matrices o compute shaders, y una red cuantizada a int8 exportada como grafo TOSA que es bit-exacta con el script de referencia `unet_int8.py`.

La relevancia del modelo es acotada pero clara: no es un modelo de lenguaje ni de propósito general, sino un componente de producción para pipelines de renderizado Vulkan en dispositivos ARM con soporte de `VK_ARM_data_graph`. Su interés radica en la reproducibilidad bit a bit del proceso de entrenamiento, cuantización y exportación, y en que demuestra que una red int8 puede aproximarse al error de la red en coma flotante (0.048 frente a 0.045 de error L1 relativo) manteniendo la viabilidad en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net (denoiser de imagen) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de secuencia) |
| Tipos de cuantización | f16 (coma flotante) e int8 (grafo TOSA) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.bin` (float e int8), `.pt` (checkpoints PyTorch) |

## Arquitectura y entrenamiento

El modelo es una U-Net que trabaja a media resolución y predice la luz subsuperficial difusa de la piel a partir de una sola muestra de random walk por bloque de 2x2 píxeles. Las entradas al network son cuatro: el random walk del fotograma actual por bloque, la acumulación de caminatas de fotogramas anteriores por bloque, el perfil de difusión de Burley y el G-buffer. La variante int8 se entrena específicamente con pooling y upsampling enteros, de modo que la aritmética entera del grafo TOSA coincide bit a bit con la implementación de referencia en `scripts/unet_int8.py`.

El entrenamiento se realiza con `scripts/train_denoise.py` durante 200 épocas, con un conjunto de entrenamiento compuesto por las vistas `head` y `headclose` y un conjunto de test con `einar` y `einarclose`, usando escala 2, `--walk-block` y `--history`. En una RTX 4090 el entrenamiento tarda aproximadamente 9 minutos para la red en coma flotante y 15 minutos para la variante entera. El entrenamiento no es determinista, pero la exportación y cuantización sí reproducen los ficheros bit a bit a partir de los checkpoints y del dataset `rokuz7/lvk-skin-denoiser-dataset`.

## Capacidades

- Predicción de la componente difusa de la luz subsuperficial de la piel a partir de una única muestra por bloque de 2x2 píxeles.
- Eliminación de ruido temporal mediante acumulación de caminatas de fotogramas anteriores por bloque.
- Integración del perfil de difusión de Burley y del G-buffer como entradas auxiliares.
- Ejecución en dos rutas de renderizado: f16 con cooperative matrices o compute shaders, e int8 como grafo TOSA para `VK_ARM_data_graph`.
- Cuantización int8 bit-exacta respecto a la implementación de referencia en Python.
- Reproducibilidad completa del pipeline de entrenamiento, cuantización y exportación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y de dominio específico.

## Casos de uso

- Renderizado de piel en tiempo real en dispositivos ARM: el modelo se integra en el pipeline Vulkan del ejemplo `ARM_006_NeuralSkin` para sustituir el trazado de caminos completo por una inferencia de bajo coste en el grafo TOSA int8, manteniendo el error L1 relativo por debajo de 0.05 en vistas de test.
- Videojuegos y aplicaciones interactivas con personajes de piel realista: al operar a media resolución y aceptar una sola muestra por bloque de 2x2, reduce el número de rayos necesarios por fotograma y permite mantener tasas de refresco interactivas en GPUs móviles con soporte de data graphs.
- Previsualización en herramientas de autoría de materiales: los artistas pueden ver la iluminación subsuperficial aproximada en el viewport sin esperar a un render offline, gracias a la variante f16 ejecutada en compute shaders.
- Investigación en denoising neuronal para renderizado: el modelo sirve como referencia reproducible para comparar estrategias de cuantización int8 en redes U-Net aplicadas a imágenes, dado que el repositorio incluye scripts de entrenamiento, cuantización y verificación bit a bit.
- Validación de hardware y drivers Vulkan: el script `scripts/check_int8.py` compara un volcado de tensores del ejemplo contra la implementación de referencia, lo que permite verificar la corrección de la ruta `VK_ARM_data_graph` en un dispositivo concreto.
- Prototipado de técnicas de muestreo por bloques: la combinación de random walk por bloque de 2x2 con acumulación temporal es un patrón reutilizable en otros denoisers de iluminación global que necesiten reducir el número de muestras por píxel.

## Benchmarks y rendimiento

Error L1 relativo de la luz difusa frente a la referencia con trazado de caminos, sobre vistas no vistas del personaje Einar:

| Método | Vistas | Close-ups |
|---|---|---|
| Perfil de difusión | 0.081 | 0.120 |
| Red en coma flotante | 0.045 | 0.063 |
| Red int8 | 0.048 | 0.068 |

No se han publicado otros resultados de benchmarks (tiempos de inferencia, throughput, consumo) en la información disponible.

## Requisitos de hardware

- El modelo está pensado para GPUs con soporte de Vulkan y, en la ruta int8, para la extensión `VK_ARM_data_graph`; la ruta f16 requiere soporte de cooperative matrices o compute shaders.
- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB y los pesos son ficheros `.bin` de tamaño no especificado en la información proporcionada.
- GPU de entrenamiento documentada: RTX 4090 (200 épocas en unos 9 minutos para la red float y 15 minutos para la entera).
- No se documenta compatibilidad con GPUs de consumo para inferencia más allá de la mención a hardware ARM con data graphs; tampoco se especifican modelos concretos de GPU móvil.
- Opciones de despliegue: integración en el ejemplo `ARM_006_NeuralSkin` de LightweightVK; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de denoising de piel con cuantización int8 y exportación TOSA en la documentación proporcionada. La comparación interna entre las tres variantes del propio modelo (perfil de difusión, red float y red int8) se recoge en la sección de benchmarks.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo predice la componente difusa de la luz subsuperficial de la piel; no es aplicable a otros materiales, tareas de visión general ni procesamiento de lenguaje.
- El error L1 relativo aumenta en close-ups (0.063 en float y 0.068 en int8) frente a vistas generales (0.045 y 0.048), por lo que la calidad en primeros planos es inferior.
- La variante int8 introduce una degradación adicional medible respecto a la red en coma flotante (0.048 frente a 0.045 en vistas, 0.068 frente a 0.063 en close-ups).
- El entrenamiento no es determinista; solo la exportación y cuantización a partir de los checkpoints reproducen los ficheros bit a bit.
- La ruta int8 requiere hardware y drivers con soporte de `VK_ARM_data_graph`, lo que restringe su despliegue a plataformas ARM compatibles.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa texto ni datos lingüísticos.
- Licencia MIT: permite uso comercial y modificación con atribución de copyright a Roman Kuznetsov y contribuidores, sin restricciones adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción fuera del ejemplo de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rokuz7/lvk-skin-denoiser
- Dataset: https://huggingface.co/datasets/rokuz7/lvk-skin-denoiser-dataset
- Repositorio LightweightVK: https://github.com/corporateshark/lightweightvk

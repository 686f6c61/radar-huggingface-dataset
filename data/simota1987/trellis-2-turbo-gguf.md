# simota1987/TRELLIS.2-Turbo-GGUF

## Resumen

TRELLIS.2-Turbo-GGUF es una conversión no oficial a GGUF de 8 bits de TRELLIS.2 (Microsoft), un modelo de generación de superficies 3D texturizadas a partir de una única imagen, combinado con el flujo de forma de pocos pasos de TRELLIS.2-Turbo (Voyager). Lo publica el usuario simota1987 y está empaquetado específicamente para ejecutarse en la NPU de un teléfono mediante el backend Hexagon de ggml.

El repositorio contiene siete ficheros GGUF que cubren el pipeline completo: el codificador de imagen DINOv3 ViT-L/16, el flujo de estructura dispersa con su decodificador, el flujo de forma 512 (versión de 4 pasos de Turbo) con su decodificador, y el flujo de textura 512 con su decodificador. Los metadatos del Hub indican 474.216.006 parámetros de pesos y un tamaño total de repositorio de 5,5 GB.

Es relevante porque demuestra una vía para llevar un pipeline image-to-3D de varios modelos a hardware móvil con cuantización mixta Q8_0/F16/F32, aunque con una advertencia importante: los tensores se renombraron, dividieron y reordenaron para una implementación concreta de ggml, por lo que estos ficheros no son intercambiables con trellis.cpp, ComfyUI ni el código original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de flujos (structure flow, shape flow, colour flow) con decodificadores dispersos y codificador de imagen DINOv3 ViT-L/16 |
| Parametros totales | 474.216.006 (metadatos del Hub); desglose por fichero: dino 323.656.384 B, structure 1.376.771.040 B, structure_decoder 78.429.728 B, shape 1.376.698.592 B, shape_decoder 504.303.840 B, colour 1.376.796.896 B, colour_decoder 504.286.912 B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo image-to-3D, no de lenguaje) |
| Tipos de cuantizacion | Q8_0 para matrices y convoluciones de decodificadores; F16 para matrices estrechas; F32 para tensores pequeños |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT para TRELLIS.2 y TRELLIS.2-Turbo; DINOv3 License para dino.gguf (licencia combinada mit-and-dinov3-license) |
| Formato de pesos | GGUF (siete ficheros separados por componente) |

## Arquitectura y entrenamiento

El pipeline sigue el diseño de TRELLIS.2: un codificador de imagen DINOv3 ViT-L/16 extrae características de la imagen de entrada, que alimentan un flujo de estructura dispersa con su decodificador (el decodificador de estructura dispersa proviene de TRELLIS-image-large de Microsoft, licencia MIT, igual que en el pipeline original). A continuación, un flujo de forma a resolución 512 genera la geometría y un flujo de textura a resolución 512 genera el color, cada uno con su decodificador correspondiente. El flujo de forma emplea la variante de 4 pasos de TRELLIS.2-Turbo.

No se ha realizado entrenamiento ni ninguna otra modificación sobre los pesos originales: la conversión parte de los ficheros GGUF de 8 bits de ilintar/trellis2-gguf (preparados para trellis.cpp) y, para el flujo de forma, de TRELLIS.2-Turbo. Las innovaciones de la conversión son de formato: las convoluciones se almacenan como un producto sobre los 27 vecinos de cada celda (o como tres productos cuando uno sería demasiado ancho), y solo se incluye la ruta de 512, sin los codificadores de malla y textura.

Los ajustes de inferencia recomendados por el autor son 6 pasos de estructura (guidance 7.5), 4 pasos de forma y 4 pasos de textura (sin guidance), frente a los 12 pasos de estructura y 12 de textura del pipeline original. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, ni uso de RLHF/DPO.

## Capacidades

- Generación de superficies 3D con color a partir de una única imagen de entrada (image-to-3D).
- Generación de geometría (shape flow) a resolución 512 y textura (texture flow) a resolución 512.
- Generación en pocos pasos gracias al flujo de forma de TRELLIS.2-Turbo (4 pasos).
- Inferencia orientada a NPU móvil mediante el backend Hexagon de ggml.
- No incluye codificadores de malla ni de textura, ni la ruta de resolución distinta de 512.
- Sin capacidades de texto, lenguaje, tool calling ni agentes: el pipeline es puramente image-to-3D.

## Casos de uso

- Digitalización de objetos en el móvil: capturar una foto de un objeto y obtener una malla coloreada directamente en el dispositivo, usando los ficheros Q8_0 con el backend Hexagon sin conexión a la nube.
- Generación de assets 3D para prototipado rápido: convertir bocetos o fotos de producto en superficies texturizadas de 512 para previsualización en herramientas de diseño.
- Aplicaciones de realidad aumentada: crear modelos 3D ligeros a partir de imágenes del entorno para superponerlos en escenas AR en el propio teléfono.
- Catalogación de productos y comercio electrónico: generar vistas 3D aproximadas de artículos a partir de fotos de catálogo para fichas interactivas.
- Creación de contenido y moda virtual: obtener superficies 3D coloreadas de prendas u objetos a partir de una imagen de referencia para visualización.
- Educación y demostraciones técnicas: ejecutar un pipeline completo de generación 3D en hardware móvil para ilustrar cuantización mixta Q8_0/F16/F32 y flujos de pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total de los pesos: 5,5 GB en el repositorio; los siete GGUF suman aproximadamente 5,497 GB.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros, la carga completa de los 5,5 GB requeriría al menos esa cantidad de memoria, aunque los componentes pueden cargarse por etapas (estructura, forma, color) para reducir el pico.
- Hardware objetivo declarado: NPU de teléfono mediante el backend Hexagon de ggml.
- GPU de escritorio recomendadas: no disponible; el formato no es compatible con trellis.cpp, ComfyUI ni el código original, por lo que las opciones de despliegue en GPU no están documentadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: únicamente la implementación ggml con backend Hexagon para la que se generaron los tensores; para trellis.cpp el autor remite a ilintar/trellis2-gguf.
- Latencia y throughput: no disponible; los ajustes de 6/4/4 pasos sugieren un diseño orientado a reducir el coste computacional en móvil.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolución / pasos | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| simota1987/TRELLIS.2-Turbo-GGUF | GGUF image-to-3D para NPU móvil | 474.216.006 (metadatos Hub) | 512; 6 estructura, 4 forma, 4 textura | MIT + DINOv3 License | GGUF (7 ficheros) | Hugging Face, 0 descargas, 0 likes |
| microsoft/TRELLIS.2-4B | Modelo original image-to-3D | no disponible | Ruta 512 incluida; 12 pasos estructura y 12 textura | MIT | Pesos originales | Hugging Face (modelo base) |
| voyager-so/TRELLIS.2-Turbo | Variante de pocos pasos | no disponible | Flujo de forma de 4 pasos a 512 | MIT | Pesos originales | Hugging Face (modelo base) |
| ilintar/trellis2-gguf | GGUF para trellis.cpp | no disponible | Ruta 512 | no disponible | GGUF 8 bits | Hugging Face |

## Limitaciones y advertencias

- Los ficheros no son intercambiables con otros runtimes: los tensores se renombraron, dividieron y reordenaron para una implementación concreta de ggml; trellis.cpp, ComfyUI y el código original no pueden leerlos.
- Solo se incluye la ruta de 512 y se omiten los codificadores de malla y textura del pipeline original.
- `dino.gguf` es un derivado de DINOv3 de Meta y se distribuye bajo la DINOv3 License, que impone límites a usos militares, armas y otros usos prohibidos; es obligatorio cumplir sus términos al usar el fichero.
- Es un producto no oficial: ni Microsoft, ni Voyager, ni Meta lo respaldan.
- Conversión con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.
- No se han publicado benchmarks ni métricas de calidad de la reconstrucción 3D.
- Riesgo de artefactos geométricos o de textura propios de la generación 3D a partir de una sola vista; no disponible información cuantitativa al respecto.
- Los ajustes de pasos recomendados (6/4/4) difieren del pipeline original (12/12), lo que puede afectar a la fidelidad del resultado.
- No hay información sobre sesgos, idiomas ni limitaciones de contexto aplicables, al no ser un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/simota1987/TRELLIS.2-Turbo-GGUF
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Variante Turbo: https://huggingface.co/voyager-so/TRELLIS.2-Turbo
- GGUF de referencia para trellis.cpp: https://huggingface.co/ilintar/trellis2-gguf
- Repositorio trellis.cpp: https://github.com/pwilkin/trellis.cpp
- Decodificador de estructura dispersa (TRELLIS-image-large): https://huggingface.co/microsoft/TRELLIS-image-large
- Licencia TRELLIS2: https://huggingface.co/simota1987/TRELLIS.2-Turbo-GGUF/blob/main/TRELLIS2_LICENSE.txt
- Licencia DINOv3: https://huggingface.co/simota1987/TRELLIS.2-Turbo-GGUF/blob/main/DINOV3_LICENSE.md

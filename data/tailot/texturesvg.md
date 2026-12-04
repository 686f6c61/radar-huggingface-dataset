# tailot/textureSVG

## Resumen

textureSVG es un modelo de visión de 38,4 millones de parámetros desarrollado por el usuario tailot, diseñado para una tarea muy concreta: dado un recorte cuadrado de una textura de material, predecir a qué grafo de filtros SVG pertenece (de un conjunto cerrado de 43), la posición del material dentro de la ventana canónica de parámetros de ese grafo (7 coordenadas normalizadas) y los dos colores dominantes del material. No genera SVG directamente: actúa como propuesta inicial para un solver externo que renderiza el grafo en un navegador de referencia y refina los parámetros hasta que el resultado rasterizado es mediblemente fiel.

El modelo emplea una arquitectura propia (custom-architecture), con pesos en fp32 y 156 tensores, y no está pensado como un modelo generativo de propósito general. Su relevancia radica en el enfoque de ingeniería: el corpus de entrenamiento se generó íntegramente renderizando el propio DSL de filtros SVG, sin fotografías reales, y todas las métricas de fidelidad se midieron sobre el raster renderizado, no sobre la salida de la red. Es, por tanto, un componente especializado dentro de un pipeline de reconstrucción de materiales procedurales.

La licencia es «all-rights-reserved» y el modelo solo declara soporte para inglés, con cero descargas y cero likes en el momento de la consulta. Está claramente orientado a un caso de uso de nicho: reconstrucción de texturas procedurales mediante SVG para gráficos, diseño o investigación sobre representación procedural de materiales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión con arquitectura propia (custom-architecture), 156 tensores |
| Parámetros totales | 38.384.184 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija de 256x256 píxeles) |
| Tipos de cuantización | fp32 (por defecto) y qint8 dinámica en capas lineales (solo CPU) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | All-rights-reserved (other) |
| Formato de pesos | safetensors (fp32), con arquitectura declarada en la cabecera del fichero |

## Arquitectura y entrenamiento

La arquitectura es propietaria y no se detalla en la model card más allá de indicar que es una red de visión personalizada con 156 tensores y 38,4 M de parámetros. La entrada sigue un contrato estricto: imagen RGB redimensionada a 256x256 con Lanczos, normalizada con `/127.5 - 1.0` y convertida a fp32 en modo `no_grad`. La salida se descompone en tres cabeceras: clasificación sobre 43 grafos, regresión de 7 coordenadas normalizadas (`u`) y predicción de dos colores (base y luz).

El entrenamiento se realizó sobre un corpus de 30.000 imágenes (semilla 20261128, entre 697 y 698 por plantilla), generadas exclusivamente renderizando el DSL cerrado de 43 grafos SVG, sin fotografías reales ni imágenes externas. El dataset se deduplicó por hash de raster (0 duplicados) tras un cribado estructural que rechazó 137 muestras. El mapeo de parámetros a la ventana canónica es no lineal (por ejemplo, `baseFrequency` se almacena en escala logarítmica), y el modelo no predice semillas ni valores enumerados, que quedan a cargo del solver. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificación de texturas en 43 grafos SVG cerrados, organizados en 8 familias (piedra, metal, madera, textil/papel, suelo, cerámica/vidrio, líquido/cera, esponja/espuma).
- Regresión de 7 coordenadas normalizadas (0-1) que sitúan el material dentro de la ventana canónica del grafo elegido.
- Predicción de dos colores del material (color base y color de luz) en formato hexadecimal y valores RGB crudos.
- Procesamiento de imagen cuadrada a 256x256 como única modalidad de entrada.
- No soporta tool calling, ni function calling, ni razonamiento multi-paso, ni agentes.
- No soporta visión general más allá de la clasificación de texturas; no genera texto ni SVG.
- No predice semillas ni valores enumerados de los parámetros.

## Casos de uso

- Reconstrucción de materiales procedurales en pipelines de render: el modelo propone grafo y coordenadas iniciales, y un solver externo refina los parámetros hasta alcanzar fidelidad rasterizada medible. Es adecuado porque reduce el espacio de búsqueda del solver a un único grafo y una posición de partida.
- Catalogación automática de texturas en bibliotecas de assets: dada una imagen de material, asignar una etiqueta de familia y grafo (por ejemplo, C07 para nudos de madera) para indexar y buscar assets.
- Generación de SVG compacto para interfaces y gráficos vectoriales: al identificar el grafo y los parámetros, se puede compilar a SVG canónico con el compilador del proyecto, útil para iconos o fondos ligeros.
- Investigación en representación procedural de materiales: el modelo sirve como banco de pruebas para estudiar la relación entre raster y espacio de parámetros de filtros SVG.
- Preprocesado en herramientas de diseño gráfico: sugerir automáticamente un filtro SVG y colores a partir de una muestra de textura importada por el usuario.
- Control de calidad en generación de texturas sintéticas: verificar que una textura renderizada cae dentro del grafo esperado y cerca de los parámetros objetivo.
- Docencia y experimentación con arquitecturas de visión de tamaño reducido: 38,4 M de parámetros y 36 ms de inferencia en CPU lo hacen apto para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta latencias de inferencia: 67 ms en un forward pass en frío en CPU fp32, y 36 ms en régimen estable fp32 / 22 ms en int8 sobre 500 texturas en un mismo proceso. No se proporcionan métricas de precisión, recall ni fidelidad numérica.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (38,4 M de parámetros, ~154 MB de pesos); no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer moderna puede ejecutarlo, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: script `inference.py` incluido en el repositorio; cuantización qint8 dinámica solo en CPU mediante `--int8`.
- Latencia: 36 ms fp32 / 22 ms int8 en régimen estable en CPU; 67 ms en forward pass en frío.
- Throughput estimado: aproximadamente 28 texturas/s en fp32 y 45 texturas/s en int8 en CPU (derivado de las latencias reportadas).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificación de texturas a grafos SVG cerrados con regresión de parámetros). Los modelos de visión general (CLIP, SigLIP, DINOv2) no cubren esta tarea específica de predicción de parámetros procedurales.

## Limitaciones y advertencias

- El modelo está fuera de distribución sobre fotografías reales: el corpus de entrenamiento se generó exclusivamente renderizando el DSL, sin imágenes reales.
- Los materiales fuera de los 43 grafos se declaran «no reproducibles»; el modelo no puede aproximarlos con un grafo inventado.
- Las coordenadas `u` son posiciones dentro de una ventana canónica privada y no constituyen un formato de parámetros público; solo tienen sentido junto al grafo al que se refieren.
- El modelo no predice semillas ni valores enumerados; el solver debe buscarlos.
- La cuantización qint8 produce un conjunto de veredictos distinto y no intercambiable con fp32.
- Las fidelidades reportadas se midieron contra Chromium 159.0.8154.6 vía Playwright 1.65.2 con `color-interpolation-filters="sRGB"`; otro motor de render produce una imagen distinta.
- Licencia «all-rights-reserved»: restricciones para uso comercial, no se permite su uso sin autorización expresa del autor.
- Solo declara soporte de inglés en la model card.
- Riesgo de alucinación: al ser un clasificador de conjunto cerrado, puede asignar un grafo incorrecto con alta confianza (el ejemplo de la model card muestra 0,9908 de confianza).
- Cero descargas y cero likes: sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tailot/textureSVG
- Repositorio del modelo (incluye `inference.py`, `requirements.txt`, figuras y LICENSE.md): https://huggingface.co/tailot/textureSVG/tree/main
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios externos ni demos.

# tim-scrypted/asc-eye-v1

## Resumen

ASC-EYE v1 (versión 1.1) es un modelo pequeño basado en una CNN que convierte parches de imagen en glifos ASCII. Lo desarrolla el usuario de Hugging Face `tim-scrypted` y resuelve un problema muy concreto: transformar cada celda de 8×16 píxeles de una imagen o vídeo en un carácter de un banco de glifos VGA 8×16, generando arte ASCII de forma automática. A diferencia de los enfoques clásicos de luminancia media, el modelo aprende a seleccionar el glifo que mejor reproduce visualmente el contenido de cada celda, usando una ventana de contexto de 24×16 píxeles.

El paquete es de inferencia exclusivamente y se distribuye con dos checkpoints: `ascii-plain` (95 caracteres ASCII imprimibles, de `0x20` a `0x7E`) y `ascii-extended` (254 glifos CP437 tras deduplicar el espacio en blanco). Incluye herramientas CLI para imágenes y vídeo, soporte opcional de color por celda y la posibilidad de reescalar la salida a la resolución original del vídeo fuente (`--fit_source`).

Es relevante para quienes necesitan convertir vídeo a arte ASCII en tiempo casi real con calidad visual superior a los conversores basados en umbrales, y para experimentos de visión por computador de bajo coste: el repositorio pesa solo 0,7 GB y el modelo es una CNN ligera que puede ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (patch-to-glyph); mapea ventanas de 24×16 px a un glifo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 24×16 píxeles por celda de 8×16 |
| Tipos de cuantizacion | no disponible (checkpoints `torch.load` en punto flotante) |
| Idiomas soportados | no aplica (modelo de imagen a texto, sin NLP) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `state_dict` dentro de un dict con clave `model`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN pequeña (`PatchToGlyph`) que recibe un parche de 24×16 píxeles y produce una distribución sobre `K` glifos. Para `ascii-plain`, `K = 95`; para `ascii-extended`, `K = 254`. El banco de glifos se carga desde la ROM de fuente VGA `assets/VGA8.F16`, de modo que la salida del modelo es un índice de glifo que se renderiza con la tipografía de 8×16 del adaptador VGA original. El proceso de codificación toma la luminancia (y opcionalmente el RGB), la estira en tono y la redimensiona a `width_cells × 8` de ancho, con la altura ajustada a un múltiplo de 16; después cada celda se codifica usando su ventana de 24×16.

La model card no documenta el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica en este dominio). Tampoco se detalla la función de pérdida ni el procedimiento de optimización. La innovación técnica destacable es el enfoque "patch-to-glyph": en lugar de elegir el carácter por luminancia media, el modelo aprende la correspondencia entre el patrón local de la imagen y la forma del glifo, lo que produce una representación ASCII más fiel. El coloreado se realiza a posteriori por celda: se calcula la media RGB, se aplica un refuerzo de saturación en HSV (×1,35 más un pequeño incremento) y se multiplica el glifo por el color sobre fondo negro.

## Capacidades

- Conversión de imagen a arte ASCII con dos bancos de glifos: ASCII imprimible (`ascii-plain`, 95 caracteres) y CP437 completo (`ascii-extended`, 254 caracteres).
- Conversión de vídeo a ASCII con remultiplexado de audio cuando el fichero fuente lo incluye.
- Color por celda opcional mediante tinte de la media RGB con refuerzo de saturación; sin `--color` genera escala de grises.
- Reajuste de la salida ASCII a la resolución original del vídeo (`--fit_source`, con LANCZOS), útil para muxear a 1080p.
- Escalado configurable mediante `--width_cells` (240 para 1× y 480 para 2× a 1080p) y `--scale` para el PNG final.
- Salida en PNG (renderizado) y TXT (texto plano) para imágenes; MP4 para vídeo.
- API de Python (`PatchToGlyph`, `GlyphBank`, `encode`, `render_ascii_png`) para integrar en pipelines propios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es una utilidad de visión, no un modelo de lenguaje.

## Casos de uso

- Conversión de vídeo a arte ASCII para streaming o vídeo pregrabado: con `--width_cells 480 --fit_source` se obtiene un MP4 a 1080p con audio remuxeado, adecuado para publicar demos o contenido visual retro.
- Generación de arte ASCII para terminales y TUI: la salida TXT con `--width_cells 240` encaja en anchos de terminal estándar y permite incrustar logotipos o capturas en documentación y READMEs.
- Previsualización ligera de imágenes en entornos sin capacidad gráfica: el modelo corre en CPU y produce una representación textual de una imagen sin necesidad de visor.
- Prototipado de efectos visuales retro en pipelines de vídeo: el flag `--keep_frames` y la API de Python permiten integrar la codificación en un script de postproducción con ffmpeg.
- Investigación en visión por computador de bajo coste: sirve como banco de pruebas para estudiar la correspondencia entre parches de imagen y glifos, o para comparar enfoques de cuantización visual.
- Generación de assets para juegos y demos con estética de terminal: los glifos CP437 de `ascii-extended` permiten bordes, bloques y símbolos de caja para interfaces de estilo DOS.
- Automatización de banners y splash screens: el ejemplo `examples/splash_logo.{png,txt}` muestra cómo generar un logotipo en color ASCII a partir de una imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (fidelidad estructural, SSIM, PSNR, velocidad de codificación) ni comparaciones con conversores clásicos de imagen a ASCII.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,7 GB, que incluye pesos, ROM de fuente y ejemplos de vídeo) los pesos son muy pequeños y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA; el código selecciona `cuda` si está disponible y cae a `cpu` en caso contrario. Una RTX 4090 o A100 no aportan ventaja significativa frente a GPUs de gama baja por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte CUDA; también funciona en CPU.
- Opciones de despliegue: scripts `encode_image.py` y `encode_video.py` incluidos, o la API de Python (`asc_eye`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El procesado de vídeo requiere `ffmpeg` en el PATH y depende de la resolución y del número de celdas (`width_cells`).

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Glifos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASC-EYE v1 | CNN patch-to-glyph | Aprendido (parche 24×16 → glifo VGA) | 95 / 254 | MIT | Hugging Face |
| Conversores clásicos de imagen a ASCII (p. ej. `ascii-magic`, `img2txt`) | Reglas / luminancia media | Mapeo por umbral de brillo a rampa de caracteres | Variable (rampas de 10-70) | Variable (GPL, MIT) | PyPI, repositorios |
| `chafa` | Reglas + análisis de color | Selección de glifo por coincidencia de forma y color | Amplio (Unicode, bloques) | LGPL | Repositorios de sistemas |

La diferencia principal frente a los conversores clásicos es que ASC-EYE selecciona el glifo mediante una CNN entrenada, no mediante una rampa de luminancia, lo que produce una representación más fiel de patrones locales. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Modelo de inferencia únicamente: no se distribuyen scripts de entrenamiento ni el dataset, por lo que no es posible reentrenarlo con los materiales publicados.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; las etiquetas `image-to-text` se refieren a la salida de caracteres ASCII, no a descripciones semánticas.
- Resolución de glifo fija de 8×16 píxeles: la fidelidad depende de `width_cells`; a 1× en 1080p (240 celdas) se pierde detalle frente a 2× (480 celdas).
- El coloreado usa la media RGB por celda con refuerzo de saturación, lo que puede producir dominantes de color en zonas con gradientes o detalles finos.
- No hay información publicada sobre sesgos, tasas de alucinación ni evaluación cualitativa más allá de los vídeos de ejemplo.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia de la ROM de fuente VGA `assets/VGA8.F16` incluida en el repositorio antes de redistribuirla.
- El paquete depende de `ffmpeg` en el PATH para la ruta de vídeo; sin él, la codificación de vídeo falla.
- El repositorio tiene pocas descargas (55) y un solo like en el momento de la consulta: es un proyecto pequeño sin validación externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tim-scrypted/asc-eye-v1
- Vídeo de ejemplo ascii-plain 2× color: https://huggingface.co/tim-scrypted/asc-eye-v1/resolve/main/examples/promo_ascii-plain_2x_color.mp4
- Vídeo de ejemplo ascii-extended 2× color: https://huggingface.co/tim-scrypted/asc-eye-v1/resolve/main/examples/promo_ascii-extended_2x_color.mp4
- Vídeo de ejemplo ascii-plain 2× escala de grises: https://huggingface.co/tim-scrypted/asc-eye-v1/resolve/main/examples/promo_ascii-plain_2x_bw.mp4
- Splash logo de ejemplo: https://huggingface.co/tim-scrypted/asc-eye-v1/resolve/main/examples/splash_logo.png

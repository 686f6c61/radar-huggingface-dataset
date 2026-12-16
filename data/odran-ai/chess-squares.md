# odran-ai/chess-squares

## Resumen

Chess squares es un clasificador de imágenes muy pequeño (0,6 MB en formato ONNX) desarrollado por Odran AI que identifica el contenido de cada casilla de un diagrama de ajedrez impreso. El modelo recibe recortes en escala de grises de 32×32 píxeles y devuelve 13 clases por casilla: vacía o una de las 12 piezas (`P N B R Q K p n b r q k`). Forma parte del lector de diagramas de Odran, que localiza la rejilla 8×8 y reconstruye la posición en notación FEN.

Su relevancia radica en que resuelve una tarea de visión muy acotada con un coste computacional mínimo: unos pocos milisegundos por diagrama en CPU. El modelo se entrenó exclusivamente con tableros sintéticos generados por el propio script de entrenamiento, sin modelos de terceros ni imágenes raspadas de la web, lo que simplifica la trazabilidad de los datos.

Con una precisión del 98,7 % de casillas en tableros sintéticos de validación, está pensado para digitalizar diagramas de libros, revistas y escaneos de calidad razonable. Los escaneos antiguos de baja calidad quedan por debajo del umbral de confianza del lector y se dejan como imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes (no se especifica el tipo exacto de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 32×32 en escala de grises) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX de 0,6 MB) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0-or-later, con la excepción de plug-in de Odran |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red; solo indica que es un clasificador de imágenes exportado a ONNX, con entrada `squares` (recortes de 32×32 píxeles en escala de grises) y salida `logits` con 13 clases por casilla. El tamaño del artefacto (0,6 MB) sugiere una red convolucional compacta, aunque el tipo exacto no está documentado.

El entrenamiento se realizó íntegramente con datos sintéticos: tableros dibujados por el propio script de entrenamiento, con posiciones aleatorias con semilla, todos los conjuntos de piezas y estilos listados y degradaciones de impresión y escaneo. No se usó ningún modelo de terceros ni imágenes raspadas. Las fuentes de las piezas son Noto Sans Symbols 2 (OFL-1.1), DejaVu Sans (Bitstream Vera), el conjunto de Cburnett de Wikimedia Commons (BSD-3-Clause) y los conjuntos chessnut (Apache-2.0), fantasy, spatial y celtic (MIT) de Lichess. No se menciona el número de tokens, épocas ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Clasificación de casillas de ajedrez en 13 clases: vacía más las 12 piezas (mayúsculas para blancas, minúsculas para negras).
- Entrada de imagen en escala de grises de 32×32 píxeles.
- Integración en un pipeline de lectura de diagramas: el lector de Odran localiza la rejilla 8×8 y este modelo clasifica cada casilla.
- Reconstrucción de la posición en notación FEN, validada por una librería de ajedrez.
- Inferencia en CPU en pocos milisegundos por diagrama.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes).

## Casos de uso

- Digitalización de diagramas en libros y revistas de ajedrez: el modelo clasifica cada casilla del diagrama localizado por el lector y permite reconstruir la posición en FEN para su análisis posterior.
- Creación de bases de datos de posiciones a partir de material impreso: procesar páginas escaneadas de colecciones de problemas o partidas y extraer las posiciones automáticamente.
- Herramientas de accesibilidad: convertir diagramas impresos en texto FEN legible por lectores de pantalla o por motores de ajedrez.
- Integración en flujos de entrenamiento de jugadores: extraer posiciones de libros de ejercicios para generar baterías de problemas en formato digital.
- Verificación de diagramas en editoriales: comprobar automáticamente que las posiciones impresas en un manuscrito coinciden con las previstas.
- Procesamiento por lotes en servidores sin GPU: al ser un ONNX de 0,6 MB y ejecutarse en CPU en milisegundos, permite digitalizar grandes volúmenes de páginas con coste mínimo.
- Aplicaciones de OCR especializado en ajedrez: combinado con el lector de rejilla de Odran, forma un pipeline completo de imagen a FEN.

## Benchmarks y rendimiento

La model card solo reporta un dato de precisión:

| Metrica | Valor |
|---|---|
| Precisión por casilla en tableros sintéticos de validación | 98,7 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros clasificadores de casillas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es de 0,6 MB en ONNX y está pensado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier equipo, incluidos dispositivos de gama baja y entornos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en el pipeline de Odran; no se documentan otros formatos (GGUF, vLLM, Ollama, TGI).
- Latencia y throughput: unos pocos milisegundos por diagrama en CPU, según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. No disponible.

## Limitaciones y advertencias

- Solo clasifica casillas de 32×32 en escala de grises; no localiza la rejilla ni reconstruye el FEN por sí solo (eso lo hace el lector de Odran).
- Los escaneos antiguos de baja calidad quedan por debajo del umbral de confianza del lector y se dejan como imagen, por lo que no se digitalizan.
- La precisión del 98,7 % se midió en tableros sintéticos; el rendimiento en escaneos reales puede diferir y no se reporta.
- La licencia AGPL-3.0-or-later es copyleft: el uso comercial en productos distribuidos o en servicios en red puede exigir liberar el código, salvo la excepción de plug-in de Odran.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no genera texto.
- No se especifican la arquitectura interna, el número de parámetros ni el proceso de entrenamiento (épocas, tamaño del dataset), lo que dificulta evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/odran-ai/chess-squares
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

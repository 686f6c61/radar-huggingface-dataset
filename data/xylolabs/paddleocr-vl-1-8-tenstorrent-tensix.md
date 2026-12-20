# Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix

## Resumen

PaddleOCR-VL-1.8-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del modelo PaddleOCR-VL-1.8, un VLM especializado en OCR y parsing de documentos de aproximadamente 0,9B de parámetros. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., a partir del checkpoint oficial de PaddlePaddle (revisión `7ce6ff8e4aac`).

El paquete incluye dos variantes: `bfp8-packed/` (1,53 GB) y `bfp4-packed/` (1,40 GB), con 237 matrices lineales empaquetadas en formatos `bfloat8_b` y `bfloat4_b` propios de la arquitectura Tensix. Las embeddings, la LM head, los MLP de visión de ancho 4304, las normas y los sesgos permanecen en BF16.

Su relevancia radica en que permite ejecutar un modelo de parsing documental de última generación sobre hardware Tenstorrent (Blackhole/Wormhole) con pérdida de precisión medida y documentada, algo poco habitual en el ecosistema open source, donde la cuantización para NPUs alternativas a GPU suele estar menos cubierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM encoder-decoder: vision encoder NaViT + decoder ERNIE-4.5 (transformer) |
| Parametros totales | ~0,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed); embeddings, LM head, MLP de vision (ancho 4304), normas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tile-packed (carpetas `bfp8-packed/` y `bfp4-packed/`), verificables y desempaquetables a BF16 |
| Tamano del repo | 2,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 |

## Arquitectura y entrenamiento

El modelo base es un VLM de ~0,9B orientado a OCR y parsing de documentos, compuesto por un vision encoder NaViT y un decoder ERNIE-4.5. Esta exportación no reentrena el modelo: aplica una cuantización post-entrenamiento (estilo GPTQ, según la herramienta `tensix-bfp-gptq`) que empaqueta 237 matrices lineales en bloques `bfloat8_b` o `bfloat4_b` compatibles con los núcleos Tensix de Tenstorrent. En la variante `bfp4-packed/`, las 126 matrices del decoder de texto usan `bfloat4_b` calibrado con activaciones, mientras que las 111 matrices de visión y conector se mantienen en `bfloat8_b` para preservar calidad.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, pero no se aportan más datos.

## Capacidades

- OCR y parsing de documentos: extracción de texto estructurado a partir de imágenes de páginas, formularios, tablas y documentos escaneados.
- Comprensión imagen-texto: pipeline `image-text-to-text`, con entrada de imagen y salida de texto.
- Razonamiento visual sobre documentos: interpretación de layout, orden de lectura y relaciones entre elementos.
- Soporte multilingüe: la model card del modelo base menciona "broader language coverage", pero no se detalla la lista de idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Digitalización masiva de archivos: procesar lotes de PDFs escaneados y extraer texto estructurado en servidores con aceleradores Tenstorrent, aprovechando el bajo consumo y la densidad de los formatos bfp8/bfp4.
- Extracción de datos de facturas y formularios: el modelo puede identificar campos clave (importes, fechas, emisores) en documentos administrativos y devolverlos en formato estructurado para integrarlos en ERPs.
- Parsing de tablas en informes financieros: reconstruir tablas complejas de estados de cuentas o memorias anuales, manteniendo la relación fila-columna.
- Accesibilidad documental: convertir documentos impresos o imágenes en texto legible para lectores de pantalla, con un modelo de 0,9B que cabe en un único acelerador.
- Indexación para RAG sobre documentos: alimentar pipelines de recuperación aumentada con texto limpio extraído de PDFs, imágenes y escaneos, reduciendo el coste de preprocesado.
- Procesamiento en el borde (edge): desplegar OCR en dispositivos con aceleradores Tenstorrent Wormhole o Blackhole para digitalización local sin depender de la nube.
- Moderación de contenido en imágenes con texto: detectar y transcribir texto incrustado en imágenes enviadas por usuarios para su revisión automática.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización medidas en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) frente a BF16, sobre WikiText-2 (40×512) y texto held-out (40×512):

| Carpeta | Tamano | WikiText-2 KL | Wiki top-1 | Held-out KL | Held top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|
| bfp8-packed | 1,53 GB | 0,014634 | 89,12% | 0,017107 | 90,29% | 0,015870 |
| bfp4-packed | 1,40 GB | 0,486887 | 53,07% | 0,482881 | 52,74% | 0,484884 |

No se han publicado resultados de benchmarks de tareas OCR (por ejemplo, precisión de extracción o F1 en datasets de documentos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto, ya que el destino es hardware Tenstorrent Tensix; el tamaño de los pesos es de 1,53 GB (bfp8) y 1,40 GB (bfp4).
- GPU recomendadas: no disponible para GPU; el hardware objetivo son aceleradores Tenstorrent (Wormhole, Blackhole).
- Compatibilidad con GPU de consumo: no está documentada; el modelo base en BF16 (~0,9B) podría ejecutarse en GPUs de consumo con suficiente VRAM, pero esta exportación está pensada para Tensix.
- Opciones de despliegue: verificación y desempaquetado a BF16 mediante `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`); el despliegue en Tensix se realiza con el stack de Tenstorrent, no documentado en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.8-Tenstorrent-Tensix (este) | ~0,9B | no disponible | Apache-2.0 | Hugging Face, formato Tensix bfp8/bfp4 |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | ~0,9B | no disponible | Apache-2.0 | Hugging Face, BF16 |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros VLM de OCR de ~1B (p. ej. Qwen2-VL-2B, Florence-2) | 0,2B–2B | variable | variable | Hugging Face |

La comparativa con modelos de la misma categoría (VLM de OCR de ~1B) no está respaldada por datos de benchmarks en la información disponible; la única diferencia documentada frente al modelo base es el formato de pesos y las métricas de fidelidad de cuantización.

## Limitaciones y advertencias

- La cuantización bfp4 introduce una degradación notable: KL media de 0,485 y top-1 de ~53% frente a BF16, lo que la hace inadecuada para tareas que requieran alta fidelidad textual; bfp8 es la opción recomendada (KL media 0,016, top-1 ~90%).
- No se han publicado evaluaciones de precisión OCR sobre datasets de documentos para estas variantes cuantizadas; las métricas disponibles son de perplejidad/KL sobre texto, no de calidad de extracción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en OCR: no cuantificado en la información proporcionada; en modelos de este tipo es habitual en documentos de baja calidad o layouts atípicos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente; no está afiliado ni respaldado por Tenstorrent Inc.
- Marcas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.; su mención no implica patrocinio.
- La model card contiene notas TODO del autor sobre la cadena de licencia y el modelo base, lo que indica que algunos metadatos pueden no estar completamente confirmados.
- Contexto máximo e idiomas soportados no están documentados, lo que dificulta planificar despliegues en producción con requisitos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado (arXiv:2612.04209): https://arxiv.org/abs/2612.04209
- Documentación de benchmarks del autor: BENCHMARKS.md, quant_report.json y MANIFEST en el repositorio del modelo.

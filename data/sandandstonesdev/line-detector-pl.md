# sandandstonesdev/line-detector-pl

## Resumen

line-detector-pl es un modelo de segmentación de imagen basado en U-Net desarrollado por sandandstonesdev (Pawel Aksiutowicz) que detecta líneas de texto en escaneos de impresos históricos en polaco. Su función es predecir una máscara de línea base (baseline) sobre la página completa; a partir de esa máscara se recortan las líneas, se enderezan siguiendo la línea base y se pasan al reconocedor `sandandstonesdev/crnn-ocr-pl`. No realiza OCR de extremo a extremo: es un componente intermedio de un pipeline de digitalización.

El modelo tiene 1.684.226 parámetros y se entrenó exclusivamente sobre el conjunto sintético `sandandstonesdev/pl-lines-synth` (renderizados de páginas con máscaras de verdad fundamental). Su relevancia actual es limitada: el F1 declarado en el split de test (0.7803, n=25 páginas) queda muy por debajo de un baseline clásico con OpenCV (0.9739) sobre el mismo conjunto, por lo que el propio autor lo presenta como un trabajo en desarrollo y no como una alternativa competitiva a métodos consolidados.

La ficha describe un modelo de nicho, con licencia MIT, orientado a la digitalización de colecciones bibliotecarias polacas y a la transcripción a gran escala, pero con datos de entrenamiento únicamente sintéticos y una evaluación de muestra muy pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (segmentación de imagen) |
| Parametros totales | 1.684.226 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl (polaco) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint `best.safetensors`, epoch 27) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica de segmentación de imagen, con 1.684.226 parámetros, que recibe una página renderizada o escaneada y devuelve una máscara binaria de líneas base de texto. El entrenamiento se realizó en PyTorch sobre el dataset sintético `sandandstonesdev/pl-lines-synth` (versión 1.0.2, dataset_sha 9d639777…, seed 21450), compuesto por renderizados de páginas con máscaras de verdad fundamental generadas con fuentes de licencia abierta (familia DejaVu, entre otras). El entrenamiento se ejecutó en modo determinista con `device=cuda` y seed 21450; el log de consola registra la fecha 13.12.2026 y el archivo `ocr-v1.0.3`, pero no el modelo de GPU, que según la nota del propietario fue una L40S.

El autor declara explícitamente una laguna de procedencia (provenance gap): los registros de las ejecuciones de evaluación no incluyen campos de entorno (gpu_name, torch, cuda), y el modelo de GPU procede de una nota del propietario y no del log. Además, el subconjunto publicado de `pl-lines-synth` es un "line-level subset"; los renderizados de página completa con máscaras GT usados para entrenar el detector provienen del mismo build y generador, pero no forman parte del conjunto publicado. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Detección de líneas de texto sobre páginas completas mediante predicción de máscara de línea base.
- Segmentación de imagen (tarea `image-segmentation` en el model-index).
- Generación de máscaras utilizables para recorte y enderezado (dewarping) de líneas antes de un reconocedor OCR.
- Integración como primer paso de un pipeline OCR junto a `sandandstonesdev/crnn-ocr-pl`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al polaco (etiqueta `pl`); no hay evidencia de otros idiomas.
- No incluye modo thinking, visión general, audio ni otras capacidades especiales.
- Fuera de alcance declarado: reconocimiento de texto, segmentación de columnas, tablas y gráficos, detección de layout de página, escritura manuscrita y documentos contemporáneos.

## Casos de uso

- Digitalización de impresos históricos polacos: el modelo se usa como primer paso de un pipeline (detección → dewarping → reconocimiento con `crnn-ocr-pl`) para localizar líneas de texto en escaneos de páginas completas antes de pasarlas al reconocedor.
- Recorte y enderezado de líneas: a partir de la máscara de línea base se cortan las líneas y se rectifican siguiendo la línea base, lo que facilita el reconocimiento posterior en páginas con cierta inclinación.
- Procesamiento por lotes de colecciones bibliotecarias: el tamaño reducido (1,68 M de parámetros) permite ejecutar la detección sobre grandes volúmenes de páginas con requisitos de hardware modestos.
- Evaluación comparativa de métodos de detección de líneas: sirve como referencia para medir la brecha frente a baselines clásicos como OpenCV sobre el conjunto `pl-lines-synth`.
- Investigación en OCR histórico: útil como componente reproducible (seed, sha256 de pesos y dataset documentados) en experimentos de pipelines OCR para polaco.
- Prototipado de pipelines de transcripción a gran escala: al ser un modelo pequeño y con licencia MIT, se puede integrar en prototipos de digitalización sin restricciones de licencia comercial.
- No es adecuado para OCR de extremo a extremo ni para documentos contemporáneos, manuscritos o páginas con tablas y gráficos, según el propio autor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| B3 — deteccion de lineas (split test, n=25 paginas) | F1 | 0.7803 |
| B3 — baseline OpenCV (mismo conjunto) | F1 | 0.9739 |

El autor advierte de que la muestra de 25 páginas es pequeña y está sujeta a alta varianza, y que el resultado no es comparable con métodos maduros. Los números provienen del run B3 (`metrics.json`, archivo `ocr-v1.0.3`, 13.12.2026, checkpoint 1:1 con los pesos publicados). El conjunto de evaluación PPE-v1 es eval-only y sus imágenes no se publican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 1,68 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones oficiales; el entrenamiento se realizó en una NVIDIA L40S según nota del propietario (no registrada en el log).
- Cabe en GPU consumer: sí, por tamaño (1,68 M de parámetros); no se especifican modelos concretos.
- Opciones de despliegue: no disponible; al ser un modelo U-Net en safetensors, el despliegue típico sería mediante PyTorch, pero no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F1 B3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| line-detector-pl | 1.684.226 | no aplica | 0.7803 (n=25) | MIT | Hugging Face |
| Baseline OpenCV (pipeline clásico) | no aplica | no aplica | 0.9739 (mismo conjunto) | según OpenCV | OpenCV |
| Otros detectores de líneas U-Net para OCR histórico | no disponible | no aplica | no disponible | no disponible | no disponible |

El único comparable con datos en la información disponible es el baseline clásico de OpenCV, que supera al modelo en 0,1936 puntos de F1 sobre el mismo conjunto. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Rendimiento inferior al baseline clásico: F1 de 0.7803 frente a 0.9739 con OpenCV en el mismo conjunto; el autor lo declara no competitivo.
- Evaluación con muestra muy pequeña (n=25 páginas) y alta varianza; el resultado no es comparable con métodos maduros.
- Datos de entrenamiento exclusivamente sintéticos: los escaneos reales quedan fuera de la distribución de entrenamiento.
- Modos de error típicos: líneas cortadas en los bordes de página, páginas muy inclinadas o con iluminación desigual, y gráficos que interfieren en la máscara.
- No realiza OCR: no lee el contenido; depende del reconocedor `crnn-ocr-pl` y carece de valor de uso fuera del pipeline.
- Fuera de alcance: segmentación de columnas, tablas y gráficos, detección de layout, escritura manuscrita y documentos contemporáneos.
- Solo polaco; no hay evidencia de soporte para otros idiomas.
- Laguna de procedencia declarada: los registros de evaluación no incluyen campos de entorno (GPU, versión de torch, CUDA); el modelo de GPU procede de una nota del propietario.
- El subconjunto publicado del dataset es line-level; los renderizados de página usados para entrenar el detector no forman parte del conjunto publicado.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el modelo no está validado para producción.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de máscaras incorrectas que degraden el pipeline posterior.

## Enlaces

- Hugging Face: https://huggingface.co/sandandstonesdev/line-detector-pl
- Dataset de entrenamiento: https://huggingface.co/datasets/sandandstonesdev/pl-lines-synth
- Reconocedor asociado: https://huggingface.co/sandandstonesdev/crnn-ocr-pl
- Fuente de escaneos de evaluación: https://polona.pl
- Perfiles citados en agradecimientos: https://github.com/kwikiel/, https://github.com/PiotrStyla/, https://github.com/Elwenor, https://github.com/LoIlita, https://github.com/Maggio333, https://github.com/slayerlabs

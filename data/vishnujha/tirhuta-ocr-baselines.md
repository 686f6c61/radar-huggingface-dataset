# vishnujha/tirhuta-ocr-baselines

## Resumen

`vishnujha/tirhuta-ocr-baselines` es un repositorio de checkpoints de referencia para OCR histórico de escritura tirhuta (también llamada mithilakshar), la escritura histórica empleada para lenguas como el maithili y el sánscrito. Lo publica el usuario `vishnujha` el 25 de diciembre de 2026 y agrupa cinco sistemas de línea base entrenados y evaluados sobre un conjunto de test bloqueado de 74 muestras: CRNN v1 sin relleno, CRNN v1 con escala fijada, CRNN v2, HTR-VT y HTR-ViTRNN.

El propósito del repositorio no es el despliegue en producción, sino la reproducibilidad científica y la comparación de referencia: el propio autor indica que para OCR real de manuscritos se utilicen los modelos insignia de su colección (con CER entre el 36,36 % y el 47,59 %), mientras que estas líneas base presentan CER entre el 89,84 % y el 50,27 %. Su interés radica en documentar el suelo de rendimiento de paradigmas clásicos (CTC con CRNN, ViT+CTC e híbridos ViT+RNN+CTC) antes de pasar a modelos basados en visión-lenguaje.

El repo ocupa 0,4 GB, usa la licencia Apache 2.0 y se etiqueta como pipeline `image-to-text`, con idiomas `mai` y `sa`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco checkpoints con paradigmas distintos: CRNN (CNN + RNN + CTC), HTR-VT (ViT + CTC) y HTR-ViTRNN (hibrido ViT + RNN + CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maithili (`mai`) y sanscrito (`sa`) en escritura tirhuta / mithilakshar |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (distribuido con `infer_baselines.py` y descarga mediante `hf download`) |

## Arquitectura y entrenamiento

El repositorio reúne tres familias de arquitectura. La familia CRNN sigue el esquema clásico convolucional-recurrente con pérdida CTC, con dos variantes de vocabulario: v1 con 73 caracteres y v2 con 77 caracteres, y dos configuraciones de entrenamiento para v1 (27k y 38k pasos o muestras, según la tabla del autor). HTR-VT plantea un enfoque zero-shot de ViT con CTC sobre el vocabulario v2. HTR-ViTRNN es un híbrido ViT + RNN con CTC que decodifica en modo greedy.

No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO; estos modelos no emplean alineamiento por preferencias, sino entrenamiento supervisado con CTC. Sí se documenta el detalle metodológico relevante de cada checkpoint: el valor de `pad_y` bloqueado en la evaluación (0,0 o 0,4 según la variante), que afecta drásticamente al resultado y explica por qué CRNN v1 sin relleno cae al 89,84 % de CER mientras que la misma arquitectura con escala fijada baja al 60,96 %.

## Capacidades

- Reconocimiento óptico de texto de líneas de manuscrito impreso o escrito en escritura tirhuta / mithilakshar.
- Transcripción a texto Unicode en maithili y sánscrito (etiquetas `mai` y `sa`).
- Decodificación CTC greedy en todos los checkpoints, con decodificación beam-4 documentada para CRNN en la tabla de referencia (59,46 % de Exact en la variante con escala fijada).
- Soporte de dos vocabularios: v1 con 73 caracteres y v2 con 77 caracteres.
- Inferencia mediante script propio (`infer_baselines.py`) con selección de modelo por línea de comandos (`--model`).
- No dispone de tool calling, function calling, modo thinking, capacidades de agente ni multimodalidad más allá de imagen a texto.

## Casos de uso

- Reproducción de resultados de publicación: ejecuta cada checkpoint con el `pad_y` bloqueado indicado en la tabla y el conjunto de test de 74 muestras para verificar las cifras de CER y WER publicadas.
- Línea base de comparación en nuevos experimentos: sirve como referencia inferior al evaluar arquitecturas modernas (TrOCR, SVTRv2, PARSeq o modelos visión-lenguaje) sobre el mismo conjunto bloqueado.
- Investigación sobre robustez de CTC: mide el efecto del padding de altura (`pad_y` 0,0 frente a 0,4) sobre el CER, útil para diseñar protocolos de preprocesado de imágenes históricas.
- Docencia y formación en HTR: ilustra la diferencia práctica entre CRNN con CTC, ViT con CTC y arquitecturas híbridas en un caso real de escritura de bajos recursos.
- Estudio de vocabulario y expansión de alfabeto: compara la mejora de CRNN v1 (73 caracteres) a CRNN v2 (77 caracteres), de 60,96 % a 55,08 % de CER, para decidir la cobertura de caracteres de un sistema nuevo.
- Auditoría de conjuntos de datos de escrituras históricas: los checkpoints permiten detectar imágenes anómalas o mal etiquetadas en el conjunto bloqueado cuando el error es desproporcionado respecto al resto.
- Análisis de coste computacional en CPU: los modelos CRNN y SVTR pueden ejecutarse sin GPU y servir para estimar el coste mínimo de un pipeline de digitalización archivística.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test histórico bloqueado con `N = 74` muestras, tal como los publica el autor:

| CLI (`--model`) | Paradigma | Vocab | `pad_y` | CER real (%) | CER sin espacios (%) | WER (%) | Exact (%) |
|---|---|---|---|---|---|---|---|
| `crnn_v1_unpadded` | CTC | v1 (73 chars) | 0.0 | 89.84 | 89.19 | 106.58 | 1.35 |
| `crnn_v1_scalefixed` | CTC | v1 (73 chars) | 0.4 | 60.96 | 59.46 | 76.32 | 28.38 |
| `crnn_v2` | CTC | v2 (77 chars) | 0.0 | 55.08 | 53.51 | 64.47 | 39.19 |
| `htrvt` | ViT+CTC | v2 (77 chars) | 0.4 | 56.15 | 55.68 | 67.11 | 33.78 |
| `htrvitrnn` | Hibrido+CTC | v2 (77 chars) | 0.4 | 50.27 | 47.03 | 60.53 | 45.95 |

Para contexto, el autor cita en la misma model card sus modelos insignia con CER inferior: Top-4 MBR Ensemble (36,36 %), Qwen3-VL-8B LoRA (42,78 %), TrOCR-Base (45,99 %, con 59,46 % de Exact en beam-4), SVTRv2 (46,52 %) y PARSeq (47,59 %).

## Requisitos de hardware

- VRAM: no disponible de forma explícita; por el tamaño del repo (0,4 GB para cinco checkpoints) los pesos son ligeros y compatibles con inferencia en CPU.
- GPU recomendadas: no disponibles en la información proporcionada; los checkpoints CRNN, ViT y ViTRNN pueden ejecutarse en GPU de consumo (por ejemplo, RTX 4090 o inferiores), aunque no se especifican cifras oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM.
- Opciones de despliegue: el repositorio distribuye un script propio de inferencia (`infer_baselines.py`) con dependencias `torch`, `torchvision`, `opencv-python`, `aksharamukha` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | CER (%) | Paradigma | Licencia | Fuente |
|---|---|---|---|---|
| Top-4 MBR Ensemble | 36.36 | Ensemble + MBR | no disponible (misma colección) | Colección `tirhuta-mithilakshar-historical-ocr-suite` |
| Qwen3-VL-8B LoRA | 42.78 | Modelo visión-lenguaje con LoRA | no disponible en esta ficha | `vishnujha/qwen3-vl-8b-tirhuta-ocr-lora` |
| TrOCR-Base | 45.99 | Transformer encoder-decoder | no disponible en esta ficha | `vishnujha/trocr-base-tirhuta-ocr` |
| SVTRv2 | 46.52 | CTC ligero | no disponible en esta ficha | `vishnujha/svtrv2-tirhuta-ocr` |
| PARSeq | 47.59 | CTC con modelado de lenguaje implícito | no disponible en esta ficha | `vishnujha/parseq-tirhuta-ocr` |
| HTR-ViTRNN (este repo) | 50.27 | ViT + RNN + CTC | Apache 2.0 | este repositorio |
| CRNN v2 (este repo) | 55.08 | CRNN + CTC | Apache 2.0 | este repositorio |

## Limitaciones y advertencias

- Los checkpoints son de referencia archivística; el propio autor desaconseja su uso para OCR real y recomienda los modelos insignia de la colección.
- El CER es muy alto: entre 50,27 % y 89,84 %, con un Exact de solo 1,35 % a 45,95 %. En la práctica, la transcripción no es utilizable sin corrección humana.
- El resultado depende críticamente de `pad_y`: `crnn_v1_unpadded` con `pad_y=0.0` obtiene 89,84 % de CER, mientras que con escala fijada (`0.4`) obtiene 60,96 %. Reutilizar mal este parámetro invalida cualquier comparación.
- El conjunto de evaluación es muy pequeño (`N = 74` muestras); las diferencias de décimas de CER no son estadísticamente significativas.
- Solo cubre dos idiomas (`mai`, `sa`) y una escritura (tirhuta / mithilakshar); no hay capacidades plurilingües generales.
- No se especifica el origen, la licencia ni la composición exacta de los datos de entrenamiento; la licencia Apache 2.0 del repo no necesariamente cubre los datos originales de los manuscritos.
- La decodificación es CTC greedy en la mayoría de variantes, lo que penaliza aún más la precisión en clases con caracteres visualmente similares.
- No se documentan sesgos lingüísticos concretos ni métricas por clase; no disponible información sobre robustez a ruido, manchas o degradaciones del papel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishnujha/tirhuta-ocr-baselines
- Colección OCR histórico tirhuta: https://huggingface.co/collections/vishnujha/tirhuta-mithilakshar-historical-ocr-suite
- Qwen3-VL-8B LoRA para tirhuta: https://huggingface.co/vishnujha/qwen3-vl-8b-tirhuta-ocr-lora
- TrOCR-Base para tirhuta: https://huggingface.co/vishnujha/trocr-base-tirhuta-ocr
- SVTRv2 para tirhuta: https://huggingface.co/vishnujha/svtrv2-tirhuta-ocr
- PARSeq para tirhuta: https://huggingface.co/vishnujha/parseq-tirhuta-ocr
- Conjunto de datos y benchmark bloqueado: https://huggingface.co/datasets/vishnujha/tirhuta-mithilakshar-historical-ocr
- Repositorio de referencia: no disponible (no se ha enlazado un paper ni un repositorio GitHub en la información proporcionada)

# SonNX24042005/mdgt-edge-fingerprint

## Resumen

`mdgt-edge-fingerprint` es un repositorio de Hugging Face que contiene dos modelos de reconocimiento e identificación de huellas dactilares basados en la arquitectura MDGT (Dynamic Graph Transformer sin minucias), descrita en el artículo *Accelerating large-scale fingerprint identification using minutiae-free dynamic graph transformers* (IEEE Signal Processing Letters, 2026). Lo publica el usuario SonNX24042005 y su objetivo es ofrecer un pipeline de identificación de huellas listo para dispositivos de borde (edge), con pesos en PyTorch, ONNX FP32 y ONNX INT8, además del código de inferencia, evaluación y preprocesado.

El modelo principal, `c3_p16wide_clean`, combina un backbone ViT-S/16 con un transformer de grafos sobre tokens seleccionados dinámicamente (TRAM) y un grafo kNN con capas GAT y codificación posicional relativa (RPE), produciendo un embedding de 256 dimensiones normalizado L2. Tiene 20,39 millones de parámetros, entrada de imagen en escala de grises de 224 × 224 y está entrenado sin usar FVC2002 ni FVC2004 Set A, por lo que las métricas sobre esos conjuntos son una evaluación limpia.

Su relevancia radica en que demuestra que un modelo sin extracción de minucias puede igualar o superar a la variante original con ViT-S/8 y filtros de Gabor (86,71 % frente a 86,30 % de Rank-1 en Set A) con un coste computacional mucho menor: 83,2 ms por imagen en GPU TensorRT FP16 y 269,9 ms en CPU con ONNX INT8 sobre una Jetson Nano de 4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDGT: ViT-S/16 (10 bloques, 196 tokens) + TRAM (K = 64 tokens en capas 3, 7 y 10) + grafo kNN (k = 8) sobre 192 nodos + 2 capas GAT con RPE + pooling de 4 semillas |
| Parametros totales | 20,39 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224 × 224) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 dinámico (ONNX Runtime, solo capas lineales con pesos constantes) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), ONNX FP32 (opset 14), ONNX INT8 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MDGT: un backbone ViT-S/16 procesa la imagen en 196 tokens; en las capas 3, 7 y 10 un módulo TRAM selecciona K = 64 tokens (44 por atención y 20 por rejilla uniforme) que se organizan en un grafo kNN con k = 8 sobre 192 nodos. Dos capas GAT con codificación posicional relativa refinan las representaciones y un pooling de 4 semillas genera el embedding final de 256 dimensiones, normalizado L2. El preprocesado (`preprocess.wide_view`) localiza el centro de la huella con Otsu, recorta un cuadrado de 448 × 448 px alrededor del centro y lo reduce a 224 × 224 mediante interpolación bilineal; no usa filtros de Gabor ni reescalado a 200 ppi.

El entrenamiento se realizó sobre NIST SD300a, SD302a, SD302b, FVC2000 Set A y B y FVC2004 Set B (41.129 imágenes, 11.360 dedos), excluyendo FVC2002 y FVC2004 Set A. Se inicializó el backbone desde `timm/vit_small_patch16_224.dino` y se entrenó en dos fases con muestreo P × K por lotes de múltiples sensores, triplet batch-hard (margen 0,3) más ArcFace dinámico (escala 30, margen 0,3), aumentos geométricos (±25° de rotación, escalado y desplazamiento), AdamW con tasas diferenciadas y EMA de 0,9995. La primera fase duró 20.000 iteraciones (P × K = 48 × 2) y la segunda 6.000 iteraciones (P × K = 32 × 2) con cuotas por dataset. El coste total fue de aproximadamente 1 h 45 min en una RTX A4000 de 16 GB.

## Capacidades

- Generación de embeddings de huella dactilar de 256 dimensiones normalizados L2, aptos para búsqueda por similitud coseno.
- Identificación 1:N y verificación 1:1 mediante comparación de embeddings.
- Reconocimiento sin extracción de minucias, lo que simplifica el pipeline y reduce dependencias.
- Ejecución en dispositivos de borde: exportación a ONNX opset 14 y TensorRT 8.2, con variante INT8 dinámica para CPU.
- Preprocesado integrado que localiza el centro de la huella y normaliza el recorte, reutilizable junto con un modelo PAD que use un recorte de 287 px.
- No dispone de tool calling, capacidades de agente, multilingüismo, visión general ni modo de razonamiento; su alcance es exclusivamente biométrico.

## Casos de uso

- Verificación de identidad en terminales de acceso: el modelo genera un embedding de 256 dimensiones y se compara por coseno contra la plantilla almacenada del usuario; los 83,2 ms en GPU TensorRT FP16 y 269,9 ms en CPU INT8 lo hacen viable en lectores de borde.
- Identificación 1:N en sistemas de control de asistencia o acceso a edificios: con un gallery de plantillas precomputadas, el modelo permite búsqueda por similitud en milisegundos por consulta en hardware modesto.
- Autenticación en dispositivos móviles o embebidos: la variante ONNX INT8 con 269,9 ms por imagen en CPU de 4 hilos y 20,39 millones de parámetros permite desplegar en SoCs sin GPU dedicada.
- Integración con detección de vida (PAD): el recorte de 448 px comparte el centro y el nivel de fondo con el paso de recorte de un modelo PAD de 287 px, por lo que ambos pueden calcular el preprocesado una sola vez.
- Evaluación de calidad de capturas: la distancia coseno entre el embedding de una captura y la plantilla de referencia sirve como señal para descartar lecturas de baja calidad antes de una decisión final.
- Investigación en biometría sin minucias: el repositorio incluye `infer.py`, `evaluate_fvc.py` y la definición del modelo, lo que facilita reproducir las métricas FVC y comparar variantes de backbone o de selección de tokens.
- Sistemas de registro civil o control fronterizo con galerías grandes: el modelo está pensado para identificación a gran escala, aunque el repositorio no publica métricas específicas de escalado más allá de FVC.

## Benchmarks y rendimiento

Resultados sobre FVC (protocolo del repositorio: gallery = imagen 1, probe = imágenes 2-8; Set A = FVC2002 + FVC2004 Set A; Set B = FVC2002 Set B):

| Fichero | Set A R1 | Set A R5 | Set A EER | Set B R1 | Set B EER |
|---|---:|---:|---:|---:|---:|
| `c3_p16wide_clean.pt` | 86,71 % | 96,52 % | 4,76 % | 96,07 % | 3,27 % |
| `c3_p16wide_clean.onnx` | 86,71 % | 96,54 % | 4,76 % | 96,07 % | 3,27 % |
| `c3_p16wide_clean_int8.onnx` | 86,59 % | 96,48 % | 4,76 % | 96,07 % | 3,32 % |

Por base de datos (`.pt`, R1 / EER): FVC2002 DB1 94,29 % / 2,93 %, DB2 95,00 % / 3,24 %, DB3 67,86 % / 8,67 %, DB4 88,57 % / 3,86 %; FVC2004 DB1 91,71 % / 3,54 %, DB2 87,29 % / 6,68 %, DB3 90,71 % / 3,39 %, DB4 78,29 % / 5,75 %.

Comparativa con variantes entrenadas con los mismos datos limpios (Set A, R1 / EER):

| Variante | Entrada | Set A R1 / EER |
|---|---|---|
| Arquitectura original (ViT-S/8, 784 tokens) | Gabor, 200 ppi | 86,30 % / 4,61 % |
| ViT-S/16, recorte 287 px | Recorte de PAD | 82,89 % / 5,70 % |
| `c3_p16wide_clean` (ViT-S/16, recorte 448 px) | Recorte ancho alrededor del centro PAD | 86,71 % / 4,76 % |

Latencia en Jetson Nano 4 GB (TensorRT 8.2.1.8, ONNX Runtime 1.23.2, batch 1, ms por imagen):

| | GPU TensorRT FP16 | CPU 4 hilos ONNX FP32 | CPU 4 hilos ONNX INT8 |
|---|---:|---:|---:|
| Solo el modelo | 83,2 | 375,2 | 269,9 |
| Pipeline completo (PAD → decodificación → recorte 448 → MDGT) | 145,1 | 546,1 | 430,8 |

La variante original ViT-S/8 + Gabor en la misma máquina tarda 380 ms en GPU y 1.320 ms en CPU INT8 solo para el modelo, y 483 ms / 1.506 ms con el pipeline completo.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB para inferencia en FP32 con batch 1, dado el tamaño de 20,39 millones de parámetros (unos 82 MB en pesos FP32) y una entrada fija de 224 × 224. La variante INT8 reduce el peso a aproximadamente 20 MB.
- GPU recomendadas: cualquier GPU con soporte TensorRT 8.2 o superior, incluida la RTX A4000 de 16 GB usada para el entrenamiento y la Jetson Nano de 4 GB usada para las pruebas de latencia. No se publican mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe con holgura en cualquier GPU de consumo actual por tamaño de memoria; no se han publicado tiempos concretos en esas tarjetas.
- Despliegue: PyTorch (`.pt`), ONNX Runtime (FP32 e INT8), TensorRT 8.2 (con el grafo ONNX ya plegado y reescrito para evitar operadores problemáticos en TensorRT 8.2). No se menciona soporte para vLLM, llama.cpp ni Ollama, que no aplican a un modelo de visión.
- Latencia y throughput: 83,2 ms por imagen en GPU TensorRT FP16 y 269,9 ms en CPU de 4 hilos con ONNX INT8 sobre Jetson Nano; el pipeline completo con PAD, decodificación y recorte sube a 145,1 ms y 430,8 ms respectivamente. No se publica throughput para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Set A R1 / EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `c3_p16wide_clean` (este repo) | 20,39 M | 224 × 224, recorte 448 px | 86,71 % / 4,76 % | no disponible | Hugging Face, PyTorch + ONNX FP32/INT8 |
| MDGT original (ViT-S/8 + Gabor) | no disponible (backbone ViT-S/8, 784 tokens) | 200 ppi con Gabor | 86,30 % / 4,61 % | no disponible | Reentrenado en este repo como `mdgt-fingerprint-vits8` |
| ViT-S/16 con recorte 287 px | no disponible | recorte de PAD | 82,89 % / 5,70 % | no disponible | Variante interna del mismo entrenamiento |

No se dispone de datos de otros modelos de reconocimiento de huellas comparables en la información proporcionada.

## Limitaciones y advertencias

- Rotación de la huella: el modelo tolera hasta unos 30° (Set A R1 83,71 % a 30°, 74,25 % a 45°, 39,18 % a 60° y 7,04 % a 90°), porque el entrenamiento solo aplica rotaciones de ±25°. La variante con Gabor falla del mismo modo, por lo que RPE y los filtros de Gabor no aportan invariancia a la rotación.
- Evaluación limitada a FVC: no se ha evaluado en sensores distintos de los de FVC ni en condiciones de campo ajenas a esos conjuntos.
- Métricas de precisión medidas solo en GPU y CPU de servidor; en Jetson Nano únicamente se midió velocidad, no exactitud.
- FVC2002 Set B contiene solo 40 dedos, de modo que diferencias inferiores a un punto de Rank-1 en ese conjunto no son significativas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene contactar con el autor antes de integrarlo en producción.
- El repositorio no incluye código de entrenamiento ni los datos FVC o NIST, lo que dificulta la reproducción completa del entrenamiento.
- Riesgo de falsos positivos y negativos propio de cualquier sistema biométrico: las tasas EER de 3,27 % a 4,76 % en FVC implican que no debe usarse como único factor de autenticación en escenarios de alta seguridad.
- El modelo no es un modelo de lenguaje ni tiene capacidades de razonamiento, tool calling o multilingüismo; cualquier uso fuera de la biometría de huellas dactilares no está soportado.

## Enlaces

- Hugging Face: https://huggingface.co/SonNX24042005/mdgt-edge-fingerprint
- Artículo de referencia: *Accelerating large-scale fingerprint identification using minutiae-free dynamic graph transformers*, IEEE Signal Processing Letters, 2026 (no se proporciona DOI ni URL en la información disponible)
- Repositorio de código incluido en el propio repo de Hugging Face: `code/infer.py`, `code/evaluate_fvc.py`, `code/preprocess.py`, `code/mdgt/`, `code/requirements.txt`
- Resultados originales: `c3_p16wide_clean/results/` dentro del repositorio de Hugging Face

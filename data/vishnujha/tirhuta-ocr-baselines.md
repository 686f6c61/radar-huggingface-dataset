# vishnujha/tirhuta-ocr-baselines

## Resumen

`vishnujha/tirhuta-ocr-baselines` es un repositorio de checkpoints de referencia para OCR de manuscritos historicos en escritura tirhuta (mithilakshar), utilizado para maithili y sanscrito. Lo publica el usuario vishnujha el 25 de diciembre de 2026 con licencia Apache 2.0 y un pipeline de `image-to-text`.

El repositorio no contiene un unico modelo, sino cinco lineas base archivadas: CRNN v1 (unpadded y scale-fixed), CRNN v2, HTR-VT y HTR-ViTRNN. El autor las delimita explicita y repetidamente como material de reproducibilidad cientifica y comparacion de benchmarks; recomienda no usarlas como solucion productiva y remite a modelos mas recientes de su coleccion (`Qwen3-VL-8B LoRA`, `TrOCR-Base`, `SVTRv2`, `PARSeq` y un ensemble MBR Top-4 con 36,36 % CER) para OCR real.

Su relevancia es acotada pero concreta: documenta una tarea de HTR historico de bajos recursos sobre un conjunto de test bloqueado de N = 74 con CER entre 50,27 % y 89,84 %, y sirve como linea base reproducible para evaluar mejoras posteriores en la misma escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 5 lineas base: CRNN con CTC (v1 y v2), HTR-VT (ViT + CTC) e HTR-ViTRNN (hibrido + CTC) |
| Parametros totales | no disponible (el conjunto de checkpoints ocupa 0,4 GB en el repositorio) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto; la entrada es un recorte de imagen, no una secuencia de tokens) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch en el repositorio |
| Idiomas soportados | maithili (`mai`) y sanscrito (`sa`) en escritura tirhuta / mithilakshar |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (checkpoints; no se declara safetensors ni GGUF). El repositorio incluye `infer_baselines.py` y la descarga se hace con `hf download` |

Vocabulario declarado por checkpoint: v1 con 73 caracteres y v2 con 77 caracteres. Valores de `pad_y` bloqueados en evaluacion: 0.0 para `crnn_v1_unpadded` y `crnn_v2`; 0.4 para `crnn_v1_scalefixed`, `htrvt` y `htrvitrnn`.

## Arquitectura y entrenamiento

Se archivan tres familias de arquitectura de reconocimiento de texto: CRNN (red convolucional recurrente con decodificacion CTC), HTR-VT (Vision Transformer con cabeza CTC) y HTR-ViTRNN (hibrido convolucional/recurrente con CTC). No hay en la informacion disponible un modelo generativo grande ni un transformer decoder, ni tampoco rasgos de decodificacion especulativa o atencion lineal.

Los nombres de los checkpoints indican volumen de entrenamiento y regimen: CRNN v1 con 27k ejemplos y CRNN v2 con 38k, ambos en el conjunto S2; HTR-VT evaluado en regimen zero-shot sobre S1; HTR-ViTRNN con decodificacion greedy sobre S1. No se detallan la composicion del dataset, el numero de tokens ni el uso de RLHF/DPO, que no son aplicables a este tipo de modelo. La evaluacion se hizo sobre un conjunto de test historico bloqueado de N = 74. El propio autor advierte que estos modelos son referencia cientifica y que para OCR real existen modelos mas precisos en la coleccion del mismo autor.

## Capacidades

- Reconocimiento de texto en imagen (image-to-text) sobre recortes de manuscritos historicos en escritura tirhuta / mithilakshar.
- Transcripcion en maithili (`mai`) y sanscrito (`sa`) usando alfabeto tirhuta; el vocabulario de salida es de 73 caracteres (v1) o 77 (v2).
- Transcripcion a nivel de akshara o de linea, con metricas CER, CER sin espacios (NoSp) y WER.
- Inferencia por linea de comando via `infer_baselines.py` con seleccion de checkpoint mediante `--model`.
- Integracion en canalizaciones de evaluacion y comparacion de benchmarks; el repositorio esta pensado para reproducibilidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision generalista.

## Casos de uso

- Reproduccion de resultados de articulo: ejecutar `infer_baselines.py` con los cinco checkpoints sobre el conjunto de test bloqueado de N = 74 para reconstruir la tabla 1 del articulo y verificar cifras (de 89,84 % CER en CRNN v1 unpadded a 50,27 % en HTR-ViTRNN).
- Comparacion de lineas base para nuevas investigaciones: usar estos CER como suelo de comparacion al evaluar modelos como `TrOCR-Base` (45,99 % CER) o `SVTRv2` (46,52 % CER) sobre el mismo test.
- Estudio de impacto de la normalizacion de escala y del relleno (`pad_y` 0.0 frente a 0.4): la diferencia entre `crnn_v1_unpadded` (89,84 % CER) y `crnn_v1_scalefixed` (60,96 % CER) sirve como control experimental documentado.
- Analisis de errores en OCR historico: comparar salidas de CRNN con CTC frente a ViT+CTC e hibridos ViT+RNN para caracterizar que fallos son atribuibles al paradigma arquitectonico.
- Preservacion digital de archivo a escala piloto: transcribir lotes pequenos de documentos tirhuta con `htrvitrnn` y revisar manualmente, aceptando la limitacion de calidad (50,27 % CER) solo en tareas de indexacion y busqueda aproximada.
- Docencia y experimentacion con CTC: el repositorio ofrece un baseline ligero y ejecutable en CPU para practicas de entrenamiento y evaluacion de CRNN/CTC sobre alfabetos de bajos recursos.
- Validacion de canalizaciones de preprocesado: comprobar que el recorte, la binarizacion y el escalado de imagenes producen CER coherentes antes de pasar a modelos mas costosos.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test historico bloqueado (`N = 74`). CER y WER en porcentaje; Exact como porcentaje de transcripciones exactas. Menor CER/WER es mejor; mayor Exact es mejor.

| CLI (`--model`) | Sistema (tabla 1 del articulo) | Paradigma | Vocab | `pad_y` | CER (%) | NoSp CER (%) | WER (%) | Exact (%) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `crnn_v1_unpadded` | CRNN v1 (27k, unpadded S2) | CTC | v1 (73) | 0.0 | 89,84 | 89,19 | 106,58 | 1,35 |
| `crnn_v1_scalefixed` | CRNN v1 (27k, scale-fixed S2) | CTC | v1 (73) | 0.4 | 60,96 | 59,46 | 76,32 | 28,38 |
| `crnn_v2` | CRNN v2 (38k, S2) | CTC | v2 (77) | 0.0 | 55,08 | 53,51 | 64,47 | 39,19 |
| `htrvt` | HTR-VT (S1 zero-shot) | ViT+CTC | v2 (77) | 0.4 | 56,15 | 55,68 | 67,11 | 33,78 |
| `htrvitrnn` | HTR-ViTRNN (S1 greedy) | Hibrido+CTC | v2 (77) | 0.4 | 50,27 | 47,03 | 60,53 | 45,95 |

Como referencia, la model card indica que los modelos de la coleccion principal alcanzan 36,36 % CER el ensemble MBR Top-4, 42,78 % `Qwen3-VL-8B LoRA`, 45,99 % `TrOCR-Base`, 46,52 % `SVTRv2` y 47,59 % `PARSeq`. No se publican resultados de benchmarks distintos de estas metricas de OCR.

## Requisitos de hardware

- El repositorio completo ocupa 0,4 GB, lo que corresponde a cinco checkpoints de OCR ligeros; el peso individual de cada uno no esta desglosado en la informacion disponible.
- VRAM estimada: no disponible en la model card; por el tipo de arquitectura (CRNN, ViT base con cabeza CTC) y el tamano del repositorio, la inferencia cabe con holgura en GPU de consumo (8-24 GB) y previsiblemente tambien en GPU de 4-8 GB.
- GPU recomendadas: no se especifican. No se citan A100, H100 ni RTX 4090 en la documentacion; la evaluacion del autor describe modelos alternativos para CPU y GPU, no requisitos de estos baselines.
- Cabe en GPU de consumo: si, por tamano del artefacto, aunque el dato de VRAM exacta no esta publicado.
- Opciones de despliegue: script propio `infer_baselines.py` con PyTorch, torchvision, OpenCV y aksharamukha; descarga de pesos con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | CER (%) | Licencia / disponibilidad | Notas |
|---|---|---:|---|---|
| `vishnujha/tirhuta-ocr-baselines` (HTR-ViTRNN) | Hibrido+CTC, baseline | 50,27 | Apache 2.0, abierto | Solo referencia/reproducibilidad |
| `vishnujha/trocr-base-tirhuta-ocr` | TrOCR-Base | 45,99 | No disponible en la informacion | Recomendado como opcion CPU+GPU de un solo akshara; 59,46 % Exact con Beam-4 |
| `vishnujha/svtrv2-tirhuta-ocr` | SVTRv2 | 46,52 | No disponible en la informacion | Opcion ligera y rapida en CPU/GPU |
| `vishnujha/qwen3-vl-8b-tirhuta-ocr-lora` | VLM 8B con LoRA | 42,78 | No disponible en la informacion | Requiere GPU de 16 GB segun el autor |
| Ensemble MBR Top-4 | Ensemble | 36,36 | No disponible en la informacion | Mejor resultado global del autor; consume GPU de 16 GB |

No hay datos de parametros, contexto ni licencia para los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estos checkpoints son material de archivo y reproducibilidad; el propio autor indica que no deben emplearse para OCR real y remite a modelos de la coleccion principal.
- Calidad baja: CER entre 50,27 % y 89,84 % y Exact entre 1,35 % y 45,95 % en el test bloqueado de N = 74. El WER alcanza el 106,58 %, por encima del 100 %, lo que implica sustituciones e inserciones que exceden el total de palabras de referencia.
- La evaluacion se limita a 74 muestras; las cifras tienen alta incertidumbre estadistica y no deben extrapolarse a volumenes mayores.
- Cobertura linguistica restringida a maithili y sanscrito en tirhuta; no hay indicacion de manejo de otros idiomas ni de texto impreso moderno.
- Sesgos y datos de entrenamiento no documentados: no se detallan la composicion del dataset ni los posibles sesgos de las fuentes manuscritas.
- No se indica el formato de distribucion de cada checkpoint de forma desglosada (no se declara safetensors); conviene revisar los ficheros del repositorio antes de integrarlo.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero la utilidad practica es dudosa por la baja precision.
- No se documentan latencias, requisitos de VRAM ni comportamiento en GPU concretas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/vishnujha/tirhuta-ocr-baselines
- Coleccion principal (modelos recomendados por el autor): https://huggingface.co/collections/vishnujha/tirhuta-mithilakshar-historical-ocr-suite
- Dataset y benchmark bloqueado: https://huggingface.co/datasets/vishnujha/tirhuta-mithilakshar-historical-ocr
- `qwen3-vl-8b-tirhuta-ocr-lora`: https://huggingface.co/vishnujha/qwen3-vl-8b-tirhuta-ocr-lora
- `trocr-base-tirhuta-ocr`: https://huggingface.co/vishnujha/trocr-base-tirhuta-ocr
- `svtrv2-tirhuta-ocr`: https://huggingface.co/vishnujha/svtrv2-tirhuta-ocr
- `parseq-tirhuta-ocr`: https://huggingface.co/vishnujha/parseq-tirhuta-ocr

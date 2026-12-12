# omar-mohamed/device-models

## Resumen

`omar-mohamed/device-models` es un repositorio de artefactos ONNX cuantizados pensados para inferencia en dispositivo (on-device), publicado por el usuario omar-mohamed. No se trata de un modelo único, sino de una colección de conversiones fijadas a versiones concretas ("pinned-upstream") de tres familias de modelos: los reconocedores y detector de PP-OCRv5, el modelo de embeddings multilingual-e5-small y el modelo de chat LFM3-1.7B. Cada artefacto se deriva del fichero original registrado en `manifest.json`, que actúa como tabla autoritativa de URL, SHA-256 y tamaño en bytes.

La relevancia del repositorio reside en su enfoque de ingeniería: no solo convierte los pesos, sino que documenta una matriz de precisión por familia y plataforma (CPU/GPU), aplica puertas de calidad sobre fixtures fijos y mide en hardware real arm64 Android de clase Cortex-A75/A55 con 4 hilos de inferencia. El repositorio ocupa 8,1 GB y contiene 44 ficheros con un total de 3.456.233.109 bytes.

El modelo de chat incluido, LFM3-1.7B, es un decoder de 1,7 mil millones de parámetros cuantizado a int4 (CPU) y q4f16 (GPU) mediante MatMulNBits con cuantización solo de pesos. La política de precisión es explícita: fp32 para detector y clasificador de orientación en CPU, int8 para reconocedores y embeddings, int4 para el decoder de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de grafos ONNX: PP-OCRv5 (detector + reconocedores), PP-LCNet (orientacion), multilingual-e5-small (embeddings), LFM3-1.7B (decoder de chat) |
| Parametros totales | 1,7B en el decoder de chat LFM3-1.7B; no disponible para el resto de componentes |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (QDQ estatico y dinamico), fp16, int4 (MatMulNBits solo pesos), q4f16 |
| Idiomas soportados | Reconocedores OCR para arabe, CJK, cirilico, devanagari, ingles, eslavo, griego, coreano, latin, tamil, telugu y thai; embeddings multilingues (e5-small); idiomas del decoder de chat no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (grafos ONNX Runtime); 44 ficheros, 3.456.233.109 bytes |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte a ONNX pesos upstream ya entrenados. La familia OCR sigue la arquitectura PP-OCRv5 de PaddleOCR, con un detector de cajas de texto, un clasificador de orientacion PP-LCNet y reconocedores por sistema de escritura. La cuantizacion se aplica de forma diferenciada: los reconocedores usan QDQ estatico a int8, mientras que el detector y el clasificador de orientacion se mantienen en fp32 en CPU porque int8 rompe la paridad de cajas y de volteo (100 % de paridad de flip). El modelo de embeddings multilingual-e5-small usa cuantizacion dinamica a int8, ya que el QDQ estatico pierde paridad de coseno.

El decoder de chat LFM3-1.7B se cuantiza con MatMulNBits solo en pesos a int4 para CPU y a q4f16 para GPU; la model card lo describe como un decoder limitado por ancho de banda de memoria. Una innovacion destacable del repositorio es el sistema de puertas de calidad sobre fixtures fijos (recortes de linea y paginas), que valida cada artefacto contra metricas concretas antes de publicarlo, y la documentacion de una limitacion de hardware: ARMv8.0 (clase Cortex-A75/A55) carece de aritmetica fp16 nativa, por lo que los grafos de vision en fp16 pagan sobrecoste de conversiones en el execution provider de CPU y el detector fp16 produjo una sola caja en ese entorno.

## Capacidades

- Reconocimiento optico de caracteres (OCR) en doce sistemas de escritura: arabe, CJK, cirilico, devanagari, ingles, eslavo, griego, coreano, latin, tamil, telugu y thai.
- Deteccion de cajas de texto y clasificacion de orientacion de linea de texto.
- Generacion de embeddings de frases multilingues con multilingual-e5-small.
- Generacion de texto conversacional con el decoder LFM3-1.7B en int4/q4f16.
- Inferencia en dispositivo mediante ONNX Runtime en CPU y GPU.
- No se documenta soporte de tool calling, function calling, agentes, vision multimodal ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en movil: el pipeline PP-OCRv5 (detector fp32 + reconocedores int8) permite extraer texto de facturas, tickets y formularios directamente en el dispositivo, sin enviar imagenes a un servidor.
- Escaneo multilingue en aplicaciones Android: los reconocedores por escritura (arabe, CJK, cirilico, devanagari, etc.) cubren usuarios que alternan alfabetos en un mismo documento, con CER int8 por debajo de 0,015 en todos los casos medidos.
- Correccion de orientacion de capturas: el clasificador PP-LCNet fp16 detecta lineas giradas 180 grados con precision de 1,00000 en el fixture, util en apps de escaneo con camara manual.
- Busqueda semantica local: multilingual-e5-small int8 con coseno 0,99366 frente al original permite indexar y recuperar notas o articulos por significado en el propio dispositivo, sin conexion.
- Asistente conversacional offline: LFM3-1.7B int4 con coincidencia exacta de tokens de 1,00000 frente al upstream q4 sirve para chatbots integrados en apps que deben funcionar sin red y con presupuesto de memoria reducido.
- Clasificacion y enrutado de texto en el borde: los embeddings e5-small permiten tareas de clustering y deteccion de intencion en tiempo real dentro de una app movil.
- Preprocesado OCR en pipelines de servidor: los mismos grafos ONNX pueden ejecutarse en CPU x86 con ONNX Runtime para procesar lotes de imagenes con un consumo de memoria menor que los modelos fp32 originales.

## Benchmarks y rendimiento

Los datos disponibles son puertas de calidad sobre fixtures fijos, no benchmarks academicos (MMLU, HumanEval, GSM8K no estan publicados).

| Modelo | Precision | Tarea | Metrica | Umbral | Resultado |
|---|---|---|---:|---:|---|
| embedding-e5-small | int8 | coseno | 0,99366 | 0,9900 | PASS |
| embedding-e5-small | fp16 | coseno | 1,00000 | 0,9999 | PASS |
| ocr-det-mobile | fp16 | mask_iou | 0,99747 | 0,9900 | PASS |
| ocr-ori | fp16 | accuracy | 1,00000 | 0,9900 | PASS |
| ocr-rec-arabic | int8 | cer | 0,01423 | 0,0200 | PASS |
| ocr-rec-arabic | fp16 | cer | 0,00331 | 0,0050 | PASS |
| ocr-rec-cjk | int8 | cer | 0,00824 | 0,0200 | PASS |
| ocr-rec-cjk | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-cyrillic | int8 | cer | 0,00000 | 0,0200 | PASS |
| ocr-rec-cyrillic | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-devanagari | int8 | cer | 0,00000 | 0,0200 | PASS |
| ocr-rec-devanagari | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-english | int8 | cer | 0,00686 | 0,0200 | PASS |
| ocr-rec-english | fp16 | cer | 0,00046 | 0,0050 | PASS |
| ocr-rec-eslav | int8 | cer | 0,00444 | 0,0200 | PASS |
| ocr-rec-eslav | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-greek | int8 | cer | 0,00063 | 0,0200 | PASS |
| ocr-rec-greek | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-korean | int8 | cer | 0,01268 | 0,0200 | PASS |
| ocr-rec-korean | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-latin | int8 | cer | 0,00861 | 0,0200 | PASS |
| ocr-rec-latin | fp16 | cer | 0,00045 | 0,0050 | PASS |
| ocr-rec-tamil | int8 | cer | 0,00000 | 0,0200 | PASS |
| ocr-rec-tamil | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-telugu | int8 | cer | 0,00063 | 0,0200 | PASS |
| ocr-rec-telugu | fp16 | cer | 0,00000 | 0,0050 | PASS |
| ocr-rec-thai | int8 | cer | 0,00063 | 0,0200 | PASS |
| ocr-rec-thai | fp16 | cer | 0,00000 | 0,0050 | PASS |
| chat-lfm3-1.7b | int4 | chat | token_exact_match vs upstream q4: 1,00000 | 0,9900 | PASS |
| chat-lfm3-1.7b | q4f16 | chat | token_exact_match vs fp32: 0,80000 | 0,8000 | PASS |

Las mediciones de dispositivo se realizaron en hardware arm64 Android clase Cortex-A75/A55 con 4 hilos de inferencia; la model card advierte que los tiempos de host no son representativos. No se publican cifras de latencia o throughput agregadas.

## Requisitos de hardware

- VRAM/RAM: no se publican cifras exactas. El decoder LFM3-1.7B en int4 ocupa aproximadamente 1 GB de pesos (estimacion por tamano de parametros, no confirmada en la model card); los reconocedores OCR y e5-small son de decenas o cientos de MB.
- Plataformas objetivo: dispositivos arm64 Android de clase Cortex-A75/A55 con 4 hilos de inferencia.
- GPU: grafos fp16 para vision y embeddings y q4f16 para el decoder de chat; apto para GPUs moviles con soporte fp16.
- Consumer GPU: no se documenta compatibilidad con GPUs de escritorio (RTX 4090, etc.) en la informacion disponible.
- Despliegue: ONNX Runtime como unico runtime documentado (CPU y GPU execution providers). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Limitacion de hardware: ARMv8.0 no tiene aritmetica fp16 nativa, lo que penaliza los grafos de vision fp16 en CPU y provoco que el detector fp16 generase una sola caja en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B (este repo, int4/q4f16) | 1,7B | no disponible | int4, q4f16 | no disponible | ONNX en este repo |
| PP-OCRv5 (este repo, int8/fp16) | no disponible | no aplica | int8, fp16 | no disponible | ONNX en este repo |
| multilingual-e5-small (este repo) | no disponible | no disponible | int8, fp16 | no disponible | ONNX en este repo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial de ningun artefacto; es imprescindible verificar la licencia de los modelos upstream (PaddleOCR, multilingual-e5, LFM3) antes de produccion.
- El repositorio es una coleccion de conversiones, no un modelo entrenado por el autor; la calidad depende enteramente de los pesos upstream fijados en `manifest.json`.
- El detector y el clasificador de orientacion no admiten int8 en CPU: usar int8 en esos componentes rompe la paridad de cajas y de volteo.
- El detector fp16 en CPU ARMv8.0 produjo una sola caja en las pruebas, por lo que no es apto para ese execution provider.
- La cuantizacion dinamica es obligatoria para e5-small; el QDQ estatico pierde paridad de coseno.
- El decoder de chat q4f16 alcanza solo 0,80000 de coincidencia exacta de tokens frente a fp32, en el limite del umbral; puede degradar respuestas en tareas sensibles.
- No hay informacion sobre sesgos, riesgo de alucinacion ni composicion del dataset de entrenamiento de los modelos upstream en la informacion disponible.
- El contexto maximo del decoder de chat no esta documentado.
- Los tiempos de host no son representativos del rendimiento en dispositivo; las mediciones validas son las de arm64 Android con 4 hilos.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omar-mohamed/device-models
- Artefactos (prefijo de resolucion): https://huggingface.co/omar-mohamed/device-models/resolve/main/
- multilingual-e5-small int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/multilingual-e5-small_int8.onnx
- multilingual-e5-small fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/multilingual-e5-small_fp16.onnx
- Detector OCR movil fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_det_mobile_fp16.onnx
- Clasificador de orientacion fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_textline_ori_fp16.onnx
- Reconocedor arabe int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_arabic_int8.onnx
- Reconocedor arabe fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_arabic_fp16.onnx
- Reconocedor CJK int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_cjk_int8.onnx
- Reconocedor CJK fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_cjk_fp16.onnx
- Reconocedor cirilico int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_cyrillic_int8.onnx
- Reconocedor cirilico fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_cyrillic_fp16.onnx
- Reconocedor devanagari int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_devanagari_int8.onnx
- Reconocedor devanagari fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_devanagari_fp16.onnx
- Reconocedor ingles int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_english_int8.onnx
- Reconocedor ingles fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_english_fp16.onnx
- Reconocedor eslavo int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_eslav_int8.onnx
- Reconocedor eslavo fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_eslav_fp16.onnx
- Reconocedor griego int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_greek_int8.onnx
- Reconocedor griego fp16: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_greek_fp16.onnx
- Reconocedor coreano int8: https://huggingface.co/omar-mohamed/device-models/resolve/main/ocr_rec_korean_int8.onnx

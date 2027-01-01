# zha-chicken/yanwai-v18-edge-bge-uploop

## Resumen

Yanwai v18 Edge BGE UpLoop es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, orientado a la detección de sarcasmo, ciberacoso, hostilidad y análisis pragmático en contextos de seguridad para jóvenes. Se construye sobre el encoder BGE-Small de BAAI (`BAAI/bge-small-zh-v1.5`) mediante una arquitectura de pesos compartidos con bucle ascendente (UpLoop) que expande las 4 capas originales a un equivalente de 6 capas con un coste adicional de solo 22,7 KiB. Convive con más de 33 millones de parámetros totales empaquetados.

El modelo está diseñado específicamente para su despliegue en entornos de borde (edge AI): su variante ONNX cuantizada en INT4 ocupa 16,12 MiB y se ejecuta en `onnxruntime` sobre CPU, incluso mediante WebAssembly (`ort-wasm`). Su relevancia actual radica en que proporciona detección de daño implícito y conversaciones multi-turno con una huella de memoria inferior a 18 MiB, algo poco común en modelos de moderación de contenido multilingüe.

La licencia MIT y la certificación de entrenamiento "fail-closed" con cero filtración de datos de benchmarks lo sitúan como una opción comercialmente limpia para pipelines de moderación. La información disponible no detalla la longitud máxima de contexto soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BGE-Small) con UpLoop de pesos compartidos 4L->6L |
| Parametros totales | 33.140.751 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT-INT4 (SQ-A8W4-b64-sym); PyTorch safetensors completo |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (INT4 QAT) |

## Arquitectura y entrenamiento

El modelo parte del encoder BGE-Small en chino (`BAAI/bge-small-zh-v1.5`), un transformer encoder de 4 capas. Sobre esa base se aplica un mecanismo UpLoop que reutiliza bloques de pesos compartidos para simular una profundidad efectiva de 6 capas (`[L1->L2]x2`, `reuse=13 EXACT`, `dup=0`), consiguiendo una mejora de rendimiento con apenas 22,7 KiB adicionales respecto a la versión de 4 capas. El vocabulario se fija en 10.000 tokens e incluye comillas tipográficas chinas.

La cuantización se realizó mediante Quantization-Aware Training (QAT) en formato INT4 simétrico con activaciones en 8 bits (`SQ-A8W4-b64-sym`), produciendo un artefacto ONNX de 16,12 MiB (14,36 MiB comprimido en gzip). El entrenamiento incorpora datos de licencias permisivas (Apache-2.0, MIT, CC-BY-4.0) y aplica una certificación denominada "fail-closed zero-leakage" sobre 31.067 filas de evaluación, con 0 fugas duras y 0 clones de pinyin. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en chino para detección de sarcasmo (tareas `FGVIrony` y `ToSarcasm`, incluido el subconjunto de *understatement*).
- Detección de ciberacoso y hostilidad (`HateCheck`, `PCR-ToxiCN`, amenazas implícitas, negaciones positivas y lenguaje derogatorio).
- Análisis pragmático de conversaciones multi-turno con ventanas de chat nativas (`predict_chat_window`), sin resumen intermedio por LLM.
- Seguridad para jóvenes (`YOUTH_WATCH`, `WATCH_CHAT_V16`) con tasas de falsos positivos reducidas.
- Extracción de características (`feature-extraction`) mediante el pipeline de transformers.
- Soporte de ejecución en CPU mediante ONNX Runtime y en navegador vía WebAssembly (`ort-wasm 1.20.1`).
- Predicción de eventos o citas completas (`predict(reply=..., context=...)`) y llamadas posicionales con dominio (`domain="event"`).

## Casos de uso

- Moderación de chats juveniles en tiempo real: clasificar mensajes multi-turno con `predict_chat_window` para detectar acoso entre menores sin necesidad de resúmenes de LLM, gracias a sus ventanas nativas por turno.
- Detección de sarcasmo e ironía en foros y comentarios: identificar afirmaciones aparentemente positivas con intención negativa, algo habitual en plataformas chinas.
- Filtrado de ciberacoso en entornos escolares: revisar mensajes en busca de insultos implícitos y amenazas veladas con un modelo de menos de 18 MiB desplegable en servidores modestos.
- Análisis de toxicidad en redes sociales a gran escala: procesar lotes de comentarios en CPU con `onnxruntime` y cuantización INT4, optimizando coste por inferencia.
- Detección de hostilidad en atención al cliente: señalar mensajes abusivos o sarcásticos en conversaciones antes de que escalen a moderadores humanos.
- Sistemas embebidos y aplicaciones navegador: ejecutar el modelo en WebAssembly para moderación local en el cliente sin enviar texto a servidores.
- Sistemas de alerta temprana para protección de menores: desplegar el modelo como clasificador de bajo consumo en pasarelas de mensajería que monitorizan interacciones grupales.

## Benchmarks y rendimiento

| Modelo | Licencia | ONNX | HateCheck-3377 AUC / BalAcc | PCR-499 AUC / F1 (HR) | FGVIrony-1563 AUC (Und) | WATCH_CHAT Acc / F1 (FPR) | YOUTH_WATCH Acc / F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| yanwai-v18-lite | Apache-2.0 | 134,79 MiB | 0,7953 / 70,2 % | 0,7513 / 44,4 % | 0,7343 (0 %) | 90,6 % / 89,7 % (0,0 %) | 92,5 % / 92,4 % |
| yanwai-v18-edge-bge-uploop | MIT | 16,12 MiB | 0,7027 / 64,3 % | 0,7050 / 44,7 % (20,7 %) | 0,7029 (33,3 %) | 90,6 % / 89,8 % (1,6 %) | 87,2 % / 87,1 % |
| yanwai-v18-edge-bge | MIT | 16,10 MiB | 0,7095 / 65,1 % | 0,7064 / 44,5 % (19,5 %) | 0,6872 (33,3 %) | 90,4 % / 89,5 % (1,6 %) | 87,0 % / 86,7 % |

La versión UpLoop obtiene un AUC de 0,7029 en `FGVIrony-1563` (frente a 0,6872 de la versión sin UpLoop), un *HR Rec* del 20,7 % en `PCR-ToxiCN` (récord de la familia para el rango de tamaño) y reduce el FPR de `WATCH_CHAT_V16` al 1,6 %. También registra 100 % en `ident_neutral_nh` de HateCheck y 52,9 % en `threat_norm`.

## Requisitos de hardware

- VRAM estimada para el ONNX INT4: aproximadamente 16 MiB de fichero, con RAM adicional para el runtime de ONNX y kernels (decenas de MiB en CPU).
- La versión PyTorch safetensors con 33 M de parámetros ocupa del orden de 100 MB en memoria en FP32; cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con `onnxruntime`. Para lotes grandes se pueden usar RTX 4090, A100 o H100, aunque es un modelo de borde.
- Cabe en cualquier GPU consumer y también en dispositivos de borde (móviles, navegadores).
- Opciones de despliegue: `onnxruntime` (CPU), `ort-wasm 1.20.1` (WebAssembly), transformers con `trust_remote_code=True`, y `YanwaiStreamEngine v4` como opcional.
- Latencia medida: 40,4 ms de mediana en `ort-wasm`. No hay más datos de throughput disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Tamaño ONNX | Punto fuerte | Disponibilidad |
|---|---:|---|---:|---|---|
| yanwai-v18-edge-bge-uploop | 33,1 M | MIT | 16,12 MiB | Mejor FGVIrony AUC en <18 MiB, HR Rec récord | Hugging Face (0 descargas) |
| yanwai-v18-edge-bge | no disponible | MIT | 16,10 MiB | Mejor HateCheck AUC (0,7095) | Hugging Face |
| yanwai-v18-lite | 134,7 M (aprox. del card) | Apache-2.0 | 134,79 MiB | Mejor rendimiento global, FPR 0 % | Hugging Face |

No se han encontrado modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no está validado en otros idiomas.
- El modelo emite puntuaciones de clasificación, no es un generador; pueden existir sesgos derivados de los datasets de entrenamiento, no detallados.
- Riesgo de falsos positivos y negativos en mensajes ambiguos o de contexto muy largo (longitud máxima de contexto no publicada).
- Aunque el FPR en `WATCH_CHAT_V16` es bajo (1,6 %), no es cero; en producción con moderación automática conviene combinar con revisión humana.
- Licencia MIT permite uso comercial, pero la certificación de entrenamiento es responsabilidad del autor y no auditada de forma independiente en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.
- El modelo requiere `trust_remote_code=True` en transformers por usar código personalizado, lo que implica riesgo de ejecución de código arbitrario.
- No confundir las etiquetas de pensamiento externas con el funcionamiento del modelo; este no tiene modo de razonamiento generativo.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v18-edge-bge-uploop
- Release GitHub: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v18
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Comparativa yanwai-v18-lite: https://huggingface.co/zha-chicken/yanwai-v18-lite
- Comparativa yanwai-v18-edge-bge: https://huggingface.co/zha-chicken/yanwai-v18-edge-bge

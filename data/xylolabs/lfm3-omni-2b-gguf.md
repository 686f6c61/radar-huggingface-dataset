# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la cuantizacion en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por Xylolabs. El modelo base es un modelo omni de 2B de parametros (1.728.801.600 pesos segun los metadatos del Hub) desarrollado por LiquidAI que acepta entradas de texto, imagen, video y audio y produce salida de texto. Esta release concreta empaqueta los pesos en cuantizaciones GGUF de distintos niveles de compresion para su uso con llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal completo (texto + vision + audio + video) en hardware de consumo, con ficheros que van desde 0.487 GB en cuantizaciones muy agresivas hasta 1.846 GB en Q8_0, mas un proyector multimodal (mmproj) de 0.507 GB en Q8_0 o 0.950 GB en BF16. El autor incluye ademas una matriz de imatrix y graficas de divergencia KL frente a los pesos BF16 originales, lo que facilita elegir el nivel de cuantizacion segun las restricciones de memoria.

El modelo esta pensado para despliegues locales y edge con llama.cpp, con soporte de conversacion, imagenes, audio y video, y una ventana de contexto de 32K segun la tabla de hardware de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo omni multimodal de LiquidAI; arquitectura interna no detallada en la informacion) |
| Parametros totales | 1.728.801.600 (aprox. 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M/S/XXS, IQ2_M/S/XS/XXS, IQ1_M/S; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B, mas alla de que es un modelo omni con soporte de entrada de texto, imagen, video y audio y salida de texto. Segun la model card, la release GGUF cubre "text output from text, image, video and audio input with llama.cpp", lo que implica un encoder multimodal externo (el fichero mmproj) acoplado a un backbone de lenguaje.

El proceso de cuantizacion emplea una matriz de importancia (imatrix.gguf, 3.66 MB) y varias cuantizaciones "MIX" propias del autor (MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, MIX-Q4_K_M) que asignan tipos de tensor distintos segun su importancia. Las cuantizaciones IQ por debajo de 4.5 bits por peso se marcan como "pending" y "for memory-limited use", es decir, orientadas a equipos con poca memoria. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagen (entrada visual a traves del mmproj, usando llama-mtmd-cli).
- Comprension de audio y transcripcion (entrada de audio via mmproj).
- Comprension de video (requiere llama.cpp b11960 o superior).
- Salida exclusivamente de texto (no se indica generacion de imagen, audio ni video).
- Soporte de contexto de 32K segun la tabla de hardware.
- Etiquetas think: no se mencionan en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes: no disponible en la informacion.

## Casos de uso

- Asistente multimodal local en escritorio: ejecutar el modelo con llama-mtmd-cli y el mmproj BF16 en una RTX 4090 o 3090 (24 GB) para responder preguntas sobre imagenes y audio sin salir del equipo, aprovechando el contexto de 32K.
- Transcripcion y analisis de audio: usar la entrada de audio para transcribir reuniones o notas de voz y resumirlas en texto, con el fichero Q8_0 (1.846 GB) mas mmproj Q8_0 (0.507 GB) para minimizar el uso de memoria.
- Descripcion y etiquetado de imagenes en pipelines de datos: procesar lotes de imagenes con llama-mtmd-cli para generar descripciones o metadatos, usando cuantizaciones Q4_K_M o IQ4_XS (en torno a 1 GB) para maximizar el throughput.
- Analisis de video en edge: con llama.cpp b11960 o superior, extraer resumenes o descripciones de clips de video en un equipo con DGX Spark o Mac Studio (memoria unificada de 128 GB) usando Q8_0 y mmproj BF16.
- Despliegue en dispositivos con memoria limitada: emplear las cuantizaciones IQ2 o IQ1 (0.487-0.671 GB) para entornos donde no cabe un modelo multimodal mayor, aceptando la perdida de fidelidad que reflejan las metricas KL de la model card.
- Chat conversacional embebido en aplicaciones: integrar el modelo via llama.cpp (endpoints compatibles segun las tags) para un asistente de texto con contexto de 32K en una GPU consumer.
- Evaluacion comparativa de cuantizaciones: usar la matriz de accuracy (KL y top-1 frente a BF16) para seleccionar el punto de equilibrio entre tamano y calidad en un despliegue concreto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a los pesos BF16) sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MIX-Q2_K | 0.750 GB | 0.416730 | 71.574% | 0.266619 | 79.157% | 0.348904 | 72.824% |
| MIX-Q3_K_M | 0.873 GB | 0.151519 | 81.779% | 0.091064 | 86.951% | 0.130535 | 82.961% |
| MIX-IQ4_XS | 0.972 GB | 0.075819 | 86.794% | 0.051856 | 90.324% | 0.066053 | 87.294% |
| Q4_K_S | 1.056 GB | 0.072354 | 87.490% | 0.043615 | 91.225% | 0.060388 | 88.029% |
| MIX-Q4_K_M | 1.071 GB | 0.049280 | 89.750% | 0.031278 | 92.667% | 0.041281 | 90.333% |
| Q5_K_M | 1.259 GB | 0.021820 | 92.902% | 0.013519 | 95.235% | 0.015880 | 93.951% |
| Q6_K | 1.428 GB | 0.008062 | 95.863% | 0.005255 | 96.971% | 0.007575 | 95.941% |
| Q8_0 | 1.846 GB | 0.002278 | 97.799% | 0.001543 | 98.431% | 0.002056 | 97.833% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0 (1.846 GB) mas mmproj BF16 (0.950 GB) el peso total es de unos 2.8 GB; con mmproj Q8_0 (0.507 GB) baja a unos 2.35 GB. Con Q4_K_M (1.071 GB) mas mmproj Q8_0 el total ronda los 1.58 GB. Las cuantizaciones IQ2/IQ1 (0.487-0.671 GB) requieren menos de 1 GB de pesos.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada) y Mac Studio M5 Max (128 GB unificada), todas con contexto de 32K y el par Q8_0 + mmproj BF16.
- Cabe en GPU consumer: si; el modelo completo en Q8_0 con mmproj BF16 ocupa menos de 3 GB, por lo que cabe en cualquier GPU consumer con 8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli para texto y llama-mtmd-cli para imagen/audio/video), requiere b11941 o superior para texto, imagen y audio, y b11960 o superior para video. La tag endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo endpoint, aunque no se detalla.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia del mismo autor y familia, el modelo base LiquidAI/LFM3-Omni-2B (BF16, sin cuantizar) es la alternativa directa a esta release GGUF; el resto de comparativas con otros modelos omni de tamano similar no esta disponible.

## Limitaciones y advertencias

- Las cuantizaciones IQ por debajo de 4.5 bits por peso (IQ4_NL, IQ3, IQ2, IQ1) estan marcadas como "pending" y "for memory-limited use": la propia model card advierte de su uso solo cuando la memoria es limitada, y las metricas KL muestran una degradacion notable (por ejemplo, MIX-Q2_K baja al 71.574% de top-1 en WikiText-2).
- La salida es exclusivamente de texto: el modelo no genera imagenes, audio ni video.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar el rendimiento multilingue.
- La licencia es lfm1.0 (license: other), con un fichero LICENSE en el repositorio; no se detallan en la informacion las restricciones concretas para uso comercial, por lo que deben revisarse antes de desplegar en produccion.
- El modelo base es de LiquidAI y la cuantizacion de Xylolabs; la calidad final depende de la cuantizacion elegida y de la fidelidad del mmproj (BF16 frente a Q8_0).
- Requiere versiones especificas de llama.cpp (b11941 para texto/imagen/audio, b11960 para video); versiones anteriores no soportaran todas las modalidades.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de 2B, cabe esperar limitaciones propias de su escala.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp b11941: https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- llama.cpp b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Referencia arXiv citada en las tags: arxiv:2612.00514 (no se dispone de URL directa en la informacion)
- Fichero BENCHMARKS.md del repositorio: ./BENCHMARKS.md (ruta relativa dentro del repo de Hugging Face)

# s1lvrn0/parakeet-ultra-ggml

## Resumen

Parakeet Ultra GGML es una conversión al formato ggml del modelo de reconocimiento automático del habla Parakeet Ultra, desarrollado por Moondream a partir de NVIDIA parakeet-tdt-0.6b-v3. El repositorio, publicado por el usuario s1lvrn0, empaqueta el modelo en un fichero ggml cuantizado a q8_0 de 668 MB para su uso con el runtime Parakeet de whisper.cpp, lo que permite ejecutar transcripción de voz en CPU y dispositivos móviles sin dependencias de Python.

El modelo mantiene la arquitectura TDT (Token-and-Duration Transducer) y el tokenizador del original de NVIDIA (8.192 piezas), cubriendo 25 idiomas europeos con tasas de error inferiores a las de la versión base. Además del fichero ggml, el repositorio incluye binarios del encoder compilados para las NPU de Qualcomm Snapdragon (SM8750, SM8550, SM8850, SM8650) y MediaTek Dimensity (MT6989, MT6991), lo que lo convierte en una opción relevante para despliegues de ASR en dispositivos móviles de gama alta.

La relevancia actual radica en que ofrece una alternativa ligera y portable a los modelos Whisper para transcripción multilingüe en entornos sin GPU, con licencia CC-BY-4.0 y compatibilidad directa con el ecosistema whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), derivada de NVIDIA parakeet-tdt-0.6b-v3 |
| Parametros totales | 0,6 mil millones (aproximado, segun el modelo base parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 1320 frames (13,2 s) en los binarios NPU; no disponible para el fichero ggml |
| Tipos de cuantizacion | q8_0 (matrices grandes), float32 (resto); fp16 en los binarios NPU |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas europeos) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ggml (whisper.cpp), QNN context binary (Snapdragon), TFLite/LiteRT (Dimensity) |

## Arquitectura y entrenamiento

Parakeet Ultra es un modelo post-entrenado a partir de NVIDIA parakeet-tdt-0.6b-v3, con la misma arquitectura TDT, el mismo tokenizador (8.192 piezas) y los mismos 25 idiomas europeos. La arquitectura TDT combina un encoder de audio con un predictor y un joint network que emite tokens y duraciones de forma conjunta, lo que permite transcripción eficiente sin necesidad de alineamiento forzado.

El proceso de conversión a ggml no implicó reentrenamiento: se tomaron los pesos de Parakeet Ultra en safetensors (formato `ParakeetForTDT` de Hugging Face Transformers), se cuantizaron las matrices grandes a q8_0 y se reordenaron las puertas LSTM del prediction network de (i, f, g, o) a (i, f, o, g) según espera whisper.cpp. Se omitió la cabeza de detección de actividad de voz (6 tensores) porque whisper.cpp no la utiliza. Para los binarios NPU se exportó el encoder a ONNX y se compiló a QNN (Snapdragon) o se convirtió a LiteRT (Dimensity) en fp16, con la máscara adaptada a entradas float en el caso de MediaTek.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 idiomas europeos.
- Transcripción de audio con ventana fija de 13,2 segundos en los binarios NPU.
- Ejecución en CPU y dispositivos móviles sin Python gracias al runtime Parakeet de whisper.cpp.
- Aceleración por NPU en Qualcomm Snapdragon (Hexagon v73, v75, v79, v81) y MediaTek Dimensity (MT6989, MT6991).
- Compatibilidad drop-in con el fichero `ggml-parakeet-tdt-0.6b-v3-q8_0.bin` de ggml-org/parakeet-GGUF (mismo layout, mismo tamaño, misma velocidad).
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de voz en dispositivos móviles sin conexión: el fichero ggml q8_0 de 668 MB se ejecuta en CPU mediante whisper.cpp, permitiendo dictado y transcripción local en Android o iOS sin depender de la nube.
- Aceleración en smartphones de gama alta: los binarios QNN para Snapdragon 8 Elite, 8 Gen 2, 8 Gen 3 y 8 Elite Gen 5 permiten descargar el encoder a la NPU Hexagon y reducir el consumo energético en aplicaciones de transcripción continua.
- Subtitulado y transcripción de reuniones multilingües: los 25 idiomas europeos cubiertos permiten transcribir contenido en inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano y lenguas eslavas, bálticas y nórdicas con un único modelo.
- Integración en pipelines de audio en servidores sin GPU: al ser compatible con whisper.cpp, puede desplegarse en contenedores ligeros y entornos CI/CD para procesar lotes de audio en CPU.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en dispositivos móviles con NPU MediaTek o Qualcomm.
- Procesamiento de audio en el borde (edge computing): los binarios TFLite para Dimensity permiten ejecutar el encoder íntegramente en la NPU de dispositivos MediaTek sin enviar datos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que Parakeet Ultra tiene "tasas de error inferiores" que parakeet-tdt-0.6b-v3, pero no se proporcionan cifras concretas de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero ggml q8_0 ocupa 668.757.119 bytes (aproximadamente 638 MB), por lo que cabe en cualquier dispositivo con al menos 1 GB de RAM libre.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y NPU, no para GPU de escritorio.
- Cabe en consumer GPU: sí, aunque su uso principal es CPU y NPU móvil; cualquier GPU con más de 1 GB de VRAM podría ejecutarlo si el runtime lo soporta.
- Opciones de despliegue: whisper.cpp v1.9.5 o superior (comando `parakeet-cli`), runtime QNN 2.53 o superior para Snapdragon, LiteRT 2.3.0 con plugin MediaTek para Dimensity.
- Latencia y throughput: no disponibles; la model card indica "same speed" que el fichero v3 de ggml-org, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Ultra GGML (este) | ~0,6B | 13,2 s (NPU) | 25 europeos | CC-BY-4.0 | ggml, QNN, TFLite |
| NVIDIA parakeet-tdt-0.6b-v3 | ~0,6B | no disponible | 25 europeos | CC-BY-4.0 | safetensors |
| Whisper large-v3 | 1,55B | 30 s | ~99 | MIT | safetensors, ggml |
| Whisper small | 244M | 30 s | ~99 | MIT | safetensors, ggml |

Parakeet Ultra GGML se posiciona como una alternativa más ligera que Whisper large-v3 (0,6B frente a 1,55B) con cobertura de 25 idiomas europeos y soporte nativo de NPU móvil, aunque con menor cobertura lingüística que Whisper.

## Limitaciones y advertencias

- Cobertura lingüística limitada a 25 idiomas europeos; no soporta asiático, árabe ni otras familias.
- Los binarios NPU están compilados para chips concretos (SM8750, SM8550, SM8850, SM8650, MT6989, MT6991) y no funcionan en otros modelos.
- Los binarios para SM8850 y SM8650 solo se han verificado en teléfonos alojados de Qualcomm AI Hub, no en dispositivos físicos.
- Los binarios QNN requieren runtime 2.53 o superior; versiones anteriores (QAIRT 2.50) no son compatibles.
- Los binarios TFLite para MediaTek requieren LiteRT 2.3.0 y su librería de despacho MediaTek.
- La primera subida de los ficheros TFLite carecía de la librería de despacho y no producía resultados útiles.
- La cabeza de detección de actividad de voz se omitió en la conversión ggml, por lo que no está disponible en whisper.cpp.
- Riesgo de alucinación en audio con ruido o silencios largos, inherente a los modelos ASR.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución a Moondream y NVIDIA.
- El repositorio no está afiliado ni respaldado por Moondream ni NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s1lvrn0/parakeet-ultra-ggml
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio ggml-org/parakeet-GGUF: https://huggingface.co/ggml-org/parakeet-GGUF
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Proyecto Whiscribe: https://github.com/s1lvrn/Whiscribe
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Moondream: https://moondream.ai

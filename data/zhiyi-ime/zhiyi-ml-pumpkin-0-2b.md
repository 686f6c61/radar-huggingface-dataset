# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen
Zhiyi ml-pumpkin-0.2B (tambien identificado como pumpkin-E92M / ml-pumpkin-1222) es un modelo poliglota para metodos de entrada (IME) desarrollado por zhiyi-ime, disenado para ejecutarse en local y en tiempo real. Parte del encoder jhu-clsp/mmBERT-small (16 capas ModernBERT de anchura 384, vocabulario reducido a 100.000 tokens) y anade una tabla de memoria de n-gramas compartida (2.000.003 filas x 64, almacenada con cuantizacion de producto PQ16, ~32 MB) y un decodificador de 8 capas ligero.

La arquitectura combina 16 capas de encoder con 256 tokens de contexto y un decodificador de 8 capas (4 con self-attention y 4 con cross-attention coseno mas bloque feed-forward), todo empaquetado en un unico fichero ONNX. Con ~92 M de parametros efectivos (124 M de pesos totales segun metadatos del Hub, hasta ~220 M contando la tabla de n-gramas) cubre tres tareas: eleccion de palabra (word choice), composicion de frase token a token y prediccion de siguiente palabra, unidad o signo de puntuacion.

Es relevante porque unifica en un solo modelo de 0.2B capacidades que normalmente requieren varios modelos y desplegarlo en dispositivos de usuario (escritorio, movil) sin GPU, con soporte de pinyin simplificado con tonos, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, japones, coreano y vietnamita, bajo licencia Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384, base mmBERT-small) + decodificador de 8 capas (4 self-attention + 4 cross-attention coseno) + tabla de memoria de n-gramas con cuantizacion de producto PQ16 |
| Parametros totales | ~220 M (124.022.665 pesos en metadatos del Hub; ~92 M efectivos de red + tabla de 128 M valores) |
| Parametros activos | No aplica (no es MoE); ~92 M efectivos por inferencia segun el autor |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | ONNX y Safetensors (precisión PyTorch fp32 en evaluacion); tabla n-gramas en PQ16 (cuantizacion de producto de 16) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico), Safetensors |

## Arquitectura y entrenamiento
El modelo sigue un esquema encoder-decoder hibrido poco habitual en IME: un encoder tipo ModernBERT (16 capas bidireccionales con atencion local/global) procesa la secuencia de entrada de hasta 256 tokens sobre un vocabulario de 100.000 tokens derivado de mmBERT-small. Entre las capas del encoder y el decodificador hay una tabla compartida de n-gramas con hash de 2.000.003 filas x 64 dimensiones, almacenada como PQ16 (~32 MB); se consultan pocas filas por posicion, por lo que el coste computacional anadido es minimo. El decodificador tiene 8 capas: las 4 primeras usan self-attention y las 4 restantes son "light layers" con cross-attention de similitud coseno + bloque feed-forward, sin self-attention.

En composicion, el decodificador genera token a token (un caracter por silaba tecleada; en japones, por kana), produce 8 frases con beam 8 y el mismo decodificador actua releyendolas como modelo de lenguaje para re-ranquearlas. La version 1222 se obtuvo reentrenando 1214 con un mix propio mas filas nuevas de tonos en pinyin simplificado y codigos Array 30 y Dayi, con media de pesos 0.7/0.3 respecto a 1214. No se dispone de informacion detallada sobre volumen de datos, composicion exacta del dataset ni uso de RLHF/DPO.

## Capacidades
- Eleccion de palabra (word choice): puntuacion por candidato en chino simplificado (pinyin completo con o sin tonos tecleados), ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi), japones, coreano y vietnamita.
- Composicion de frase (decoder): convierte entrada larga en una frase generada token a token, un caracter por silaba tecleada (kana en japones), en chino simplificado, chino tradicional y japones; beam 8 con re-rankeo por el mismo decoder como LM.
- Prediccion de siguiente palabra/unidad: completar palabra, predicciones a mitad de texto (leyendo tambien el texto posterior al cursor), caracteres sueltos cuando se solicita, y signos de puntuacion de cada idioma como unidad completa.
- Soporte de tonos: pinyin simplificado con tonos completos o parciales (1-4 y 5 neutro), equivalentes a Zhuyin.
- Evaluacion configurable mediante fichero de configuracion (`ml.tones`, `ml.shape_marks`).
- Multilingue en 6 idiomas con tipografias asiaticas y codigos de forma para chino tradicional.

## Casos de uso
- Teclado (IME) de escritorio en local: integrar el modelo ONNX en un editor de texto para ofrecer word choice y composicion sin conexion, aprovechando sus 256 tokens de contexto y la tabla de n-gramas de bajo coste.
- IME en movil o dispositivo embebido: 92 M de parametros efectivos y un unico ONNX de ~2.1 GB de repo (pesos en pocos MB tras conversión) permiten ejecucion en CPU/movil sin GPU.
- Entrada en chino simplificado con tonos: usuarios que teclean pinyin con marcas de tono obtienen desambiguacion directa (`shi4 jian4` -> 事件, `shi2 jian1` -> 时间) sin pasar por un modelo adicional.
- Entrada en chino tradicional con codigos de forma: cubre Zhuyin, Jyutping (cantonés/yue), Cangjie, Quick, Array 30 y Dayi en una sola pieza, util para comunidades de Taiwan/Hong Kong.
- Prediccion de siguiente palabra en escritura prolongada: completar frases en chino, ingles, japones, coreano y vietnamita; util en editores de texto y herramientas de autor.
- Re-rankeo de candidatos de entrada: usar solo la cabeza de word choice para ordenar candidatos de diccionarios preexistentes en pipelines de IME personalizados.
- Composicion de frases para japones: conversión de kana a texto con decoder y re-rankeo (utils para editores de texto en japones).

## Benchmarks y rendimiento
Resultados publicados por el autor (PyTorch fp32, tabla como PQ16, comparados con ml-pumpkin-1214):

| Prueba (Simplified full pinyin) | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Word choice, palabras y pares (4.719), sin/con tonos | 91.5 / 92.2% | 91.6 / 92.9% |
| Word choice, entrada larga (1.345), sin/con tonos | 86.4 / 89.6% | 86.5 / 90.0% |
| Composicion, pinyin largo (3.000), frase completa: sin / todos / ~mitad | 62.8 / 66.3 / 62.3% | 62.7 / 67.1 / 63.3% |

Word choice por codigo de forma (3.000 filas cada uno, orden de tabla / 1214 / 1222):

| Codigo | Orden tabla | 1214 | 1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54.9% | 83.2% | 88.0% |
| Dayi (大易) | 57.6% | 85.0% | 88.6% |
| Cangjie 5 | 67.4% | 95.5% | 95.4% |
| Quick 3 | 39.1% | 79.4% | 79.3% |

Otras tareas (1214 vs 1222):

| Tarea | 1214 | 1222 |
|---|---|---|
| Word choice neutral v2 / v3 / v4 / v5 | 94.97 / 94.53 / 91.92 / 76.88% | 94.82 / 94.50 / 92.08 / 76.86% |
| Composition re-ranked, web / chat | 58.6 / 46.5% | 57.8 / 46.3% |
| Composition re-ranked, Traditional pinyin / Zhuyin / Jyutping | 56.1 / 79.8 / 51.2% | 56.1 / 79.3 / 52.0% |
| Composition re-ranked, Japanese kana | 77.8% | 77.6% |
| Next word, Chinese, top-1 / top-5 | 15.6 / 27.8% | 15.7 / 28.0% |
| Next unit (incl. single chars), top-1 / top-5 | 20.8 / 36.8% | 20.4 / 36.9% |
| Next word, English, top-1 / top-5 | 24.0 / 43.9% | 24.5 / 44.1% |
| English completion, top-1 / top-5 | 27.9 / 38.0% | 26.4 / 39.5% |
| Japanese completion, top-1 / top-5 | 53.0 / 75.2% | 52.0 / 75.2% |

En los test completos de word choice (23 conjuntos), 10 suben y 12 bajan, ninguna mas de 0.5 puntos.

## Requisitos de hardware
- VRAM estimada: al tratarse de un modelo ONNX de 0.2B, la inferencia puede ejecutarse en CPU; en GPU apenas requiere 1-2 GB de VRAM segun precision y el fichero ONNX cargado.
- GPU recomendadas: no es necesaria GPU para produccion; para experimentacion cabe en RTX 3060, RTX 4090, A10, L4 o incluso integradas. Modelos de datacenter (A100, H100) son sobredimensionados.
- Cabe en GPU de consumo: si, con holgura; recomendado para despliegue en escritorio/móvil.
- Opciones de despliegue: ONNX Runtime (via Python/JS/C++), llama.cpp/Ollama no son el formato principal (el modelo publica ONNX y Safetensors, no GGUF); posible despliegue en navegador con onnxruntime-web y en dispositivos moviles con onnxruntime-mobile.
- Latencia/throughput: no disponible explicitamente en la informacion; por diseno (92 M efectivos, contexto 256) esta optimizado para latencia de teclado, pero no se proporcionan medidas.

## Comparativa con modelos similares
No disponible. Los modelos comparables directos (otros IME open source como librime/Rime o modelos de prediccion especificos) no aparecen con datos en la informacion proporcionada; las unicas comparaciones disponibles son frente a versiones anteriores del mismo autor (ml-pumpkin-1214 y Zhiyi Flash 1222), reflejadas en la seccion de benchmarks.

## Limitaciones y advertencias
- Contexto corto (256 tokens) frente a modelos modernos; la prediccion de siguiente palabra a mitad de texto y el re-rankeo pierden informacion en documentos muy largos.
- Es un modelo especializado en tareas de IME (clasificacion / decodificacion controlada), no un LLM generativo general: no debe usarse para generacion libre ni razonamiento.
- Las metricas de composicion re-rankeada son modestas (por ejemplo 46%-58% en web/chat), lo que puede producir errores en produccion si no hay candidatos de respaldo.
- Riesgo de sesgo derivado de los corpus de entrenamiento (no se detalla su composicion); la desambiguacion depende de frecuencias aprendidas del web.
- Restricciones de licencia: Apache-2.0, sin restriccion conocida para uso comercial; verificar atribucion al modelo base mmBERT-small (tambien bajo licencia open source).
- Al no publicarse detalles de datos, no es posible auditar completamente el modelo para seguridad o alineacion.
- La tabla de n-gramas PQ16 introduce ruido de cuantizacion (metricas reportadas ya en PQ16); reproducir en fp32 puede requerir conversion de la tabla.
- Estado de disponibilidad: creado en 2026-11-23, 198 descargas, 0 likes: comunidad muy pequena, sin soporte garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Coleccion completa Zhiyi: https://huggingface.co/zhiyi-ime
- Version hermana Zhiyi Flash 1222: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small

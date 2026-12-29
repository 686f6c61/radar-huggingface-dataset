# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi pumpkin-E92M (ml-pumpkin-1225) es un modelo especializado en métodos de entrada (IME) desarrollado por zhiyi-ime, disenado para asistir en la escritura multilingue. Parte de la arquitectura del modelo base jhu-clsp/mmBERT-small, al que anade una tabla de memoria de n-gramas con hash y un decodificador de 8 capas, todo empaquetado en un unico fichero ONNX.

Resuelve tres tareas propias de un motor de IME: seleccion de palabra candidata (word choice), composicion de frases largas a partir de texto tecleado (pinyin, Zhuyin, Jyutping, Cangjie, japones) y prediccion de la siguiente palabra, con soporte para seis idiomas (chino simplificado, chino tradicional, ingles, japones, coreano y vietnamita). Es relevante porque ofrece estas capacidades con un coste computacional reducido: aproximadamente 92 millones de parametros efectivos en la red activa mas una tabla de 128 millones de valores consultada mediante product quantization.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y ONNX, y sustituye a ml-pumpkin-1222 en el mismo repositorio manteniendo compatibilidad de entradas y salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, ancho 384) + tabla de n-gramas con hash compartida + decoder de 8 capas (4 con self-attention y 4 con cross-attention coseno) |
| Parametros totales | 124.022.665 (metadatos del Hub); ~220M segun la model card (92M efectivos + 128M en la tabla de n-gramas) |
| Parametros activos | ~92M efectivos (no es MoE; el termino E sigue la convencion de Gemma 3n) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Product quantization PQ16 para la tabla de n-gramas (32 MB); matrices en F16 en safetensors |
| Idiomas soportados | Chino simplificado, chino tradicional, ingles, japones, coreano, vietnamita (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F16) y ONNX (grafo unico) |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 16 capas y ancho 384 (tokenizador mmBERT-small con 100.000 tokens retenidos) que procesa 256 tokens de contexto, una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas x 64 valores almacenada como product quantization (32 MB), y un decoder de 8 capas: 4 capas con self-attention seguidas de 4 capas ligeras con cross-attention coseno y un bloque feed-forward. Todo se exporta como un unico grafo ONNX.

La model card indica que el modelo se ha desarrollado sobre el base jhu-clsp/mmBERT-small y que las novedades de la version 1225 respecto a 1222 incluyen mejoras en la seleccion de candidatos largos (especialmente en chino tradicional y en ingles) y en el conjunto neutral v5. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Las innovaciones destacadas son el uso de cross-attention coseno en las capas ligeras del decoder, la decodificacion por beam search (beam 8) con re-rankeo mediante el mismo decoder leido como modelo de lenguaje, y la consulta de una tabla de n-gramas compartida con coste computacional minimo (pocas filas por posicion).

## Capacidades

- Seleccion de palabra candidata (word choice) con una puntuacion por candidato en chino simplificado, ingles y chino tradicional con multiples sistemas de entrada (pinyin con o sin tonos, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi).
- Composicion de frases largas mediante decodificacion token a token del decoder (un caracter por silaba tecleada; en japones, por kana) en chino simplificado, chino tradicional y japones; el decoder genera 8 frases (beam 8) y las re-ordena leido como modelo de lenguaje.
- Prediccion de la siguiente palabra en los seis idiomas soportados, incluyendo prediccion de caracteres sueltos y de signos de punturacion como unidades propias.
- Prediccion de marcas de puntuacion especificas por idioma (`,`, `.`, `，`, `。`, `！`, etc.).
- Clasificacion de texto (pipeline declarado: text-classification).
- Soporte multilingue de entrada para los seis idiomas indicados.
- Capacidades de modelo de lenguaje aplicadas a re-rankeo de hipotesis durante la composicion.

## Casos de uso

- Integracion en un motor de IME de escritorio o movil: el modelo puntua candidatos de pinyin, Zhuyin, Jyutping o Cangjie y elige la mejor opcion por contexto, reduciendo la necesidad de correcciones manuales del usuario.
- Composicion de frases largas en chino y japones: a partir de una secuencia larga de silabas tecleadas, el decoder genera hasta 8 frases candidatas y las re-ordena, util para usuarios que escriben frases completas sin pausas.
- Prediccion de la siguiente palabra en editores de texto y aplicaciones de mensajeria: el modelo sugiere palabras, caracteres o signos de puntuacion tras confirmar una palabra, mejorando la velocidad de escritura en los seis idiomas soportados.
- Autocompletado en barras de busqueda y campos de formulario: usando el pipeline de text-classification y el contexto previo del campo, el modelo propone la siguiente unidad de texto probable.
- Asistencia a la escritura en chino tradicional con sistemas de entrada minoritarios (Array 30, Dayi): el modelo puntua candidatos y candidatos largos para estos esquemas, donde la seleccion por reglas suele ser menos precisa.
- Aplicaciones de accesibilidad y productividad: personas con dificultades motoras que escriben con esquemas de entrada silabicos pueden beneficiarse de la composicion automatica y la prediccion de palabras para reducir pulsaciones.
- Procesamiento local en dispositivos con recursos limitados: al exportarse como ONNX con ~92M parametros efectivos y una tabla de 32 MB, es viable ejecutarlo en moviles o portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados por el autor son sobre conjuntos de desarrollo propios, comparando la version 1225 con la 1222. El autor advierte explicitamente de que no son benchmarks independientes y de que parte del material de evaluacion aparece en sus datos de entrenamiento.

| Metrica (PyTorch fp32, tabla PQ16) | ml-pumpkin-1222 | ml-pumpkin-1225 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | 94.82 / 94.50 / 92.08 / 76.86% | 94.86 / 94.53 / 91.87 / 78.10% |
| Candidatos largos (span completo), simplificado / tradicional / ingles | 80.2 / 76.0 / 72.4% | 79.5 / 89.2 / 78.4% |
| Composicion re-rankeada, web neutral / chat | 57.8 / 46.3% | 57.4 / 45.7% |
| Composicion re-rankeada, pinyin tradicional / Zhuyin / Jyutping | 56.1 / 79.3 / 52.0% | 55.9 / 79.7 / 51.1% |
| Composicion re-rankeada, kana japones | 77.6% | 77.0% |
| Siguiente palabra, chino, primera / en el top 5 | 15.7 / 28.0% | 15.6 / 28.0% |
| Siguiente unidad, incluyendo caracteres sueltos | 20.4 / 36.9% | 20.5 / 36.7% |
| Siguiente palabra, ingles | 24.5 / 44.1% | 23.8 / 43.4% |
| Siguiente palabra, japones | 15.9 / 29.3% | 15.9 / 28.6% |
| Puntuacion, simplificado: primera marca / en el top 5 | 38.5 / 70.4% | 39.4 / 70.3% |

En los conjuntos completos de word choice (23 tests), 4 mejoran y 16 empeoran, ninguno en mas de 0,9 puntos. El coste computacional y la velocidad son los mismos que en 1222 (el grafo es identico).

## Requisitos de hardware

- VRAM estimada: el fichero safetensors pesa ~220 MB (matrices F16 y tabla en PQ16); en inferencia con ONNX el grafo unico requiere memoria inferior a ~1 GB con contexto de 256 tokens.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta consumer moderna (RTX 3060 en adelante) es sobrada; tambien en A100/H100 si se necesita throughput alto en servidor.
- Cabe en cualquier GPU consumer y en dispositivos moviles o portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato principal), llama.cpp y Ollama no son formatos nativos del modelo pero podrian requerir conversion; el modelo esta pensado para integracion directa via ONNX.
- Latencia y throughput estimados: no disponibles. La model card indica que la velocidad es equivalente a la de 1222 (mismo grafo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-0.2B (1225) | 124M totales / ~92M efectivos | 256 tokens | IME: word choice, composicion, next word | Apache 2.0 | Hugging Face |
| zhiyi-ml-pumpkin-1222 | Similar al 1225 | 256 tokens | IME: word choice, composicion, next word | Apache 2.0 | Hugging Face (historial) |
| zhiyi-ml-flash-E73M (Flash 1225) | ~73M efectivos | 128 tokens (segun la model card de pumpkin, la mitad que pumpkin) | IME: word choice, composicion, next word | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | Modelo base (encoder) | No disponible | Clasificacion, embeddings multilingues | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks publicados son conjuntos de desarrollo propios con solapamiento documentado con el entrenamiento (~20% en chino tradicional, ~19% en ingles, ~40% en chino simplificado); no deben interpretarse como rendimiento en texto no visto.
- La seleccion de candidatos largos en chino tradicional y en ingles mejora respecto a 1222, pero en chino simplificado ligeramente baja (80,2 a 79,5%).
- La composicion y la prediccion de siguiente palabra son ligeramente inferiores a 1222 (hasta 0,9 puntos en composicion; 0,7 en siguiente palabra en ingles).
- El modelo esta especializado en tareas de IME; no es un modelo de chat ni de generacion abierta general.
- El contexto es corto (256 tokens), adecuado para frases tecleadas pero insuficiente para documentos largos.
- No se dispone de datos sobre sesgos ni sobre comportamiento en dominio fuera de la escritura asistida.
- La licencia Apache 2.0 permite uso comercial, siempre que se mantenga el aviso de licencia y atribucion.
- La model card no detalla la composicion exacta de los datos de entrenamiento ni si se aplicaron tecnicas de alineacion (RLHF/DPO).
- El repositorio pesa 2,5 GB, aunque el fichero de pesos safetensors es de ~220 MB; conviene revisar que ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio GitHub de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo Flash 1225: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Lista de modelos Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small

# Skepsun/hayai-ocr-v2.7-supernova-zh-onnx

## Resumen

Hayai OCR v2.7 Supernova ZH en formato ONNX INT4 es una conversion cuantizada del modelo de reconocimiento optico de caracteres perennialtech/hayai-ocr-v2.7-supernova-zh, preparada por Skepsun para su ejecucion con ONNX Runtime en telefonos moviles. Su proposito es leer bloques de texto ya recortados procedentes de comics y manga en chino, japones, coreano e ingles, por lo que requiere un detector de texto previo en el pipeline. Es el motor OCR que utiliza la aplicacion Kototoro.

El repositorio no contiene los pesos originales, sino grafos ONNX divididos en dos ficheros (prefill y decodificacion con cache de clave/valor) mas una tabla de posiciones y el tokenizador. El modelo ocupa unos 0,2 GB en disco, lo que permite desplegarlo en dispositivos de gama alta con Snapdragon 8 Elite y obtener resultados equivalentes a los de escritorio: 601 de 612 bloques en ingles y coreano produjeron exactamente los mismos tokens en movil que en un equipo de sobremesa.

Su relevancia actual radica en que demuestra que un OCR multilingue para manga puede ejecutarse integramente en local y sin conexion en un telefono, con una perdida de precision minima frente a la version fp32 (167/189 frente a 168/189 en chino y 183/186 en coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision mas decoder autorregresivo (según los ficheros de grafo: vision encoder + decoder), no disponible el detalle de capas y dimensiones |
| Parametros totales | No disponible (el modelo base no publica el recuento en la informacion proporcionada) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; se especifica un limite de 192 parches por recorte en las pruebas |
| Tipos de cuantizacion | INT4 simetrica, tamano de bloque 128, nivel de precision 4 (pesos MatMul); tablas de posicion en float32 |
| Idiomas soportados | Chino (zh), japones (ja), coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (hayai_prefill_int4.onnx, hayai_decode_int4.onnx), pos_embedding.npy y tokenizer.json |

## Arquitectura y entrenamiento

La informacion disponible indica que el pipeline consta de un codificador de vision y las fases de prefill y decodificacion de un modelo secuencial, distribuidos en dos grafos ONNX: hayai_prefill_int4.onnx, que integra el encoder de vision y el primer paso del decoder, y hayai_decode_int4.onnx, que ejecuta un paso de decoder con cache de clave/valor. Una tabla de embeddings posicionales de 16x16 en float32 (pos_embedding.npy) se remuestrea a la rejilla de parches de cada recorte, y el tokenizador es un BPE a nivel de byte sin modificar, con IDs especiales pad 16000, bos 16001 y eos 16002. No se dispone de datos sobre el numero de capas, dimensiones ocultas ni mecanismo de atencion del modelo base.

El proceso de conversion se documenta en tres pasos: se parte de los grafos fp32 publicados por JustANormalTinkerer/hayai-ocr-v2.7-supernova-onnx (commit 22f62c73), se sustituyen sus pesos por los de perennialtech/hayai-ocr-v2.7-supernova-zh (commit 19eb33e5) mediante scripts/swap_weights.py, y se cuantizan los pesos MatMul a INT4 simetrica con tamano de bloque 128 y nivel de precision 4 usando ONNX Runtime 1.24.3. No hay informacion sobre el dataset de entrenamiento original, el numero de tokens, el regimen de ajuste (RLHF/DPO) ni innovaciones de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text) sobre bloques de texto previamente recortados de comics y manga.
- Cobertura multilingue de cuatro idiomas: chino, japones, coreano e ingles.
- Inferencia en local mediante ONNX Runtime, pensada para telefonos moviles sin conexion.
- Decodificacion autoregresiva con cache de clave/valor, separada en respecto de prefill y respecto de paso de decodificacion.
- Procesamiento por lotes de multiples recortes; en la prueba del autor se procesaron 612 bloques en 60 s.
- No se documenta soporte de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de manga en aplicaciones moviles: tras detectar y recortar las burbujas, el modelo transcribe el texto en chino, japones o coreano para alimentar un traductor; su tamano de 0,2 GB y la ejecucion con ONNX Runtime lo hacen apto para dispositivos de gama alta.
- Lectura asistida de comics escaneados: permite indexar o buscar texto dentro de tomos digitalizados en cualquiera de los cuatro idiomas soportados.
- Digitalizacion de archivos de comics en bibliotecas: con los grafos prefill y decodificacion se puede procesar una pagina completa como una secuencia de recortes con cache de clave/valor para acelerar la generacion.
- Herramientas de accesibilidad: convertir globos de dialogo en texto para lectores de pantalla o sintesis de voz en telefonos.
- Extraccion de dialogos para anotacion o corpora: los resultados identicos entre movil y escritorio (601 de 612 bloques con los mismos tokens) facilitan protocolos de transcripcion replicables y offline.
- Verificacion de calidad en pipelines editoriales: cuantificar los recortes leidos correctamente (por ejemplo, 168/178 en ingles con la version INT4) antes de pasar el contenido a un flujo de traduccion o revision humana.
- Aplicaciones de aprendizaje de idiomas: mostrar la transcripcion original del bocadillo mientras el usuario estudia japones, coreano o chino.

## Benchmarks y rendimiento

Los datos disponibles son las comprobaciones de lectura exacta del autor sobre paginas de OpenMantra rotuladas en cada idioma, ignorando espacios, puntuacion y mayusculas, con un maximo de 192 parches por recorte:

| Idioma | fp32 | INT4 |
|---|---|---|
| Chino | 168/189 | 167/189 |
| Coreano | 183/186 | 183/186 |
| Ingles | 166/178 | 168/178 |
| Japones | no probado | no probado |

Rendimiento de dispositivos: en un telefono Snapdragon 8 Elite, 612 bloques en ingles y coreano se procesaron en 60 s con 4 hilos, y 601 de ellos generaron exactamente los mismos tokens que en escritorio. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio completo ocupa 0,2 GB, reducido respecto a los pesos fp32 del modelo base.
- Dispositivos probados: Snapdragon 8 Elite (movil) con 4 hilos, con rendimiento de 60 s para 612 recortes.
- GPU de escritorio: no se especifican requisitos ni modelos recomendados; el pipeline se ha validado en escritorio como referencia de tokens.
- Despliegue: ONNX Runtime 1.24.3, el mismo entorno empleado para la cuantizacion. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: aproximada de 98 ms por bloque en el caso medido (612 bloques en 60 s), dependiendo del hardware.
- Preprocesado: el script inference_onnx.py del repositorio JustANormalTinkerer/hayai-ocr-v2.7-supernova-onnx documenta el tratamiento previo de las imagenes y las entradas y salidas de los grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Skepsun/hayai-ocr-v2.7-supernova-zh-onnx | No disponible | zh, ja, ko, en | ONNX INT4 | Apache-2.0 | Version cuantizada para movil |
| perennialtech/hayai-ocr-v2.7-supernova-zh | No disponible | zh, ja, ko, en | No disponible | Apache-2.0 | Modelo base original |
| JustANormalTinkerer/hayai-ocr-v2.7-supernova-onnx | No disponible | No disponible | ONNX fp32 | No disponible | Grafos fp32 de partida |

No se indican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un OCR de pagina completa: requiere ejecutar antes un detector de texto y pasarle recortes; sin ese paso no funciona.
- El japones no fue probado por el autor, aunque el modelo lo declara entre sus idiomas.
- Las pruebas se hicieron con un maximo de 192 parches por recorte; recortes mayores no estan validados.
- La cuantizacion INT4 introduce ligeras perdidas: 1 bloque menos en chino respecto a fp32 (167/189 frente a 168/189), aunque en ingles mejora (168/178 frente a 166/178).
- Los ficheros no son los pesos originales: se sustituyeron los pesos del grafo ONNX por los del modelo zh y se cuantizaron, por lo que la trazabilidad del pipeline de constitucion debe tenerse en cuenta.
- Riesgo de alucinacion y sesgos linguisticos: no hay datos publicados sobre el comportamiento ante texto borroso, rotulado decorativo o tipografias no estandar.
- Licencia Apache-2.0, la misma que los pesos fuente: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- No se documentan requisitos de version de ONNX Runtime distintas de 1.24.3, ni el formato de las entradas y salidas fuera de la referencia al script externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skepsun/hayai-ocr-v2.7-supernova-zh-onnx
- Modelo base: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-zh
- Grafos ONNX fp32 de origen: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova-onnx
- Aplicacion que lo utiliza: https://github.com/Kototoro-app/Kototoro

# XformAI-india/ERNIE-4.5-0.3B-xrt

## Resumen

ERNIE-4.5-0.3B-xrt es una conversion del modelo ERNIE-4.5-0.3B-PT de Baidu al formato `.xrt`, el runtime de inferencia on-device de XformAI. El paquete, publicado por XformAI-india, mantiene los pesos originales sin reentrenamiento alguno y solo cambia el numero de bits por peso entre las distintas variantes. Cada fichero `.xrt` es un unico archivo que contiene el modelo completo junto con su tokenizador y su plantilla de chat.

El modelo base es un transformer de 0,3 mil millones de parametros orientado a generacion de texto (texto de entrada, texto de salida). La relevancia de esta ficha radica en que ofrece una via de despliegue en dispositivos moviles con cuantizaciones desde 16 hasta 3 bits por peso, con tamanos que van de 725 MB a 197 MB, lo que permite ejecutar un LLM en telefonos de gama media con velocidades de entre 21 y 47 tokens por segundo.

La licencia es Apache 2.0, heredada del modelo original, lo que facilita el uso comercial y la redistribucion. No obstante, la informacion publicada es escasa: no se detallan idiomas, arquitectura interna ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 0,3 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato `.xrt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (single-file, incluye tokenizador y plantilla de chat) |

Variantes publicadas:

| Fichero | Bits por peso | Tamano | Velocidad en movil |
|---|---|---|---|
| `ERNIE-4.5-0.3B-q16.xrt` | 16 | 725 MB | 21 tokens/s |
| `ERNIE-4.5-0.3B-q8.xrt` | 8 | 365 MB | 35 tokens/s |
| `ERNIE-4.5-0.3B-q6.xrt` | 6 | 319 MB | 34 tokens/s |
| `ERNIE-4.5-0.3B-q5.xrt` | 5 | 274 MB | 34 tokens/s |
| `ERNIE-4.5-0.3B-q4.xrt` | 4 | 229 MB | 47 tokens/s |
| `ERNIE-4.5-0.3B-q3.xrt` | 3 | 197 MB | 47 tokens/s |

## Arquitectura y entrenamiento

El modelo subyacente es ERNIE-4.5-0.3B-PT de Baidu, un transformer de 0,3 mil millones de parametros. La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO).

La conversion a `.xrt` no implica reentrenamiento: los pesos son los publicados por Baidu, convertidos directamente desde el checkpoint. La unica diferencia entre variantes es el numero de bits retenidos por peso. La variante de 3 bits emplea redondeo con calibracion. Segun el autor, la variante de 16 bits selecciona el mismo token que la libreria `transformers` en 62 de 62 posiciones, y el tokenizador produce los mismos tokens en 40 de 40 textos de prueba.

## Capacidades

- Generacion de texto en modo texto-a-texto (text in, text out).
- Razonamiento basico y respuesta a preguntas factuales (el ejemplo publicado responde correctamente a "What is the capital of France?").
- Generacion de frases coherentes sobre un tema dado (el autor reporta dos frases sensatas sobre el rio Ganga en portatil y movil).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones moviles: con la variante de 4 bits (229 MB) y 47 tokens/s en un MediaTek Dimensity 1200, el modelo puede gestionar respuestas cortas en local sin conexion a la nube, reduciendo latencia y coste de servidor.
- Autocompletado y sugerencias de texto en teclados de movil: la variante de 3 bits (197 MB) cabe en memoria y ofrece 47 tokens/s, adecuada para predicciones breves en tiempo real.
- Clasificacion y etiquetado de texto en el dispositivo: el modelo puede procesar entradas breves para categorizar mensajes, correos o notas sin enviar datos a un servidor, lo que ayuda con la privacidad.
- Traduccion o reformulacion de frases cortas offline: util en aplicaciones de viaje o entornos sin conectividad, aunque la cobertura de idiomas no esta documentada.
- Prototipado rapido de chatbots en entornos de pocos recursos: el formato single-file con tokenizador y plantilla de chat incluidos simplifica el despliegue en dispositivos con RAM limitada.
- Filtrado y moderacion local de contenido generado por usuarios: la variante de 8 bits (365 MB, 35 tokens/s) permite analizar mensajes entrantes antes de enviarlos a un backend, actuando como primera capa de defensa.
- Pruebas de concepto de IA generativa en hardware de consumo: la variante de 16 bits (725 MB) sirve como referencia de fidelidad frente a `transformers`, con coincidencia reportada en 62 de 62 posiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados son de velocidad de inferencia en un MediaTek Dimensity 1200 (cuatro hilos, CPU), con resultados de 21 a 47 tokens/s segun la variante, y una coincidencia de 62/62 posiciones frente a `transformers` en la variante de 16 bits.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 197 MB (q3) y 725 MB (q16) de pesos, mas overhead del runtime y del contexto. En moviles, la variante q4 (229 MB) es la mas equilibrada por tamano y velocidad.
- GPUs recomendadas: no se especifican GPU de servidor; el modelo esta orientado a CPU movil (MediaTek Dimensity 1200) y GPU integrada Mali-G77, con velocidad similar entre ambas.
- Cabe en GPU de consumo: si, por tamano (menos de 1 GB en todas las variantes), aunque el runtime `.xrt` esta disenado para dispositivos moviles.
- Opciones de despliegue: runtime XRT de XformAI (unico soportado oficialmente para `.xrt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21 tokens/s (q16), 35 tokens/s (q8), 34 tokens/s (q6 y q5) y 47 tokens/s (q4 y q3) en Dimensity 1200 con cuatro hilos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ERNIE-4.5-0.3B-xrt (este) | 0,3B | no disponible | Apache 2.0 | `.xrt` | Cuantizaciones 16-3 bits, enfocado a movil |
| ERNIE-4.5-0.3B-PT (base) | 0,3B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original de Baidu |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa similar en tamano, con amplio ecosistema de cuantizacion |
| SmolLM2-360M | 0,36B | 8K | Apache 2.0 | safetensors, GGUF | Alternativa de Hugging Face para dispositivos |

La comparativa se basa en caracteristicas generales conocidas de los modelos alternativos; no se dispone de datos de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: propio de modelos de 0,3B parametros; el autor no publica evaluaciones de fidelidad factual mas alla del ejemplo de Paris.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero conviene verificar los terminos del modelo base de Baidu por si hubiera condiciones adicionales no reflejadas en la model card.
- Caveat de produccion: el formato `.xrt` solo es compatible con el runtime XRT de XformAI; no hay soporte documentado para ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Calidad en 3 bits: el autor indica que las frases generadas son mas planas y repiten una frase, por lo que q3 debe usarse con cautela en aplicaciones sensibles a la calidad.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, lo que sugiere un artefacto sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/ERNIE-4.5-0.3B-xrt
- Modelo base: https://huggingface.co/baidu/ERNIE-4.5-0.3B-PT

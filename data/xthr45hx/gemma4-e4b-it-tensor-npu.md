# xThr45hx/Gemma4-E4B-IT-Tensor-NPU

## Resumen
Gemma4-E4B-IT-Tensor-NPU es un repositorio de terceros (autor de la comunidad `xThr45hx`, no oficial de Google) con adaptaciones cuantizadas de Gemma 4 E4B-it de Google empaquetadas en formato LiteRT-LM (`.litertlm`) para ejecutarse en la NPU Tensor de los Pixel 8, 9, 10 y 11 (chips Tensor G3, G4, G5 y G6). Incluye cuatro ficheros específicos por generación de chip, de entre 3,81 GB y 3,85 GB cada uno, lo que permite inferencia multimodal (texto, imagen y audio) íntegramente en dispositivo sin root y con SELinux en modo enforcing.

El modelo base es un transformer multimodal de la familia Gemma 4 (variante E4B, "efectiva" en el sentido de que su huella de ejecución se corresponde con un modelo de clase 4B pese a sus parámetros totales). El paquete cuantizado emplea pesos INT4 con activaciones FP16 (W4A16) y caché KV en INT8, con una ventana de contexto de 4.096 tokens. La relevancia actual reside en que demuestra que un asistente multimodal de nivel pequeño-medio puede correr a 18-22 tokens/s en un móvil actual sin conexión, algo reservado hace poco a GPUs de escritorio.

Los añadidos propios del paquete son la compilación a NPU con librerías dispatch específicas y un *drafter* de decodificación especulativa (MTP-drafter) que, según pruebas de la comunidad, reduce la latencia a la mitad en dispositivos compatibles. El repositorio suma 2.402 descargas y 2 likes en Hugging Face.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen + audio) con cuantizacion W4A16 y KV-cache INT8... no disponible (arquitectura interna de Gemma 4 E4B no detallada) |
| Parametros totales | no disponible (variante "E4B" de Gemma 4; no se publica cifra exacta) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | INT4 en pesos con activaciones FP16 (W4A16) y KV-cache en INT8 |
| Idiomas soportados | no disponible (los idiomas del modelo base se heredan del repositorio oficial; aqui no se listan) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), cuatro variantes por chip: G3 (3,82 GB), G4 (3,82 GB), G5 (3,81 GB), G6 (3,85 GB) |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna de Gemma 4 E4B ni sus datos de entrenamiento; declara como modelo base `google/gemma-4-E4B-it` y la variante QAT (`google/gemma-4-E4B-it-qat-q4_0-unquantized`), lo que indica que los pesos cuantizados proceden de una versión del modelo oficial ya preparada para cuantización *quantization-aware training*. Sobre esa base, el autor ha generado ficheros `.litertlm` específicos por chip Tensor G3/G4/G5/G6 y ha añadido un *drafter* MTP (multi-token prediction) que actúa como proponente en decodificación especulativa.

La innovación técnica reseñable es la ruta de ejecución sobre NPU Tensor en lugar de CPU/GPU, documentada vía LiteRT-LM `v0.20.1` o superior con la librería `libLiteRtDispatch_GoogleTensor.so` extraída del APK de Edge Gallery. La decodificación especulativa permite que el *drafter* proponga varios tokens y el modelo principal los verifique en paralelo; el autor reporta que en las pruebas de la comunidad 16 de 28 respuestas largas cambiaron ligeramente de formulación con el drafter activado, aunque en 15 de esos 16 casos el modelo principal consideró las alternativas cuasi-equivalentes. No se dispone de detalles sobre composición del dataset, número de tokens de entrenamiento, ni si Gemma 4 E4B recibió RLHF/DPO.

## Capacidades
- Generación de texto en modo conversacional (chat) y razonamiento con modo de pensamiento (*thinking*) opcional.
- Comprensión de imagen (image-text-to-text): descripción y respuesta a preguntas sobre capturas de pantalla, fotos y carteles; validado con lectura de texto en imagen.
- Audio: transcripción de grabaciones de voz; probado con transcripción literal palabra por palabra.
- Llamada a herramientas (*tool calling* / *function calling*): el tester `@Fatman88` confirmó que funcionan las llamadas a herramientas en Pixel 10.
- Contexto largo de 4.096 tokens: prototipo en pruebas de más de 3.500 tokens con recuperación de la primera interacción (14/15 aciertos en Pixel 11, 15/16 en Pixel 9).
- Decodificación especulativa mediante MTP-drafter: activable desde app o línea de comandos.
- Funcionamiento *on-device* sin conexión a red, sin root y con SELinux en modo enforcing.

No se documentan capacidades de agentes multipaso prolongados, ni de otras modalidades externas a las anteriores.

## Casos de uso
- Asistente en dispositivo en apps de Pixel: integrar el `.litertlm` en una aplicación Android de Dearlie como Edge Gallery y ofrecer chat, resumen de pantalla y transcripción de notas de voz sin enviar datos a la nube.
- Atención al cliente *in-app* sin conexión: usar los 4.096 tokens de contexto para conversaciones multiturno con historial extenso, manteniendo el estado en el telefonía sin latencia de red.
- Accesibilidad para personas con discapacidad visual: descripciones de escenas y lectura de textos mediante la rama de imagen (demostrado con lectura de carteles).
- Toma de notas de reunión: grabar audio y transcribir en el móvil sin conexión, que el modelo transcribe palabra por palabra según las pruebas.
- Automatización de capturas de pantalla: procesar y responder a preguntas sobre pantallazos con salida de 800 y pocos tokens a ~21 tok/s en Pixel 11.
- Prototipado de funciones de IA locales sin infraestructura: usar la CLI de LiteRT-LM para pruebas reproducibles en dispositivos antes de integrar en una app con el SDK.
- Consulta de documentación offline: uso con tool calling en un asistente que accede a APIs locales o bases de datos embebidas (según confirmación de que las llamadas a herramientas funcionan en Pixel 10).
- Evaluación comparativa de rendimiento en NPU para investigadores: medir tok/s, tiempos de lectura y diferencias con/sin drafter en hardware específico de la serie Pixel.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de inferencia medidas sobre dispositivos concretos:

| Medición (Pixel 11 Pro XL, Edge Gallery 1.0.25) | Escritura | Lectura |
|---|---|---|
| Pregunta por texto (281 tokens generados) | 18,4 tok/s | 164 tok/s |
| Pregunta por voz (192 tokens generados) | 19,9 tok/s | 212 tok/s |
| Pregunta sobre captura (858 tokens generados) | 20,9 tok/s | 283 tok/s |

| Otras mediciones | Valor |
|---|---|
| LiteRT-LM 0.20.1, 6 preguntas cortas sin decodificación especulativa (Pixel 11) | 9,0 a 10,7 tok/s |
| LiteRT-LM 0.20.1, con decodificación especulativa (Pixel 11) | 13,1 a 19,6 tok/s |
| Pixel 8 (8 GB), con decodificación especulativa | 4,5 tok/s sin drafter; 7 tok/s con drafter (~50-60% de mejora) |
| RAM de la app durante la ejecución (Pixel 11) | 2,0-2,4 GB |
| Coincidencia con precisión completa (512 palabras siguientes) | 506 de 512 |

## Requisitos de hardware
- Dispositivos objetivo exclusivamente Google Pixel 8, 9, 10 y 11 (chips Tensor G3, G4, G5 y G6 respectivamente). Cada chip requiere un fichero distinto: `Gemma4-E4B-IT_Tensor_G3/G4/G5/G6.litertlm`, de 3,81-3,85 GB.
- Memoria: Pixel 8 con 8 GB de RAM cargó el modelo con imagen y audio activos al mismo tiempo; la app reportó 2,0-2,4 GB de uso en Pixel 11. No hay cifras de VRAM publicadas para GPU/CPU.
- No se puede ejecutar en `llama.cpp`, en navegador ni en teléfonos distintos a los Pixel indicados.
- Opciones de despliegue: app Edge Gallery (variante `ai_edge_gallery_app_tensor_g6.apk`; en Pixel 10 usar `tensor_g5`), Box y la app TPU de ejemplo de Google LiteRT; por CLI, LiteRT-LM `v0.20.1` o superior con `litert_lm_advanced_main` y `libLiteRtDispatch_GoogleTensor.so`. Para la API de agente/CLI, `--backend=npu --max_num_tokens=4096`.
- Latencia y throughput: ver sección de benchmarks. En Pixel 11, escritura 18-22 tok/s con decodificación especulativa activada y lectura 164-283 tok/s; el autor advierte que las mediciones se tomaron en un solo pase en un móvil enfriándose/caliente en carga y que serán inferiores con temperatura alta.

## Comparativa con modelos similares
| Modelo | Tamaño / cuantización | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-IT-Tensor-NPU (este) | W4A16, INT8 KV, 3,81-3,85 GB por chip | 4.096 tokens | Pixel 8-11 (NPU Tensor G3-G6) | Apache 2.0 | Hugging Face (2.402 descargas, 2 likes) |
| Gemma 4 E4B-it oficial (`google/gemma-4-E4B-it`) | Precisión completa / QAT q4_0 | No disponible en esta ficha | GPU/CPU futuro; base de este paquete | No disponible en esta ficha | Hugging Face (repositorio oficial) |
| `litert-community/Gemma4-E4B-IT-Tensor-NPU` | Previsiblemente misma familia | No disponible | Pixel | Apache 2.0 (según discusión enlazada) | Hugging Face (referenciado en la model card) |

No hay más modelos comparables documentados en la información disponible; no se ofrecen cifras de rendimiento de terceros que no hayan sido publicadas en esta ficha.

## Limitaciones y advertencias
- Terceros: es un paquete de la comunidad `@xThr45hx`, no producido ni avalado por Google; la model card lo indica explícitamente.
- Exclusivo de NPU Tensor en Pixel 8-11: los ficheros no funcionan en `llama.cpp`, en navegador ni en otros teléfonos. Elegir el fichero correcto por chip es obligatorio; un fichero para G3 no sirve para G5/G6.
- Contexto limitado a 4.096 tokens: la calidad en conversaciones largas se degrada; en pruebas de más de 3.500 tokens se registraron 1 error de 15 (Pixel 11) y 1 de 16 (Pixel 9), con un fallo de aritmética reproducido (40 mm a 1 hora/25 mm debía ser 1,6 horas y respondió 1 y 1,2). El autor recomienda verificar los cálculos manualmente.
- Decodificación especulativa no determinística: con el drafter activado, 16 de 28 respuestas largas variaron respecto a la ejecución sin drafter; aunque en 15 de 16 el modelo principal consideró las alternativas equivalentes, la salida puede requerir validaciones extras en producción.
- Memoria: si la app se cierra durante la carga con imagen y audio activos, el autor sugiere reimportar con ambos desactivados; no se garantiza el cargado simultáneo en dispositivos de 8 GB con temperatura alta.
- Licencia Apache 2.0 declarada, pero sin mención de términos adicionales del modelo base (Gemma suele tener una licencia de uso comunitaria propia); conviene verificar la licencia del modelo base oficial antes de uso comercial.
- Idiomas no documentados: no se especifica en esta ficha cobertura multilingüe del paquete; todo uso en castellano debería validarse empíricamente.
- Rendimiento condicionado por temperatura: las cifras de tok/s se obtuvieron en un único pase en un móvil enfrío y cargando; en uso sostenido serán menores.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/Gemma4-E4B-IT-Tensor-NPU
- Modelo base oficial: https://huggingface.co/google/gemma-4-E4B-it
- Variante QAT del modelo base: `google/gemma-4-E4B-it-qat-q4_0-unquantized` (referenciado en la model card, sin URL directa publicada).
- Discusión de `@Fatman88` (Pixel 10): https://huggingface.co/litert-community/Gemma4-E4B-IT-Tensor-NPU/discussions/1
- Comentario de George Goose (Pixel 8): https://github.com/xThr45hx-npu/pixel-tensor-npu/issues/4#issuecomment-8244695648
- Releases de Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- App de ejemplo TPU de Google: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/google/sample_app_tpu
- Box (cliente alternativo): https://github.com/jegly/Box/releases
- Repositorio del autor: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Fichero de textos y números de las pruebas del drafter: `recipes/tests/drafter_on_off.txt` (referenciado en la model card, sin URL directa).

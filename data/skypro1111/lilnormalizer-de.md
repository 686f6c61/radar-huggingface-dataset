# skypro1111/lilnormalizer-de

## Resumen

lilnormalizer-de (v2) es un modelo de normalización de texto para síntesis de voz (TTS) en alemán, desarrollado por skypro1111. Su tarea es convertir texto escrito en bruto (números, fechas, abreviaturas, rangos, unidades compuestas, IBAN, URLs, correos, etc.) en su forma verbalizada y pronunciable, respetando las inflexiones de caso y género del alemán. Resuelve un problema clásico de los pipelines TTS: la brecha entre el texto escrito y el texto que un motor de voz puede leer correctamente.

Se trata de un modelo puramente neuronal, de 13,06 millones de parámetros, con una arquitectura de transformer a nivel de carácter (6 capas de codificador y 6 de decodificador) combinada con una capa CRF para la detección de spans, un planificador de morfología y un decodificador de caracteres con caché KV. Se ha entrenado desde cero sobre 400.544 filas alemanas, sin preprocesado basado en regex ni reglas, y sin tokens desconocidos. Es relevante ahora porque ofrece una alternativa compacta, con licencia Apache-2.0, ejecutable en CPU vía ONNX e incluso íntegramente en navegador mediante WebAssembly SIMD, lo que facilita su integración en pipelines TTS de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter (6 capas encoder + 6 capas decoder) con CRF, planificador de morfología y decoder de caracteres con caché KV |
| Parametros totales | 13.062.886 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos ONNX se distribuyen en FP32) |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch/best.pt`) y ONNX (`encoder.onnx`, `spans.onnx`, `decoder_step.onnx`) |

## Arquitectura y entrenamiento

lilnormalizer-de v2 es un modelo puramente neuronal que afronta la normalización de texto como una tarea de text2text. El componente de entrada es un transformer a nivel de carácter con 6 capas de codificador y 6 de decodificador, con un vocabulario de 1.285 tokens. La detección de los fragmentos que deben verbalizarse se resuelve con una capa CRF de 28 clases sobre una cabeza de "span pooling", que identifica los límites de los spans relevables. A continuación, un planificador de morfología y un decodificador de caracteres con caché KV se encargan de generar la verbalización final, manejando inflexiones de caso y género del alemán.

El entrenamiento se realizó desde cero sobre 400.544 filas alemanas preendurecidas, según el autor, sin preprocesado por regex ni reglas y sin tokens de vocabulario desconocido. La exportación a ONNX (opset 17) se verificó frente a la implementación PyTorch con diferencias máximas en torno a 1,5e-5 y 3,4e-5 según el submodelo. Se han cuidado explícitamente casos complejos del alemán: genitivos ("Aufgrund eines Unfalls", "des vierzehnten Stockwerks"), distinción entre años y cantidades de cuatro cifras, meses abreviados, rangos con unidades compuestas ("700–870 €/t", "50–100 Mbit/s"), abreviaturas legales y de referencia ("§ 242 BGB", "Abb. 3"), álgebra con letras, IBAN, URLs, correos y hashtags. El repositorio incluye asimismo las métricas de entrenamiento por paso (hasta el paso 70.000) y 12 sondas multidisciplinares verificadas como idénticas entre PyTorch y ONNX Runtime.

## Capacidades

- Normalización de texto alemán para TTS: verbalización de números, fechas, años y cantidades.
- Inflexión de caso y género en alemán, incluyendo genitivo ("eines Unfalls", "des vierzehnten Stockwerks").
- Desambiguación de años de cuatro cifras frente a cantidades ("Im Jahr 1998" frente a "1998 Kunden").
- Expansión de meses abreviados ("Jan."–"Dez.").
- Manejo de rangos y unidades compuestas ("700–870 €/t", "50–100 Mbit/s").
- Expansión de abreviaturas legales y de referencia ("§ 242 BGB", "Abb. 3", "Tab. 2").
- Verbalización de álgebra con letras ("a + b > c", "x² + y² = z²").
- Verbalización de IBAN, URLs, correos electrónicos, hashtags y alargamientos.
- Ejecución en PyTorch, en ONNX Runtime para CPU y en navegador mediante WASM SIMD.
- No consta soporte de tool calling, agentes, visión ni audio; no es un modelo conversacional sino de transformación de texto.

## Casos de uso

- Pipeline TTS para asistentes de voz en alemán: insertar el modelo como etapa de normalización antes del motor de síntesis permite convertir números, fechas y abreviaturas en texto pronunciable de forma consistente, evitando reglas manuales frágiles y manteniendo la prosodia al respetar la inflexión de caso.
- Locución de noticias y artículos: supone un normalizador específico para alemán que resuelve años, cantidades, porcentajes, unidades compuestas y abreviaturas legales; se integraría en el backend de un sistema TTS de medios para leer informaciones de forma natural.
- Accesibilidad y lectura de documentos: convierte fragmentos normativos, referencias legales ("§ 242 BGB", "Abb. 3") y datos tabulares en texto hablado para lectores de pantalla en alemán.
- Verbalización en aplicaciones web sin servidor: la versión ONNX + WASM permite ejecutar la normalización íntegramente en el navegador, útil en editores TTS, herramientas de accesibilidad o demos con requisitos de privacidad.
- Datos financieros y de contacto: la verbalización de IBAN y correos es aplicable a sistemas de atención al cliente o notificaciones bancarias por voz en alemán, reduciendo errores de lectura.
- Herramientas educativas y de matemáticas: la verbalización de expresiones algebraicas ("x² + y² = z²") permite que plataformas de aprendizaje en alemán lean fórmulas y desigualdades.
- Normalización en preprocesado de corpus/ASR-TTS: como preprocesador de datasets en alemán para alinear texto y audio en pipelines de entrenamiento o evaluación de sistemas de voz.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Normalizacion de texto TTS (aleman) | lilnormalizer-de-dataset (val) | Sentence Exact Match (2k val) | 98,6 |
| Normalizacion de texto TTS (aleman) | lilnormalizer-de-dataset (val) | Span Boundary F1 | 99,39 |
| Normalizacion de texto TTS (aleman) | gold_eval_de (500 frases gold sin solapamiento) | Exact Match | 68,4 |
| Normalizacion de texto TTS (aleman) | benchmark_de_v1 (240 frases alemanas multidisciplinares) | Exact Match | 75,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint completo en FP32 ocupa aproximadamente 52,33 MB en PyTorch y los tres artefactos ONNX suman unos 54,4 MB.
- GPU recomendadas: no requiere GPU; es apto para ejecución en CPU vía ONNX Runtime y en navegador vía WASM SIMD.
- Cabe en cualquier GPU de consumo, y en equipos sin GPU, dado su tamaño reducido.
- Opciones de despliegue: PyTorch (`pytorch/best.pt`), ONNX Runtime (`onnx/encoder.onnx`, `onnx/spans.onnx`, `onnx/decoder_step.onnx`) y WebAssembly SIMD en navegador (onnxruntime-web). No se detalla soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La ficha no proporciona datos de rendimiento de normalizadores TTS comparables con mediciones homogéneas. El autor ofrece variantes por idioma de la misma familia, con las que puede compararse cualitativamente:

| Modelo | Idioma | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| lilnormalizer-de | Alemán (de) | 13,06M | Apache-2.0 | Hugging Face, ONNX, WASM |
| lilnormalizer-en | Inglés (en) | no disponible | Apache-2.0 | Hugging Face |
| lilnormalizer-es | Español (es) | no disponible | Apache-2.0 | Hugging Face |
| lilnormalizer-pl | Polaco (pl) | no disponible | Apache-2.0 | Hugging Face |
| lilnormalizer-uk | Ucraniano (uk) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de comparativas con normalizadores basados en reglas o con otros modelos neuronales de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado solo para alemán; no debe usarse en otros idiomas.
- Los benchmarks declarados no están verificados externamente (`verified: false`), y la caída entre el split de validación (98,6) y conjuntos gold sin solapamiento (68,4) o benchmarks multidisciplinares (75,0) sugiere una generalización limitada a datos no vistos.
- Al ser un modelo de normalización de texto, no es apto para generación libre, conversación ni razonamiento.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento se distribuyen bajo CC-BY-4.0, lo que exige mantener la atribución correspondiente.
- No hay información sobre cuantización ni sobre rendimiento en producción con grandes volúmenes de texto.
- No se detalla longitud de contexto máxima; conviene asumir fragmentos cortos de texto por frase o span.
- Riesgo de errores en casos morfológicos poco representados o en variantes regionales del alemán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-de
- Demo en navegador (WASM, alemán): https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=de
- Dataset: https://huggingface.co/datasets/skypro1111/lilnormalizer-de-dataset
- Variante en ucraniano: https://huggingface.co/skypro1111/lilnormalizer-uk
- Variante en inglés: https://huggingface.co/skypro1111/lilnormalizer-en
- Variante en español: https://huggingface.co/skypro1111/lilnormalizer-es
- Variante en polaco: https://huggingface.co/skypro1111/lilnormalizer-pl

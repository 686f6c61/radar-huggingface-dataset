# Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yogeshan v0.1 es un modelo text-to-speech (TTS) de un solo locutor desarrollado por Suarify, pensado para generar voz en Singlish, Manglish, malayo, mandarín y situaciones de code-switching entre esos idiomas. Se distribuye como un único fichero ONNX de 1.998.395 bytes (aproximadamente 2 MB), lo que supone una reducción del 78,4% respecto a la versión original Yogeshan v1 de 9 MB.

El modelo sintetiza audio mono a 24 kHz y combina un predictor compacto de prosodia (timing, pitch y energía) con bloques decodificadores de pesos de baja precisión calibrados. El predictor se entrenó con 800 prompts y se validó sobre 60 entradas, todas renderizadas como audio finito y no silencioso, con una diferencia de duración media absoluta del 2,90% respecto al modelo original.

Su relevancia radica en el tamaño extremadamente reducido, que permite ejecutar TTS en entornos con recursos muy limitados, y en el soporte explícito de code-switching entre inglés, malayo, mandarín y tamil romanizado, un caso poco cubierto por los modelos TTS convencionales. El tamil es experimental y queda fuera de la comprobación de timing de los 60 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor compacto de prosodia más bloques decodificadores con pesos de baja precisión calibrados; detalles de arquitectura no disponibles |
| Parametros totales | No disponible (el fichero ONNX ocupa 1.998.395 bytes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | Pesos de baja precisión calibrados (sin detalle del esquema exacto); cuantización adicional no disponible |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh), tamil (ta); Singlish y Manglish como variantes de code-switching |
| Licencia | Apache-2.0 (con posibles excepciones de licencias upstream: CC BY-SA 4.0 de Wiktionary y léxicos Hokkien, CC BY 4.0 de fuentes cantonés) |
| Formato de pesos | ONNX (fichero kuih-tts-2m-yogeshan-0.1.onnx) |

## Arquitectura y entrenamiento

La información disponible describe un modelo TTS que separa la predicción de prosodia (timing, pitch y energía) de la síntesis acústica. El predictor compacto se entrenó con 800 prompts y el modelo conserva bloques decodificadores con pesos de baja precisión calibrados. La salida es audio mono a 24 kHz. El frontend en Python procesa el texto antes de la inferencia y aplica ecualización (opciones match, bright u off) después de la síntesis. No se especifica el tipo exacto de arquitectura base (transformer, SSM, etc.) ni el número de parámetros totales.

En cuanto al entrenamiento, se indica que el predictor vio 60 prompts adicionales de tamil, si bien el tamil es experimental. No se reporta el número total de tokens de audio, la composición completa del dataset, ni si se empleó RLHF, DPO o técnicas de alineación. La validación reportada es técnica: 60 entradas produjeron audio finito y no silencioso con una diferencia de duración media absoluta del 2,90% frente al modelo original, aunque esa comprobación no mide pronunciación ni naturalidad.

## Capacidades

- Generación de voz (text-to-speech) mono a 24 kHz para un único locutor (Yogeshan).
- Soporte de Singlish y Manglish como variantes de inglés de Singapur y Malasia.
- Soporte de code-switching entre inglés, malayo, mandarín y otros idiomas en una misma frase.
- Malayo y mandarín como idiomas soportados de forma nativa según el frontmatter.
- Tamil experimental: el script tamil se romaniza y se enruta por las reglas de pronunciación del malayo; queda fuera de la comprobación de timing de 60 prompts.
- Control de prosodia en inferencia: pitch en semitonos, rango de variación de pitch, velocidad y ecualización (match, bright, off).
- No se indican capacidades de tool calling, agentes, visión, audio de entrada ni reasoning.

## Casos de uso

- Asistentes de voz para usuarios de Singapur y Malasia: el modelo genera respuestas habladas en Singlish y Manglish naturales, incluyendo cambios de idioma dentro de la misma frase, algo habitual en estos mercados.
- Atención al cliente multilingüe automatizada: permite responder en inglés, malayo y mandarín en un mismo flujo conversacional sin cambiar de modelo TTS, reduciendo la complejidad del pipeline.
- Sistemas embebidos y dispositivos con pocos recursos: con un fichero ONNX de aproximadamente 2 MB, el modelo puede desplegarse en hardware de memoria muy limitada donde otros modelos TTS de 9 MB o más no caben.
- Navegación y anuncios en transporte público: generación de avisos en malayo, mandarín e inglés con prosodia controlable (velocidad y pitch) en un entorno de cómputo reducido.
- Prototipos de aplicaciones educativas o de e-learning: el soporte de code-switching facilita contenidos que mezclan inglés con mandarín y malayo en explicaciones.
- Generación de contenido breve para redes o atención telefónica: la síntesis a 24 kHz con ecualización configurable ofrece clips de voz cortos sin infraestructura pesada.
- Investigación en TTS multilingüe y code-switching: el modelo es útil como referencia ligera para comparar técnicas de compresión (reducción del 78,4% frente a v1) y calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es de validación técnica: sobre 60 prompts, todos renderizaron audio finito y no silencioso, con una diferencia de duración media absoluta del 2,90% respecto al modelo original. Esa comprobación no evalúa pronunciación ni naturalidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ONNX ocupa aproximadamente 2 MB, por lo que el requisito fundamental es la memoria del runtime (dependencias Python y procesamiento del frontend), no explicitado.
- GPU recomendadas: no disponible; el tamaño tan reducido sugiere que puede ejecutarse en CPU, aunque esto no se afirma en la información disponible.
- ¿Cabe en GPU de consumo?: prácticamente con certeza por el tamaño de pesos (2 MB), pero no hay confirmación explícita de despliegue en GPUs concretas.
- Opciones de despliegue: ONNX (librería declarada), con un script `synth.py` y `requirements.txt` en el repositorio; requiere `spacy` con el modelo `en_core_web_sm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles; solo se reporta la diferencia de duración relativa del 2,90% frente al modelo original.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| Kuih TTS 2MB · Yogeshan v0.1 | 1.998.395 bytes (ONNX) | en, ms, zh, ta (tamil experimental), Singlish/Manglish | Apache-2.0 | Disponible en Hugging Face |
| Kuih TTS Yogeshan v1 (9 MB) | 9 MB | no disponible en detalle | Apache-2.0 según el repositorio | Disponible en Hugging Face |
| Otros modelos TTS de tamaño similar | no disponible | no disponible | no disponible | — |

Comparativa adicional disponible: Yogeshan v1 (9 MB) funciona como referencia directa, y el 2MB v0.1 ocupa un 78,4% menos de espacio. No se dispone de comparativas con modelos TTS de terceros en la información proporcionada.

## Limitaciones y advertencias

- El soporte de tamil es experimental: el script tamil se romaniza y se rutea por reglas de pronunciación del malayo, con posible pérdida de precisión; además queda fuera de la validación de timing de 60 prompts.
- La validación reportada mide solo finitud, no silencio y duración relativa; no mide pronunciación ni naturalidad, por lo que puede haber degradación perceptual frente al modelo original.
- No se detallan sesgos conocidos, pero al tratarse de un modelo entrenado con 800 prompts, la cobertura de dominios y estilos puede ser limitada.
- Riesgo de alucinación no evaluado en este contexto; en TTS se traduce habitualmente en pronunciación incorrecta o prosodia atípica en entradas fuera de dominio.
- Licencia Apache-2.0 para pesos y código, pero con posibles excepciones upstream (CC BY-SA 4.0 de Wiktionary y léxicos Hokkien, CC BY 4.0 de fuentes cantonés); conviene revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- El modelo se ofrece "AS IS" sin garantía ni responsabilidad por parte de Suarify.
- El tamaño de 2 MB no incluye diccionarios de pronunciación, dependencias de Python ni memoria del runtime, por lo que el despliegue real requiere más recursos que el fichero ONNX.
- El tamaño del repositorio se reporta como 0.0 GB en la metadata, coherente con el tamaño reducido, pero no detalla el total tras descargar muestras y dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1
- Modelo original Yogeshan v1 (9 MB): https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra compacta: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1/resolve/main/samples/Yogeshan_2M.wav
- Comparación emparejada A/B: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1/resolve/main/samples/Yogeshan_AB.wav
- Resultados de validación: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1/blob/main/validation.json

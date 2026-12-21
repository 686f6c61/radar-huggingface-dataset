# puar-playground/pocket-ayaka

## Resumen

Pocket Ayaka es un modelo de texto a voz (TTS) de voz única desarrollado por puar-playground, un fine-tune de kyutai/pocket-tts orientado a la síntesis de mandarín, inglés y texto mixto (code-switching entre ambos idiomas). El modelo está pensado para funcionar en CPU de portátil a velocidad superior al tiempo real y sin necesidad de audio de referencia, lo que lo hace adecuado para prototipado rápido y despliegues ligeros.

El modelo se presenta en la model card con 18,9 millones de parámetros, repartidos en un modelo autorregresivo de flujo de 16,3 millones y un decodificador Mimi de 2,6 millones. Los metadatos del Hub reportan 28.678.259 parámetros en los pesos completos, una discrepancia que conviene verificar antes de planificar el despliegue. La salida es audio float32 a 24 kHz y la licencia es CC-BY-4.0.

Su relevancia actual radica en que cubre un caso poco frecuente: TTS bilingüe chino-inglés de tamaño muy reducido, con API de streaming y pesos publicados en safetensors, lo que permite ejecutarlo en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo de flujo (16,3 M) + decodificador Mimi (2,6 M) |
| Parametros totales | 18,9 M segun model card; 28.678.259 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | Chino mandarín, inglés y texto mixto |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (librería PyTorch, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo autorregresivo de flujo de 16,3 millones de parámetros con un decodificador de audio Mimi de 2,6 millones, heredado de la base kyutai/pocket-tts. El modelo es de voz única y no requiere audio de referencia en inferencia, es decir, la voz está fijada en los pesos. La síntesis se expone mediante dos métodos: `synthesize`, que devuelve un array numpy float32 a 24 kHz, y `stream`, que entrega el audio por fragmentos para reproducción progresiva.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineación. El modelo es un fine-tune de kyutai/pocket-tts, pero no se detalla el corpus utilizado para el ajuste. Un detalle técnico relevante es la dependencia fijada de `pypinyin==0.55.0`: el diccionario de esa versión determina la lectura de los caracteres polifónicos del chino, por lo que cambiar la versión puede alterar la pronunciación.

## Capacidades

- Síntesis de voz de voz única a partir de texto en mandarín, inglés y texto mixto (por ejemplo, frases que alternan chino e inglés).
- Generación de audio a 24 kHz en formato float32, lista para escribir con soundfile.
- Streaming de audio por fragmentos mediante el método `stream`, adecuado para reproducción mientras se genera.
- Control de la variabilidad de la salida mediante los parámetros `temperature` (por defecto 0,3; valores más bajos dan resultados más estables) y `seed`.
- Inferencia en CPU a velocidad superior al tiempo real, sin audio de referencia.
- Ejecución en GPU moviendo el modelo con `tts.to("cuda")`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni clonación de voz.

## Casos de uso

- Lectura de texto mixto chino-inglés en interfaces de usuario: el modelo sintetiza frases que mezclan caracteres chinos y palabras en inglés, un escenario habitual en aplicaciones para hablantes bilingües, sin necesidad de cambiar de motor TTS entre idiomas.
- Prototipado de asistentes de voz en portátil: al ser más rápido que el tiempo real en CPU, permite iterar sobre guiones y voces en un equipo sin GPU antes de pasar a producción.
- Generación de audio para contenido educativo de idiomas: se puede usar para producir locuciones de vocabulario y frases de ejemplo en mandarín e inglés con una sola voz consistente.
- Reproducción progresiva en aplicaciones interactivas: el método `stream` entrega el audio por fragmentos, lo que reduce la latencia percibida en respuestas largas de un chatbot o asistente.
- Automatización de avisos y notificaciones: con 18,9 M de parámetros y un repo de 0,1 GB, el modelo cabe en entornos con recursos muy limitados y puede generar mensajes cortos bajo demanda.
- Pruebas de regresión de pipelines TTS: al fijar `seed` y `temperature`, las salidas son reproducibles, lo que facilita comparar cambios en el texto de entrada o en la versión de pypinyin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modelo es más rápido que el tiempo real en CPU de portátil, sin cifras de latencia, RTF ni métricas de calidad (MOS, WER de ASR de vuelta, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 18,9 M de parámetros en fp32 los pesos ocupan del orden de 75 MB, y en fp16 la mitad, por lo que la huella es mínima.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: la vía documentada es `transformers` con `trust_remote_code=True`, más `torch`, `safetensors`, `sentencepiece`, `pypinyin==0.55.0` y `soundfile`. También hay una herramienta de línea de comandos en el repositorio de código (`synthesize.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica que es más rápido que el tiempo real en CPU de portátil, pero no se publican cifras concretas de RTF ni de latencia por fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Ayaka (puar-playground) | 18,9 M (card) / 28,7 M (Hub) | zh, en | No disponible | CC-BY-4.0 | Hugging Face + GitHub |
| kyutai/pocket-tts (modelo base) | No disponible en la informacion | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Otras alternativas TTS ligeras | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible con los datos proporcionados es frente a su modelo base, kyutai/pocket-tts, del que Pocket Ayaka es un fine-tune. No se dispone de información sobre parámetros, licencia ni rendimiento del modelo base en esta ficha, ni de otros modelos TTS comparables.

## Limitaciones y advertencias

- Voz única: no hay clonación de voz ni selección de hablante; la voz está fijada en los pesos.
- Solo cubre mandarín e inglés; no se documenta soporte para otros idiomas.
- La pronunciación de caracteres polifónicos del chino depende del diccionario de `pypinyin==0.55.0`; actualizar esa dependencia puede cambiar la salida.
- Discrepancia entre los 18,9 M de parámetros de la model card y los 28.678.259 de los metadatos del Hub: conviene verificar el recuento real antes de dimensionar el despliegue.
- No se han publicado benchmarks de calidad ni de latencia, por lo que no hay evidencia objetiva de fidelidad de la síntesis.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; hay que revisarlo antes de usarlo en producción.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige acreditar al autor y no admite restricciones adicionales sobre el material derivado.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, por lo que no hay historial de uso ni validación comunitaria.
- No se documentan mecanismos de seguridad frente a texto malicioso ni límites de longitud de entrada; el comportamiento con entradas muy largas no está descrito.

## Enlaces

- Hugging Face: https://huggingface.co/puar-playground/pocket-ayaka
- Repositorio de código: https://github.com/puar-playground/pocket-ayaka
- Modelo base: https://huggingface.co/kyutai/pocket-tts

# Suarify/kuih-tts-yvonneta-singlish-1mb-v0.2

## Resumen

kuih-tts-yvonneta-singlish-1mb-v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, diseñado para generar una voz femenina en singlish con capacidad de alternancia de código (code-switching) hacia malayo, mandarín y tamil. Se distribuye como un único fichero ONNX de 984.950 bytes en cuantización int8, con salida de audio mono a 24 kHz y ejecución posible en CPU sin necesidad de GPU.

El modelo forma parte de la familia Kuih TTS, que incluye variantes de 1 MB (esta versión y una variante "fast" de 991.590 bytes) y de 9 MB (9.270.946 bytes). Su relevancia actual radica en su tamaño extremadamente reducido, que lo hace apto para entornos con recursos muy limitados, aplicaciones en navegador y despliegues en el borde, siempre que se use junto al runtime de Kuih TTS (JavaScript o Python) publicado en GitHub.

El repositorio contiene únicamente el fichero ONNX; no incluye código de inferencia ni configuración adicional. No se han publicado resultados de benchmarks ni medidas de calidad para este tamaño de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz destilado; el autor indica que es un "student model" entrenado sobre clips de una voz clonada) |
| Parametros totales | no disponible (tamaño del fichero ONNX: 984.950 bytes en int8) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero ONNX de 984.950 bytes) |
| Idiomas soportados | en, ms, zh, ta (con alternancia de código singlish/manglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kuih-tts-yvonneta-singlish-1mb-v0.2.onnx`) |

## Arquitectura y entrenamiento

La información disponible indica que se clonó una voz de referencia sobre líneas en inglés de Singapur, malayo, mandarín y tamil romanizado, y que posteriormente se entrenó un modelo estudiante ("student model") pequeño sobre los clips generados. No se especifica la arquitectura interna del modelo (tipo de red, componentes de vocoder, mecanismo de síntesis ni número de parámetros), ni el número de tokens o horas de audio empleados en el entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

El resultado es un modelo de voz femenina denominado "Yvonetta" que genera audio mono a 24 kHz y soporta alternancia de código entre inglés de Singapur y las otras tres lenguas. La inferencia debe realizarse con el runtime Kuih TTS (repositorios `suarify/kuih-tts` en JavaScript y `suarify/kuih-tts-py` en Python), especificando la voz `yvonneta`.

## Capacidades

- Síntesis de voz femenina en singlish con alternancia de código hacia malayo, mandarín y tamil.
- Generación de audio mono a 24 kHz.
- Ejecución en CPU sin GPU dedicada, gracias a su tamaño reducido (984.950 bytes en int8).
- Integración con el runtime Kuih TTS en JavaScript (con demo en navegador) y en Python.
- Descarga y ejecución sin necesidad de token ni inicio de sesión en Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente en Singapur y Malasia: el modelo puede sintetizar respuestas en singlish con alternancia natural a malayo o mandarín, adecuado para asistentes telefónicos o chatbots con salida de voz en mercados multilingües de la región.
- Aplicaciones web en navegador: al ejecutarse mediante el runtime JavaScript de Kuih TTS y caber en 1 MB, puede integrarse en demos o interfaces web que requieran voz sintética sin depender de servicios en la nube.
- Dispositivos con recursos limitados: su tamaño en int8 y la ejecución en CPU permiten desplegarlo en Raspberry Pi, dispositivos IoT o entornos embebidos para avisos y locuciones locales.
- Prototipado rápido de voces multilingües: investigadores que necesiten una voz base en singlish/manglish para experimentos de diálogo o evaluación de sistemas de voz pueden usar este modelo como punto de partida sin infraestructura GPU.
- Sistemas de accesibilidad: lectura en voz alta de contenido en inglés de Singapur con inserción de fragmentos en malayo, mandarín o tamil romanizado, útil para aplicaciones de lectura asistida en contextos multilingües.
- Generación de audio para contenidos locales: locuciones para vídeos, anuncios o material educativo dirigidos a audiencias de Singapur y Malasia, donde el code-switching es habitual en el habla cotidiana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la calidad para este tamaño no se ha medido todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; no requiere GPU.
- Compatibilidad con GPU de consumo: no es necesaria, aunque podría ejecutarse en cualquier GPU si el runtime lo permite (no documentado).
- Opciones de despliegue: runtime Kuih TTS en JavaScript (`suarify/kuih-tts`, con demo en navegador) y en Python (`suarify/kuih-tts-py`), usando la voz `yvonneta`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables a este modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yvonneta-singlish-1mb-v0.2 | TTS (ONNX int8) | 984.950 bytes | en, ms, zh, ta | Apache-2.0 | Hugging Face + runtimes GitHub |
| kuih-tts-yvonneta-singlish-1mb-fast-0.2 | TTS (ONNX int8) | 991.590 bytes | en, ms, zh, ta | Apache-2.0 | Hugging Face |
| kuih-tts-yvonneta-singlish-9mb-v0.2 | TTS (ONNX int8) | 9.270.946 bytes | en, ms, zh, ta | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El tamil es el idioma más débil y no ha sido revisado por un hablante nativo; se aprendió a partir de texto romanizado y el script tamil se convierte a forma romanizada antes de la lectura, por lo que se pierden diferencias fonéticas.
- Algunas expresiones coloquiales (slang) y nombres propios pueden pronunciarse incorrectamente.
- La calidad del modelo para este tamaño no se ha medido; no hay métricas objetivas (MOS, WER, etc.) publicadas.
- No se documentan sesgos específicos, pero al estar entrenado sobre una voz clonada y un conjunto limitado de clips, puede presentar limitaciones de cobertura léxica y prosódica.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de errores de pronunciación o entonación en texto fuera del dominio de entrenamiento.
- El modelo se distribuye "AS IS", sin garantía de ningún tipo ni cobertura de responsabilidad por parte de Suarify.
- La licencia Apache-2.0 permite uso comercial, pero deben consultarse los términos completos y créditos en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`.
- El repositorio solo contiene el fichero ONNX; es imprescindible usar el runtime Kuih TTS para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-v0.2
- Variante 1MB Fast: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-fast-0.2
- Variante 9MB: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2
- Runtime JavaScript: https://github.com/suarify/kuih-tts
- Runtime Python: https://github.com/suarify/kuih-tts-py

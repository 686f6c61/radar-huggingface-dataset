# Suarify/kuih-tts-yvonneta-singlish-1mb-fast-0.2

## Resumen

Kuih TTS Yvonetta Singlish 1MB Fast 0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX de tamano muy reducido (991.590 bytes), desarrollado por Suarify. Genera una voz femenina de Singlish capaz de cambiar entre inglés de Singapur, malayo, mandarín y tamil en una misma locución, es decir, está orientado a code-switching entre esas cuatro lenguas. Se ejecuta en CPU y produce audio mono a 24 kHz.

Su relevancia radica en el perfil de despliegue: con menos de 1 MB de pesos cuantizados en int8, es apto para entornos con recursos mínimos (navegador, dispositivos embebidos o servicios sin GPU). El modelo es un student destilado a partir de una voz de referencia clonada sobre frases en inglés singapurense, malayo, mandarín y tamil romanizado. El repositorio contiene únicamente el archivo ONNX y requiere el runtime Kuih TTS (JavaScript o Python) para su inferencia.

No se dispone de datos publicados sobre arquitectura interna, número de parámetros, ventana de contexto ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz exportada a ONNX (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS de texto a voz, sin ventana de contexto declarada) |
| Tipos de cuantizacion | int8 (pesos cuantizados; archivo de 991.590 bytes) |
| Idiomas soportados | inglés (Singlish), malayo (Manglish), mandarín, tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo kuih-tts-yvonneta-singlish-1mb-fast-0.2.onnx) |

Datos adicionales declarados por el autor: salida de audio a 24 kHz, canal mono, ejecución en CPU, y variantes hermanas de 1 MB (984.950 bytes) y 9 MB (9.270.946 bytes).

## Arquitectura y entrenamiento

El autor indica que se clonó una voz de referencia sobre frases en inglés de Singapur, malayo, mandarín y tamil romanizado, y que sobre esos clips se entrenó un modelo student pequeno. No se especifica la arquitectura concreta del student (tipo de red, capas, mecanismo de síntesis), ni el volumen de datos, ni si hubo etapas de ajuste adicional.

La innovación destacable es la combinación de tres factores: soporte de code-switching entre cuatro lenguas del entorno singapurense, cuantización int8 que deja el artefacto por debajo de 1 MB y ejecución en CPU. El tamil se aprende a partir de texto romanizado: antes de la síntesis, el texto en escritura tamil se convierte a forma romanizada, lo que implica pérdida de matices fonéticos.

## Capacidades

- Síntesis de voz femenina (voz "yvonneta") a partir de texto.
- Code-switching entre inglés de Singapur (Singlish), malayo (Manglish), mandarín y tamil dentro de una misma locución.
- Conversión de texto tamil a forma romanizada antes de la lectura.
- Salida de audio mono a 24 kHz.
- Ejecución en CPU sin necesidad de GPU.
- Inferencia mediante runtime Kuih TTS en JavaScript (con demo de navegador) o Python.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Locución de avisos y anuncios en Singapur: el modelo puede leer mensajes que mezclan inglés, malayo, mandarín y tamil, algo habitual en comercios y transporte público, gracias al soporte de code-switching y a su ejecución en CPU para sistemas de megafonía con hardware modesto.
- Asistentes de voz en navegador: con el runtime JavaScript y un archivo de menos de 1 MB, se puede integrar TTS en una web sin servidor GPU, descargando el modelo sin token de Hugging Face.
- Aplicaciones móviles o embebidas con memoria limitada: el tamano int8 de 991.590 bytes permite incluir la voz en el propio paquete de la aplicación y sintetizar en el dispositivo.
- Prototipado de interfaces conversacionales multilingües: útil para probar flujos de diálogo en entornos singapurenses antes de invertir en un modelo TTS mayor (la variante de 9 MB del mismo autor).
- Generación de audio para contenido educativo de lenguas locales: lectura de frases de ejemplo en malayo, mandarín o tamil romanizado, con la advertencia de revisar la calidad del tamil.
- Servicios de atención telefónica de bajo coste: al ejecutarse en CPU, puede desplegarse en contenedores sin GPU para mensajes pregrabados dinámicos o respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que la calidad para este tamano aún no se ha medido.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU.
- Huella en disco: 991.590 bytes para el archivo ONNX.
- GPU recomendadas: no disponible; no se requiere GPU.
- Compatibilidad con GPU de consumo: no es necesaria; el despliegue objetivo es CPU.
- Opciones de despliegue: runtime Kuih TTS en JavaScript (repositorio suarify/kuih-tts, con demo de navegador) o en Python (repositorio suarify/kuih-tts-py). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. El autor no publica mediciones; la etiqueta "Fast" del nombre alude a la variante, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kuih-tts-yvonneta-singlish-1mb-fast-0.2 | 991.590 bytes (int8) | en (Singlish), ms, zh, ta | ONNX | Apache-2.0 | Variante "Fast" de 1 MB, CPU |
| kuih-tts-yvonneta-singlish-1mb-v0.2 | 984.950 bytes | en (Singlish), ms, zh, ta | ONNX | Apache-2.0 | Variante de 1 MB sin etiqueta "Fast" |
| kuih-tts-yvonneta-singlish-9mb-v0.2 | 9.270.946 bytes | en (Singlish), ms, zh, ta | ONNX | Apache-2.0 | Variante de mayor tamano del mismo autor |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | No se han proporcionado alternativas de otras familias |

La comparación más directa es con las variantes hermanas del mismo autor, que comparten voz, idiomas y licencia y difieren en tamano y perfil de velocidad.

## Limitaciones y advertencias

- El tamil es el idioma más débil y no ha sido revisado por un hablante nativo. Se aprendió a partir de texto romanizado y la escritura tamil se convierte a forma romanizada antes de leer, por lo que se pierden diferencias fonéticas.
- Algunas expresiones coloquiales (slang) y nombres propios pueden pronunciarse incorrectamente.
- La calidad de esta variante de 1 MB no se ha medido; no hay métricas objetivas publicadas.
- No se dispone de información sobre sesgos de la voz clonada ni sobre el dataset de referencia.
- Licencia Apache-2.0 para pesos y código del runtime; los términos completos y créditos están en los archivos LICENSE y NOTICE del repositorio suarify/kuih-tts.
- El modelo y sus salidas se distribuyen "AS IS", sin garantía de ningún tipo ni cobertura de responsabilidad por parte de Suarify.
- Requiere el runtime Kuih TTS (JavaScript o Python) y la selección de la voz "yvonneta"; no es un modelo autónomo de generación de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 29 de diciembre de 2026, por lo que no existe validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-fast-0.2
- Variante 1MB: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-v0.2
- Variante 9MB: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2
- Runtime JavaScript (con demo de navegador): https://github.com/suarify/kuih-tts
- Runtime Python: https://github.com/suarify/kuih-tts-py

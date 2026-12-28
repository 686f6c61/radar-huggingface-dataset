# Suarify/kuih-tts-yvonneta-singlish-1mb-fast-0.1

## Resumen

kuih-tts-yvonneta-singlish-1mb-fast-0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, disenado para generar voz femenina en Singlish (ingles de Singapur) con capacidad de cambio de codigo (code-switching) hacia malayo, mandarin y tamil. El modelo se distribuye como un unico archivo ONNX de 987.322 bytes (en torno a 1 MB) en cuantizacion int8, con salida de audio mono a 24 kHz, y esta pensado para ejecutarse en CPU sin necesidad de GPU.

Su relevancia radica en el tamano extremadamente compacto y en el enfoque en un registro linguistico poco cubierto: el habla code-switching propia de Singapur y Malasia, donde los hablantes alternan ingles, malayo, mandarin y tamil en una misma conversacion. El modelo forma parte de la familia Kuih TTS, que ofrece variantes de 1 MB y 9 MB, y requiere el runtime Kuih TTS (disponible en JavaScript y Python) para su inferencia. Se trata de un modelo derivado mediante clonacion de una voz de referencia y entrenamiento de un estudiante pequeno sobre los clips generados.

La informacion disponible no precisa la arquitectura interna (transformer, SSM, etc.), el numero de parametros ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de TTS, formato ONNX) |
| Parametros totales | no disponible (archivo int8 de 987.322 bytes) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variante "Fast"); otros tipos no disponibles |
| Idiomas soportados | en (singlish/manglish), ms, zh, ta |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico archivo `.onnx`) |

Datos adicionales de la model card: salida de audio mono a 24 kHz, ejecucion en CPU, voz denominada `yvonneta`, y familia de tamanos 1 MB Fast (987.322 bytes), 1 MB (985.965 bytes) y 9 MB (9.270.946 bytes).

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo que si se documenta es el procedimiento de creacion: se clono una voz de referencia sobre frases en singlish, malayo, mandarin y tamil romanizado, y posteriormente se entreno un modelo estudiante pequeno sobre los clips resultantes. Este esquema de destilacion a partir de una voz clonada explica el tamano reducido del artefacto final (bajo 1 MB en int8).

No se proporcionan datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco consta ninguna innovacion tecnica destacable mas alla del propio runtime Kuih TTS, que ejecuta el modelo en JavaScript (navegador) y en Python. El texto en tamil se convierte a forma romanizada antes de la sintesis, lo que implica una perdida de matices foneticos del tamil nativo.

## Capacidades

- Sintesis de voz femenina (voz `yvonneta`) a 24 kHz, mono.
- Code-switching entre ingles de Singapur (singlish/manglish), malayo, mandarin y tamil dentro de un mismo enunciado.
- Ejecucion en CPU, sin GPU, en un runtime especifico (Kuih TTS).
- Distribucion como archivo ONNX unico de ~1 MB, apto para entornos con restricciones fuertes de memoria o de descarga.
- Ejecucion en navegador mediante el runtime JavaScript incluido en el repositorio `suarify/kuih-tts`.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo TTS).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica a un modelo TTS).

## Casos de uso

- Aplicaciones web ligeras de lectura en voz alta en Singapur y Malasia: el modelo se carga desde el navegador con el runtime JavaScript y sintetiza texto en singlish o malayo sin backend dedicado, gracias a su tamano inferior a 1 MB en ONNX int8.
- Asistentes de voz embebidos en dispositivos de bajo consumo (Raspberry Pi, modulos con CPU): el modelo se ejecuta en CPU a 24 kHz, por lo que puede integrarse en kioscos o dispositivos sin GPU.
- Aplicaciones de atencion al cliente en contextos singapurenses: la capacidad de alternar entre ingles, malayo, mandarin y tamil en un mismo dialogo permite responder a usuarios con code-switching natural, un patron habitual en la region.
- Prototipado rapido de locuciones para videojuegos o demos: el reducido tamano y la ejecucion en CPU facilitan iteraciones rapidas en entornos de desarrollo sin infraestructura de GPU.
- Generacion de audio para navegacion o avisos en transporte publico multilingue: el modelo cubre las cuatro lenguas oficiales de Singapur (ingles, malayo, mandarin y tamil) en un unico artefacto compacto.
- Educacion linguistica y demostraciones de code-switching: investigadores pueden reproducir ejemplos de cambio de codigo en singlish y comparar la variante 1 MB Fast con las variantes 1 MB y 9 MB disponibles.
- Pruebas de integracion en pipelines serverless con limites estrictos de memoria: el archivo ONNX de 987.322 bytes cabe en funciones ligeras y evita la descarga de modelos de cientos de MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad para este tamano aun no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU y el artefacto int8 pesa 987.322 bytes.
- GPU recomendadas: no aplica segun la informacion disponible; ejecucion en CPU.
- Compatibilidad con GPU consumer: no disponible (no se documenta soporte GPU; el modelo se ejecuta en CPU).
- Opciones de despliegue: runtime Kuih TTS en JavaScript (navegador) y en Python (`suarify/kuih-tts` y `suarify/kuih-tts-py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| kuih-tts-yvonneta-singlish-1mb-fast-0.1 | 987.322 bytes (int8) | en (singlish), ms, zh, ta | ONNX | Apache-2.0 | no disponible | Variante Fast de la familia Kuih TTS |
| kuih-tts-yvonneta-singlish-1mb-v0.1 | 985.965 bytes | en (singlish), ms, zh, ta | ONNX | Apache-2.0 | no disponible | Variante estandar de 1 MB |
| kuih-tts-yvonneta-singlish-9mb-v0.1 | 9.270.946 bytes | en (singlish), ms, zh, ta | ONNX | Apache-2.0 | no disponible | Variante de mayor tamano de la misma familia |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El tamil es el idioma mas debil y no ha sido revisado por un hablante nativo; se aprendio a partir de texto romanizado y el texto en tamil se convierte a forma romanizada antes de la sintesis, con perdida de diferencias foneticas.
- Algunos argots y nombres propios pueden pronunciarse incorrectamente.
- La calidad de esta variante de 1 MB Fast no se ha medido todavia.
- Riesgo de alucinacion: no disponible en el sentido de generacion de texto; al ser un modelo TTS, el riesgo se manifiesta como prosodia o pronunciacion inexacta.
- El modelo requiere el runtime Kuih TTS especifico; no se documenta compatibilidad con runtimes ONNX genericos de TTS.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que el modelo y sus salidas se ofrecen "AS IS", sin garantia de ningun tipo y sin cobertura de responsabilidad por parte de Suarify.
- No se documentan sesgos conocidos, pero la voz esta limitada a una unica identidad femenina (`yvonneta`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-fast-0.1
- Variante 1 MB: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-1mb-v0.1
- Variante 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1
- Runtime Kuih TTS (JavaScript, demo en navegador): https://github.com/suarify/kuih-tts
- Runtime Kuih TTS (Python): https://github.com/suarify/kuih-tts-py

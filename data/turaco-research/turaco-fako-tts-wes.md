# turaco-research/turaco-fako-tts-wes

## Resumen

Turaco Fako es un modelo de síntesis de voz (text-to-speech) desarrollado por Turaco Research, una iniciativa orientada a construir herramientas de voz y lenguaje para lenguas africanas con poca representación tecnológica. En concreto, Fako convierte texto escrito en *Cameroon Pidgin English* (código ISO `wes`) en audio de 24 kHz, con un tamaño de 109,5 millones de parámetros incluyendo el códec de voz.

El modelo forma parte de la familia Turaco y se distribuye con pesos completos, tokenizador y 16 "flavors" (variantes de entrega) seleccionables que reutilizan los mismos pesos y se diferencian por la referencia de hablante anónimo empleada. Su diseño compacto de seis capas busca que pueda ejecutarse en un portátil o en un navegador sin GPU dedicada, lo que lo hace relevante para aplicaciones de accesibilidad, educación y servicios locales en comunidades que hablan pidgin camerunés.

La ficha se basa en la información pública de la model card en Hugging Face; varios detalles técnicos (datos de entrenamiento, benchmarks, requisitos exactos de hardware) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS compacto de seis capas (detalle interno no disponible) |
| Parametros totales | 109,5 millones (incluye el códec de voz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | Cameroon Pidgin English (`wes`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |
| Frecuencia de muestreo de salida | 24 kHz |
| Pipeline | text-to-speech |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

La model card describe Fako como un modelo TTS ligero con una arquitectura de seis capas y 109,5 millones de parámetros que incluye el códec de voz. No se detalla en la información disponible si se trata de un transformer puro, un modelo híbrido o qué tipo de códec emplea, ni se especifican hiperparámetros como dimensiones de atención, número de cabezas o vocabulario del tokenizador.

Respecto al entrenamiento, la model card indica que en esta versión se amplió el conjunto de entrenamiento más allá de un único hablante, manteniendo la arquitectura compacta. Las 16 variantes ("flavors") corresponden a referencias de distintos hablantes anónimos del split de entrenamiento. No se proporcionan datos sobre número de tokens, horas de audio, composición del dataset, uso de RLHF/DPO ni técnicas de aumento de datos. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz a partir de texto en Cameroon Pidgin English (`wes`) con salida a 24 kHz.
- 16 variantes de entrega seleccionables mediante el parámetro `--flavor` (fako-01 a fako-16), que permiten ajustar ritmo y tono sin cambiar los pesos.
- Ejecución ligera pensada para portátil o navegador sin GPU dedicada.
- Distribución con tokenizador y pesos completos en safetensors y GGUF.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Accesibilidad y lectura en voz alta: convertir textos en pidgin camerunés a audio para personas con discapacidad visual o baja alfabetización, aprovechando la salida a 24 kHz y la ligereza del modelo para ejecutarse en dispositivos modestos.
- Aplicaciones educativas locales: generar locuciones de materiales didácticos en `wes` para escuelas y programas comunitarios, seleccionando entre las 16 variantes para adaptar el tono al público.
- Atención al cliente y avisos automatizados: producir mensajes de voz pregrabados o dinámicos en pidgin para servicios públicos, sanidad o banca local, donde el inglés estándar no es la lengua de uso cotidiano.
- Integración en navegador o aplicaciones web: al ser un modelo de 109,5 millones de parámetros y ~0,7 GB de repo, puede desplegarse en entornos sin GPU para demos interactivas o prototipos de accesibilidad.
- Investigación en lenguas africanas subrepresentadas: servir como base para experimentos de TTS de bajo coste y para comparar variantes de hablante en un mismo idioma.
- Generación de contenido multimedia local: doblaje o locución de vídeos cortos, pódcasts y anuncios comunitarios en `wes`, usando las variantes para dar diversidad de voces sin reentrenar.
- Prototipado de asistentes de voz offline: combinar el modelo con un ASR y un LLM ligero para construir asistentes que funcionen sin conexión en zonas con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección "Measured results" con una fila "Training GPU o..." que aparece truncada en los datos proporcionados, por lo que no se pueden extraer métricas fiables (MOS, WER, latencia, throughput) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 109,5 millones de parámetros, la inferencia en `float32` ocuparía aproximadamente 0,44 GB solo en pesos, y en `float16`/`bfloat16` alrededor de 0,22 GB, a lo que habría que sumar el códec y los buffers de audio; estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: no disponibles. El modelo está diseñado explícitamente para funcionar en portátil o navegador sin GPU dedicada.
- Compatibilidad con GPU de consumo: por tamaño, es previsible que quepa en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU, aunque no hay cifras oficiales.
- Opciones de despliegue: el repositorio incluye pesos en safetensors y GGUF, lo que sugiere compatibilidad con runtimes tipo llama.cpp/Ollama para la parte GGUF; no se documentan integraciones con vLLM ni TGI. El código de investigación está en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia cualitativa, Fako se posiciona frente a otros sistemas TTS multilingües (por ejemplo, familias como XTTS o MMS-TTS) por su especialización en `wes` y su tamaño reducido, pero no hay cifras públicas en esta ficha para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turaco Fako (wes) | 109,5 M (con códec) | No disponible | No disponible | CC-BY-4.0 | Hugging Face, safetensors y GGUF |
| Alternativas TTS multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como `experimental`, por lo que no debe asumirse estabilidad de calidad en producción.
- Cobertura lingüística muy limitada: solo `wes` (Cameroon Pidgin English); no se documenta soporte para inglés estándar ni otras lenguas.
- Variantes de voz muy similares: las 16 flavors pueden sonar parecidas y sus números son etiquetas, no rankings de calidad.
- Sin datos de entrenamiento ni benchmarks: no se conocen horas de audio, composición del dataset ni métricas objetivas de calidad, lo que dificulta evaluar sesgos y robustez.
- Riesgo de artefactos y alucinaciones acústicas: al no haber métricas publicadas, no se puede descartar inestabilidad en textos largos o poco frecuentes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario cumplir los términos de atribución y no se permite añadir restricciones adicionales.
- Sin garantías de generalización más allá de los hablantes anónimos del split de entrenamiento.
- El recuento de parámetros no está verificado según la información de Hugging Face, por lo que las estimaciones de VRAM deben tomarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/turaco-research/turaco-fako-tts-wes
- Código de investigación: https://github.com/turaco-research/turaco-fako-tts-wes
- Archivo de flavors y checksums: https://huggingface.co/turaco-research/turaco-fako-tts-wes/blob/main/voices.json
- Muestras de audio (ejemplo): https://huggingface.co/turaco-research/turaco-fako-tts-wes/resolve/main/samples/fako-01.wav

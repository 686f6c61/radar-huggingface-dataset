# philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac

## Resumen

Wisp 3.8 Max es un artefacto de cuantización y empaquetado publicado por Wisp Science Lab (autor `philipjohnbasile`) que adapta el modelo base `Qwen/Qwen3.8-Flash-Next` para su ejecución en Apple Silicon mediante el formato EXL3 (ExLlamaV3) y un runtime propio llamado Kapitsa. El modelo se presenta como un agente de código de 180B de parámetros capaz de ejecutarse en un Mac con memoria unificada, combinando la conversión densa de Nace AI con las proyecciones enrutadas y la tabla de n-gramas de beamster. El resultado es un paquete orientado a inferencia local en macOS, no un entrenamiento nuevo.

La relevancia del artefacto radica en su propuesta de despliegue: un agente conversacional de gran tamaño servido junto a un editor de código ligero (Wisp Coder Pro 1.5B con drafter EAGLE3) sobre un único equipo Apple M5 Max de 128 GiB, con un rendimiento declarado de 82,55 tokens/s en decodificación nativa y un pico de RSS de proceso de 49,89 GiB. El repositorio ocupa 79,2 GB y los pesos en safetensors suman 25.959.006.099 parámetros reales, una cifra muy inferior a los 180B que sugiere el nombre comercial, lo que apunta a una arquitectura MoE con parámetros activos reducidos o a un recuento nominal distinto del almacenado.

La licencia es `qwen-community-1.0` (etiquetada como `other`), heredada del modelo base Qwen. El artefacto está pensado para desarrolladores que quieran probar agentes de código de gran contexto en hardware de consumo Apple, con un contexto configurado de 65.536 tokens y decodificación especulativa MTP de dos tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre base Qwen3.8-Flash-Next, cuantizada en EXL3 |
| Parámetros totales | 25.959.006.099 (según safetensors); nominal comercial 180B |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en la medición) |
| Tipos de cuantización | 4-bit EXL3 (ExLlamaV3) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (EXL3), runtime Kapitsa |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantización y empaquetado del base `Qwen/Qwen3.8-Flash-Next`, que a su vez combina la conversión densa de Nace AI (`nace-ai/Qwen3.8-Flash-Next-MLX-4bit`) con las proyecciones enrutadas y la tabla de n-gramas de beamster (`beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw`). La arquitectura subyacente es un transformer con mezcla de expertos (MoE), según las etiquetas del repositorio, cuantizado a 4 bits en formato EXL3 para aprovechar el backend Metal de Apple Silicon.

El paquete incluye un runtime de servicio propio, Kapitsa, que expone endpoints compatibles con OpenAI Chat Completions y con el protocolo FIM (fill-in-the-middle) para completado de código. La decodificación incorpora especulación nativa MTP de dos tokens y una tabla de n-gramas con lecturas acotadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base, por lo que esos datos deben consultarse en la model card de Qwen3.8-Flash-Next.

## Capacidades

- Generación de texto conversacional multi-turno a través de un endpoint compatible con OpenAI Chat Completions.
- Agente de código: el paquete se integra con Qwen Code 0.29.3 para tareas de reparación y edición en repositorios.
- Completado de código FIM (fill-in-the-middle) mediante el endpoint `/v1/fim/completions` servido por el editor Wisp Coder Pro.
- Razonamiento multi-paso con esfuerzo de razonamiento configurable (la medición usó "medium reasoning effort").
- Decodificación especulativa MTP de dos tokens para acelerar la generación.
- Soporte de tabla de n-gramas para recuperación acotada durante la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Agente de código local en Mac: el paquete arranca un servidor en el puerto 8080 y se conecta a Qwen Code para editar y reparar repositorios sin enviar código a la nube, aprovechando los 65.536 tokens de contexto y el runtime Kapitsa sobre memoria unificada.
- Autocompletado en el editor: el endpoint FIM en `http://127.0.0.1:8240/v1/fim/completions` permite integrar el modelo en un IDE para sugerencias de código en tiempo real, con el drafter EAGLE3 reduciendo la latencia.
- Reparación automática de tests: la medición de desarrollo (5 de 9 reparaciones superadas con un límite de 180 s por tarea) indica un uso viable en pipelines de corrección de código con razonamiento medio.
- Asistente conversacional de desarrollo: el endpoint Chat Completions permite construir un chatbot técnico que responde sobre el código del repositorio local, con temperatura 0 para respuestas deterministas.
- Prototipado de agentes multi-paso: la combinación de razonamiento configurable, tool calling vía protocolo OpenAI y contexto largo permite orquestar agentes que leen, editan y verifican código en local.
- Evaluación de cuantizaciones EXL3: investigadores pueden usar el artefacto para medir el impacto de la cuantización 4-bit EXL3 frente al modelo base en tareas de código, con métricas de throughput y memoria ya documentadas.
- Despliegue en hardware Apple de gama alta: equipos con 128 GiB de memoria unificada pueden servir simultáneamente el agente de 180B nominal y el editor de 1.5B, útil para equipos que quieran un entorno de desarrollo asistido sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados son mediciones de rendimiento del runtime, no benchmarks académicos estándar. Se presentan a continuación:

| Medición | Resultado | Ámbito |
|---|---:|---|
| Decodificación nativa | 82,55 tok/s | Mediana de 194 peticiones Kapitsa, tras prefill |
| Tasa observada por cliente | 68,16 tok/s | Mediana de nueve medianas por tarea, incluye prefill y round-trip HTTP |
| Pico de RSS del proceso | 49,891 GiB | Medido en un M5 Max físico de 128 GiB |
| Crecimiento de swap | 0 MiB | Configuración de agente solo |
| Reparaciones de código superadas | 5 de 9 | Panel de desarrollo, esfuerzo medio, límite 180 s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete requiere aproximadamente 82 GB de descarga más espacio para macOS y caché del runtime; el pico de RSS medido es de 49,89 GiB en configuración de agente solo.
- Equipo de referencia: Apple M5 Max con 40 núcleos GPU y 128 GiB de memoria unificada, macOS 27.2.1.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) ni en Macs con menos de 128 GiB si se quiere ejecutar el agente y el editor simultáneamente; el autor indica que "Macs más pequeños requieren mediciones separadas".
- Opciones de despliegue: runtime Kapitsa incluido en el paquete, con endpoints compatibles con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 82,55 tok/s de decodificación nativa y 68,16 tok/s observados por cliente en el equipo de referencia; la primera ejecución puede tardar más por la compilación de shaders Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wisp 3.8-180B-Max-EXL3-Mac | 25.959.006.099 (nominal 180B) | 65.536 | qwen-community-1.0 | Hugging Face, 761 descargas | Cuantización EXL3 para Apple Silicon con runtime Kapitsa |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Modelo original de Qwen; sin cuantizar |
| Qwen3.8-Flash-Next-MLX-4bit (Nace AI) | no disponible | no disponible | no disponible | Hugging Face | Conversión densa 4-bit para MLX |
| Qwen3.8-Flash-Next-Sushi-2.6bpw (beamster) | no disponible | no disponible | no disponible | Hugging Face | Proyecciones enrutadas y tabla de n-gramas, 2,6 bpw |

Los datos de parámetros, contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a la relación de derivación y al formato de despliegue.

## Limitaciones y advertencias

- El nombre comercial "180B" no coincide con los 25.959.006.099 parámetros almacenados en safetensors; conviene verificar el recuento real antes de dimensionar hardware.
- Las mediciones de rendimiento corresponden a un único equipo (M5 Max, 128 GiB) y a la configuración de agente solo; el modo emparejado con el editor no tiene mediciones propias de velocidad, latencia y memoria.
- Solo se validaron 5 de 9 reparaciones de código en el panel de desarrollo, con esfuerzo de razonamiento medio y un límite de 180 s por tarea; el rendimiento en tareas más complejas no está documentado.
- La licencia `qwen-community-1.0` impone restricciones de uso comercial heredadas de Qwen; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de esta cuantización.
- El artefacto depende del runtime Kapitsa y de macOS/Apple Silicon; no es portable a otras plataformas sin reconversión.
- La primera ejecución puede tardar por la compilación de shaders Metal, lo que afecta a despliegues con arranque en frío.
- El estado de caché KFlash puede alterar los tiempos de forma independiente de la caché de prefijo en disco, lo que complica la reproducibilidad de las mediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Conversión MLX 4-bit de Nace AI: https://huggingface.co/nace-ai/Qwen3.8-Flash-Next-MLX-4bit
- Proyecciones Sushi 2.6bpw de beamster: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw
- Wisp Science Lab: https://wisp.science/
- Modelos de Wisp Science: https://wisp.science/models/
- Colección Wisp Family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Qwen Code (repositorio): https://github.com/QwenLM/qwen-code
- Documentación de autenticación de Qwen Code: https://github.com/QwenLM/qwen-code/blob/eec27c5d01c76665b6d712d5e3f3cf213d083672/docs/users/configuration/auth.md

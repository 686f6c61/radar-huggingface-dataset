# philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac

## Resumen

Wisp 3.8 Max es una cuantización de 4 bits en formato EXL3 del modelo Qwen/Qwen3.8-Flash-Next, empaquetada por philipjohnbasile para ejecutarse en Apple Silicon mediante un runtime propio llamado Kapitsa. El repo se presenta como un "modelo de coding de 180B que corre en tu Mac", aunque los pesos safetensors publicados suman 25.959.006.099 parámetros (unos 26B), no 180B: la cifra de 180B corresponde al nombre comercial del paquete y no al recuento real de parámetros del checkpoint. Es, por tanto, un artefacto de despliegue orientado a inferencia local en macOS con memoria unificada, más que un modelo entrenado desde cero.

El modelo base es un Mixture-of-Experts de la familia Qwen 3.8 Flash Next, del que se han derivado varias cuantizaciones intermedias (MLX 4-bit de nace-ai y Sushi 2.6 bpw de beamster) antes de llegar a este empaquetado EXL3. El autor acompaña el agente con un editor auxiliar de 1.5B ("Wisp Coder Pro") y un drafter EAGLE3 para decodificación especulativa, servidos conjuntamente a través de un script `serve.sh` que expone el chat en el puerto 8080.

Su relevancia actual es doble: por un lado, demuestra un flujo de cuantización EXL3 + runtime Metal para modelos MoE de gran tamaño en hardware de consumo Apple; por otro, documenta métricas de rendimiento medidas (82,55 tok/s de decodificación nativa, 49,89 GiB de RSS pico, cero swap) en un M5 Max de 128 GiB. La licencia es `qwen-community-1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) heredada de Qwen3.8-Flash-Next |
| Parametros totales | 25.959.006.099 (según safetensors); el nombre comercial indica 180B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4-bit (artefacto principal); base derivada de MLX 4-bit y Sushi 2.6 bpw |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (EXL3), más runtime nativo Kapitsa y drafter EAGLE3 |
| Tamano del repo | 79,2 GB |
| Hardware de referencia | Apple M5 Max, 40 núcleos GPU, 128 GiB memoria unificada, macOS 27.2.1 |
| Runtime | Kapitsa (binario propio) + Python 3.12 para dependencias del editor |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un modelo entrenado de novo. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen 3.8 Flash Next; el autor no publica en la model card el número de expertos, la proporción de parámetros activos por token ni la longitud de contexto del modelo original. El proceso de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) tampoco se documenta en este repo, ya que corresponde al modelo base de Qwen.

La innovación técnica del paquete es el pipeline de despliegue: cuantización EXL3 a 4 bits, runtime Kapitsa compilado para Metal, y un esquema de decodificación especulativa con un drafter EAGLE3 que acelera las completaciones del editor de 1.5B. La model card menciona que el agente de 180B (nombre comercial) y el editor Wisp Coder Pro 8-bit conviven en el mismo servicio, con el agente atendiendo el chat en el puerto 8080 y el editor sirviendo completaciones. Las cifras publicadas (82,55 tok/s, 49,89 GiB RSS, 0 MiB de swap) corresponden a una ejecución "agent-only" en el M5 Max de referencia.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a tareas de programación y agentes de código.
- Razonamiento de varios pasos y flujos de agente ("coding-agent" es una de las etiquetas declaradas).
- Completado de código asistido mediante el editor auxiliar Wisp Coder Pro de 1.5B y su drafter EAGLE3.
- Ejecución local en Apple Silicon con memoria unificada, sin depender de GPUs discretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo "thinking" explícito: no disponible.
- Cobertura multilingüe: no disponible (el campo de idiomas no está relleno).

## Casos de uso

- Asistencia de código en local para desarrolladores con Mac de gama alta: el paquete permite levantar un agente conversacional y un editor de completaciones en el mismo equipo, sin enviar código a servicios externos, gracias al runtime Kapitsa y a los pesos EXL3.
- Revisión y refactorización de repositorios: el modelo puede mantener conversaciones largas sobre fragmentos de código y proponer cambios; encaja en flujos donde la confidencialidad del código impide usar APIs en la nube.
- Prototipado de agentes de programación: la etiqueta `coding-agent` y el servidor en el puerto 8080 permiten integrar el modelo como backend de un agente que ejecuta pasos múltiples sobre un workspace local.
- Completado inline en el IDE: el editor de 1.5B con drafter EAGLE3 está pensado para sugerencias de baja latencia mientras el agente grande atiende consultas más complejas.
- Evaluación de cuantizaciones EXL3: investigadores que comparan EXL3 frente a MLX 4-bit y Sushi 2.6 bpw pueden usar este repo como referencia reproducible con checksums SHA256.
- Despliegue en entornos Apple Silicon aislados (air-gapped): al ser un paquete autónomo con binario y dependencias fijadas, sirve para laboratorios o equipos con restricciones de red.
- Demostración de decodificación especulativa en Mac: útil para medir el impacto de EAGLE3 en throughput sobre memoria unificada.

## Benchmarks y rendimiento

La model card incluye métricas de sistema medidas en un M5 Max de 128 GiB, no benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K no se publican).

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion nativa (mediana) | 82,55 tok/s | Ejecucion agent-only en M5 Max |
| RSS pico del proceso | 49,89 GiB | Memoria unificada |
| Crecimiento de swap observado | 0 MiB | Sin presion de swap |
| Reparaciones de desarrollo superadas | 5 de 9 | Indica que 4 de 9 no pasaron |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor recomienda reservar unos 82 GB para la descarga y contar con espacio adicional para macOS y la caché del runtime; el RSS pico medido es de 49,89 GiB, por lo que se necesita un equipo con al menos 64 GiB de memoria unificada y, para reproducir la medición, 128 GiB.
- GPU: Apple Silicon de gama alta; la referencia es un M5 Max con 40 núcleos GPU. No se documenta soporte para CUDA ni ROCm.
- ¿Cabe en GPU de consumo? Solo en Apple Silicon con memoria unificada grande; no está pensado para RTX 4090 ni GPUs discretas de 24 GB.
- Despliegue: runtime Kapitsa (binario incluido), script `serve.sh`, Python 3.12 para el entorno del editor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 82,55 tok/s de decodificación nativa en el hardware de referencia; no se publican cifras para otras configuraciones.
- Almacenamiento: 79,2 GB de repo más caché de shaders Metal en el primer arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp 3.8 Max (este) | 25,96B (safetensors) | no disponible | EXL3 4-bit + Kapitsa | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-MLX-4bit (nace-ai) | no disponible | no disponible | MLX 4-bit | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Sushi-2.6bpw (beamster) | no disponible | no disponible | 2,6 bpw | qwen-community-1.0 | Hugging Face |

Los tres comparables son derivados del mismo modelo base y comparten licencia; las diferencias están en el formato de cuantización y en el runtime objetivo (EXL3/Metal frente a MLX y a un empaquetado de 2,6 bpw). No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El nombre "180B" no coincide con los 25.959.006.099 parámetros reales del checkpoint safetensors; conviene verificar el recuento antes de planificar despliegues.
- Solo 5 de 9 reparaciones de desarrollo superadas según la propia model card: hay 4 pruebas que no pasaron, lo que sugiere calidad aún en maduración.
- El paquete depende de un runtime propietario (Kapitsa) y de macOS 27.2.1; no hay soporte documentado para Linux, CUDA ni ROCm.
- La licencia `qwen-community-1.0` puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de producción.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; el campo de idiomas está vacío.
- El contexto máximo no se publica, lo que impide dimensionar casos de uso con documentos largos.
- La primera ejecución requiere compilación de shaders Metal, con latencia inicial elevada.
- El repo pesa 79,2 GB y exige hardware Apple con memoria unificada amplia; no es viable en equipos de 32 GB o menos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac
- Colección Wisp Family Fieldbook: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización MLX 4-bit intermedia: https://huggingface.co/nace-ai/Qwen3.8-Flash-Next-MLX-4bit
- Cuantización Sushi 2.6 bpw intermedia: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw

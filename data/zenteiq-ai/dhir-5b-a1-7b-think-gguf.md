# zenteiq-ai/Dhir-5B-A1.7B-think-GGUF

## Resumen

Dhir 5B MoE Think es un modelo de razonamiento de tipo Mixture-of-Experts (MoE) desarrollado por ZenteiQ dentro de su familia BrahmAI, orientado a inglés y a once lenguas de la India. Cuenta con 5.094 millones de parámetros totales y 1.700 millones activos por token, repartidos en 12 expertos de los que se activan 2 por token, con una ventana de contexto de 16.384 tokens. El modelo genera un borrador de razonamiento antes de responder, controlado mediante etiquetas think y desactivable por petición.

Esta ficha corresponde a la versión GGUF del modelo, publicada para su ejecución con llama.cpp en tres cuantizaciones: BF16 (10,2 GB), Q8_0 (5,4 GB) y Q4_K_M (3,4 GB). El objetivo declarado es llevar razonamiento multilingüe (inglés, hindi, bengalí, tamil, telugu, canarés, malabar, maratí, guyaratí, panyabí y oriya) a dispositivos de borde, móviles y equipos de consumo con memoria limitada, manteniendo una licencia Apache 2.0 permisiva para uso comercial.

Su relevancia actual radica en la combinación de una arquitectura MoE de bajo coste computacional por token con un formato de despliegue ligero: el build Q4_K_M cabe en 3,4 GB de memoria, lo que permite inferencia local en hardware modesto sin renunciar a un modo de razonamiento explícito ni a cobertura multilingüe del subcontinente indio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 12 expertos, 2 activos por token |
| Parametros totales | 5.094.471.168 (5,1B) |
| Parametros activos | 1,7B por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); pesos de atención en Q8_0 dentro de Q4_K_M |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, pa, or |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo original en safetensors en el repo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE de enrutamiento disperso: de los 12 expertos, se activan 2 por token, lo que da 1,7B parámetros activos sobre un total de 5,1B. Esta relación de activación (aproximadamente un tercio del total) reduce el coste de cómputo por token frente a un modelo denso equivalente, manteniendo la capacidad de representación. El contexto máximo es de 16.384 tokens.

Los datos concretos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card sí documenta el proceso de cuantización: los GGUF se generaron con `convert_hf_to_gguf.py` de la rama `dhir-support` de llama.cpp y se cuantizaron con `llama-quantize`; el build Q4_K_M emplea una importance matrix calculada sobre texto de chat multilingüe y conserva los pesos de atención en 8 bits. El archivo BF16 fue validado contra el modelo original en tokenizador (unos 100.000 textos) y en predicciones de siguiente token. La innovación destacable es el modo de razonamiento integrado mediante etiquetas think, con el razonamiento devuelto en el campo `reasoning_content` y la respuesta final en `content`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y diez lenguas de la India.
- Razonamiento explícito en modo thinking, activado por defecto y desactivable con `enable_thinking: false`.
- Razonamiento matemático y resolución de problemas aritméticos planteados en lenguaje natural (la model card incluye un ejemplo de cálculo de distancia).
- Generación y comprensión de código, con buen acuerdo de cuantización en esta categoría (95-97% de coincidencia de siguiente token frente a BF16 en el build Q4_K_M).
- Capacidades multilingües con cobertura de FLORES-200 en inglés y diez lenguas indias.
- Integración con servidor compatible con la API de OpenAI (`llama-server`) y con LangChain mediante `langchain-openai`.
- Plantilla de chat aplicada con `--jinja`, necesaria para abrir el bloque de razonamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia conversacional en lenguas indias: el modelo cubre once idiomas y puede gestionar diálogos multi-turno dentro de una ventana de 16.384 tokens, adecuado para atención al usuario en hindi, bengalí, tamil o telugu sin necesidad de modelos separados por idioma.
- Razonamiento matemático en el aula o en herramientas educativas: el modo thinking permite mostrar el desarrollo del problema y la respuesta final por separado, útil para tutores automáticos que quieran exponer el proceso paso a paso.
- Despliegue en dispositivos de borde: con el build Q4_K_M (3,4 GB) el modelo cabe en móviles, chips embebidos y equipos con poca memoria, lo que habilita asistentes locales sin conexión en zonas con conectividad limitada.
- Generación de código en local: el acuerdo del 95-97% de siguiente token frente a BF16 en código y matemáticas permite usar el build de 4 bits para autocompletado y asistencia de programación en estaciones de trabajo sin GPU dedicada.
- Servicio compatible con OpenAI en infraestructura propia: `llama-server` expone un endpoint `/v1/chat/completions` que se integra con clientes existentes y con LangChain, facilitando sustituir APIs en la nube por inferencia local.
- Procesamiento de documentación multilingüe: la ventana de 16.384 tokens y la cobertura de FLORES-200 permiten resumir, traducir o extraer información de textos en inglés y lenguas indias en pipelines por lotes.
- Prototipado de agentes con razonamiento controlado: la posibilidad de desactivar el thinking por petición o globalmente permite alternar entre respuestas rápidas y respuestas razonadas según el coste y la latencia requeridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de calidad de cuantización frente al build BF16:

| Build | Perplejidad WikiText-2 | Mismo siguiente token que BF16 |
|---|---|---|
| 16-bit (BF16) | 25,55 (referencia) | 100% (referencia) |
| 8-bit (Q8_0) | 25,54 (dentro del 0,1%) | 98% |
| 4-bit (Q4_K_M) | 25,77 (+0,9%) | 92% |

La divergencia KL se midió sobre 1,5 millones de tokens en FLORES-200 (inglés y diez lenguas indias), WikiText-2, código, matemáticas y chat. El build de 4 bits coincide más en código, matemáticas y chat (95-97% de mismo siguiente token) y menos en prosa de FLORES-200 (90-91%). La perplejidad se midió con `llama-perplexity` sobre el conjunto de test de WikiText-2 en ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada: 10,2 GB para BF16, 5,4 GB para Q8_0 y 3,4 GB para Q4_K_M, más 0,07 MB por cada token de contexto.
- Caché de contexto: para conversaciones largas en dispositivos con poca memoria, la model card recomienda caché de contexto en 8 bits (`-ctk q8_0 -ctv q8_0`), que reduce a la mitad el consumo de la segunda parte.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el build Q4_K_M está pensado para dispositivos de borde, móviles y chips embebidos.
- GPU de consumo: el build Q4_K_M (3,4 GB) cabe en tarjetas de consumo con 4 GB o más de VRAM; Q8_0 requiere al menos 6 GB y BF16 al menos 12 GB.
- Opciones de despliegue: llama.cpp (rama `dhir-support` de zenteiq-research, con `llama-server` y `llama-cli`), servidor compatible con OpenAI y LangChain vía `langchain-openai`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: hasta que el soporte de Dhir se fusione en llama.cpp upstream, es necesario compilar desde la rama `dhir-support`; `--jinja` es obligatorio para aplicar la plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dhir 5B MoE Think (GGUF) | 5,1B | 1,7B | 16.384 | Apache 2.0 | GGUF en HF; requiere rama de llama.cpp |
| Dhir 2B Think (GGUF) | 2B (denso) | 2B | no disponible | Apache 2.0 | GGUF en HF; mismo autor |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación de rendimiento. El propio autor ofrece el Dhir 2B Think denso como alternativa de menor tamaño dentro de la misma familia.

## Limitaciones y advertencias

- La cuantización de 4 bits sacrifica algo de precisión; la model card recomienda el build de 8 bits cuando la memoria lo permita.
- El texto dentro del bloque think es un borrador de trabajo y puede contener errores; debe mostrarse a los usuarios el campo `content`, no el razonamiento en bruto.
- Riesgo de bucles con decodificación greedy: se recomienda muestreo con temperatura 0,6, top-p 0,95, top-k 40 y penalización de repetición 1,05, valores almacenados en los GGUF.
- El razonamiento consume muchos tokens, por lo que conviene reservar un presupuesto de tokens generoso y vigilar el consumo de memoria de la caché de contexto en conversaciones largas.
- Cobertura lingüística limitada a inglés y diez lenguas de la India; no se documenta soporte de castellano ni de otras lenguas.
- El soporte en llama.cpp upstream aún no está fusionado; el despliegue requiere compilar desde la rama `dhir-support`, lo que añade fricción operativa.
- Sesgos conocidos y tasas de alucinación: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas, pero conviene verificar los términos del modelo base en el repo original.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think-GGUF
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think
- Dhir 2B Think GGUF: https://huggingface.co/zenteiq-ai/Dhir-2B-think-GGUF
- Sitio del autor: https://www.zenteiq.ai
- Rama de llama.cpp con soporte Dhir: https://github.com/zenteiq-research/llama.cpp
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp

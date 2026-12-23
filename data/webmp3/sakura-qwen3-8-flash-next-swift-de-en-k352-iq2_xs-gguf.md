# webmp3/Sakura-Qwen3.8-Flash-Next-Swift-DE-EN-K352-IQ2_XS-GGUF

## Resumen

Sakura-Qwen3.8-Flash-Next-Swift-DE-EN-K352-IQ2_XS-GGUF es una cuantización GGUF experimental con poda de expertos del fine-tune Swift 1.5 de Qwen3.8-Flash-Next, publicado por el usuario de la comunidad webmp3. El modelo conserva 352 de los 512 expertos enrutados por capa (seleccionados mediante estadísticas de router sobre una mezcla de calibración en alemán e inglés) y elimina el resto sin recuantizar, partiendo de la cuantización IQ2_XS (GSQ-RCO) de UkisAI. El resultado son 53,08 GiB repartidos en dos shards, con aproximadamente 26 GiB de pesos residentes en GPU.

La relevancia práctica del build es de despliegue: al reducir el conjunto de expertos, los pesos caben en una GPU de 32 GB (validado en una Radeon 8060S con 32 GiB de carve-out dedicado en un AMD Strix Halo de 64 GB), mientras que el hermano de 3 bits necesita unos 31,4 GiB de pesos en GPU y no cabe. La tabla de tokens por capa (26,8 GiB) se mantiene en disco/RAM mediante carga perezosa. Es un build comunitario independiente, no una versión oficial de Qwen ni de UkisAI, con alemán e inglés como idiomas objetivo.

La arquitectura subyacente es `qwen4exp`: 48 capas, 512 expertos y 10 activos, con un total de 139.175.502.720 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE, 48 capas, 512 expertos, 10 activos) |
| Parametros totales | 139.175.502.720 (metadatos del Hub) |
| Parametros activos | 10 de 512 expertos por token (valor de arquitectura; no se indica el número absoluto de parámetros activos) |
| Longitud de contexto | 32k (configuración usada en las pruebas; no se declara un máximo oficial en la información disponible) |
| Tipos de cuantizacion | IQ2_XS (GSQ-RCO), aproximadamente 2,5 bits; KV cache q8_0 en las pruebas |
| Idiomas soportados | de, en |
| Licencia | swift-open-license-v1.0 (etiqueta `other`) |
| Formato de pesos | GGUF en dos shards (34,31 GiB + 18,77 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (`qwen4exp`) con 48 capas, 512 expertos enrutados y 10 activos por token. Sobre la base Qwen/Qwen3.8-Flash-Next se aplicó el fine-tune Swift 1.5 de UkisAI, cuantizado en el nivel IQ2_XS (GSQ-RCO); Swift se caracteriza por consumir claramente menos tokens de razonamiento que el modelo base.

La intervención de este build es exclusivamente la poda de expertos: se conservan 352 de 512 expertos por capa según estadísticas de masa de enrutamiento medidas con `llama-expert-stats` sobre una mezcla de calibración en alemán e inglés (se mantiene un experto si es "caliente" en cualquiera de los dos idiomas). La misma medición sobre el modelo Swift da un conjunto de retención con un 98 % de solapamiento. La selección está documentada en `kept_experts_K352.json`. No se recuantiza tras la poda.

El despliegue previsto usa carga perezosa de la tabla de tokens por capa (`-lm dio --lazy-mode on`) y, opcionalmente, una cabeza MTP compartida (`mtp-Qwen3.8-Flash-Next-shared-Q4_K_M.gguf`, 1,78 GiB) que requiere un fork de llama.cpp (rama `qwen4exp/mtp`, commit `6fcaa16`).

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con presupuesto de tokens de pensamiento (el fine-tune Swift reduce el consumo de tokens think frente al base).
- Generación de código: en las pruebas propias del autor supera 7/8 tareas estilo LeetCode/AtCoder y 10/12 tareas duras de un conjunto congelado de 32.
- Decodificación especulativa mediante cabeza MTP compartida (requiere fork de llama.cpp).
- Multilingüe limitado a alemán e inglés; la puerta de idioma mide 0,005 de palabras en idioma incorrecto en DE y 0,01 en EN.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente conversacional local en alemán e inglés: el modelo está calibrado y evaluado específicamente en ambos idiomas, con una tasa de palabras en idioma incorrecto inferior al 1 %, lo que lo hace adecuado para chatbots de escritorio o servidores domésticos en esos idiomas.
- Generación de código en estación de trabajo: con 7/8 y 10/12 en las pruebas de programación del autor, puede usarse como asistente de código local en un equipo con GPU de 32 GB, sin depender de API externa.
- Despliegue en hardware Strix Halo: es uno de los pocos builds de este tamaño que cabe en los 32 GiB dedicados de una Radeon 8060S, con unos 29,9 GiB de memoria GPU dedicada en la configuración probada (32k de contexto, KV q8_0, cabeza MTP y `-ub 2048`).
- Inferencia con latencia interactiva: 37,6 tok/s de decodificación y 238 tok/s de prefill con especulación MTP en Vulkan permiten uso conversacional fluido; sin especulación baja a unos 24 tok/s.
- Experimentación con poda de expertos: el build sirve como caso de estudio reproducible de selección de expertos por estadísticas de router, con el conjunto de retención publicado y métricas de perplejidad comparadas frente al modelo de 512 expertos.
- Evaluación de cuantizaciones de muy baja precisión: con IQ2_XS (~2,5 bits) y perplejidad en alemán de 2,0681 e inglés de 1,8229 (frente a 2,0605/1,8245 del modelo completo), es útil para medir el coste real de la poda y la cuantización agresiva.
- Servidor local compatible con endpoints: la etiqueta `endpoints_compatible` y el formato GGUF permiten exponerlo con llama.cpp server en una red local para herramientas internas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Puerta de idioma (14 prompts DE + 14 EN), proporción de palabras en idioma incorrecto | DE 0,005 / EN 0,01 (umbral: cada uno <= 0,06) |
| Bucles / respuestas en CJK | 0 / 0 |
| Perplejidad en held-out (mezcla DE / mezcla EN) | 2,0681 / 1,8229 |
| Velocidad de decodificación / prefill | 37,6 tok/s / 238 tok/s con especulación (Vulkan, MTP n-max 2) |
| Tareas de código propias (8 tareas LeetCode/AtCoder) | 7/8 superadas (33.430 tokens generados, ~18,0 min) |
| Tareas 9-20 del conjunto congelado de 32 (más difíciles) | 10/12 superadas (85.714 tokens generados) |

Referencia de perplejidad sobre los mismos textos: Swift 512 expertos IQ2_XS 2,0605 / 1,8245; hermano de 3 bits de este build 2,0514 / 1,8231. Las diferencias entre builds están dentro de aproximadamente ±1 %, por lo que la perplejidad no los separa.

Velocidad adicional: con MTP n-max 3, prefill 253,3 tok/s y decodificación 35,2 tok/s. Sin especulación, unos 24 tok/s en llama.cpp oficial (Vulkan, b11259 y b11297). En ROCm (build comunitario halo-box, sin especulación): 322 tok/s de prefill y 21,6 tok/s de decodificación.

## Requisitos de hardware

- VRAM estimada: unos 26 GiB de pesos en GPU; en la prueba con 32k de contexto, KV q8_0, cabeza MTP y `-ub 2048` el servidor usó 29,9 GiB de memoria GPU dedicada más 5,7 GiB de memoria compartida. Sin la cabeza MTP necesita aproximadamente 1,8 GiB menos.
- GPU recomendadas: Radeon 8060S con 32 GiB de carve-out dedicado (Strix Halo, 64 GB de memoria total), hardware en el que se midió. No se probó una tarjeta discreta de 32 GB.
- Cabe en GPU de consumo: sí, en el sentido de una GPU con 32 GB de memoria dedicada; no se aportan datos de tarjetas de consumo concretas (por ejemplo, RTX 4090) y el autor indica explícitamente que no probó una discreta de 32 GB.
- Opciones de despliegue: llama.cpp (build oficial b11259/b11297 para puerta de idioma y perplejidad; fork `qwen4exp/mtp` para especulación MTP). No se mencionan vLLM, Ollama ni TGI.
- Requisitos de runtime: `-lm dio --lazy-mode on` para mantener la tabla de tokens por capa (26,8 GiB) en disco/RAM; cargar el shard 1 y llama.cpp localiza el shard 2. Se recomienda compilar con Vulkan (`-DGGML_VULKAN=ON`).
- Latencia y throughput: 37,6 tok/s de decodificación y 238 tok/s de prefill con MTP n-max 2 en Vulkan; 24 tok/s sin especulación; 21,6 tok/s en ROCm.

## Comparativa con modelos similares

| Modelo | Parámetros / expertos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Qwen3.8-Flash-Next-Swift-K352-IQ2_XS (este build) | 139.175.502.720 totales; 352 de 512 expertos por capa; ~2,5 bits | 32k en pruebas | Perplejidad 2,0681 DE / 1,8229 EN; 7/8 y 10/12 en código | swift-open-license-v1.0 | GGUF en dos shards, 53,08 GiB |
| Swift 512 expertos IQ2_XS (base de este build) | 512 expertos; ~2,5 bits | no disponible | Perplejidad 2,0605 DE / 1,8245 EN | swift-open-license-v1.0 (según base) | GGUF |
| Sakura-Qwen3.8-Flash-Next-Swift-3bit-352E (hermano de 3 bits) | 352 expertos; ~3 bits | no disponible | Perplejidad 2,0514 DE / 1,8231 EN | swift-open-license-v1.0 | Ya no disponible; ~31,4 GiB de pesos en GPU, no cabe en 32 GB |

La diferencia de perplejidad entre los tres builds queda dentro de ±1 %, de modo que la elección entre ellos depende del presupuesto de memoria y no de la calidad medida.

## Limitaciones y advertencias

- Build experimental y comunitario: no es una versión oficial de Qwen ni de UkisAI; el autor lo etiqueta como experimental.
- La poda de expertos puede degradar capacidades no cubiertas por la calibración en alemán e inglés; los expertos se seleccionaron con estadísticas de router sobre esos dos idiomas.
- Idiomas: solo alemán e inglés; no hay datos de rendimiento en otros idiomas.
- Licencia: swift-open-license-v1.0 (etiqueta `other`); deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; las pruebas se limitan a perplejidad, puerta de idioma y tareas de código.
- Dependencia de un fork de llama.cpp para la decodificación especulativa MTP; sin el fork se pierde el aumento de velocidad (24 tok/s frente a 37,6 tok/s).
- Requiere carga perezosa de la tabla de tokens por capa; sin `-lm dio --lazy-mode on` el consumo de memoria aumenta.
- En ROCm el rendimiento de decodificación medido es inferior (21,6 tok/s) y el hermano de 3 bits "colapsa" en ese entorno.
- No se documentan capacidades de tool calling, agentes o multimodalidad; no asumir su disponibilidad.
- El contexto de 32k es la configuración de prueba, no un máximo oficial declarado.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-DE-EN-K352-IQ2_XS-GGUF
- Modelo base (fine-tune + cuantización): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Colección Sakura Micro: https://huggingface.co/collections/webmp3/sakura-micro-6aba74331f2e996ba1268a92
- Comparativa de builds Sakura Flash-Next: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
- Fork de llama.cpp con soporte MTP: https://github.com/danielhanchen/llama.cpp (rama `qwen4exp/mtp`, commit `6fcaa16`)
- Resultado de búsqueda web no relacionado con el modelo (test de velocidad de internet): https://www.speed-test.com/

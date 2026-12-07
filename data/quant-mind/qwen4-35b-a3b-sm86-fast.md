# quant-mind/Qwen4-35B-A3B-SM86-Fast

## Resumen

Qwen4-35B-A3B-SM86-Fast es una compilación comunitaria no oficial del modelo Qwen4-35B-A3B de Qwen/Alibaba, publicada por el usuario quant-mind. No es un modelo nuevo entrenado desde cero, sino una cuantización y optimización agresiva del checkpoint Qwen4-35B-A3B orientada a decodificación rápida en un solo flujo sobre dos GPU RTX 3090 (arquitectura Ampere, sm_86) usando vLLM. Parte del checkpoint palmfuture/Qwen4-35B-A3B-GPTQ-Int4 (expertos enrutados en GPTQ INT4) e introduce dos modificaciones principales: un `lm_head` cuantizado a INT4 GPTQ recalibrado y una cabeza draft podada de 65.536 filas para el drafter MTP, que reduce el coste de cada token especulado al puntuar solo el 26% del vocabulario.

El modelo es un MoE (mixture of experts) con 56.957.479.571 parámetros totales según safetensors, aunque la nomenclatura comercial "35B-A3B" indica 35B parámetros y aproximadamente 3B activos. Soporta una longitud de contexto de 262.144 tokens y está pensado para servirse con vLLM 0.34.0 parcheado (o la build HyperQwen) en tensor-parallel 2. Su relevancia radica en demostrar que es posible exprimir hardware consumer de gama alta (dos RTX 3090 sin NVLink) para servir un modelo MoE grande con contexto muy largo y decodificación especulativa, alcanzando velocidades cercanas a 222 tok/s en geomean.

La licencia declarada es Apache 2.0, heredada del modelo base. Es una build no afiliada a Qwen/Alibaba, vLLM ni palmfuture, y requiere aplicar parches al código de vLLM, por lo que su adopción en producción exige validación propia. Es un artefacto claramente orientado a entusiastas e investigadores que quieran reproducir el setup, no a un despliegue estándar sin ingeniería.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer con drafter MTP; base Qwen4-35B-A3B |
| Parámetros totales | 56.957.479.571 (según safetensors) |
| Parámetros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GPTQ INT4, W4A16; `lm_head` INT4 GPTQ; KV cache fp8; también disponible variante DFlash2 W4A16 |
| Idiomas soportados | No disponible (la model card menciona pruebas en portugués de Brasil e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y una capa drafter MTP (multi-token prediction) para decodificación especulativa. Esta build comunitaria no reentrena el modelo: parte del checkpoint palmfuture/Qwen4-35B-A3B-GPTQ-Int4, donde los expertos enrutados ya están en GPTQ INT4. Sobre esa base se aplican dos cambios. Primero, un `lm_head` cuantizado a INT4 GPTQ recalibrado sobre 10,0M filas de estados ocultos finales capturadas mientras el propio modelo respondía a 8.469 prompts. Segundo, una cabeza draft podada de 65.536 filas para el drafter MTP, de modo que cada token draft puntúa el 26% del vocabulario (65.536 de 248.320 filas) en lugar de todas; las filas corresponden a los tokens más frecuentes del mismo texto autogenerado (8,0M tokens). La verificación sigue ejecutándose sobre la cabeza target completa, por lo que la decodificación es exacta y solo cambia la tasa de aceptación.

Con el paso draft más barato, dos tokens draft MTP resultan rentables (en el checkpoint fuente dos empatan y tres pierden). Adicionalmente, el autor ofrece una variante con drafter DFlash2 (7 tokens draft) que decodifica aproximadamente un 21% más rápido que con la capa MTP nativa. No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens de preentrenamiento ni si hubo RLHF/DPO; esos datos corresponden a Qwen y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de código, con soporte de decodificación especulativa MTP y DFlash2.
- Razonamiento multi-paso y modo de razonamiento (parser `qwen3` en el comando de servicio).
- Tool calling / function calling: el comando de servicio habilita `--enable-auto-tool-choice` con parser `qwen3_coder`; la model card reporta pruebas de tool call forzado (4/4) y opcional (10/10 en esta build).
- Capacidades de agente: soporte de tool calling y razonamiento multi-paso apto para pipelines agénticos.
- Contexto muy largo: hasta 262.144 tokens, con pruebas a 224.132 tokens de prompt.
- Capacidades multilingües: la model card menciona pruebas en portugués de Brasil e inglés, pero no se declara una lista oficial de idiomas.
- Capacidad especial: drafter MTP con cabeza draft podada y opción de drafter DFlash2; KV cache en fp8; prefix caching.

## Casos de uso

- Servicio de código en local para un solo desarrollador: con 222 tok/s de geomean en decodificación y contexto de 262.144 tokens, se puede usar como asistente de código sobre repositorios grandes en dos RTX 3090, sin depender de la nube.
- Atención al cliente automatizada multi-turno: el contexto largo permite mantener historiales extensos de conversación y documentación de soporte en una sola ventana, con tool calling para consultar sistemas internos.
- Agentes autónomos con tool calling: el soporte de `--enable-auto-tool-choice` y parser `qwen3_coder` permite construir agentes que invocan funciones y razonan en varios pasos, con verificación exacta gracias al drafter sobre la cabeza target completa.
- Análisis de documentos largos: con 224.132 tokens de prompt probados y prefill en frío de unos 7.400 tok/s (30 s hasta el primer token), es viable procesar informes, contratos o bases de código extensas en una sola pasada.
- Generación de código en pipelines de CI/CD: la velocidad en modo greedy (243,6 tok/s) y la reproducibilidad de la decodificación exacta facilitan tareas de generación y revisión de código automatizadas.
- Investigación y reproducción de técnicas de cuantización y decodificación especulativa: la build incluye parches, comandos y mediciones que permiten reproducir el setup en laboratorio.
- Prototipado de asistentes multilingües (portugués de Brasil e inglés): la model card valida el rendimiento en prosa en ambos idiomas, aunque no se declara soporte oficial de idiomas.

## Benchmarks y rendimiento

Datos medidos por el autor en dos RTX 3090 a 270 W, PCIe P2P, sin NVLink, TP2, KV cache fp8, un solo flujo, runtime HyperQwen (vLLM 0.34.0 con parches). "Source" es el checkpoint palmfuture con un token draft MTP.

| Métrica | Source | Esta build |
|---|---|---|
| Decode código T 1.0 (tok/s) | 181,0 / 177,4 | 221,4 |
| Decode código greedy (tok/s) | 191,1 / 191,7 | 243,6 |
| Decode prosa PT-BR (tok/s) | 176,0 / 173,2 | 214,3 |
| Decode prosa EN (tok/s) | 173,1 / 168,9 | 211,3 |
| Geomean (tok/s) | 180,2 / 177,6 | 222,3 |
| Drafts aceptados | 81% / 79% | 62% |
| Perplejidad (36.465 tokens de Go) | 2,2504 | 2,2545 (+0,18%) |
| Acuerdo top-1 con el source | — | 96,7% |
| GSM8K, 200 preguntas, greedy | 197 | 198 |
| Copia verbatim de 10 archivos fuente, greedy | 9 | 9 (falla el mismo archivo) |
| Tool call forzado con comando hostil | 4/4 | 4/4 |
| Tool call opcional (10 necesarios / 10 no) | 9 + 1 malformado / 10 | 10 / 10 |

Rendimiento adicional: decodificación a prompt de 224.132 tokens de 197-214 tok/s; prefill en frío de 224.132 tokens a unos 7.400 tok/s (30 s hasta el primer token); pool KV en TP2 de 714.434 tokens; VRAM pico 18,9/18,8 GiB con `--gpu-memory-utilization 0.82`; pesos residentes en GPU 11,78 GiB por tarjeta.

Con drafter DFlash2 (7 tokens draft), misma máquina y prompts:

| Especulación | Código T 1.0 | Código greedy | Prosa PT-BR | Prosa EN | Geomean |
|---|---|---|---|---|---|
| MTP, 2 tokens draft | 217,3 / 221,3 | 240,3 / 244,7 | 206,2 / 208,5 | 198,1 / 203,6 | 214,9 / 219,0 |
| DFlash2 W4A16 | 291,0 / 289,1 | 327,9 / 327,6 | 197,2 / 225,0 | 230,7 / 233,3 | 256,7 / 265,5 |

Con DFlash2, tres ejecuciones de prefill en frío dieron una mediana de 242 tok/s tras un prompt de 12,6k tokens y 256 tras uno de 224k, prefill en frío de 7.792 tok/s, pico de 18,9/18,8 GiB y pool KV de 734.328 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,9/18,8 GiB por tarjeta en TP2 con `--gpu-memory-utilization 0.82`; pesos residentes en GPU de 11,78 GiB por tarjeta.
- GPU recomendadas: dos RTX 3090 (sm_86) es el objetivo declarado; el modelo está preparado específicamente para Ampere sm_86. No se documenta soporte para otras arquitecturas.
- Cabe en GPU consumer: sí, en dos RTX 3090. No se indica que quepa en una sola GPU consumer.
- Opciones de despliegue: vLLM 0.34.0 parcheado o build HyperQwen (recomendado por el autor); requiere el parche `reproduce/qwen4_exp-quant-head-draft-vocab.patch` y, para DFlash2, `reproduce/qwen4_exp-aux-hidden-states.patch` con `--block-size 2304`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: geomean de 222,3 tok/s con MTP (2 tokens draft) y 256,7-265,5 tok/s con DFlash2; prefill en frío de aproximadamente 7.400-7.792 tok/s; 30 s hasta el primer token con 224.132 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SM86-Fast (esta build) | 56,96B totales (≈3B activos) | 262.144 | 222,3 tok/s geomean (MTP); 256,7-265,5 tok/s con DFlash2 | Apache 2.0 | Hugging Face, requiere vLLM parcheado |
| palmfuture/Qwen4-35B-A3B-GPTQ-Int4 (source) | 56,96B totales (≈3B activos) | 262.144 | 180,2 tok/s geomean con 1 token draft | No disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,96B totales (≈3B activos) | 262.144 | No disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada. La comparación se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- Build comunitaria no oficial, no afiliada a Qwen/Alibaba, vLLM ni palmfuture; el soporte y la garantía de funcionamiento recaen en el usuario.
- Requiere vLLM 0.34.0 parcheado o la build HyperQwen; el vLLM estándar no construye el `lm_head` Qwen4 con configuración de cuantización ni tiene cabeza draft podada. El autor indica que el stock 0.34.0 con el parche no fue ejecutado.
- La variante DFlash2 requiere un segundo parche y un repositorio drafter adicional cuyo autor upstream no declara licencia, lo que añade incertidumbre legal.
- La tasa de aceptación de drafts baja del 81% al 62% respecto al source; la decodificación sigue siendo exacta, pero el beneficio depende del patrón de texto.
- La perplejidad aumenta un 0,18% y el acuerdo top-1 con el source es del 96,7%, por lo que hay pequeñas diferencias de calidad respecto al checkpoint original.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- No se declara una lista oficial de idiomas soportados; las pruebas se limitan a portugués de Brasil e inglés.
- El contexto máximo de 262.144 tokens requiere un pool KV grande (714.434 tokens en TP2), lo que limita el número de secuencias concurrentes; el autor usa `--max-num-seqs 1`.
- La licencia Apache 2.0 se hereda del modelo base, pero la licencia del drafter DFlash2 upstream no está declarada, lo que puede afectar al uso comercial de esa variante.
- El setup está optimizado para sm_86 (Ampere); no se documenta compatibilidad con Ada, Hopper u otras arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida (GPTQ Int4): https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Drafter DFlash2 W4A16: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
- Runtime HyperQwen: https://github.com/syv-ai/HyperQwen
- Parche de cabeza cuantizada y draft podado: `reproduce/qwen4_exp-quant-head-draft-vocab.patch` (en el repositorio del modelo)
- Parche auxiliar para DFlash2: `reproduce/qwen4_exp-aux-hidden-states.patch` (en el repositorio del modelo)

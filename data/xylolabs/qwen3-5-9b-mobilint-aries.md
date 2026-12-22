# Xylolabs/Qwen3.5-9B-Mobilint-ARIES

## Resumen

Qwen3.5-9B-Mobilint-ARIES es un paquete cuantizado y empaquetado del modelo Qwen/Qwen3.5-9B de Alibaba, preparado por Xylolabs Inc. (Jiyong Youn) para ejecutarse sobre la NPU Mobilint ARIES MLA100 mediante el formato `.mxqpack` y el runtime `aries-rt`. No es un modelo nuevo: es una adaptación de despliegue que traduce los pesos originales de 9B parámetros a un formato ejecutable en aceleradores NPU específicos, con cuantización W8A16 y W4A16 mixed-W8 con Hadamard+GPTQ.

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención completa con compuertas, organizada en 32 capas con layout `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, dimensión oculta de 4096 y un vocabulario de 248.320 tokens. Incluye codificador de visión y fue entrenado con fusión temprana multimodal, cubriendo 201 idiomas y dialectos según la model card original.

La relevancia de este paquete es que permite desplegar un modelo de 9B en hardware NPU de bajo consumo (24,71 W medidos en la variante W4) con throughput de 7,31 a 9,55 tok/s, lo que interesa a quienes trabajan con inferencia en el borde o en entornos con restricciones energéticas. La licencia Apache-2.0 y el carácter de proyecto comunitario independiente (no afiliado a Mobilint) son factores importantes a considerar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con FFN; incluye codificador de visión en el modelo base |
| Parámetros totales | 9B (modelo base Qwen3.5-9B) |
| Parámetros activos | No disponible (la model card no indica que sea MoE; el layout descrito es denso por capas) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | W8A16 (Global8) y W4A16 mixed-W8 con Hadamard+GPTQ (Global8) |
| Idiomas soportados | Inglés, chino, coreano y multilingüe (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES MLA100); el modelo base está en formato Hugging Face Transformers |

Datos adicionales del paquete: tamaño de repo 18,1 GB; dos bundles publicados de 10,07 GB (W8) y 7,98 GB (W4); DRAM de NPU requerida de 7,43 GiB (W8) y 5,49 GiB (W4).

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un modelo de lenguaje causal con codificador de visión, con dimensión oculta de 4096, 32 capas y embedding de 248.320 tokens (con padding). El layout híbrido alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de Gated Attention (16 cabezas para Q, 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64). Esta combinación busca alto throughput con baja latencia, según la model card original.

El entrenamiento del modelo base incluyó pre-entrenamiento y post-entrenamiento, con fusión temprana multimodal sobre tokens de visión y lenguaje, y escalado de reinforcement learning en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La model card menciona infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a entrenamiento solo de texto y frameworks de RL asíncronos para scaffolds de agentes a gran escala. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO de forma explícita.

La contribución específica de este paquete es la cuantización: la variante W8A16 Global8 y la variante W4A16 mixed-W8 con Hadamard+GPTQ, ambas empaquetadas con `aries-open-compiler` para el runtime `aries-open-runtime` (v0.1.5 o superior) y el driver `aries-open-driver`. Se reportan métricas de fidelidad frente a FP32 de Hugging Face: KL de 0,0011 en WikiText-2 (96,88 % top-1) para W8 y KL de 0,0299 (92,58 % top-1) para W4.

## Capacidades

- Generación de texto en inglés, chino, coreano y multilingüe (el modelo base declara 201 idiomas y dialectos).
- Razonamiento, código, matemáticas y comprensión visual heredados del modelo base Qwen3.5-9B, que integra codificador de visión.
- Capacidades de agente y razonamiento multi-paso, según el entrenamiento con RL en entornos multi-agente descrito en la model card del base.
- Modo chat mediante el flag `--chat` del runtime `aries-rt`.
- Ejecución en NPU Mobilint ARIES MLA100 con dos perfiles de precisión (W8 y W4).
- No se documenta en la información disponible soporte explícito de tool calling o function calling para este paquete; debe verificarse en la documentación del modelo base.

## Casos de uso

- Inferencia en el borde con restricciones energéticas: la variante W4 consume 24,71 W y 2,589 J/tok medidos en MLA100, lo que la hace adecuada para despliegues en dispositivos o servidores con presupuesto térmico y eléctrico limitado.
- Servicio de chat multilingüe en inglés, chino y coreano: el paquete conserva el soporte de idiomas del modelo base y el runtime ofrece modo chat, útil para asistentes en mercados asiáticos.
- Procesamiento por lotes de bajo coste: el prefill batcheado Global8 con M=64 permite atender cargas de trabajo moderadas con TTFT de 442,7 ms (W8, 12 tokens) y 807,1 ms (W4, 128 tokens).
- Evaluación de cuantización en producción: los bundles permiten comparar directamente W8 frente a W4 en el mismo hardware, con métricas de KL y top-1 publicadas, útil para equipos que calibran el compromiso calidad/latencia.
- Prototipado de agentes en entornos aislados: el modelo base fue entrenado con RL multi-agente y el paquete permite ejecutarlo en NPU sin GPU, adecuado para laboratorios con hardware ARIES.
- Investigación sobre arquitecturas híbridas: la combinación Gated DeltaNet + Gated Attention es un caso de estudio replicable en el hardware MLA100, con benchmarks de WikiText-2 y prompts EN+KO publicados.
- Despliegue de referencia para integradores de Mobilint ARIES: el paquete incluye compilador, runtime y driver versionados, lo que facilita reproducir el pipeline completo.

## Benchmarks y rendimiento

Métricas medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill batcheado Global8 de 8 núcleos con M=64), evaluadas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a FP32 de Hugging Face:

| Bundle | Precisión | Tamaño | DRAM NPU | Calidad WikiText-2 | Calidad chat | Throughput | TTFT | Consumo |
|---|---|---|---|---|---|---|---|---|
| `qwen35_9b_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 10,07 GB | 7,43 GiB | KL 0,0011 (96,88 % top-1) | KL 0,0014 (99,22 % top-1) | 7,31 tok/s (32 tok y EOS) | 442,7 ms @12 | No disponible |
| `qwen35_9b_w4a16o16_had_gptq_mixedw8_global8.mxqpack` | W4A16 mixed-W8 Hadamard+GPTQ (Global8) | 7,98 GB | 5,49 GiB | KL 0,0299 (92,58 % top-1) | KL 0,0397 (92,58 % top-1) | 9,55 tok/s (+30,6 % vs W8, tg128) | 807,1 ms @128 | 24,71 W, 2,589 J/tok |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este paquete ni para el modelo base Qwen3.5-9B; la model card original enlaza una figura de benchmarks sin cifras textuales.

## Requisitos de hardware

- VRAM/DRAM: el paquete no está pensado para GPU; requiere NPU Mobilint ARIES MLA100 con 7,43 GiB (W8) o 5,49 GiB (W4) de DRAM de NPU.
- GPU recomendadas: no aplica; el formato `.mxqpack` es específico de la NPU MLA100. Para el modelo base Qwen3.5-9B en formato Transformers se necesitaría hardware GPU convencional, pero no se detallan requisitos en la información disponible.
- GPU de consumo: no aplica para este paquete; no cabe en GPU consumer porque el formato no es compatible con CUDA.
- Opciones de despliegue: `aries-rt` v0.1.5 o superior sobre `/dev/aries0`, con `aries-open-driver` y `aries-open-runtime`; el modelo base admite Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card original.
- Latencia y throughput: 7,31 tok/s (W8) y 9,55 tok/s (W4, tg128); TTFT de 442,7 ms (W8, 12 tokens) y 807,1 ms (W4, 128 tokens); consumo de 24,71 W y 2,589 J/tok en W4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Mobilint-ARIES (W8/W4) | 9B | No disponible | 7,31–9,55 tok/s en MLA100; KL 0,0011–0,0397 | Apache-2.0 | Hugging Face, formato `.mxqpack` |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la información | Apache-2.0 | Hugging Face Transformers, vLLM, SGLang, KTransformers |
| Alternativas de 9B en NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros paquetes cuantizados para MLA100 ni sobre modelos comparables de 9B en el mismo hardware, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El paquete solo funciona en NPU Mobilint ARIES MLA100; no es portable a GPU ni a CPU sin reconvertir los pesos al formato original.
- Requiere `aries-rt` v0.1.5 o superior: versiones anteriores rechazan algunos textos en hindi, bengalí y vietnamita y coreano descompuestos, según la model card.
- La variante W4 pierde calidad frente a W8: KL de 0,0299 frente a 0,0011 en WikiText-2 y top-1 de 92,58 % frente a 96,88 %; el chat KL sube de 0,0014 a 0,0397.
- El throughput es bajo en términos absolutos (7,31–9,55 tok/s), adecuado para cargas moderadas pero no para alta concurrencia.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- La model card original del base menciona 201 idiomas, pero el paquete declara solo inglés, chino, coreano y multilingüe; conviene verificar el soporte real de otros idiomas.
- No se documentan sesgos específicos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del proyecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del paquete: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai

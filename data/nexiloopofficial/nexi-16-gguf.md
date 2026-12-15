# nexiloopofficial/nexi-16-GGUF

## Resumen

NEXI-16 es un repositorio de cuantización GGUF publicado por `nexiloopofficial` que empaqueta una versión de 2 bits (UD-IQ2_XXS) del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos. El objetivo del autor es ofrecer un modelo de la generación de diciembre de 2026 que quepa en una máquina con 16 GB de RAM y se ejecute íntegramente en CPU mediante llama.cpp, midiendo 12,7 GB de RAM pico con contexto de 4096 tokens y 9,7 tok/s de decodificación en un Xeon de 8 vCPU.

El repositorio incluye dos ficheros GGUF divididos (`00001-of-00002` y `00002-of-00002`) que suman unos 22,5 GB en disco, y se distribuye bajo licencia Apache 2.0. La propuesta es sustituir en el tramo de 16 GB a los modelos densos de 8-13B por una arquitectura MoE más reciente con mayor velocidad de decodificación. El autor advierte de que se trata de cuantizaciones UD de Unsloth reempaquetadas con mediciones independientes, y de que la decodificación especulativa nativa de Qwen4 (MTP) no pudo verificarse en ese entorno por falta de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) |
| Parámetros totales | 35B (11.907.350.576 según metadatos del Hub para el fichero GGUF) |
| Parámetros activos | ~3B |
| Longitud de contexto | 4096 tokens medidos en las pruebas del autor; no se indica máximo nativo |
| Tipos de cuantización | UD-IQ2_XXS (2 bits, dynamic quant de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 2 partes (shards) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y unos 3B activos por token. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es MTP (multi-token prediction), la decodificación especulativa nativa de Qwen4, que según benchmarks independientes citados en la card aporta entre un 25 y un 40 % en máquinas con alto ancho de banda de memoria; el autor no pudo verificar este dato en su equipo por no caber los pesos adicionales.

La cuantización utilizada es UD-IQ2_XXS, un esquema dinámico de 2 bits de Unsloth que protege las capas más sensibles. El autor afirma que la degradación por cuantizar a 2 bits no resultó evidente en las muestras de chat del repositorio. El modo de razonamiento (etiquetas think) está activado por defecto y se desactiva pasando `{"enable_thinking":false}` en `--chat-template-kwargs`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en modo "thinking" activable o desactivable mediante el parámetro `enable_thinking`.
- Inferencia en CPU sin GPU, diseñada para máquinas con 16 GB de RAM.
- Compatible con endpoints de chat (tag `endpoints_compatible`).
- Soporte de cuantización dinámica UD de Unsloth con `imatrix`.
- Capacidades de código, matemáticas y tool calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en portátiles sin GPU: el modelo cabe en 16 GB de RAM con contexto de 4096 tokens (12,7 GB pico) y decodifica a ~9,7 tok/s en un Xeon de 8 vCPU, suficiente para chat interactivo en entornos sin acceso a GPU.
- Prototipado y evaluación de modelos MoE en CPU: permite probar una arquitectura de 35B con 3B activos en hardware de oficina, útil para investigadores que quieran medir calidad frente a densos de 8-13B.
- Despliegue en servidores sin acelerador: el repositorio está etiquetado como `cpu-inference`, por lo que encaja en máquinas virtuales o servidores legacy donde no se puede instalar una GPU.
- Chat con razonamiento controlado: la opción `enable_thinking` permite alternar entre respuestas directas y cadenas de razonamiento según el caso de uso, sin cambiar de modelo.
- Sustitución de modelos densos de 12B en el tramo de 16 GB: el autor lo presenta como alternativa más rápida (9,7 tok/s frente a 5,6 tok/s de gemma-4-12B Q4) con menor consumo de RAM pico.
- Integración en pipelines de llama.cpp: el formato GGUF de dos shards se carga directamente con `llama-cli` o `llama-server`, lo que facilita su incorporación a herramientas existentes basadas en llama.cpp.
- Despliegue con cuantización de 2 bits en entornos con restricciones de memoria: cuando no cabe un Q4_K_M (el autor remite a NEXI-35 para 32 GB+), esta build es la opción viable.

## Benchmarks y rendimiento

| Prueba | NEXI-16 (Qwen4 IQ2) | gemma-4-12B Q4 (referencia) |
|---|---|---|
| RAM pico con ctx 4096 | 12,7 GB | 13,3 GB |
| Decodificación | 9,7 tok/s | 5,6 tok/s |
| Prefill | 26,5 tok/s | 41,2 tok/s |
| Parámetros (total/activo) | 35B / ~3B | 12B denso |

Mediciones del autor en un Xeon de 8 vCPU, solo CPU, llama.cpp de diciembre de 2026. Una medición independiente citada (theforloops, diciembre de 2026) reporta 11-15 tok/s en una máquina similar de 8 núcleos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 12,7 GB de RAM pico con contexto de 4096 tokens en la cuantización UD-IQ2_XXS; el repositorio ocupa 33,6 GB en disco, con dos shards de ~11 GB y ~11,5 GB.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia en CPU.
- Cabe en consumer GPU: no se indica; el diseño apunta a máquinas con 16 GB de RAM sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con compatibilidad de endpoints de chat.
- Latencia y throughput: 9,7 tok/s de decodificación y 26,5 tok/s de prefill en un Xeon de 8 vCPU; 11-15 tok/s en una máquina similar según medición independiente.
- El autor recomienda 16 GB de RAM como mínimo real (cerrando otras aplicaciones), descarta 8-10 GB y sugiere NEXI-35 (Q4_K_M) para 32 GB o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-16 (Qwen4-35B-A3B UD-IQ2_XXS) | 35B totales / ~3B activos | 4096 medidos | 9,7 tok/s decode, 12,7 GB RAM pico | Apache 2.0 | GGUF en Hugging Face |
| gemma-4-12B Q4 | 12B denso | no disponible | 5,6 tok/s decode, 13,3 GB RAM pico | Apache 2.0 (según la card) | no disponible |
| NEXI-8 (Qwen3.5-9B) | 9B (según la card) | no disponible | no disponible | no disponible | no disponible |
| NEXI-35 (Q4_K_M) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 2 bits (UD-IQ2_XXS) puede degradar la calidad en tareas exigentes; el autor solo verificó que la degradación "no resultó evidente" en muestras de chat.
- La decodificación especulativa MTP de Qwen4 no pudo verificarse en el entorno del autor por falta de memoria para los pesos adicionales; el beneficio de +25-40 % no está confirmado en esta build.
- El prefill es más lento que el del modelo denso de referencia (26,5 frente a 41,2 tok/s), lo que penaliza prompts largos.
- El contexto medido es de 4096 tokens; no se indica la longitud máxima nativa ni el comportamiento más allá de ese límite.
- No se especifican los idiomas soportados.
- Los metadatos del Hub indican 11.907.350.576 parámetros, muy por debajo de los 35B que declara la model card; la discrepancia no se explica en la información disponible.
- El repositorio tiene 1 like y 1342 descargas, por lo que la validación comunitaria es escasa.
- Es un reempaquetado de cuantizaciones UD de Unsloth con mediciones del autor; conviene reproducir las pruebas antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo subyacente Qwen4 debería verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-16-GGUF
- Repositorio de mediciones citado en la card: `nexi-tiers/FINDINGS.md` en GitHub (URL completa no disponible)
- Medición independiente citada: theforloops, diciembre de 2026 (URL no disponible)

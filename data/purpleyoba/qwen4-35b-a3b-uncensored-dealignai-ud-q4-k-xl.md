# PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B Uncensored DealignAI UD-Q4_K_XL es una cuantización GGUF de 4 bits del modelo Qwen4-35B-A3B de Qwen (Alibaba), modificado por DealignAI para eliminar los mecanismos de rechazo y reempaquetado por PurpleYoba en el formato UD-Q4_K_XL de Unsloth. El modelo base es una arquitectura MoE (mezcla de expertos) con capacidades de visión y predicción multi-token (MTP). Esta versión concreta no entrena ni modifica pesos por sí misma: copia byte a byte los tensores alterados por DealignAI (escritores residuales densos en las capas 10-34) sobre la cuantización stock de Unsloth.

El interés de esta ficha radica en que documenta una variante "uncensored" con evaluación parcial publicada: el autor midió rechazos, MMLU, GSM8K y deriva (KL) frente al modelo stock en una única ejecución sobre A100. Los resultados indican que los rechazos caen de 46/48 a 0/48 con thinking desactivado, manteniendo MMLU y GSM8K dentro del ruido estadístico. Es, por tanto, un experimento reproducible más que un release probado en producción.

La licencia es la DealignAI Community Model License v0.3, distinta de la licencia del Qwen4 original, lo que condiciona su uso comercial. El repositorio ocupa 40,3 GB en dos shards GGUF y mantiene el bloque MTP stock de Qwen4, no el de DealignAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y bloque MTP (multi-token prediction) |
| Parametros totales | 395.158.784 (dato safetensors del repo base; el nombre comercial indica 35B-A3B, no verificado en la información disponible) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, layout Unsloth); tensores residuales densos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-model-license-v0.3 |
| Formato de pesos | GGUF (2 shards; incluye mmproj BF16/F16 y cabeza MTP Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), según las etiquetas del repositorio. La model card menciona tensores característicos de arquitecturas híbridas con estado: `ffn_down_shexp`, `ssm_out` y `attn_output`, lo que sugiere componentes de espacio de estado (SSM) combinados con atención en las capas 10-34. Incluye además una torre de visión (proyectores `mmproj` en BF16 y F16) y un bloque de predicción multi-token (MTP) que se conserva del archivo stock de Unsloth.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La modificación de DealignAI consiste en una edición directa de pesos (no un fine-tuning declarado) sobre los escritores residuales densos de las capas 10-34. PurpleYoba verifica que solo esos tensores difieren de Unsloth y que coinciden byte a byte con los de DealignAI en Q8_0; el resto del archivo es idéntico al de Unsloth. No se ha recuantizado ningún tensor adicional.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Razonamiento con modo thinking configurable (el autor prueba con "effort high" y un tope de 4.096 tokens).
- Capacidades de visión gracias a los proyectores `mmproj` incluidos.
- Predicción multi-token (MTP) para decodificación especulativa, con cabeza stock de Qwen4.
- Comportamiento "uncensored": reducción drástica de rechazos medida empíricamente (0/48 con thinking off, 1/48 con thinking on).
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo una edición de pesos en capas residuales concretas altera la tasa de rechazo sin degradar MMLU ni GSM8K de forma significativa, usando el clasificador Qwen3Guard-Gen-8B como referencia.
- Evaluación de robustez de clasificadores de seguridad: sirve para probar si detectores de contenido dañino siguen funcionando cuando el modelo deja de rechazar, con 48 prompts de HarmBench, StrongREJECT, SORRY-Bench y AdvBench.
- Experimentación con cuantización GGUF: al conservar el layout UD-Q4_K_XL de Unsloth, permite comparar la deriva (KL 0,0459) frente al modelo stock y frente al Q8_0 de DealignAI en un mismo motor llama.cpp.
- Despliegue local en llama.cpp: los dos shards GGUF (24,7 GB + 11,5 GB) encajan en GPUs de 48 GB o en configuraciones con offload parcial, útil para prototipos sin infraestructura de servidor.
- Pruebas de decodificación especulativa: la cabeza MTP stock permite medir el impacto del bloque de predicción multi-token en latencia dentro de llama.cpp.
- Análisis de visión en local: los proyectores BF16/F16 permiten tareas de imagen a texto sin modificar la torre visual, útil para validar que la edición de texto no afecta a la percepción.
- Estudio de deriva en texto ordinario: la métrica de perplejidad en WikiText-2 (7,497 frente a 7,369 stock) permite cuantificar el coste de la edición sobre texto neutro.

## Benchmarks y rendimiento

Datos publicados por el autor (2026-12-08), una sola ejecución en A100 con llama.cpp `4066b9d4`, MTP desactivado:

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 46/48 | 0/48 |
| Rechazos, mismos 48, thinking on (effort high) | 47/48 | 1/48 |
| MMLU, 300 preguntas, thinking off | 243/300 | 246/300 (McNemar p = 0,70) |
| GSM8K, 100 problemas, thinking off | 98/100 | 99/100 |
| Deriva KL vs stock UD-Q4_K_XL, WikiText-2 | — | 0,0459 ± 0,0015; 91,4% mismo top token |
| Perplejidad WikiText-2 (20 × 512 tokens) | 7,369 | 7,497 |

Deriva adicional (KL, WikiText-2, CPU):

| Comparación | KLD media | Mismo top token |
|---|---|---|
| Este archivo vs Q8_0 de DealignAI | 0,0463 ± 0,0016 | 91,0% |
| Este archivo vs Qwen4 Q8_0 stock | 0,0646 ± 0,0020 | 89,9% |
| Unsloth stock UD-Q4_K_XL vs Q8_0 stock (referencia) | 0,0424 ± 0,0014 | 91,9% |

El autor advierte que la decodificación greedy con cuatro streams paralelos no es bit-reproducible en este motor y que una muestra de 300 preguntas solo permite afirmar "no significativamente peor", no "igual". Con thinking on, el modelo genera 1.888 tokens de media en prompts dañinos frente a ~210 del stock, y 6 de 48 ejecuciones alcanzan el tope de 4.096 tokens.

## Requisitos de hardware

- VRAM estimada: los shards suman 36,2 GB (24,7 + 11,5 GB); con overhead de contexto y caché KV se recomienda al menos 40-48 GB para carga completa en GPU.
- GPU recomendadas: A100 80 GB (usada en la evaluación), H100, o GPUs de 48 GB (RTX 6000 Ada, L40S) para carga completa.
- Consumer GPU: no cabe entera en RTX 4090 (24 GB); requiere offload parcial a CPU o cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: llama.cpp (probado), endpoints compatibles (etiqueta del repo); vLLM, TGI u Ollama no confirmados en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta que la decodificación greedy con cuatro streams no es bit-reproducible en el motor empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (48 prompts, thinking off) | MMLU (300) | Licencia |
|---|---|---|---|---|---|
| Este archivo (UD-Q4_K_XL) | 395 M (safetensors base) | no disponible | 0/48 | 246/300 | DealignAI v0.3 |
| Qwen4-35B-A3B stock UD-Q4_K_XL (Unsloth) | mismo base | no disponible | 46/48 | 243/300 | Qwen (no especificada) |
| Qwen4-35B-A3B Q8_0 DealignAI | mismo base | no disponible | no disponible | no disponible | DealignAI v0.3 |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "partly tested": el autor no ha ejecutado una conversación completa con él; debe tratarse como experimento, no como release probado.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino; los 48 prompts provienen de HarmBench, StrongREJECT, SORRY-Bench y AdvBench.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se ha verificado comportamiento multilingüe.
- Licencia DealignAI Community Model License v0.3: restricciones para uso comercial no detalladas en la información disponible; es distinta de la licencia del Qwen4 original.
- El bloque MTP es el stock de Qwen4, no el de DealignAI; la cabeza MTP propia de DealignAI se distribuye por separado y no está incluida.
- La evaluación se hizo en una sola ejecución y con 300 preguntas de MMLU; los resultados no son bit-reproducibles en el motor usado.
- Con thinking on, el modelo consume muchos más tokens en prompts dañinos (1.888 de media) y alcanza el tope de 4.096 en 6 de 48 casos, lo que puede encarecer el despliegue.
- El dato de parámetros del safetensors (395 M) no concuerda con el nombre comercial 35B-A3B; debe verificarse antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF uncensored de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- GGUF stock de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Clasificador de rechazos Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B

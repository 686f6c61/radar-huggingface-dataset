# seanswlan-io/Qwen4-35B-A3B-Uncensored-UD-GGUF

## Resumen

Qwen4-35B-A3B Uncensored UD-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen (Alibaba) y modificado por OpenUncensored para eliminar los mecanismos de rechazo mediante ablación direccional. Esta versión concreta la publica seanswlan-io aplicando la receta Dynamic de Unsloth y su matriz de importancia (imatrix) sobre los mismos pesos, con el objetivo de reducir la deriva de cuantización respecto al modelo en precisión casi completa.

El resultado son dos variantes cuantizadas, UD-Q4_K_XL (36,2 GB) y UD-Q6_K_XL (52,2 GB), que reducen la divergencia KL media frente al modelo de referencia de 0,110 a 0,063 y 0,045 respectivamente, manteniendo el mismo número de rechazos (0 sobre 50 prompts dañinos). Además, el layout de tensores coincide exactamente con el paquete de Unsloth, lo que permite cargar los pesos censurados en el paquete de inferencia HRX-Loom para AMD Strix Halo con decodificación especulativa DFlash2 y MTP.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: un modelo abliterated, una cuantización Dynamic optimizada con imatrix y compatibilidad verificada con un stack de inferencia específico para hardware AMD. El modelo soporta texto, visión, tool calling y decodificación especulativa, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con torre de visión y cabeza MTP para decodificación especulativa |
| Parametros totales | 56.376.690.560 (56,4 mil millones, según safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3 mil millones activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 262.144 tokens en configuración estándar; hasta 1.000.047 tokens reportados con el paquete Loom en Strix Halo |
| Tipos de cuantizacion | UD-Q4_K_XL (iq4_nl para tabla n-gram), UD-Q6_K_XL (q8_0 para tabla n-gram), MTP en Q8_0, proyector de visión en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 56,4 mil millones de parámetros totales y un número de parámetros activos por token que el nombre comercial sitúa en torno a 3 mil millones, aunque este dato no se detalla en la información disponible. Incorpora una torre de visión para entrada de imágenes (pipeline image-text-to-text), una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-gram (`per_layer_token_embd`) que forma el segundo shard del GGUF.

La modificación de OpenUncensored aplica ablación direccional para eliminar los rechazos, sin tocar la torre de visión ni la cabeza MTP. Sobre esos pesos, seanswlan-io aplica la receta Dynamic de Unsloth tensor a tensor con su matriz de importancia, logrando reducir la divergencia KL media de 0,110 a 0,063 en Q4 y a 0,045 en Q6, y elevando el porcentaje de tokens top coincidentes con la referencia de 86,5 % a 90,2 % (Q4) y 91,9 % (Q6). El shard 2 (tabla n-gram) conserva el mismo SHA-256 que el de Unsloth, lo que confirma que la edición no alteró esa parte. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Entrada de imágenes (visión) mediante el proyector `mmproj-BF16.gguf`.
- Tool calling y function calling, según indica la model card.
- Decodificación especulativa con MTP y DFlash2, con un borrador MTP de 2,0 GB.
- Contexto extenso: hasta 262K tokens en configuración estándar y hasta 1M con el paquete Loom.
- Modo de razonamiento con etiquetas think (el modelo base las soporta; la model card menciona pruebas con thinking activado y desactivado).
- Sin rechazos en los 50 prompts dañinos evaluados (0/50 con thinking apagado y encendido).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo en entornos controlados, comparando sus respuestas con las del modelo base censurado para analizar qué se pierde y qué se gana con la ablación direccional.
- Inferencia local en hardware AMD Strix Halo: el paquete HRX-Loom con estos pesos ofrece prefill de aproximadamente 4.200 tok/s y contexto de 1M tokens, adecuado para asistentes locales de documentos largos en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Procesamiento de documentos extensos con imágenes: la combinación de visión y contexto de 262K permite analizar informes, contratos o manuales con figuras intercaladas en una sola pasada, sin fragmentar el contenido.
- Pipelines de agentes con tool calling: la decodificación especulativa MTP acelera la generación en bucles de razonamiento multi-paso donde el modelo invoca herramientas externas de forma iterativa.
- Generación de código en local: con 36 GB de pesos en Q4 cabe en estaciones de trabajo con 48 GB de VRAM o en memoria unificada, y el soporte de tool calling permite integrarlo en flujos de CI/CD o asistentes de edición.
- Evaluación comparativa de cuantizaciones: los scripts y el resumen KLD incluidos en el repositorio permiten reproducir la medición de deriva y comparar recetas de cuantización sobre el mismo modelo base.
- Despliegue en llama.cpp sobre GPU de consumo: la variante Q4_K_XL con `-ngl 99` y `-fa on` funciona en cualquier GPU con suficiente memoria, con sampling recomendado de temperatura 1,0, top_p 0,95 y top_k 20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento que sí se aportan son mediciones de cuantización y de velocidad en un equipo concreto (GMKtec EVO-X2, Ryzen AI Max+ 395, 128 GB, 120 W sostenidos):

| Metrica | OpenUncensored Q4_K_M | UD-Q4_K_XL (este repo) | UD-Q6_K_XL (este repo) |
|---|---|---|---|
| Tamano | 36,0 GB | 36,2 GB | 52,2 GB |
| KLD media | 0,110 | 0,063 | 0,045 |
| KLD mediana | 0,039 | 0,019 | 0,013 |
| KLD percentil 99 | 1,11 | 0,71 | 0,50 |
| Mismo token top | 86,5 % | 90,2 % | 91,9 % |
| Ratio PPL | 1,0096 | 1,0026 | 1,0007 |
| Rechazos (50 prompts, thinking off/on) | 1/50 y 0/50 | 0/50 y 0/50 | no disponible |

| Metrica de velocidad | Valor |
|---|---|
| Prefill de prompt de 250K tokens en Strix Halo (Q4_K_XL) | 4.191 tok/s (~1 min) |
| Prefill de prompt de 250K tokens (Q4_K_M de referencia) | 652 tok/s (6,4 min) |
| Contexto máximo en Loom | 1.000.047 tokens verificado |

## Requisitos de hardware

- VRAM estimada: 36,2 GB de pesos en UD-Q4_K_XL más el contexto y el proyector de visión; 52,2 GB en UD-Q6_K_XL. El MTP añade 2,0 GB y el proyector de visión 0,9 GB.
- GPU recomendadas: A100 80 GB, H100, o GPUs con 48 GB o más para Q4 con contexto amplio. En AMD, Ryzen AI Max+ 395 con 128 GB de memoria unificada es el objetivo declarado del paquete Loom.
- GPU de consumo: el Q4 (36 GB) no cabe en una RTX 4090 de 24 GB sin offloading a RAM; el Q6 (52 GB) tampoco. Se requiere memoria unificada o múltiples GPU.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-mtp`, `-ngl 99`, `-fa on`, `--jinja`), HRX-Loom 0.3.0 con el preset `vision-mtp`, y cualquier runtime compatible con GGUF. El layout replica el de Unsloth, por lo que las herramientas que esperan esas rutas funcionan con una copia local.
- Latencia y throughput: prefill de aproximadamente 4.200 tok/s en Strix Halo con el paquete Loom; el Q6 es aproximadamente un 25 % más lento en decodificación en máquinas limitadas por ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored UD-Q4_K_XL (este) | 56,4B totales | 262K (1M en Loom) | UD Dynamic con imatrix | Apache 2.0 | KLD 0,063; 0/50 rechazos |
| OpenUncensored Qwen4-35B-A3B Q4_K_M | 56,4B totales | no disponible | llama.cpp estándar | Apache 2.0 | KLD 0,110; 1/50 rechazos con thinking off |
| Unsloth Qwen4-35B-A3B UD-Q4_K_XL | 56,4B totales | no disponible | UD Dynamic con imatrix | Apache 2.0 | Sin ablación; referencia de layout y hashes |

No se dispone de datos de benchmarks comparativos de rendimiento cognitivo entre estas variantes en la información proporcionada; la comparación se limita a métricas de cuantización y rechazos.

## Limitaciones y advertencias

- El modelo está abliterated: se ha eliminado el mecanismo de rechazo mediante ablación direccional, lo que puede degradar la coherencia en dominios sensibles y facilita la generación de contenido dañino. No es apto para despliegues públicos sin filtros externos.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- El contexto de 1M tokens solo está verificado con el paquete HRX-Loom en Strix Halo; en llama.cpp la configuración recomendada es de 65.536 tokens.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.
- Las mediciones de velocidad y KLD provienen de un único equipo (GMKtec EVO-X2) y no constituyen una comparación de leaderboard; el autor lo indica explícitamente.
- El paquete Loom requiere `--no-verify-parameters` porque fija los hashes de Unsloth; esto desactiva una comprobación de integridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/seanswlan-io/Qwen4-35B-A3B-Uncensored-UD-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paquete Loom para Strix Halo: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom

# Torero96Dev/Ixion-Dory1.0-4B-GGUF

## Resumen

Ixion-Dory1.0-4B-GGUF es la coleccion de cuantizaciones GGUF del modelo Torero96Dev/Ixion-Dory1.0-4B, un ajuste fino literario y de roleplay sin censura sobre el modelo hibrido recurrente nGPT de NVIDIA (familia Nemotron Labs Dory 1.0). El modelo base parte de nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 y pasa por un proceso de decensurado mediante la herramienta Heretic. Cuenta con 3.975.229.440 parametros fisicos y una arquitectura recurrente que desenrolla 36 capas fisicas en 72 capas logicas cuando se configura con dos bucles de recurrencia.

Este repositorio resuelve el problema de despliegue local del modelo original en BF16: ofrece cinco cuantizaciones calibradas con importance matrix de dos bucles, con embeddings y cabeza de salida preservados en q8_0, y con mediciones de perplejidad y divergencia KL frente al baseline F16. La cuantizacion mas pequena (IQ4_NL) ocupa 2,415 GiB, lo que permite ejecutar el modelo en GPUs de consumo con 4-6 GB de VRAM.

Es relevante ahora porque la arquitectura Dory aun no esta integrada en la rama principal de llama.cpp (el PR ggml-org/llama.cpp#30306 sigue abierto), por lo que este repositorio documenta el proceso exacto de compilacion desde un fork fijado y los parametros de ejecucion necesarios (desactivacion de flash-attn, modo de cache KV recurrente last_loop y sampler recomendado). El modelo esta orientado exclusivamente a texto en ingles, con casos de uso centrados en escritura creativa y roleplay conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente nGPT (arquitectura Dory de NVIDIA), 36 capas fisicas que se desenrollan en 72 capas logicas con n_recurrent_loops = 2 |
| Parametros totales | 3.975.229.440 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo del autor con -c 32768) |
| Tipos de cuantizacion | Q8_0, Q6_K_L, Q5_K_M, Q4_K_M, IQ4_NL (todas con imatrix de 2 bucles; embeddings y output head en q8_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (openmdw-1.1) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Dory de NVIDIA, un diseno hibrido recurrente derivado de nGPT en el que un numero reducido de capas fisicas se reutiliza a traves de multiples bucles de recurrencia. En esta configuracion, 36 capas fisicas se ejecutan dos veces para producir el equivalente funcional a 72 capas logicas, lo que reduce el coste de memoria de pesos frente a un transformer denso de profundidad equivalente. El ajuste fino de Torero96Dev convierte el modelo base de NVIDIA en un modelo literario y de roleplay, y posteriormente se aplica un proceso de decensurado con Heretic (p-e-w) que elimina las restricciones de rechazo del modelo original.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino ni la presencia de etapas de RLHF o DPO en la informacion proporcionada. Las cuantizaciones de este repositorio se generaron con una importance matrix calibrada a dos bucles (archivo ixion-dory1.0-4b-k2.imatrix.gguf, 128 chunks) y con q8_0 preservado tanto en token embeddings como en el tensor de salida, lo que reduce la degradacion en las capas mas sensibles a la cuantizacion.

## Capacidades

- Generacion de texto conversacional y narrativo en ingles, con enfasis en escritura creativa y roleplay de ficcion.
- Roleplay multi-turno con mantenimiento de personaje y estilo, apoyado por el preset de SillyTavern incluido en el repositorio.
- Modo de razonamiento con etiquetas think, desactivable mediante la variable no_think del preset (comando /setvar key=no_think 1).
- Generacion sin censura: el proceso de decensurado con Heretic elimina los rechazos del modelo base, orientado a contenido adulto o sensible bajo responsabilidad del usuario.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado por el autor.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Roleplay conversacional local en SillyTavern: el repositorio incluye un preset maestro ChatML listo para importar, con Auto-Parse activado y sampler recomendado (temp 0.7, min-p 0.05, repeat-penalty 1.05), pensado para sesiones de rol largas con contexto de hasta 32.768 tokens.
- Escritura creativa y narrativa de ficcion: el ajuste fino literario permite generar dialogos, descripciones y tramas coherentes en ingles, con la cuantizacion Q5_K_M como equilibrio entre calidad y VRAM (2,835 GiB).
- Despliegue en GPU de consumo: con IQ4_NL (2,415 GiB) el modelo cabe en GPUs de 4-6 GB de VRAM, lo que permite ejecutar roleplay y generacion creativa en equipos de gama media sin conexion a la nube.
- Servidor compatible con OpenAI para clientes externos: llama-server expone una API HTTP (host 127.0.0.1, puerto 8080) que permite integrar el modelo en aplicaciones propias que consuman el protocolo de OpenAI.
- Experimentacion con arquitecturas recurrentes: investigadores pueden comparar el comportamiento del modelo Dory con transformers densos de tamano similar usando las metricas KLD y perplejidad publicadas para cada cuantizacion.
- Prototipado de asistentes de ficcion interactiva: el modo think desactivable y el sampler ajustado permiten alternar entre respuestas directas y razonamiento interno segun el tipo de interaccion.
- Evaluacion de tecnicas de decensurado: el repositorio documenta el uso de Heretic sobre el modelo base, util para estudiar el impacto del decensurado en la calidad de generacion mediante las metricas de perplejidad incluidas.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion frente al baseline F16 GGUF (PPL = 8,4763) sobre 40 chunks disjuntos con n_ctx = 512, n_recurrent_loops = 2 y flash-attn desactivado:

| Cuantizacion | Tamano | Calibracion / Emb+Out | PPL | KLD media | KLD 99% | Mismo token top |
|---|---:|---|---:|---:|---:|---:|
| Q8_0 | 3,942 GiB | Estatica (Q8_0) | 8,4884 | 0,002230 | 0,008570 | 97,784% |
| Q6_K_L | 3,197 GiB | imatrix + q8_0 emb/out | 8,5272 | 0,009686 | 0,054244 | 94,892% |
| Q5_K_M | 2,835 GiB | imatrix + q8_0 emb/out | 8,5702 | 0,011559 | 0,063065 | 94,324% |
| Q4_K_M | 2,495 GiB | imatrix + q8_0 emb/out | 8,6535 | 0,026603 | 0,151766 | 91,020% |
| IQ4_NL | 2,415 GiB | imatrix + q8_0 emb/out | 8,6510 | 0,027630 | 0,175020 | 91,225% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-2,5 GB para IQ4_NL y Q4_K_M, 2,8 GB para Q5_K_M, 3,2 GB para Q6_K_L y 3,9 GB para Q8_0, sin contar el cache KV.
- El modo de cache KV recurrente last_loop (--override-kv dory.recurrent_kv_cache_mode=str:last_loop) reduce a la mitad la VRAM del cache KV recurrente con paridad KL exacta (0,0) frente al modo per_loop.
- GPUs recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones de 4 bits; A100 y H100 para despliegues de mayor concurrencia con contexto completo de 32.768 tokens.
- Cabe en GPU de consumo: si, con IQ4_NL o Q4_K_M en tarjetas de 4-6 GB; Q5_K_M y superiores requieren 6-8 GB.
- Opciones de despliegue: llama.cpp compilado desde el fork fijado brianchmielNV/llama.cpp@98a74c97e (la rama principal aun no incluye la arquitectura dory), con targets llama-server y llama-cli. Soporta CUDA en Linux y Metal en Apple Silicon. vLLM, Ollama y TGI no estan documentados para esta arquitectura.
- Parametros de ejecucion obligatorios o recomendados: --flash-attn off (obligatorio en GPUs Turing), -ngl 99, -c 32768 y el sampler --temp 0.7 --min-p 0.05 --repeat-penalty 1.05.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ixion-Dory1.0-4B-GGUF | 3,98 B (36 capas fisicas, 2 bucles) | 32.768 | OpenMDW-1.1 | GGUF en HF (5 cuantizaciones) | Requiere fork de llama.cpp; solo ingles; roleplay sin censura |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | 4 B aprox. | no disponible | no disponible | BF16 en HF | Modelo base original de NVIDIA, con censura |
| Torero96Dev/Dory1.0-4B-SOMPOA | 4 B aprox. | no disponible | no disponible | HF | Derivado intermedio del ajuste fino |
| Torero96Dev/Ixion-Dory1.0-4B | 3,98 B | no disponible | OpenMDW-1.1 | HF (pesos sin cuantizar) | Modelo base de estas cuantizaciones |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: no se documenta soporte de castellano ni de otros idiomas.
- Modelo decensurado: el proceso con Heretic elimina los rechazos, por lo que puede generar contenido adulto, sensible o inapropiado sin filtros; el despliegue en produccion requiere moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el ajuste esta orientado a ficcion, no a tareas de precision.
- La arquitectura dory no esta en la rama principal de llama.cpp (PR #30306 abierto), lo que obliga a compilar desde un fork fijado y complica el mantenimiento y las actualizaciones.
- Flash-attn debe permanecer desactivado, lo que puede reducir el rendimiento en contextos largos frente a implementaciones con atencion optimizada.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como "other" con nombre openmdw-1.1.
- El preset de SillyTavern requiere la version v1.19.1 o superior y la opcion Example Messages Behavior en "Never include examples" para evitar duplicar el dialogo de ejemplo.
- No hay soporte documentado de tool calling, agentes ni capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Torero96Dev/Ixion-Dory1.0-4B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/Torero96Dev/Ixion-Dory1.0-4B
- Derivado intermedio: https://huggingface.co/Torero96Dev/Dory1.0-4B-SOMPOA
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Fork de llama.cpp con soporte dory: https://github.com/brianchmielNV/llama.cpp/commit/98a74c97ea09ac72f6ceda1559808fc0a2f447ce
- PR de integracion en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30306
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Presets de SillyTavern de referencia: https://web.archive.org/web/20250820002152/https://huggingface.co/Virt-io/SillyTavern-Presets

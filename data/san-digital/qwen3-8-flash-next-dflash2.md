# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

DFlash2 para Qwen3.8 Flash-Next es un modelo borrador (drafter) de decodificación especulativa publicado por san-digital bajo la marca tokspur. No es un modelo generativo autónomo: se acopla al modelo principal Qwen3.8 Flash-Next para proponer hasta 15 tokens por paso que el verificador acepta o rechaza, acelerando la inferencia en entornos Apple Silicon con Metal. El checkpoint contiene 603 millones de parámetros en 81 tensores BF16 (1,21 GB en disco, unos 788 MB cuantizado en carga) y deriva de un borrador previo de incoai, afinado en dos etapas.

El modelo es relevante porque ataca un cuello de botella concreto: la latencia de decodificación de Flash-Next en hardware de consumo. Según la model card, con tokspur 0.7.0 sobre un MacBook Pro con M5 Max de 40 núcleos y 128 GB de memoria unificada alcanza 230,5 tokens/s de extremo a extremo en prompts de código Rust con caché de 2.048 tokens. La mejora se mide también en tokens propuestos aceptados por ronda: de 2,45 a 2,73 en 32 prompts de código reservados.

La ficha describe un artefacto de infraestructura, no un modelo de propósito general: su utilidad depende del runtime tokspur (versión 0.6.0 o superior) y del modelo objetivo Flash-Next en formato Q4_K. La licencia es mixta: partes derivadas de Qwen bajo Qwen Community License 1.0 y partes derivadas de incoai bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (drafter) acoplado a Qwen3.8 Flash-Next; consume hidden states del modelo principal |
| Parametros totales | 603.065.600 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; depende del modelo objetivo. En las pruebas se reutilizan 2.048 tokens de prompt en caché |
| Tipos de cuantizacion | Pesos BF16 en origen; cuantización en carga a unos 788 MB; el modelo objetivo se distribuye en Q4_K |
| Idiomas soportados | Japonés, otras lenguas CJK y multilingüe (según tags y model card); lista completa no disponible |
| Licencia | Qwen Community License 1.0 (partes derivadas de Qwen) y Apache 2.0 (partes derivadas de incoai) |
| Formato de pesos | safetensors (81 tensores BF16) |
| Tamano del repo | 3,6 GB |
| Tamano del checkpoint | 1,21 GB en disco; unos 788 MB cuantizado en carga |
| Tamano de bloque | 16 tokens |
| Propuestas por paso | Hasta 15 tokens |
| Runtime requerido | tokspur 0.6.0 o superior |
| Modelo base | Qwen/Qwen3.8-Flash-Next; incoai/Qwen3.8-Flash-Next-DFlash2 |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa: lee los hidden states del modelo principal Flash-Next, propone hasta 15 tokens en un bloque de 16 y deja que el verificador compruebe la elección greedy del modelo principal o aplique rejection sampling cuando se muestrea. El vocabulario de borrador puede ampliarse a CJK (64k) para japonés y otras lenguas CJK, y admite modos de búsqueda híbridos. La selección de kernels bajo el preset de velocidad puede alterar la respuesta final.

El entrenamiento se hizo en dos etapas sobre el borrador de incoai. La primera usó 2.013 conversaciones y aproximadamente 1,75 millones de tokens generados de japonés, razonamiento y código. La segunda entrenó 500 pasos sobre 248 conversaciones adicionales, tomando hidden states del verificador Q4_K en tokspur. El resultado medido: en 32 prompts de código reservados, la media de propuestas aceptadas por ronda subió de 2,45 (checkpoint anterior) a 2,73 (este checkpoint con el schedule de horizonte).

## Capacidades

- Aceleración de decodificación especulativa sobre Qwen3.8 Flash-Next en Apple Silicon con Metal.
- Propuesta de hasta 15 tokens por paso con verificación por el modelo principal.
- Soporte de muestreo con rejection sampling, además de decodificación greedy.
- Vocabulario de borrador ampliado para japonés y otras lenguas CJK (`--dflash2-vocab-gather cjk64k`).
- Modos de búsqueda de borrador híbridos (`--dflash2-lookup hybrid`).
- Caché de prefijo compartida (`--shared-prefix-cache`) para reutilizar prompts.
- Residencia en RAM de embeddings posicionales (`--ple-ram-resident`).
- No es un modelo de chat, tool calling ni agentes por sí mismo: hereda esas capacidades del modelo objetivo.

## Casos de uso

- Servicio local de generación de código en Mac: desplegar tokspur con el drafter DFlash2 y el modelo Q4_K para obtener unos 230 tokens/s en prompts Rust con caché, adecuado para asistentes de código en estación de trabajo.
- Generación de texto en japonés y CJK: activar el vocabulario CJK de 64k para mantener 67,9 tokens/s en 16 prompts japoneses muestreados, útil para herramientas de redacción o traducción local.
- Razonamiento multilingüe interactivo: usar el preset de velocidad con caché de prefijo compartida para conversaciones de varios turnos donde la latencia de decodificación es crítica.
- Evaluación de pipelines de decodificación especulativa: comparar tasas de aceptación (2,45 frente a 2,73 propuestas por ronda) para decidir si merece la pena el drafter en un workload concreto.
- Prototipado en hardware de consumo: 788 MB cuantizado en carga permiten integrar el borrador junto al modelo principal en un equipo con memoria unificada de 128 GB.
- Investigación sobre verificación y rejection sampling: el par drafter-verificador sirve para estudiar cómo la selección de kernels y el schedule de propuestas afectan a la calidad de la salida.

## Benchmarks y rendimiento

Datos publicados en la model card (no se han verificado de forma independiente):

| Prueba | Configuracion | Resultado |
|---|---|---|
| Throughput extremo a extremo, código Rust | tokspur 0.7.0, M5 Max 40 núcleos, 128 GB, preset 32K, 2 prompts en caché de 2.048 tokens | 230,5 tokens/s |
| Throughput con vocabulario de borrador 8K | Misma configuración | 231,1 tokens/s |
| Calidad en código Rust | 12 calificaciones en tres configuraciones | 12/12 aprobadas |
| Decodificación, 16 prompts de código muestreados | tokspur 0.6.0, revisión anterior frente a esta | 88,0 a 95,5 tokens/s |
| Decodificación, 16 prompts japoneses muestreados | tokspur 0.6.0 | 67,9 tokens/s (estable) |
| Propuestas aceptadas por ronda, 32 prompts de código reservados | Checkpoint anterior frente a este con schedule de horizonte | 2,45 a 2,73 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con la naturaleza del artefacto: no es un modelo evaluable de forma autónoma.

## Requisitos de hardware

- VRAM/memoria: unos 788 MB para el borrador cuantizado en carga; 1,21 GB en BF16. Hay que sumar la memoria del modelo objetivo Flash-Next en Q4_K.
- Hardware de referencia: MacBook Pro con M5 Max de 40 núcleos y 128 GB de memoria unificada.
- Cabe en GPU de consumo: sí, el borrador por sí solo; el conjunto depende del modelo principal. No hay datos publicados para RTX 4090, A100 o H100.
- Despliegue: exclusivamente mediante tokspur 0.6.0 o superior (CLI `tokspur pull --dflash2` y `tokspur serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 230,5 tokens/s de extremo a extremo en el hardware de referencia con el preset de velocidad de 32K.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| san-digital/Qwen3.8-Flash-Next-DFlash2 (este) | Drafter especulativo | 603 M | Depende del objetivo | 230,5 tokens/s; 2,73 propuestas aceptadas/ronda | Qwen Community 1.0 + Apache 2.0 |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Drafter especulativo (upstream) | No disponible | Depende del objetivo | 2,45 propuestas aceptadas/ronda (medido en el mismo test) | No disponible |
| san-digital/Qwen4-35B-A3B-tokspur-DFlash2 | Drafter especulativo para Qwen4 | No disponible | Depende del objetivo | No disponible | No disponible |

No se dispone de datos para comparar con drafters de otros ecosistemas (por ejemplo, EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Flash-Next y el runtime tokspur no genera nada.
- Dependencia fuerte del runtime: requiere tokspur 0.6.0 o superior; el comportamiento cambia con la versión y con la selección de kernels del preset de velocidad.
- La selección de kernels bajo `--speed-preset` puede alterar la respuesta, lo que complica la reproducibilidad.
- El rendimiento publicado corresponde a un único hardware (M5 Max, 128 GB) y a workloads concretos (Rust y japonés); no es extrapolable a otros modelos o idiomas.
- Licencia mixta con términos comerciales en la Qwen Community License 1.0: hay que revisar las secciones 1 y 2 antes de uso comercial.
- El modelo hereda los sesgos y el riesgo de alucinación del modelo principal; el borrador no los corrige, solo acelera.
- La lista completa de idiomas soportados no está disponible; el soporte CJK se documenta para japonés y otras lenguas CJK, no para todas.
- Los benchmarks de la model card no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo Flash-Next Q4_K: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Drafter upstream de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2/tree/a22a1744e85c17364dcc54a6a420af7135d4c7f6
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Runtime en GitHub: https://github.com/san-digital/tokspur
- Instalación de tokspur: https://tokspur.com/get-started/
- Guía de configuración: https://tokspur.com/docs/configuration/
- Resultados y condiciones de prueba: https://tokspur.com/results/
- Licencia Qwen: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Licencia Apache: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE-APACHE
- Créditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/NOTICE
- Modelo Qwen4 Q4_K: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Drafter Qwen4 para tokspur y llama.cpp: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2

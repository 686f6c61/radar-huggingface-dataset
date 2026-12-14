# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantización de Qwen/Qwen2.5-7B realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole, placas TT-QuietBox 2 / p300c). No es un modelo nuevo: es el mismo transformer decoder de Qwen2.5-7B con los pesos reempaquetados en bloques de punto flotante (block floating point, BFP) con formato de tiles propietario de Tensix, de modo que se cargan directamente en la NPU sin conversión en tiempo de ejecución.

El repositorio contiene dos variantes: BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16; 6,269 GB empaquetado; KL media frente a BF16 de 0,05152) y BFP8 (atención y MLP en bfloat8_b, resto en bf16; 9,121 GB; KL media de 0,00133). La KL se midió sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). El modelo base resuelve generación de texto y razonamiento general de 7B parámetros con contexto largo; esta versión resuelve el problema de desplegarlo en hardware Tenstorrent con la menor pérdida de calidad posible.

Es relevante ahora porque el ecosistema Tenstorrent (tt-metal, TT-NN 0.83.0, tt-forge) está madurando y necesita pesos ya empaquetados para sus tiles; este repo ofrece además métricas de calidad (KL) y de rendimiento (prefill y decode) medidas en hardware real, algo poco habitual en cuantizaciones para aceleradores no convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Qwen2.5-7B), pesos en block floating point con tiles Tensix |
| Parámetros totales | 7,6 mil millones (modelo base Qwen2.5-7B; el conteo del repo no está verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (heredada de Qwen2.5-7B; no revalidada en esta cuantización) |
| Tipos de cuantización | BFP4: MLP bfloat4_b, atención bfloat8_b, resto bf16. BFP8: atención y MLP bfloat8_b, resto bf16 |
| Idiomas soportados | Inglés (declarado); el modelo base Qwen2.5 soporta multilingüe, pero la cuantización solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desembalable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B: un transformer decoder denso con atención de causalidad completa, RoPE, RMSNorm y MLP con activación SwiGLU, entrenado por el equipo Qwen sobre un corpus multilingüe de varios billones de tokens y sometido a fases de ajuste supervisado y preferencia (ver Qwen2 Technical Report, arXiv:2407.10671). Esta ficha no cubre el entrenamiento original; el trabajo de Xylolabs es exclusivamente de cuantización post-entrenamiento.

La innovación está en el formato: los pesos se almacenan como bloques de punto flotante (BFP) con exponente compartido por bloque, en la disposición de tiles nativa de Tensix, de modo que la NPU los consume sin transformación. La cuantización se generó con la herramienta tensix-bfp-gptq (variante GPTQ adaptada a BFP) y se ejecuta con tensix-runner, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). El repo conserva únicamente las carpetas empaquetadas desde el 12 de diciembre de 2026; las rejillas desembaladas (`bfp4/`, `bfp8/`) se eliminaron. Los valores empaquetados son idénticos a la rejilla desembalada salvo el signo del cero (-0,0 se carga como +0,0).

## Capacidades

- Generación de texto y razonamiento general de un modelo de 7B parámetros, con la calidad del Qwen2.5-7B original degradada según la variante (KL 0,05152 en BFP4; 0,00133 en BFP8).
- Generación de código y matemáticas heredadas del modelo base (no se aportan evaluaciones específicas en esta cuantización).
- Conversación multi-turno con prompts largos, gracias a la ventana de contexto del modelo base.
- Ejecución sobre NPU Tenstorrent Blackhole con decodificación trazada (traced decode) y sin decodificación especulativa (no MTP).
- Desembalado a bf16 para su uso con Transformers si se necesita el checkpoint estándar.
- No se declaran tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible; deben asumirse los del modelo base, sin garantía en esta cuantización.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un 7B en una placa TT-QuietBox 2 (Blackhole) usando tensix-runner, con prefill de 4.959 tok/s y decode de 33,1 tok/s a batch 1, sin GPU convencional.
- Servicio de chat de baja concurrencia: el decode a 33,1 tok/s y 31,4 tok/s a profundidad 4.096 permite conversaciones interactivas con prompts de varios miles de tokens en una sola NPU.
- Procesamiento por lotes de textos largos: el prefill de 4.959 tok/s para 512 tokens hace viable clasificar, resumir o extraer información de documentos en pipelines offline.
- Evaluación de cuantización BFP: usar las dos variantes (BFP4 y BFP8) para medir el impacto de la precisión en una tarea concreta antes de fijar el formato de producción, apoyándose en la KL publicada.
- Prototipado de modelos sobre tt-metal: servir como referencia funcional para validar kernels, trazado y paridad numérica (32 tokens greedy idénticos a transformers, PCC ≥ 0,99803 en capas 0, 14 y 27).
- Investigación en eficiencia energética: con 59,8 W de consumo en decode, es adecuado para estudiar coste energético por token frente a GPU.
- Generación de código asistida en entornos con NPU: si se valida la calidad del modelo base en la tarea, puede integrarse en asistentes de programación autoalojados.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decode trazado, relojes de fábrica, media de 3 ejecuciones, TT-NN 0.83.0):

| Métrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.959 |
| Primer token, prompt de 512 tokens (ms) | 103,2 |
| Decode tg128 (tok/s) | 33,1 |
| Decode a profundidad 4.096 (tok/s) | 31,4 |
| Consumo en decode (W) | 59,8 |

Calidad (KL media frente a BF16 sobre 8.184 posiciones de inglés y coreano):

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 6,269 | 0,05152 |
| BFP8 | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; solo se reporta paridad funcional: 32 tokens greedy idénticos a transformers sobre los mismos pesos (con una discrepancia cuyo par de logits superiores queda dentro de un paso de bfloat16) y PCC ≥ 0,99803 en las capas 0, 14 y 27.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (un chip de placa p300c / TT-QuietBox 2); no está pensado para GPU.
- Memoria: el repo ocupa 13,2 GB en total; la carpeta BFP4 pesa 6,269 GB y la BFP8 9,121 GB empaquetadas, más el espacio de trabajo de TT-NN en la NPU.
- No cabe en GPU de consumo en su formato nativo: los pesos están en tiles Tensix y requieren tensix-runner (e4361257 o posterior).
- Despliegue alternativo: desembalar a bf16 con `tensix_bfp.packed` y ejecutar con Transformers (requiere ~15 GB en bf16, por lo que cabría en GPU de 24 GB como la RTX 4090 en esa forma desembalada, no en formato Tensix).
- Opciones de despliegue: tensix-runner sobre TT-NN 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: primer token 103,2 ms con prompt de 512 tokens; decode 33,1 tok/s (tg128) y 31,4 tok/s a profundidad 4.096; 59,8 W en decode.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Calidad reportada | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B Tensix BFP4 (este) | 7,6 mil millones | 131.072 (base) | Tiles Tensix BFP4, NPU Blackhole | KL 0,05152 a BF16 | Apache 2.0 |
| Xylolabs Qwen2.5-7B Tensix BFP8 | 7,6 mil millones | 131.072 (base) | Tiles Tensix BFP8, NPU Blackhole | KL 0,00133 a BF16 | Apache 2.0 |
| Qwen/Qwen2.5-7B (base) | 7,6 mil millones | 131.072 | safetensors bf16, GPU/CPU | Referencia BF16 | Apache 2.0 |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B | 7,6 mil millones | 131.072 | GGUF, GPTQ/AWQ, GPU/CPU | No disponible en esta información | Apache 2.0 |

No se dispone de comparaciones de rendimiento frente a otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y el riesgo de alucinación de Qwen2.5-7B; la KL de 0,05152 en BFP4 indica una degradación apreciable que conviene validar en la tarea concreta.
- Solo se declara inglés; aunque el modelo base es multilingüe, la cuantización no garantiza calidad en otros idiomas (la KL se midió también en coreano, pero no se publican resultados por idioma).
- Dependencia fuerte del ecosistema Tenstorrent: requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Las carpetas desembaladas se eliminaron el 12 de diciembre de 2026; para usar Transformers hay que desembalar manualmente.
- El rendimiento publicado corresponde a un solo chip, batch 1 y decode trazado sin MTP; el throughput con concurrencia no está documentado.
- El conteo de parámetros del repo no está verificado; no debe inferirse VRAM ni tamaño a partir de él.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y la atribución al modelo base.
- No hay evaluaciones de tareas (MMLU, HumanEval, GSM8K) en esta cuantización; la paridad numérica se verificó solo con 32 tokens greedy y tres capas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/

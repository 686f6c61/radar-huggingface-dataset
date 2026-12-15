# siasadar/modelbook-llamacpp

## Resumen

ModelBook es un proyecto de investigación publicado por el usuario siasadar que compila documentos de texto en adaptadores LoRA nativos en formato GGUF para `llama.cpp`. A diferencia de aproximaciones como Doc-to-LoRA, SHINE o Cache2LoRA, la compilación se realiza mediante álgebra lineal en forma cerrada, sin retropropagación ni preentrenamiento auxiliar, lo que permite montar "habilidades" dinámicamente a mitad de conversación sin reiniciar la caché KV activa.

El repositorio no contiene un modelo base propio, sino el código del compilador (`modelbook_compiler.py`), un parche para `llama.cpp-1.0.0` y los resultados de evaluación sobre dos modelos base: `Qwen3.8-9B-Q5_K_M.gguf` y `gemma-4-E4B-it-Q4_K_M.gguf`. La propuesta técnica es relevante porque reduce el consumo de ventana de contexto a cero celdas `n_ctx` para el conocimiento inyectado, algo útil en despliegues con ventanas limitadas o en agentes que necesitan cambiar de dominio sin perder el historial.

La ficha describe el sistema tal como aparece en la model card y los resultados publicados. No se dispone de información sobre pipeline, idiomas ni parámetros del modelo base más allá de lo indicado en los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre capas `blk.<l>.ffn_down.weight` de modelos transformer densos; compilación en forma cerrada con descomposición de Woodbury |
| Parametros totales | No disponible (depende del modelo base; el adaptador ocupa entre 9,1 MiB y 23,4 MiB según cuantización) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No definida por el adaptador; los benchmarks usan `n_ctx=256` y `n_ctx=1024` en el modelo base |
| Tipos de cuantizacion | `F16`, `Q8_0`, `Q4_0`, `Q3_K`, `Q2_K` (bloques nativos GGML) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptadores LoRA nativos para `llama.cpp`) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro etapas. Primero, una introspección agnóstica de arquitectura descubre capas `blk.<l>.ffn_down.weight` y normas post-FFN en tiempo de ejecución, y destila pares pregunta-respuesta atómicos junto con paráfrasis sin respuesta mediante dos prompts de compilación. Segundo, un blanqueado conjunto invariante al historial (Woodbury) ortogonaliza los subespacios de disparo frente al conocimiento general `K_0`, los disparos de otros cartuchos y la deriva de historial multiturno. Tercero, se expande el rango de `V_trig` a bloques alineados con matrices dual-ortogonales, se cuantiza `A` primero en bloques GGML nativos y se resuelve `B` en el espacio de activaciones cuantizado con regularización por `K_0` y deriva. Cuarto, se aplica un modelado radial seguro por escala de capa y un enrutado Softmax competitivo con ancla nula dentro de `build_lora_mm`.

No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, porque el método no entrena: compila documentos mediante álgebra lineal. La innovación destacable es que el adaptador no consume celdas de contexto (`prompt_tokens_used_by_book == 0`, `has_text_kv == False`) y permite montaje JIT a mitad de conversación sin limpiar la caché KV.

## Capacidades

- Inyección de conocimiento documental en forma de adaptadores LoRA GGUF cuantizables.
- Montaje dinámico de "habilidades" a mitad de conversación sin reiniciar la caché KV.
- Montaje paralelo de varios cartuchos (3 dominios simultáneos evaluados en `Q4_0`).
- Enrutado competitivo entre cartuchos mediante Softmax con ancla nula.
- Compilación agnóstica de arquitectura sobre capas FFN densas.
- Compatibilidad con cuantizaciones nativas GGML (`F16`, `Q8_0`, `Q4_0`, `Q3_K`, `Q2_K`).
- Ejecución sobre `llama.cpp` parcheado (versión 1.0.0) con GPU NVIDIA (CUDA 12.0, `--ngl 99`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente con manuales internos: compilar el SOP de triage en un cartucho `Q4_0` de ~17 MiB y montarlo sobre un modelo base de 9B permite responder consultas del manual sin gastar ventana de contexto; en los benchmarks, `Front-Desk Triage SOP` alcanza 80% en preguntas vistas y 50% en no vistas con `Q4_0`.
- Agentes que cambian de dominio a mitad de sesión: el montaje JIT con `n_ctx=1024` y 121 tokens KV previos logra 7/9 (77,78%) en tres intercambios secuenciales sin limpiar la caché, adecuado para asistentes que alternan entre soporte, facturación y operaciones.
- Documentación de SDK y CLI en herramientas para desarrolladores: un cartucho `Q4_0` de ~17,4 MiB sobre Qwen3.8-9B mantiene 88,9% en preguntas vistas y 60% en no vistas, útil para asistentes de ayuda offline en IDE o terminal.
- Despliegue en dispositivos con VRAM limitada: los cartuchos `Q2_K` ocupan 9,1–13,6 MiB, lo que permite cargar varios dominios en GPUs de consumo sin ampliar el modelo base.
- Sistemas multi-dominio con enrutado automático: el montaje paralelo de tres cartuchos en `Q4_0` alcanza 5/6 (83,33%) en preguntas no vistas a 105,91 tok/s, aplicable a asistentes corporativos que atienden varias áreas con un solo modelo base.
- Evaluación de conocimiento interno sin reentrenamiento: el compilador convierte manuales de operaciones (404–839 tokens por dominio) en adaptadores en minutos, evitando ciclos de fine-tuning para actualizaciones frecuentes de documentación.
- Sustitución de RAG en entornos con ventana corta: al no consumir `n_ctx`, el sistema resulta adecuado cuando el modelo base tiene contexto reducido (por ejemplo, `n_ctx=256` en los benchmarks) y no se puede ampliar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre RTX 6000 Ada, CUDA 12.0, `--ngl 99`. Se compara el rendimiento del cartucho montado frente a la línea base sin montar (0% en visto, 2% en no visto para `qwen35`; 0% en ambos para `gemma4`).

**Qwen3.8-9B-Q5_K_M.gguf (`qwen35`, 8 capas objetivo)**

| Dominio | Tok fuente | Visto F16/Q4_0/Q2_K | No visto F16/Q4_0/Q2_K | Tamaño Q4_0/Q2_K | Decode Q4_0 | ICL contexto completo |
|---|---:|---|---|---|---:|---:|
| Web Ops SOP | 665 | 100,0% / 100,0% / 100,0% | 40,0% / 50,0% / 40,0% | 17,8 / 13,6 MiB | 103,5 tok/s | 80,0% |
| SDK & CLI Reference | 625 | 88,9% / 88,9% / 88,9% | 60,0% / 60,0% / 60,0% | 17,4 / 13,2 MiB | 100,7 tok/s | 80,0% |
| Front-Desk Triage SOP | 831 | 80,0% / 80,0% / 80,0% | 30,0% / 50,0% / 50,0% | 17,8 / 13,6 MiB | 103,8 tok/s | 100,0% |
| Facility Ops Manual | 712 | 90,0% / 90,0% / 90,0% | 50,0% / 50,0% / 50,0% | 17,8 / 13,6 MiB | 104,1 tok/s | 100,0% |
| Blind Technical Holdout | 404 | 100,0% / 100,0% / 100,0% | 50,0% / 60,0% / 50,0% | 10,2 / 9,1 MiB | 93,3 tok/s | 100,0% |
| Media | — | 91,8% / 91,8% / 91,8% | 46,0% / 54,0% / 50,0% | — | 93–104 tok/s | 92,0% |

- `K_0` general retenido: 12/12 (100,0%) en `F16`, `Q4_0` y `Q2_K` con un solo cartucho montado.
- Montaje JIT a mitad de conversación: 7/9 (77,78%) en tres intercambios, `PriorMem = True`, `Leak = False`.
- Montaje paralelo de 3 cartuchos en `Q4_0`: 5/6 (83,33%) en no visto a 105,91 tok/s; `K_0 = 11/12` (91,67%).

**gemma-4-E4B-it-Q4_K_M.gguf (`gemma4`, 10 capas objetivo)**

| Dominio | Tok fuente | Visto F16/Q4_0/Q2_K | No visto F16/Q4_0/Q2_K | Tamaño Q4_0/Q2_K | Decode Q4_0 | ICL contexto completo |
|---|---:|---|---|---|---:|---:|
| Web Ops SOP | 677 | 100,0% / 100,0% / 100,0% | 50,0% / 50,0% / 50,0% | 14,1 / 10,2 MiB | 143,7 tok/s | 100,0% |
| SDK & CLI Reference | 645 | 100,0% / 100,0% / 100,0% | 30,0% / 30,0% / 30,0% | 14,3 / 10,3 MiB | 133,8 tok/s | 80,0% |
| Front-Desk Triage SOP | 839 | 60,0% / 60,0% / 50,0% | 40,0% / 40,0% / 40,0% | 16,6 / 12,2 MiB | 142,7 tok/s | 100,0% |
| Facility Ops Manual | 715 | 80,0% / 80,0% / 80,0% | 70,0% / 60,0% / 70,0% | 10,4 / 10,7 MiB | 145,4 tok/s | 100,0% |
| Blind Technical Holdout | 386 | 100,0% / 100,0% / 100,0% | 40,0% / 40,0% / 50,0% | 14,4 / 9,7 MiB | 136,6 tok/s | 100,0% |
| Media | — | 88,0% / 88,0% / 86,0% | 46,0% / 44,0% / 48,0% | — | 133–145 tok/s | 96,0% |

- `K_0` general retenido: 11/12 (91,67%) en `F16`, `Q4_0` y `Q2_K`.
- Montaje JIT a mitad de conversación: 5/9 (55,56%) en tres intercambios con 109 tokens KV previos.
- Barrido de 5 cuantizaciones en 2 dominios: se mantiene 100,0% en visto y 50,0% en no visto con `Q8_0` (23,4 MiB) y `Q3_K` (11,9 MiB).

## Requisitos de hardware

- VRAM del adaptador: 9,1–23,4 MiB por cartucho según modelo base, dominio y cuantización (`Q2_K` en el extremo inferior, `Q8_0` en el superior).
- VRAM total: la del modelo base más el adaptador. Los benchmarks se ejecutaron con `Qwen3.8-9B-Q5_K_M.gguf` y `gemma-4-E4B-it-Q4_K_M.gguf` en una RTX 6000 Ada con `--ngl 99` (descarga completa en GPU).
- GPU recomendadas: RTX 6000 Ada (verificado). No se publican mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos específicos, pero el adaptador es lo bastante pequeño para no alterar los requisitos del modelo base; un modelo de 9B en `Q5_K_M` requiere aproximadamente 6–7 GB de VRAM.
- Despliegue: `llama.cpp-1.0.0` parcheado con `patches/llama_cpp_modelbook.patch`; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput observados: 93–104 tok/s con Qwen3.8-9B `Q5_K_M` y 133–145 tok/s con gemma-4-E4B `Q4_K_M` en RTX 6000 Ada, con `Q4_0`.

## Comparativa con modelos similares

No se dispone de comparativas numéricas en la información. La model card menciona tres sistemas relacionados sin ofrecer tabla comparativa:

| Sistema | Método | Notas |
|---|---|---|
| ModelBook (este) | Álgebra lineal en forma cerrada, sin retropropagación | Adaptadores GGUF cuantizables, montaje JIT sin limpiar KV |
| Doc-to-LoRA | Generador hiperred | Referenciado en arXiv:2602.15902; sin datos comparativos |
| SHINE | Generador hiperred | Referenciado en arXiv:2602.06358v4; sin datos comparativos |
| Cache2LoRA | Generador hiperred | Referenciado en arXiv:2610.24107v1; sin datos comparativos |

## Limitaciones y advertencias

- El repositorio no incluye un modelo base; el adaptador depende del modelo sobre el que se compile y de sus capas FFN.
- Los benchmarks son de dominios pequeños (386–839 tokens por documento) y de un conjunto reducido (5 dominios por modelo); la generalización a documentos largos no está medida.
- El recall en preguntas no vistas es moderado (46–54% de media en Qwen3.8-9B y 44–48% en gemma-4-E4B), sensiblemente inferior al rendimiento en preguntas vistas (86–92%).
- En `gemma-4-E4B` el montaje JIT a mitad de conversación cae a 55,56%, frente al 77,78% de `qwen35`.
- Requiere un parche específico de `llama.cpp-1.0.0`; no es compatible con versiones sin parchear ni con otros motores de inferencia documentados.
- No hay información sobre sesgos, idiomas soportados, alucinación ni comportamiento fuera de los dominios evaluados.
- La licencia es MIT, sin restricciones comerciales declaradas, pero el uso en producción depende también de la licencia del modelo base sobre el que se monte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa.
- La fecha de creación indicada (2026-11-23) es posterior a la fecha habitual de publicación; no hay información adicional que permita verificar el estado del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/siasadar/modelbook-llamacpp
- Doc-to-LoRA (referencia citada): https://arxiv.org/pdf/2602.15902
- SHINE (referencia citada): https://arxiv.org/html/2602.06358v4
- Cache2LoRA (referencia citada): https://arxiv.org/html/2610.24107v1

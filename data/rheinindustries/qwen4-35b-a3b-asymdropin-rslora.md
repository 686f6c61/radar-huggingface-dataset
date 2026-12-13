# RheinIndustries/Qwen4-35B-A3B-AsymDropIn-rsLoRA

## Resumen

Qwen4-35B-A3B-AsymDropIn-rsLoRA es un adaptador PEFT de tipo LoRA (con `use_rslora=True`) desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE. El adaptador no es un modelo completo: pesa 14,15 millones de parametros entrenables (27 MB en safetensors) y esta disenado para ser cargado dinamicamente sobre el modelo base sin fusion de pesos, con cero `modules_to_save`. Su proposito es especializar el modelo base en correccion gramatical (GEC) y traduccion automatica en 12 idiomas europeos.

El adaptador se entreno con una estrategia de rango asimetrico (`r=8` en la configuracion base, con `rank_pattern` por modulo) y colocacion selectiva de los adaptadores en bandas concretas de la red (peak-band QSA, late-shared y DeltaNet medio/tardio). Segun el autor, supera a un adaptador uniforme de 50,87 millones de parametros (3,6 veces mas grande) en 0,99 puntos de F0.5 en el benchmark de correccion gramatical, tras 400 pasos de entrenamiento.

Es relevante ahora porque demuestra que adaptadores LoRA muy pequenos y con colocacion asimetrica pueden igualar o superar adaptadores mucho mayores en tareas linguisticas multilingues, y porque incluye conversores verificados a GGUF (para llama.cpp) y a MLX (para Apple Silicon), lo que facilita su despliegue en entornos de produccion con vLLM o SGLang mediante `--lora-modules`. El checkpoint esta marcado como archivado por el autor, que recomienda migrar a sus releases posteriores para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; `use_rslora=True`, rango asimetrico con `rank_pattern` |
| Parametros totales | 16.583.680 (repo safetensors); 14.148.096 parametros entrenables segun la model card |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | adaptador en F16 GGUF (31,7 MB) y BF16 MLX (62,2 MB); compatible con cuantizaciones del base: UD-Q4_K_XL, 4bit, 6bit, 8bit, oQ4e-mtp |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 idiomas europeos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA nativo para llama.cpp), MLX (adapter_config.json + adapters.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA puro sobre el modelo base Qwen4-35B-A3B, con `modules_to_save: null` y `use_rslora: true`. La innovacion principal es la colocacion asimetrica de los adaptadores: en lugar de aplicar un rango uniforme a todos los modulos, se usa un `rank_pattern` que asigna rangos distintos segun la capa y el tipo de modulo. La estrategia combina adaptadores en la banda de pico de atencion (peak-band QSA), modulos late-shared y DeltaNet en posiciones media y tardia, con un rango base de 8 y learning rate de 4e-5.

El entrenamiento se realizo sobre los datasets RheinIndustries/EuroGEC-Real-12L (correccion gramatical en 12 idiomas) y RheinIndustries/EuroMT-Clean-12L (traduccion entre 66 pares de idiomas, 132 direcciones). Segun el autor, el adaptador alcanza su rendimiento en 400 pasos (12.800 filas publicas). El repo incluye conversores verificados matematicamente: uno a GGUF F16 (207 pares de tensores LoRA, arquitectura `qwen4exp`) que corrige el issue #33843 de llama.cpp relativo a la fusion `attn_qkv_gate` / `ssm_beta_alpha`, y otro a MLX BF16 (239 pares, rango 32 con padding desde r=8/16/32, escala 1.0). Ambos conversores reportan cosenos de 0,999998–1,000000 frente a PyTorch en FP32.

## Capacidades

- Correccion gramatical y de estilo (GEC) en 12 idiomas europeos: checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano.
- Traduccion automatica entre 66 pares de idiomas (132 direcciones), incluyendo pares directos entre lenguas no inglesas (X↔Y sin pivotar por ingles).
- Generacion de correcciones explicadas en formato JSON valido (metrica "Explained JSON Corrected F0.5" con 94,2% de JSON valido).
- Control de sobreedicion: tasa de sobreedicion del 8,9% sobre texto ya correcto, lo que permite usarlo como corrector no intrusivo.
- Retencion de capacidades generales del modelo base: 97,5% en una evaluacion de 40 preguntas.
- Compatibilidad con tool calling y capacidades del modelo base Qwen4-35B-A3B (no documentadas especificamente para este adaptador).
- Despliegue dinamico como modulo LoRA en vLLM y SGLang (`--lora-modules`), sin necesidad de fusionar pesos.
- Carga nativa en llama.cpp (GGUF LoRA) y en mlx-lm sobre Apple Silicon.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en un pipeline de revision de textos en 12 idiomas europeos, con una tasa de sobreedicion del 8,9% que reduce las correcciones innecesarias sobre texto ya correcto. Adecuado para herramientas de estilo y proofreading multilingue.
- Traduccion directa entre lenguas europeas no inglesas: con un chrF++ de 60,53 en pares directos X↔Y, permite construir servicios de traduccion checo↔polaco, sueco↔finlandes (via el par correspondiente) o portugues↔italiano sin pivotar por ingles, reduciendo latencia y perdida de matices.
- Localizacion de documentacion tecnica: el modelo base MoE con contexto largo (heredado de Qwen4-35B-A3B) permite traducir y corregir manuales y documentacion por bloques extensos, manteniendo terminologia consistente entre secciones.
- Atencion al cliente multilingue en Europa: combinado con el modelo base, puede gestionar conversaciones multi-turno en 12 idiomas y corregir la gramatica de las respuestas generadas antes de enviarlas, mejorando la calidad percibida.
- Procesamiento de datos de entrenamiento: usar el adaptador para limpiar y normalizar corpus multilingues (correccion GEC) y para generar pares de traduccion sinteticos de alta calidad entre lenguas europeas, alimentando pipelines de data augmentation.
- Despliegue en Apple Silicon para prototipado: gracias al adaptador MLX BF16 (62,2 MB) y a los quants 4bit/6bit/8bit de la comunidad, investigadores pueden probar el modelo en un Mac sin GPU dedicada, con carga dinamica del adaptador sobre el base cuantizado.
- Servicio de correccion con explicaciones: la salida JSON valida (94,2%) permite devolver al usuario no solo el texto corregido sino la explicacion de cada cambio, util en entornos educativos o de aprendizaje de idiomas.
- Enrutamiento multilingue en agentes: como modulo LoRA dinamico en vLLM, se puede cargar junto con otros adaptadores y enrutar peticiones por idioma o tarea, aprovechando el soporte de `--lora-modules` para servir multiples especializaciones sobre un unico base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (test) | Edit F0.5 | 0,7120 (precision 74,7% / recall 60,1%) |
| EuroGEC-Real-12L (test) | Clean Over-Edit Rate | 8,9% |
| EuroGEC-Real-12L (test) | Explained JSON Corrected F0.5 (JSON valido) | 0,6948 (94,2%) |
| EuroMT-Clean-12L (test) | 66-Pair chrF++ | 61,79 |
| EuroMT-Clean-12L (test) | Direct Non-English X↔Y chrF++ | 60,53 |
| Retencion general (40 preguntas) | Precision | 97,5% |

Comparacion interna declarada por el autor: el adaptador supera a un LoRA uniforme de 50,87 millones de parametros (3,6 veces mayor) en +0,99 puntos de F0.5 (0,7021 → 0,7120) tras 400 pasos.

## Requisitos de hardware

- El adaptador en si ocupa 27 MB (safetensors), 31,7 MB (GGUF F16) o 62,2 MB (MLX BF16); el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B.
- Para inferencia del base en BF16 se requiere hardware de clase datacenter; en cuantizacion 4bit (UD-Q4_K_XL, MLX 4bit) puede caber en GPUs consumer de gama alta con VRAM suficiente, aunque el tamano exacto del base no esta disponible en la informacion proporcionada.
- GPU recomendadas: A100, H100 o similares para el base en precision completa; RTX 4090 y GPUs con 24 GB o mas para variantes cuantizadas 4bit.
- Apple Silicon: soportado nativamente via mlx-lm con quants 4bit/6bit/8bit de mlx-community y unsloth, cargando el adaptador MLX sin fusion.
- Opciones de despliegue: vLLM y SGLang con `--lora-modules` (carga dinamica), llama.cpp (`llama-server` / `llama-cli` con `--lora`), mlx-lm en Apple Silicon, y PEFT nativo con `transformers >= 5.26.0` y `peft >= 0.15.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento GEC (F0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AsymDropIn-rsLoRA | 14,15 M entrenables | no disponible | 0,7120 | apache-2.0 | Hugging Face, GGUF, MLX |
| LoRA uniforme P1 (referencia del autor) | 50,87 M | no disponible | 0,7021 | no disponible | no disponible |
| Qwen4-35B-A3B-LangLock-LoRA | no disponible | no disponible | no disponible | no disponible | Hugging Face (release posterior del autor) |
| Qwen4-35B-A3B-EuroPolyglot-LoRA | no disponible | no disponible | no disponible | no disponible | Hugging Face (release posterior del autor) |

El autor recomienda migrar a LangLock-LoRA o EuroPolyglot-LoRA para produccion; los datos de rendimiento de esos releases no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint archivado: el autor lo marca como "Archived / Superseded Study Checkpoint" y recomienda usar LangLock-LoRA o EuroPolyglot-LoRA en produccion. Se mantiene publico solo para reproducibilidad del estudio.
- Los resultados de benchmarks estan declarados por el autor y no han sido verificados (`verified: false`); conviene tratarlos como indicativos.
- El adaptador no es un modelo autonomo: requiere el modelo base Qwen4-35B-A3B y versiones minimas de `transformers >= 5.26.0` y `peft >= 0.15.0`.
- Cobertura linguistica limitada a 12 idiomas europeos; el rendimiento fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este adaptador; hereda los del modelo base, no descritos en la informacion disponible.
- La tasa de sobreedicion del 8,9% implica que en texto ya correcto puede introducir cambios no deseados en aproximadamente una de cada once ediciones; en produccion conviene validar con umbrales de confianza.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El soporte GGUF y MLX depende de conversores propios del autor; cambios futuros en llama.cpp o mlx-lm podrian romper la compatibilidad.
- El issue #33843 de llama.cpp que el conversor corrige indica fragilidad en la fusion de ciertos tensores MoE; conviene validar la salida tras actualizar llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-AsymDropIn-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Release recomendado LangLock-LoRA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA
- Release recomendado EuroPolyglot-LoRA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Conversor GGUF: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_gguf.py
- Conversor MLX: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_mlx.py
- GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX 4bit (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX 4bit (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit

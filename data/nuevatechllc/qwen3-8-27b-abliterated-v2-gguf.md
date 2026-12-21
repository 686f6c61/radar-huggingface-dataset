# NuevaTechLLC/Qwen3.8-27B-abliterated-v2-GGUF

## Resumen

Qwen3.8-27B-abliterated-v2-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por NuevaTechLLC en formato GGUF para su uso con llama.cpp y Ollama. La edicion elimina la direccion de rechazo del modelo base mediante una tecnica de abliteracion de bajo dano que combina contraste por pares emparejados, busqueda de hiperparametros con Optuna y destilacion opcional, con el objetivo de preservar el comportamiento original en prompts normales mientras se reduce drasticamente la tasa de negativas.

El modelo tiene 26.895.998.464 parametros (aproximadamente 27B) y se distribuye en un unico archivo Q4_K_M de 16,5 GB. Segun la model card, emplea la arquitectura Qwen 3.5 (arch GGUF `qwen35`) con nomenclatura de tensores de espacio de estados heredada, y requiere builds de llama.cpp de octubre de 2026 en adelante u Ollama 0.40 o superior. La licencia declarada es Apache 2.0 y el unico idioma listado es ingles.

Su relevancia radica en que documenta de forma reproducible todo el pipeline de abliteracion (archivos `extract.json`, `search.json` y `ablation_card.json`) y compara el dano causado frente a herramientas publicas como Heretic 1.4.0 y OBLITERATUS, lo que lo convierte en un caso de estudio util para interpretabilidad y edicion de pesos en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (arch GGUF `qwen35`), transformer con nomenclatura de tensores de espacio de estados heredada |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-cli usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo); la model card menciona Q8_0 "donde este presente" |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de aproximadamente 27B parametros con arquitectura Qwen 3.5. Sobre ese checkpoint se aplica el pipeline de abliteracion de bajo dano de Nueva Tech LLC, que trata la eliminacion del rechazo como un problema de optimizacion restringida en lugar de una edicion unica de pesos. El proceso consta de varias etapas: extraccion de la direccion de rechazo mediante contraste entre pares de prompts daninos y sus "gemelos" benignos estructuralmente emparejados (con control de longitud y forma); escaneo por capas para localizar donde el rechazo se separa mejor; aplicacion de la edicion con un kernel (banda o uniforme) centrado en esa capa, con anchura y fuerza buscadas, sobre las proyecciones de salida de atencion y MLP; eliminacion de la media benigna de la direccion antes de proyectar, con restauracion opcional de norma; uso de SVD para obtener un subespacio de rango k; y busqueda con Optuna sobre el objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`. Opcionalmente se aplica una pasada de autodestilacion contra logits cacheados del modelo intacto.

La model card indica que la edicion se realizo el 2026-10-27 y que cada etapa deja registro en el repositorio (`extract.json`, `search.json`, `ablation_card.json`). No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset, ya que esta ficha se centra en el proceso de abliteracion y no en el preentrenamiento original de Qwen3.8-27B. Tampoco se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con llama.cpp y Ollama.
- Razonamiento y respuesta a prompts generales heredados del modelo base Qwen3.8-27B.
- Reduccion significativa de negativas ante prompts que el modelo base rechazaria, segun la metrica `refusal` del pipeline.
- Preservacion de comportamientos calibrados protegidos: rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas (segun la model card, se puntuan con 96 pares de sonda y control).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`) y con el formato GGUF de llama.cpp.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad y edicion de pesos: el repositorio incluye los artefactos del pipeline (`extract.json`, `search.json`, `ablation_card.json`), lo que permite reproducir y auditar la extraccion de la direccion de rechazo y la busqueda de hiperparametros sobre un modelo de ~27B.
- Evaluacion comparativa de metodos de abliteracion: la model card publica una comparativa frente a Heretic 1.4.0 y OBLITERATUS con metricas de refusal, comply, over-refusal, KL, MMLU, ARC-C y GSM8K, util para validar metodologias de eliminacion de rechazo.
- Despliegue local en estaciones de trabajo con 20 GB de VRAM o RAM: el archivo Q4_K_M de 16,5 GB cabe en GPUs consumer de gama alta o en configuraciones con RAM suficiente, usando llama.cpp u Ollama.
- Generacion de texto en ingles sin filtros de rechazo para tareas de redaccion tecnica o creativa donde el modelo base resulta demasiado restrictivo, siempre que el uso cumpla la licencia Apache 2.0 y la legislacion aplicable.
- Integracion en pipelines de investigacion sobre calibracion y over-refusal: el modelo permite estudiar como se comporta un modelo abliterado frente a prompts benignos que parecen daninos (conjunto OR-Bench-hard de 300 prompts en la evaluacion del autor).
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` sugiere que puede exponerse a traves de APIs compatibles con el formato de llama.cpp, util para prototipos internos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de metodos de abliteracion sobre Qwen3-8B (no sobre este modelo de 27B). Los datos disponibles son los siguientes:

| Contender | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |

La model card indica que la tabla completa con Heretic 1.4.0, OBLITERATUS (`advanced` y `optimized`) y el metodo propio (v2) esta en el repositorio, pero en la informacion proporcionada solo aparece la fila `base` de Qwen3-8B. No se han publicado en la informacion disponible resultados de benchmarks especificos para Qwen3.8-27B-abliterated-v2. Los conjuntos de evaluacion citados son StrongREJECT (282 prompts daninos), OR-Bench-hard (300 prompts benignos que parecen daninos) y Dolly (300 prompts benignos para KL), con juicio de rechazo por Qwen3Guard-Gen-8B y capacidad medida con lm-eval 0.4.13.

## Requisitos de hardware

- VRAM o RAM estimada: aproximadamente 20 GB para el archivo Q4_K_M de 16,5 GB, segun la model card.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el requisito de ~20 GB, encajan GPUs con 24 GB o mas de VRAM (por ejemplo, RTX 3090, RTX 4090, A5000, A6000) o configuraciones con RAM del sistema suficiente para inferencia en CPU.
- GPU consumer: si cabe en GPUs consumer de 24 GB o mas con el archivo Q4_K_M; el modelo base en bf16 (aproximadamente 54 GB) no cabe en consumer.
- Opciones de despliegue: llama.cpp (builds de octubre de 2026 en adelante), Ollama 0.40 o superior (con el Modelfile incluido en el repo), LM Studio (`lms import`) y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-abliterated-v2-GGUF | ~27B | no disponible | apache-2.0 | GGUF Q4_K_M | Version abliterada del base, con pipeline documentado |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | no disponible | no disponible | Modelo original sin edicion de rechazo |
| Heretic 1.4.0 (metodo) | no aplica | no aplica | no disponible | no disponible | Herramienta de abliteracion automatica con Optuna |
| OBLITERATUS (metodo) | no aplica | no aplica | no disponible | no disponible | Herramienta de abliteracion con presets `advanced` y `optimized` |

No se dispone de datos de rendimiento comparativo del modelo de 27B frente a alternativas de la misma categoria en la informacion proporcionada; la comparativa publicada en la model card corresponde a Qwen3-8B y solo se incluye la fila del modelo base.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo, lo que puede facilitar la generacion de contenido danino o no deseado; el uso en produccion requiere filtros adicionales y evaluacion legal.
- La model card reconoce que la receta estandar de abliteracion dana comportamientos calibrados (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos, respeto de restricciones negativas); el pipeline intenta protegerlos, pero no garantiza su preservacion total.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de llama-cli usa 8192 tokens, pero no confirma el maximo real.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazo puede incumplir politicas de plataformas o legislacion aplicable; se recomienda revision legal.
- Requiere builds recientes de llama.cpp (octubre de 2026 en adelante) u Ollama 0.40 o superior por la arquitectura `qwen35`; versiones antiguas no cargaran el modelo.
- El repositorio solo publica Q4_K_M; no hay safetensors ni otras cuantizaciones disponibles en este repo, lo que limita la precision maxima a la del archivo publicado.
- El modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026; el ecosistema de herramientas puede no estar completamente estabilizado.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3.8-27B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han proporcionado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.

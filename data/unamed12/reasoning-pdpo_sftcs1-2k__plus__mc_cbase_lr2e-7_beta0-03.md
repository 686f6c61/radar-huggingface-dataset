# unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.03

## Resumen

`unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.03` es un ajuste fino completo (full fine-tuning) del modelo base Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un checkpoint experimental orientado al razonamiento y la generacion de texto conversacional, entrenado con Llama Factory y con pesos en formato safetensors. Por su nombre, el entrenamiento combina una fase de SFT sobre un conjunto de 1.2k ejemplos con una variante de P-DPO (preference DPO) con beta 0.03 y learning rate 2e-7.

El modelo conserva la arquitectura Qwen3 de 1.720.574.976 parametros del modelo base, lo que lo situa en la categoria de modelos pequenos desplegables en GPU de consumo. Su relevancia es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes, sin model card publica con datos de entrenamiento detallados, y con acceso restringido (gated) que exige aceptar condiciones en el Hub.

No se dispone de informacion sobre composicion del dataset, hiperparametros completos, idiomas soportados ni resultados de evaluacion. Cualquier uso en produccion deberia partir de una evaluacion propia, dado que el autor no publica benchmarks ni documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (~1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 27.5 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Framework de entrenamiento | Llama Factory (full fine-tuning) |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B: un transformer decoder-only denso con atencion causal estandar y 1.720.574.976 parametros. No es un modelo MoE ni hibrido, por lo que todos los parametros participan en cada pasada de inferencia. El checkpoint se ha obtenido mediante full fine-tuning, no mediante adaptadores LoRA, lo que explica el tamano de 27.5 GB del repositorio (pesos en precision alta mas posibles estados del optimizador o copias intermedias).

El entrenamiento combina, segun la nomenclatura del identificador, una fase de SFT sobre un conjunto de aproximadamente 1.2k ejemplos (`sftcs1.2k`) y una fase de P-DPO con hiperparametros `lr=2e-7` y `beta=0.03`. El sufijo `mc_cbase` sugiere una variante de configuracion del proceso de preferencia, pero no hay documentacion que aclare su significado. No se publican datos sobre numero total de tokens de entrenamiento, composicion del dataset, uso de RLHF adicional ni innovaciones tecnicas como decodificacion especulativa. La etiqueta `generated_from_trainer` indica que el checkpoint se genero con el Trainer de transformers.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, multilingue por herencia del modelo base, aunque no se documentan idiomas soportados.
- Razonamiento de un solo paso y multi-paso, segun la orientacion del ajuste (reasoning en el nombre del modelo).
- Generacion de codigo y matematicas basicas, heredadas del Qwen3-1.7B base.
- Soporte de tool calling y function calling: no documentado explicitamente en el checkpoint, aunque el modelo base Qwen3 lo soporta.
- Soporte de agentes y razonamiento multi-paso: no verificado tras el ajuste.
- Capacidades multilingues: no disponibles en los metadatos.
- Modo de razonamiento extendido (etiquetas think): el modelo base Qwen3 lo incorpora; no se confirma que el ajuste lo preserve.
- Capacidades de vision y audio: no disponibles; el modelo base es solo texto.

## Casos de uso

- Evaluacion de tecnicas de alineacion: el checkpoint sirve como referencia para comparar SFT + P-DPO frente a otros pipelines de preferencia sobre Qwen3-1.7B, midiendo deriva de comportamiento respecto al base.
- Prototipado de asistentes conversacionales en local: al tratarse de un modelo de ~1.7B, puede ejecutarse en GPU de consumo para pruebas de dialogo multi-turno antes de escalar a modelos mayores.
- Investigacion academica sobre razonamiento: util como punto de partida para estudiar como afecta un ajuste con 1.2k ejemplos y beta 0.03 a las trayectorias de razonamiento del modelo base.
- Generacion de codigo en entornos con recursos limitados: el tamano permite desplegarlo en una RTX 4090 o incluso en GPUs con 8-12 GB en cuantizacion de 8 bits, para tareas de autocompletado y generacion de scripts.
- Fine-tuning posterior: al ser un full fine-tuning con pesos safetensors estandar, puede utilizarse como punto de partida para nuevos ajustes con LoRA o QLoRA sobre dominios especificos.
- Benchmarking interno de pipelines de Llama Factory: reproduce la configuracion documentada en el nombre para validar recetas de entrenamiento en modelos pequenos.
- Educacion y demostraciones: permite ilustrar en cursos o talleres el ciclo completo SFT + DPO con un modelo de 1.7B sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada con la lista de resultados vacia (`"results": []`), por lo que no existen metricas oficiales de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3.5-4 GB para los pesos, mas overhead de activaciones y cache KV (depende de la longitud de contexto, no documentada).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, aproximadamente 1-1.5 GB.
- GPU recomendadas para produccion: A100 40GB, H100 o L40S, aunque el modelo es sobredimensionado para estas tarjetas; tambien funciona en T4 o L4 para cargas ligeras.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 3090, RTX 4080 y, en cuantizacion, en RTX 3060 12GB o GPUs de 8 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan conversiones a GGUF, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles. Como referencia orientativa para un modelo denso de 1.7B en FP16 sobre una RTX 4090, cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs1.2k+mc_cbase_lr2e-7_beta0.03 | 1.7B | No disponible | other (gated) | Hugging Face, acceso restringido | Ajuste experimental SFT + P-DPO sobre Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 1.7B | 32.768 tokens (segun model card publica de Qwen) | Apache 2.0 (segun publicacion de Qwen) | Hugging Face, acceso abierto | Modelo base con soporte de modo thinking y tool calling |
| Qwen/Qwen3-0.6B | 0.6B | 32.768 tokens (segun model card publica de Qwen) | Apache 2.0 (segun publicacion de Qwen) | Hugging Face, acceso abierto | Version mas pequena de la misma familia |
| Llama 3.2 1B Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, acceso abierto con condiciones | Alternativa de Meta para el mismo rango de tamano |

La comparativa se limita a modelos de la misma familia y rango de parametros; no hay datos de rendimiento del checkpoint de unamed12 que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de Qwen3-1.7B, hereda los sesgos del modelo base y del dataset de ajuste, que no se describe.
- Riesgo de alucinacion: no evaluado. Un ajuste con solo 1.2k ejemplos y una fase de preferencia con beta 0.03 puede incrementar la deriva respecto al base sin garantizar mejoras de factualidad.
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta; los idiomas soportados no se especifican. No debe asumirse el contexto completo de Qwen3-1.7B sin verificacion.
- Restricciones de licencia: la licencia es "other" y el acceso es restringido (gated), por lo que el uso comercial requiere revisar las condiciones exactas aceptadas en el Hub. No se garantiza compatibilidad con la licencia Apache 2.0 del modelo base.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes, no publica model card tecnica ni benchmarks, y su nombre sugiere un experimento de investigacion. No se recomienda su uso en produccion sin una evaluacion exhaustiva propia.
- Repositorio de 27.5 GB para un modelo de 1.7B: probablemente incluye estados de entrenamiento o copias redundantes; conviene revisar el contenido antes de descargarlo.
- Etiquetas think: si el ajuste ha modificado el comportamiento del modo de razonamiento del modelo base, no hay documentacion que lo confirme ni que describa como se activa o desactiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.03
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory

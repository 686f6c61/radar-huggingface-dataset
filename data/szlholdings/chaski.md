# SZLHOLDINGS/chaski

## Resumen
Chaski es un fine-tune del modelo base Qwen/Qwen3.5-0.8B publicado por SZLHOLDINGS bajo licencia Apache 2.0. Se presenta como un experimento de "drafting" ligado a un controlador externo ("controller-bound drafting experiment") dentro de un marco propio denominado doctrine-v11, orientado a lo que el autor llama IA gobernada ("governed-ai") y con un modo de operación declarado como "proposal-only": el modelo genera borradores que deben ser validados por un controlador independiente antes de su uso. El checkpoint tiene 873.438.784 parámetros y un tamaño de repositorio de 1,8 GB.

El aspecto más relevante para un evaluador es que el propio autor declara que el modelo no superó sus puertas de cualificación: 0 de 5 borradores JSON válidos y 2 de 6 rechazos en pruebas adversarias, con los indicadores `publication_eligible` y `autonomy_eligible` en falso y el artefacto en estado HOLD. Es, por tanto, un artefacto de investigación que conserva explícitamente sus resultados negativos como evidencia, no un modelo promocionado para producción.

La ficha técnica del autor incluye además una frontera de clase de cargador documentada: los tensores del adaptador están indexados para la disposición multimodal (`Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`), de modo que cargarlo con `AutoModelForCausalLM` bajo transformers 5.18 aplica 0 de los 192 tensores del adaptador y devuelve el modelo base sin ajustar. Cualquier evaluación del adaptador debe registrar la clase de cargador y los 192/192 tensores aplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (clase multimodal `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`); artefacto declarado como MERGED_FINETUNE con adaptador LoRA separado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor advierte que copiar un recibo no cualifica una cuantizacion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B mediante fine-tune, con relación `base_model_relation: finetune` y clasificación de artefacto `MERGED_FINETUNE` con originalidad `FINETUNE_DISCLOSED_BASE`. El repositorio contiene tanto un checkpoint fusionado como un adaptador LoRA separado (bajo `adapter-unsloth/`), con recibos de entrenamiento publicados (`training_receipt.json` y `adapter-unsloth/training_receipt.json`). El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La particularidad técnica más destacable es la frontera de clase de cargador ya mencionada: los tensores del adaptador usan la disposición de claves del módulo multimodal (`base_model.model.model.language_model.layers.*`). Bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` (`model.layers.*`), PEFT aplica 0 de los 192 tensores y solo emite un aviso, de forma que el resultado es el modelo base desnudo. El autor documenta este comportamiento observado en el adaptador hermano `SZLHOLDINGS/chaski-r2`, que comparte exactamente la misma disposición de claves, con salidas byte a byte idénticas al modelo base en los prompts de validación.

## Capacidades
- Generación de texto conversacional y de borradores ("drafting") en inglés, condicionada a validación externa.
- Generación de borradores JSON: capacidad declarada pero no cualificada (0/5 en la evaluación registrada).
- Rechazo ante entradas adversarias: capacidad declarada pero no cualificada (2/6 en la evaluación registrada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo declarado es "proposal-only" con controlador independiente.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidades especiales (modo thinking, visión, audio): la arquitectura base es de tipo image-text-to-text, pero el autor no documenta capacidades de visión cualificadas para este checkpoint.

## Casos de uso
- Investigación sobre IA gobernada: el artefacto sirve como caso de estudio reproducible de un pipeline con puertas de cualificación, recibos de entrenamiento y resultados negativos conservados; encaja en trabajos sobre evaluación y trazabilidad de fine-tunes.
- Estudio de fallos en generación de JSON estructurado: con 0/5 borradores válidos registrados, es un ejemplo útil para analizar por qué un fine-tune pequeño no adquiere adherencia a esquemas y para diseñar validadores posteriores.
- Análisis de robustez ante prompts adversarios: el registro de 2/6 rechazos permite estudiar el comportamiento de un modelo de 0,87B ante entradas hostiles y comparar con variantes posteriores del mismo autor.
- Reproducción de la frontera de clase de cargador: útil para ingenieros que integran adaptadores PEFT en arquitecturas multimodales y necesitan verificar que los tensores se aplican (192/192) y no se obtiene silenciosamente el modelo base.
- Experimentos de destilación o ajuste sobre Qwen3.5-0.8B: al ser un fine-tune pequeño con licencia Apache 2.0, puede servir como punto de partida controlado en entornos de investigación con recursos limitados.
- Docencia sobre documentación de artefactos: la model card incorpora pasaportes de evidencia con hashes SHA-256 de los registros recuperados, lo que constituye un ejemplo práctico de documentación verificable para cursos de MLOps.

## Benchmarks y rendimiento
Los únicos resultados publicados son las evaluaciones internas del autor, no benchmarks estándar:

| Evaluacion | Resultado | Etiqueta |
|---|---|---|
| Borradores JSON | 0/5 | MEASURED |
| Rechazo adversario | 2/6 | MEASURED |
| Puerta de cualificacion | fail | MEASURED |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 873 millones de parámetros, en FP16 el peso ronda 1,7 GB y en cuantizaciones de 8 y 4 bits aproximadamente 0,9 GB y 0,5 GB respectivamente, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: no disponible; el autor marca el campo `gpu: UNAVAILABLE` en su ficha.
- GPU de consumo: por tamaño, el modelo cabe holgadamente en tarjetas consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090), aunque el autor no lo cualifica.
- Opciones de despliegue: transformers es la librería declarada; el autor no documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI. Cualquier despliegue debe respetar la clase de cargador correcta para el adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SZLHOLDINGS/chaski | 873 M | no disponible | Apache 2.0 | Fine-tune de investigación, puertas fallidas, HOLD |
| Qwen/Qwen3.5-0.8B | ~0,8 B (no confirmado en la información) | no disponible | no disponible en la información | Modelo base oficial |
| SZLHOLDINGS/chaski-r2 | no disponible | no disponible | no disponible | Adaptador hermano con la misma disposición de claves |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Cualificación fallida declarada por el autor: 0/5 en borradores JSON y 2/6 en rechazo adversario; `publication_eligible` y `autonomy_eligible` en falso.
- Los borradores generados se consideran no fiables y requieren un controlador validador independiente; el artefacto no es un modelo insignia promocionado.
- Riesgo de cargar el modelo base por error: con `AutoModelForCausalLM` en transformers 5.18 se aplican 0 de 192 tensores del adaptador y se obtiene Qwen3.5-0.8B sin ajustar, con solo un aviso.
- Idiomas: únicamente inglés según la model card; no hay evidencia de calidad en castellano.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modo "proposal-only" implica que la salida no debe tratarse como verdad verificada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el estado HOLD y la falta de cualificación desaconsejan su uso en producción.
- Longitud de contexto no declarada: no se puede planificar su uso en conversaciones o documentos largos.
- El autor advierte que la pérdida de entrenamiento no equivale a rendimiento en held-out y que un recibo copiado no cualifica una cuantización ni un checkpoint fusionado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski
- Organización: https://huggingface.co/SZLHOLDINGS
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica: https://github.com/szl-holdings/szl-forge/tree/main/chaski
- README revisado: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski/card/README.md
- Solicitud de soporte en proveedores: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12783
- Snapshot inmutable: https://huggingface.co/SZLHOLDINGS/chaski/tree/d6306bb06fc4b5d4258ddd694fb493cf82332feb
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/training_receipt.json
- Recibo del adaptador: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/adapter-unsloth/training_receipt.json
- Informe de evaluación: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/eval_report.json
- Evaluación medida: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/eval_measured.json

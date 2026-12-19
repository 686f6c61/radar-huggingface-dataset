# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

medpool en RFT-SFT (LoRA) Qwen/Qwen3.5-2B s01m_language_medium r1 es un checkpoint derivado del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativo (native-preference-tuning). El modelo aplica una adaptacion LoRA sobre el modelo base mediante RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) y se ha entrenado sobre el dataset sanggusti/medpool-en-rft.

Se trata de un modelo de generacion de texto de 2.000 millones de parametros orientado a investigacion en entornos de bajos recursos (low-resource) y ajuste por preferencias. Su relevancia radica en que documenta de forma reproducible una receta concreta de LoRA sobre un modelo moderno de Qwen, con hiperparametros publicados y trazabilidad hacia una serie experimental (s01m_language_medium), lo que resulta util para investigadores que replican estudios de alineacion.

El checkpoint se publica bajo licencia MIT y en formato safetensors compatible con transformers. No obstante, el propio autor indica que el modelo no ha sido evaluado, por lo que su rendimiento real no esta cuantificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | Modelo base Qwen/Qwen3.5-2B (2B); el checkpoint es un adaptador LoRA (r=16, alpha=32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan cuantizaciones GGUF/INT4/INT8) |
| Idiomas soportados | Ingles (segun la model card: language: [en]); el etiquetado incluye indonesian-languages como tag de investigacion, pero no se confirma soporte multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros de la familia Qwen3.5. Sobre el se ha aplicado un ajuste LoRA con rango r=16, alpha=32, dropout=0.05 y modulos entrenables de tipo all-linear, incluyendo proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, out_proj y proyecciones especificas in_proj_qkv, in_proj_z, in_proj_a, in_proj_b). El metodo de entrenamiento es RFT-SFT: una fase de rejection fine-tuning seguida de supervised fine-tuning, entrenando sobre inputs (train_on_inputs=True).

Los hiperparametros publicados son: batch_size=4, learning_rate=2e-4, scheduler coseno con 0.5 ciclos, warmup_ratio=0.03, 3 epocas, max_grad_norm=1.0, weight_decay=0.0 y min_lr_ratio=0.0. El dataset de entrenamiento es sanggusti/medpool-en-rft, con revision no fijada (unpinned) y numero de filas no disponible. No se documenta el numero de tokens de entrenamiento ni la composicion detallada del dataset. La semilla usada es 11.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Ajuste por preferencias mediante RFT-SFT, orientado a mejorar la calidad de las respuestas frente a una linea base no ajustada.
- Soporte de conversaciones multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de razonamiento, codigo o matematicas: no disponibles de forma verificada; el modelo base Qwen3.5-2B las soporta, pero este checkpoint no ha sido evaluado.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no verificadas; la model card declara solo ingles.

## Casos de uso

- Investigacion en alineacion y ajuste por preferencias: el checkpoint sirve como punto de partida reproducible para comparar recetas RFT-SFT con LoRA sobre un modelo de 2B, gracias a que los hiperparametros y la semilla estan publicados.
- Generacion de texto en ingles para tareas de baja latencia: al ser un modelo de 2B, puede desplegarse en hardware modesto para generar respuestas conversacionales en ingles con coste reducido.
- Experimentos de ablacion sobre LoRA: el rango, alpha y modulos entrenables documentados permiten reproducir y variar la configuracion para estudiar su efecto en el rendimiento.
- Prototipado de asistentes conversacionales en ingles: util como base para pruebas internas antes de pasar a modelos mayores, siempre que se valide su calidad con evaluaciones propias.
- Generacion de datos sinteticos para pipelines de investigacion: un modelo ajustado por preferencias puede emplearse para producir candidatos de respuesta que luego se filtran y revisan.
- Docencia y formacion en tecnicas de fine-tuning: el checkpoint y su model card detallada sirven como ejemplo practico de como documentar un experimento de LoRA con trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado ("No evals of this checkpoint found in logs/ (unevaluated)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El modelo base es de 2B parametros; en safetensors en precision completa (fp32) el repositorio ocupa 3,9 GB, lo que sugiere pesos en fp32 o bf16 segun el caso. No se documentan cuantizaciones.
- GPU recomendadas: no disponible. Por tamano del modelo base (2B), es razonable esperar que quepa en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: no confirmado; no se publican requisitos.
- Opciones de despliegue: compatible con transformers (library_name: transformers) y con endpoints de inferencia (tag endpoints_compatible). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medpool en RFT-SFT Qwen3.5-2B (este) | 2B (base) + LoRA | no disponible | No evaluado | MIT | Hugging Face (sanggusti) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | No disponible en la informacion | no disponible | Hugging Face (Qwen) |
| Alternativas de 2B ajustadas por preferencias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de metricas verificables.

## Limitaciones y advertencias

- Modelo no evaluado: el autor indica explicitamente que no existen evaluaciones del checkpoint, por lo que no hay garantia de calidad ni de mejora frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 2B; sin evaluaciones no se puede acotar.
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset de investigacion no fijado (unpinned), la composicion y posibles sesgos del dataset no son trazables.
- Limitaciones de idioma: la model card declara solo ingles; el tag indonesian-languages sugiere contexto de investigacion, pero no se confirma soporte real en indonesio.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse al redistribuir o desplegar.
- Caveat para produccion: al ser un checkpoint de investigacion sin evaluar, no es recomendable su uso directo en produccion sin una validacion propia y sin revisar la licencia del modelo base.
- Trazabilidad incompleta: el dataset de entrenamiento aparece con revision unpinned y con filas y cobertura desconocidas ("?"), lo que dificulta la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/medpool-en-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

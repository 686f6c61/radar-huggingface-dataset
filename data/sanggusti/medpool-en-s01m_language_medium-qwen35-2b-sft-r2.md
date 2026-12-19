# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (LoRA, SFT con RFT) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native preference tuning" (configuración de serie `s01m_language_medium`, semilla 22). El modelo está orientado a investigación sobre ajuste de preferencias en entornos de bajos recursos, con entrenamiento en inglés (`en`) sobre el dataset `sanggusti/medpool-en-rft`.

Se trata de un adaptador LoRA fusionado o empaquetado con el modelo base, con tamaño de repositorio de 3,9 GB y librería `transformers` (formato `safetensors`). El checkpoint se declara explícitamente como **no evaluado** en la model card, por lo que debe tratarse como material experimental de investigación más que como un modelo listo para producción.

Su relevancia actual es limitada pero concreta: sirve como artefacto reproducible de un estudio de preferencias (RFT-SFT con LoRA) sobre un modelo base pequeño (Qwen3.5-2B), útil para quienes investigan metodologías de ajuste con recursos reducidos o quieren comparar checkpoints de una misma serie experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) según la model card; el campo de idiomas de Hugging Face figura como no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, `all-linear`) |
| Dataset de entrenamiento | `sanggusti/medpool-en-rft` (revisión `unpinned`, filas y cobertura no disponibles) |
| Semilla | 22 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 de 2B parámetros. La model card no detalla la arquitectura interna del base (número de capas, dimensiones, mecanismo de atención), aunque la etiqueta `qwen3_5_text` y la lista de módulos objetivo del LoRA (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) sugieren una arquitectura transformer con proyecciones de atención y MLP estándar, más módulos de proyección adicionales (`in_proj_*`) compatibles con mecanismos de estado o atención lineal.

El ajuste se realizó mediante LoRA con `r=16`, `lora_alpha=32`, `lora_dropout=0,05` sobre todos los módulos lineales (`all-linear`). Hiperparámetros: `batch_size=4`, `learning_rate=0,0002`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0,5`, `warmup_ratio=0,03`, `n_epochs=3`, `max_grad_norm=1,0`, `weight_decay=0,0`, `train_on_inputs=True`. El método se describe como "RFT-SFT" (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) dentro de un estudio de "native preference tuning". No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste orientado a preferencias mediante RFT-SFT, según la metodología declarada por el autor.
- Capacidad multilingüe: no disponible; la model card solo declara inglés (`en`), aunque las etiquetas incluyen `indonesian-languages` y `low-resource`, lo que sugiere un contexto de investigación sobre lenguas de bajos recursos sin que se documente soporte efectivo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito ("thinking"): no disponible.
- Capacidades de visión o audio: no disponibles (modelo de texto, `qwen3_5_text`).

## Casos de uso

- **Investigación reproducible sobre ajuste de preferencias**: el checkpoint sirve como artefacto de referencia para replicar o comparar experimentos RFT-SFT con LoRA sobre Qwen3.5-2B, dado que la model card documenta hiperparámetros, semilla y configuración de serie.
- **Ablaciones de hiperparámetros en entornos de bajos recursos**: al ser un LoRA de rango 16 sobre un modelo de 2B, permite estudiar el efecto de distintas configuraciones (semilla, ciclos del scheduler, módulos objetivo) sin requerir hardware de gran escala.
- **Prototipado de asistentes conversacionales en inglés**: el pipeline `text-generation` con etiqueta `conversational` permite integrarlo en demos de chat mediante `transformers`, siempre que se acepte que el modelo no está evaluado.
- **Generación de datos sintéticos para experimentos de preferencias**: un checkpoint ajustado con RFT-SFT puede emplearse para producir respuestas candidatas que alimenten pipelines de anotación o filtrado en estudios comparativos.
- **Evaluación de adaptadores LoRA fusionados**: útil para validar el flujo de carga de pesos `safetensors` y la compatibilidad con el modelo base `Qwen/Qwen3.5-2B` en entornos de investigación.
- **Punto de partida para ajustes posteriores**: al estar bajo licencia MIT y sobre un base de 2B, puede servir como inicialización para nuevos ciclos de SFT o DPO en dominios específicos, aunque requerirá evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No evals of this checkpoint found in `logs/` (unevaluated)" y "Unevaluated: matrix cells planned but never run (no sweep exports)".

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma verificada. El recuento de parámetros no está confirmado y la instrucción del repositorio advierte de no inferir tamaño de pesos ni VRAM a partir del recuento sin verificar. Como referencia cualitativa, el modelo base declarado es de 2B y el repositorio ocupa 3,9 GB, pero no se ofrece una estimación oficial.
- **GPU recomendadas**: no disponible en la información proporcionada.
- **Compatibilidad con GPU de consumo**: no confirmada; dependería del tamaño real de pesos y de la cuantización, que no se documenta.
- **Opciones de despliegue**: `transformers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ni se publican variantes GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2` | No disponible (base 2B) | No disponible | No evaluado | MIT | Hugging Face, 377 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del base) | No disponible | No disponible en esta ficha | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01m_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Checkpoint no evaluado**: la model card declara explícitamente que no existen evaluaciones en `logs/`; no hay evidencia de rendimiento en ninguna tarea.
- **Dataset sin fijar**: la revisión del dataset `sanggusti/medpool-en-rft` figura como `unpinned`, con filas y cobertura desconocidas, lo que dificulta la reproducibilidad exacta.
- **Idiomas**: solo se declara inglés (`en`); las etiquetas `indonesian-languages` y `low-resource` apuntan a un contexto de investigación, pero no hay evidencia de soporte multilingüe efectivo.
- **Riesgo de alucinación**: no cuantificado; al ser un ajuste SFT sobre un base de 2B sin evaluación, el riesgo es desconocido.
- **Sesgos conocidos**: no documentados.
- **Licencia**: MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse por separado.
- **Uso en producción**: no recomendado sin una evaluación previa propia; el autor lo etiqueta como `research`.
- **Longitud de contexto y cuantizaciones**: no documentadas, lo que limita la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/medpool-en-rft
- Repositorio del estudio (referenciado en la model card: `configs/series/s01m_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`): no disponible como URL pública en la información proporcionada.

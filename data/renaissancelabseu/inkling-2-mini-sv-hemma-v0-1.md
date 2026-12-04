# RenaissanceLabsEU/inkling-2-mini-sv-hemma-v0.1

## Resumen

Hemma on Inkling-2-Mini (`inkling-2-mini-sv-hemma-v0.1`) es un ajuste fino en sueco del modelo MoE `thinkingmachines/Inkling-2-Mini`, desarrollado por Renaissance Labs y NAISS mediante una receta de post-entrenamiento denominada Hemma ("en casa" en sueco) pensada para ejecutarse íntegramente en Apple Silicon. El entrenamiento emplea QLoRA de 4 bits sobre `mlx-community/Inkling-2-Mini-4bit` y se completa en 27 minutos en un único MacBook con chip M5 y 32 GB de memoria unificada, lo que convierte el proceso en un ejemplo reproducible de ajuste fino doméstico de un modelo de gran tamaño.

El modelo base es un MoE Apache 2.0 de 26.4B parámetros totales; el checkpoint publicado pesa 6.896.142.848 parámetros en formato safetensors de 4 bits (unos 16.1 GB), con un repositorio total de 17.3 GB que incluye también los adaptadores LoRA sin fusionar y los registros de evaluación. El objetivo declarado es mejorar la calidad del sueco nativo (concordancia de género y definitud, terminología constitucional, klarspråk administrativo, correo cotidiano y código comentado en sueco) sin degradar el conocimiento factual del modelo base.

La relevancia actual reside en dos factores: por un lado, demuestra que un MoE de decenas de miles de millones de parámetros puede ajustarse con LoRA en hardware de consumo en menos de media hora; por otro, publica una comparación cuantitativa honesta (incluyendo un trade-off reconocido en tareas de corrección gramatical) frente a otros ajustes Hemma sobre Gemma 4 12B y Prelude 9B, lo que facilita evaluar su idoneidad antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Inkling-2, soporte `inkling2_loop` en mlx-lm) |
| Parametros totales | 6.896.142.848 en el checkpoint publicado (4 bits); 26.4B en el modelo base segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); adaptadores LoRA en safetensors sin fusionar |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4 bits fusionado en la raiz; adaptadores LoRA en `adapters/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `thinkingmachines/Inkling-2-Mini`, un transformer con mezcla de expertos (MoE) de 26.4B parámetros totales bajo licencia Apache 2.0. La librería de referencia es `mlx-lm` y requiere soporte del tipo de modelo `inkling2_loop` (PR ml-explore/mlx-lm#2086 o superior). El checkpoint distribuido en la raíz es una fusión de los pesos base cuantizados a 4 bits con los adaptadores LoRA entrenados, lista para inferencia directa en Apple Silicon.

El post-entrenamiento se realizó con QLoRA de 4 bits sobre el dataset `RenaissanceLabsEU/hemma-sv-sft-v0.2`, con 202.4k tokens supervisados y 27 minutos de cómputo en un Apple M5 de 32 GB (aproximadamente 130–160 tok/s). Se publican dos puntos de control de adaptadores: el paso 2.000 y el paso 400, que registra la menor pérdida de validación (0.731). El repositorio incluye además los registros de evaluación antes/después (`eval/v02_eval_inkling2_mini_before.json` y `_after.json`) y el archivo de configuración `lora_v02_inkling2_mini.yaml`, lo que permite reproducir o continuar el ajuste.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Escritura creativa en sueco con concordancia de género y definitud correcta (el modelo base cometía errores como "en svag, osäker ljus" en lugar de "ett svagt, osäkert ljus").
- Redacción administrativa en klarspråk sueco, con terminología constitucional precisa ("riksdagen stiftar", "regeringen utfärdar bestämmelser").
- Correo electrónico cotidiano conciso y directo, sin marcadores de plantilla tipo `[Namn]` ni relleno conversacional.
- Generación de código Python con validación de entrada y comentarios en sueco natural.
- Capacidad de seguir instrucciones de formato (por ejemplo, límites de frases o párrafos).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Atención al cliente en sueco: el ajuste elimina el relleno conversacional tipo chatbot y produce respuestas directas, lo que reduce la verbosidad en conversaciones multi-turno; la ventana de contexto real debe verificarse contra el modelo base, ya que no se documenta en la ficha.
- Redacción administrativa y comunicación pública: genera textos en klarspråk con terminología jurídica correcta, adecuado para borradores de comunicados, preguntas frecuentes o explicaciones normativas dirigidas a ciudadanos.
- Generación de correo corporativo: produce mensajes breves y listos para enviar sin marcadores de plantilla, útil para asistentes de correo integrados en herramientas internas.
- Escritura creativa y editorial en sueco: mejora la concordancia gramatical en narrativa (género y definitud), lo que lo hace apto para borradores de ficción, boletines o contenido de marketing.
- Generación de código con documentación en sueco: útil en equipos suecos que requieren comentarios y mensajes de error en idioma local, con validación de parámetros incluida.
- Evaluación y experimentación en Apple Silicon: al publicar adaptadores, configuración y registros de evaluación, sirve como referencia reproducible para probar recetas de ajuste fino doméstico sobre MoE de gran tamaño.
- Filtrado o preprocesado lingüístico: su mejora en gramaticalidad sueca (92.2% en Sv-BLiMP frente al 89.1% del base) lo hace útil como generador de pares de oraciones para tareas de corrección o aumento de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en 4 bits MLX sobre los 16 fenómenos gramaticales de `Tarnyd/sv-blimp` (64 pares mínimos), 30 preguntas de `liu-nlp/swedish-facts-v1` y 4 pruebas cualitativas, todos excluidos del entrenamiento:

| Modelo (4 bits MLX) | Pérdida de validación | Sv-BLiMP (64 pares) | Swedish Facts (30 preguntas) | Tokens supervisados / tiempo |
|---|---:|---:|---:|---|
| Inkling-2-Mini (base) | 1.451 (paso 1) | 57/64 (89.1%) | 2/30 (6.7%) | — |
| Inkling-2-Mini Hemma v0.1 | 0.731 (paso 400) / 0.867 (paso 2.000) | 59/64 (92.2%) (+3.1 pp) | 2/30 (6.7%) | 202.4k · 27 min |
| Gemma 4 12B Hemma v0.1 | 1.059 | 61/64 (95.3%) (+7.8 pp) | 2/30 (6.7%) | 679.9k · 1 h 40 min |
| Prelude 9B Hemma v0.2 | 0.869 (paso 1.200) | 32/64 (50.0%) | 4/30 (13.3%) | 664.0k · 1 h 35 min |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 16.1 GB para los pesos fusionados en 4 bits, más overhead de inferencia; el entrenamiento se realizó con 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con al menos 32 GB de memoria unificada; el autor cita un MacBook con M5 y 32 GB como plataforma de referencia. No se documenta soporte para CUDA/NVIDIA en esta versión (librería `mlx`).
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta; no se documenta compatibilidad con RTX 4090 u otras GPU NVIDIA para este checkpoint MLX.
- Opciones de despliegue: `mlx-lm` (requiere soporte `inkling2_loop`, PR ml-explore/mlx-lm#2086 o superior); el quickstart usa `uvx --from "git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2086/head" mlx_lm.generate`. No se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: aproximadamente 130–160 tok/s durante el entrenamiento en un M5 de 32 GB; no se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sv-BLiMP | Swedish Facts | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini Hemma v0.1 | 26.4B totales (6.9B en checkpoint 4 bits) | no disponible | 59/64 (92.2%) | 2/30 (6.7%) | Apache 2.0 | Hugging Face (MLX 4 bits + LoRA) |
| Gemma 4 12B Hemma v0.1 | 12B | no disponible | 61/64 (95.3%) | 2/30 (6.7%) | no disponible en la información | Ajuste Hemma (referencia en la model card) |
| Prelude 9B Hemma v0.2 | 9B | no disponible | 32/64 (50.0%) | 4/30 (13.3%) | no disponible en la información | Ajuste Hemma (referencia en la model card) |

## Limitaciones y advertencias

- El ajuste no mejora el conocimiento factual: Swedish Facts se mantiene en 2/30 (6.7%), idéntico al modelo base, por lo que persiste el riesgo de alucinación en preguntas de hechos.
- Trade-off documentado: en tareas que piden corregir una frase y explicar el error, el modelo devuelve la corrección limpia pero omite la explicación, porque el bucket SFT de `KeTuTu/swedish-grammaticality-pairs` entrena salidas de frase corregida sin explicaciones.
- El alcance lingüístico se limita a sueco e inglés; no se documenta soporte multilingüe adicional.
- La longitud de contexto no está especificada en la información disponible; debe consultarse en el modelo base antes de usarlo en producción con entradas largas.
- El checkpoint está empaquetado para MLX y Apple Silicon; no se documenta compatibilidad con CUDA, vLLM, llama.cpp, Ollama o TGI, lo que restringe su despliegue en infraestructura NVIDIA.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y de los datos de entrenamiento (`hemma-sv-sft-v0.2`) antes de un despliegue en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad sobre su comportamiento en dominios distintos a los evaluados.
- No se documentan sesgos específicos más allá de los inherentes al corpus sueco de ajuste y al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/inkling-2-mini-sv-hemma-v0.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint base cuantizado en MLX: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Dataset de ajuste: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- PR de mlx-lm con soporte `inkling2_loop`: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmark Sv-BLiMP: https://huggingface.co/datasets/Tarnyd/sv-blimp
- Benchmark Swedish Facts: https://huggingface.co/datasets/liu-nlp/swedish-facts-v1
- Dataset de pares gramaticales: https://huggingface.co/datasets/KeTuTu/swedish-grammaticality-pairs

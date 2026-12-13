# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate

## Resumen

Chimpu qwen35-0.8b-v3-nemo-candidate es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un ajuste fino orientado a tareas de agente de recibos ("ReceiptAgent"), en su tercera iteración (v3) y marcado como candidato de build NeMo. El repositorio no contiene pesos completos del modelo, sino únicamente los pesos del adaptador en formato safetensors, lo que obliga a descargar el modelo base para poder ejecutarlo.

El modelo se distribuye bajo licencia Apache 2.0 y la librería declarada es peft. El tamaño del repositorio es de 0.0 GB según la información del Hub, lo que es coherente con un adaptador de pequeño tamaño más artefactos de tarjeta (SVG, JSON de recibos). El número de descargas en el momento de la consulta es de 242 y no registra likes.

La relevancia de esta ficha es limitada: la model card está dominada por artefactos de presentación (banners SVG, gráficos "holo", badges, tablas de leaderboard de la organización) y no aporta datos técnicos sustantivos sobre el entrenamiento, los datos utilizados ni los resultados de evaluación. Los campos de evaluación aparecen como "SCORED" pero sin puntuaciones numéricas visibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen/Qwen3.5-0.8B); adaptador PEFT/LoRA |
| Parametros totales | 0.8B (según el nombre del repositorio y el modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT sobre Qwen/Qwen3.5-0.8B, por lo que la arquitectura subyacente es la del transformer decoder-only del modelo base. No se especifica en la información disponible el rango del adaptador, los módulos objetivo, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o SFT. La model card menciona "ReceiptAgent v3 NeMo-build candidate" y "eval summary receipt", lo que sugiere un pipeline de ajuste orientado a agentes de procesamiento de recibos construido sobre NeMo, pero no se detalla la metodología.

Los únicos artefactos técnicos referenciados son `eval_summary.json` (esquema `szl-train.candidate-eval-summary/v1`, 1122 bytes) y `train_receipt.json`, junto con manifiestos y firmas del sistema "holo" de la organización. No se aporta información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto condicionada al adaptador sobre el modelo base Qwen3.5-0.8B.
- Orientación declarada a tareas de agente de recibos ("ReceiptAgent"), si bien no se detalla el alcance exacto (extracción, validación, clasificación o diálogo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el nombre sugiere uso agéntico, pero no hay evidencia técnica en la card.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Procesamiento de recibos y facturas: el adaptador estaría orientado a tareas de extracción o validación sobre documentos de gasto, aunque la card no detalla el formato de entrada ni el esquema de salida.
- Clasificación de gastos en pipelines contables: podría integrarse como paso de un flujo de automatización contable, condicionado a validar su comportamiento real con el modelo base.
- Extracción de campos estructurados: uso plausible dado el nombre "ReceiptAgent", pero sin esquema documentado en la información disponible.
- Experimentación con adaptadores PEFT: útil como ejemplo de adaptador LoRA de pequeño tamaño para quienes investiguen ajuste fino sobre Qwen3.5-0.8B.
- Prototipado en entornos con recursos limitados: al apoyarse en un modelo de 0.8B, podría ejecutarse en hardware modesto, aunque no se confirman requisitos.
- Evaluación comparativa de adaptadores: el repositorio incluye recibos de evaluación que podrían servir para auditar el proceso de la organización, aunque las puntuaciones no son visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card referencia un `eval_summary.json` con estado "SCORED", pero no incluye las puntuaciones en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo de 0.8B, la VRAM vendría determinada por el modelo base y la cuantización elegida (no documentada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente sí, dado el tamaño del modelo base (0.8B), pero no confirmado en la información.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT, requeriría cargar el modelo base con librerías compatibles (transformers + peft), aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL ReceiptAgent qwen35-0.8b-v3 | 0.8B (base) | No disponible | Apache 2.0 | Hugging Face (adaptador PEFT) | Adaptador específico para recibos |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base sin adaptador |
| Otros adaptadores de la organización SZLHOLDINGS | No disponible | No disponible | Apache 2.0 (según card) | Hugging Face | Familia "Chimpu · line B" |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card está centrada en artefactos de presentación y no documenta datos de entrenamiento, evaluación ni limitaciones.
- No se especifican sesgos conocidos; al heredar el modelo base Qwen3.5-0.8B, podría arrastrar los sesgos de este, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base, cuya licencia debe verificarse por separado.
- El estado "MEASURED" y "SCORED" de la card no va acompañado de puntuaciones visibles, por lo que no debe interpretarse como validación de rendimiento.
- El repositorio es de tamaño 0.0 GB y contiene principalmente artefactos SVG/JSON; conviene verificar que los pesos del adaptador estén efectivamente incluidos antes de usarlo.
- El nombre "candidate" indica que es una build candidata, no una versión estable.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate/blob/main/eval_summary.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate/blob/main/train_receipt.json

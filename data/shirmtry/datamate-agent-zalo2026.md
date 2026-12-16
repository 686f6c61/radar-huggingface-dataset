# SHIRMTRY/datamate-agent-zalo2026

## Resumen

DataMate Agent es un adaptador QLoRA (PEFT) para el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario SHIRMTRY en el contexto del Zalo AI Challenge 2026. El adaptador está especializado en tareas de text-to-SQL y comportamiento de agente conversacional, y se distribuye como pesos LoRA separados del modelo base, con un tamaño de repositorio de 0,3 GB.

El entrenamiento se realizó con QLoRA de 4 bits (NF4), LoRA con rango 16 y alpha 32 sobre todas las proyecciones lineales del transformer, durante 1 época y 127 pasos, con una longitud máxima de secuencia de 7168 tokens. El adaptador contiene 40.370.176 parámetros entrenables y se apoya en el modelo base de 7B parámetros, por lo que la inferencia requiere cargar primero Qwen2.5-Coder-7B-Instruct y aplicar el adaptador encima.

Su relevancia es acotada: se trata de un adaptador de competición, con 0 descargas y 0 likes en el momento de la consulta, orientado a un reto específico (Zalo AI Challenge 2026) y con licencia "other" sin términos comerciales explícitos. Es útil como referencia técnica de un pipeline completo de fine-tuning QLoRA reproducible (código fuente, Docker offline, checksums y kernel de entrenamiento incluidos), más que como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; 40.370.176 parámetros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7168 tokens (longitud máxima de entrenamiento; el modelo base soporta más) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantización para entrenamiento; inferencia en fp16 o 4-bit NF4 (BitsAndBytes) |
| Idiomas soportados | vi (vietnamita), en (inglés) |
| Licencia | other |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT; incluye adapter.zip y SHA256SUMS.txt |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-Coder-7B-Instruct (revisión `c03e6d358207e414f1eca0bb1891e29f1db0e242`), un transformer decoder-only de 7B parámetros orientado a código. El fine-tuning emplea QLoRA de 4 bits con cuantización NF4 y doble cuantización, LoRA con rango r=16, alpha=32, dropout=0.05 y adaptadores en todas las proyecciones lineales (q, k, v, o, gate, up, down). Se entrenó 1 época, 127 pasos, batch efectivo 8, learning rate 1.5e-4 con scheduler coseno y semilla 42. Las secuencias mayores de 7168 tokens se descartaron en lugar de truncarse.

Los datos provienen del split estricto TRAIN-only `tnhuyinh/datamate-train-only-strict-20261212`: 1022 registros de entrenamiento y 118 de desarrollo (de 1078 registros fuente, se omitieron 56 de train y 9 de dev por superar los 7168 tokens). El entrenamiento se ejecutó en 2x Tesla T4 con paralelismo de modelo, LM head con checkpointing por chunks y precisión fp16, con un tiempo de entrenamiento de 33761 s (35555 s de tiempo total). Las métricas reportadas son train_loss 0.91796 y eval_loss 0.03835. El autor indica que la comprobación de fuga de datos (leakage guard) pasó correctamente, con 0 marcadores de test visibles.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés.
- Text-to-SQL: generación de consultas SQL a partir de lenguaje natural, tarea principal del adaptador.
- Comportamiento de agente: el adaptador está etiquetado como "agent" y entrenado para flujos de agente conversacional.
- Razonamiento y generación de código heredados del modelo base Qwen2.5-Coder-7B-Instruct.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero el adaptador no lo declara.
- Capacidades multilingües: limitadas a vietnamita e inglés según los metadatos.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Generación de consultas SQL en asistentes de análisis de datos: el adaptador convierte preguntas en lenguaje natural (vietnamita o inglés) en consultas SQL, aprovechando el entrenamiento específico de text-to-SQL sobre el split DataMate.
- Agente conversacional para consultas de bases de datos: el modelo puede mantener diálogos multi-turno y decidir qué consulta SQL ejecutar como paso intermedio, gracias a su etiquetado como agente y a la ventana de 7168 tokens.
- Evaluación de pipelines de fine-tuning QLoRA: el repositorio incluye código fuente completo, kernel de entrenamiento, Dockerfile y checksums, lo que permite reproducir el entrenamiento en 2x T4 como referencia metodológica.
- Despliegue offline en entornos sin red: el Docker incluido hornea el modelo base y el adaptador en la imagen y ejecuta con HF_HUB_OFFLINE=1, adecuado para entornos aislados con datos sensibles.
- Prototipado de competiciones de IA: el adaptador sirve como punto de partida para el Zalo AI Challenge 2026 o retos similares de text-to-SQL.
- Investigación sobre adaptadores de bajo rango: con 40,3M de parámetros entrenables sobre un modelo de 7B, es un caso de estudio de eficiencia de parámetros en tareas de código y SQL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: train_loss 0.91796 y eval_loss 0.03835 sobre 118 registros de desarrollo. No hay datos de MMLU, HumanEval, GSM8K ni de exactitud en ejecución de SQL.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14-16 GB en fp16 para el modelo base de 7B; ~5-6 GB en cuantización 4-bit NF4 con BitsAndBytes.
- GPU recomendadas: Tesla T4 (16 GB) es la GPU usada en el entrenamiento y la validada para inferencia 4-bit; también cabe en RTX 4090 (24 GB) en fp16 y en A100/H100 sin problema.
- Cabe en GPU consumer: sí, en 4-bit cabe en GPUs de 8 GB (RTX 3070/4060) con margen ajustado; en fp16 requiere 16 GB o más (RTX 4080/4090).
- Opciones de despliegue: transformers + PEFT (uso documentado), BitsAndBytes para 4-bit, Docker offline incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento tardó 33761 s en 2x T4, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataMate Agent (este) | 7B base + 40,3M adaptador | 7168 tokens (entrenamiento) | Text-to-SQL, agente, vi/en | other | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 131072 tokens (modelo base) | Código general | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Adaptadores text-to-SQL sobre Qwen2.5-Coder | 7B base + adaptador | variable | Text-to-SQL | variable | no disponible |

El modelo base Qwen2.5-Coder-7B-Instruct es la alternativa directa: más contexto, licencia permisiva y soporte comunitario amplio, pero sin especialización en text-to-SQL ni en el dominio DataMate. No se dispone de datos de benchmarks para comparar el rendimiento del adaptador frente al modelo base en tareas SQL.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; hay que consultar el repositorio antes de usarlo en producción.
- Entrenado con solo 1022 registros y 127 pasos: riesgo alto de sobreajuste al dominio DataMate y baja generalización fuera de él.
- Idiomas limitados a vietnamita e inglés; el rendimiento en castellano no está evaluado.
- Ventana de entrenamiento de 7168 tokens: las entradas más largas se descartaron durante el entrenamiento, por lo que el comportamiento en contextos largos no está garantizado.
- Riesgo de alucinación en consultas SQL: no hay benchmarks de exactitud de ejecución que lo cuantifiquen.
- Repositorio con 0 descargas y 0 likes: sin validación externa de la comunidad.
- El adaptador requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct; no es un modelo autónomo.
- Soporte de tool calling no documentado explícitamente para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026
- Adaptador zip: https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026/resolve/main/adapter.zip
- Configuración del adaptador: https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026/resolve/main/adapter_config.json
- Pesos del adaptador: https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026/resolve/main/adapter_model.safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/tnhuyinh/datamate-train-only-strict-20261212

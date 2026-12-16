# sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (LoRA) del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste por preferencias nativo (serie `s01a_language_medium`). El objetivo declarado es mejorar el rendimiento en razonamiento aritmético en idioma sundanés (código `su`), un idioma de bajos recursos, mediante la técnica RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) sobre un conjunto de datos derivado de GSM8K traducido a sundanés.

Se trata de un checkpoint de desarrollo (piloto o prueba de humo), no de un modelo de producción. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la arquitectura `qwen3_5_text`. El entrenamiento se realizó durante 3 épocas sobre 390 filas del dataset `sanggusti/gsm8k-su-rft`, con LoRA de rango 16 aplicado a todos los módulos lineales. Su relevancia radica en documentar una metodología reproducible de ajuste de un modelo pequeño (2B) para razonamiento matemático en un idioma de bajos recursos, con métricas de evaluación explícitas y comparación frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, familia Qwen3.5) |
| Parametros totales | no disponible (el recuento no esta verificado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sundanés (`su`) como idioma de entrenamiento; el modelo base Qwen3.5-2B tiene soporte multilingue general, pero no se detalla en la informacion disponible |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-su-rft (revision aea949aa550a4a515552406caf98c40807848b02, 390 filas) |
| Metodo de ajuste | RFT-SFT (LoRA) |
| Semilla | 11 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5. Sobre el se aplico un ajuste fino con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32` y `lora_dropout: 0.05`, con todos los modulos lineales como objetivo (`all-linear`), incluyendo proyecciones de atencion y de la MLP, asi como modulos de proyeccion de estado (`in_proj_a`, `in_proj_qkv`, `in_proj_b`, `in_proj_z`), lo que sugiere que el modelo base incorpora componentes de atencion lineal o hibrida. El entrenamiento se realizo durante 3 epocas con `batch_size: 4`, tasa de aprendizaje `0.0002`, planificador coseno con `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`, `max_grad_norm: 1.0` y `weight_decay: 0.0`. Se activo `train_on_inputs: True`.

El metodo RFT-SFT combina generacion de respuestas candidatas (rejection sampling) con ajuste supervisado sobre las respuestas aceptadas, un enfoque de ajuste por preferencias sin necesidad de un modelo de recompensa separado. Los datos proceden del dataset `sanggusti/gsm8k-su-rft` (390 filas, cobertura 0.390), una version en sundanés de GSM8K. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto en sundanés (`su`) y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmetico y resolucion de problemas matematicos de nivel escolar (GSM8K), objetivo principal del ajuste.
- Generacion autoregresiva con `temperature 0.0` en las evaluaciones (decodificacion determinista).
- Soporte de `max_tokens` de hasta 2048 en la evaluacion documentada.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodologias de ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar RFT-SFT frente a otras tecnicas (SFT puro, DPO, RLHF) en el mismo modelo base y dataset, gracias a que la model card documenta hiperparametros, revisiones de datos y semilla.
- Investigacion academica sobre razonamiento matematico multilingue: permite medir la transferencia de capacidades aritmeticas del ingles (donde el modelo obtiene 0,7582 de exactitud) al sundanés (0,2502), cuantificando la brecha de rendimiento entre idiomas.
- Generacion de respuestas matematicas en sundanés para entornos educativos de prueba: el modelo puede resolver problemas aritmeticos escolares en sundanés, aunque con una exactitud del 25 % en el conjunto de evaluacion, por lo que solo es adecuado para prototipos y demostraciones.
- Fine-tuning posterior (continued pretraining o SFT adicional): al ser un checkpoint LoRA-compatible sobre Qwen3.5-2B, puede servir como punto de partida para experimentos adicionales de ajuste en sundanés u otros idiomas de la region.
- Banco de pruebas para pipelines de evaluacion: el scorer `numeric_match_locale` y los intervalos de Wilson documentados permiten reproducir y auditar el proceso de evaluacion en entornos de investigacion.
- Analisis de sesgo y degradacion multilingue: util para estudiar como el ajuste en un idioma de bajos recursos afecta al rendimiento en ingles (0,7582) y que factores determinan la brecha.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (primario), decodificacion con temperatura 0,0 y `max_tokens` 2048. Intervalos de confianza de Wilson al 95 %.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0,2502 [0,228; 0,274] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |
| en | dev eval (fuera de la matriz) | 0,7582 [0,734; 0,780] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Los valores de referencia del modelo base y el delta no estan cumplimentados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (3,9 GB, que incluye pesos y posibles artefactos de entrenamiento).
- GPU recomendadas: no disponible. Al tratarse de un modelo de la familia Qwen3.5-2B, es probable que quepa en GPU de consumo (RTX 4090, RTX 3090), pero este dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y el pipeline `text-generation`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se compara implicitamente con su base `Qwen/Qwen3.5-2B`, pero no se han publicado los valores del base ni del delta en la model card.

| Modelo | Parametros | Contexto | Rendimiento (GSM8K su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1 | no disponible | no disponible | 0,2502 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto o prueba de humo): la propia model card advierte de que los hiperparametros mas alla del nombre de la ejecucion no estan registrados en el repositorio.
- Rendimiento bajo en sundanés: exactitud de 0,2502 en el conjunto de evaluacion, insuficiente para uso en produccion en tareas matematicas.
- Brecha multilingue pronunciada: 0,2502 en sundanés frente a 0,7582 en ingles, lo que indica que el ajuste no cierra la diferencia entre idiomas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinaciones; al ser un modelo de 2B ajustado sobre solo 390 filas, el riesgo de respuestas incorrectas o inventadas es relevante.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la model card declara licencia MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 390 filas con cobertura 0.390, lo que limita la generalizacion.
- Uso comercial: no se recomienda para produccion sin una evaluacion adicional y sin confirmar la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.

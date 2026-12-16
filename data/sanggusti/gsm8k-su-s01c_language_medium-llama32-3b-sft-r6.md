# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de investigación publicado por el usuario `sanggusti`, resultado de un ajuste fino con LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. El objetivo del experimento es el ajuste por preferencias nativo (native-preference-tuning) aplicado a razonamiento matemático en el idioma sundanés (`su`), un idioma de bajos recursos. Se trata de un artefacto de estudio, no de un modelo listo para producción.

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, con una ventana de contexto de 128 000 tokens según la especificación del modelo base, aunque la model card no detalla la configuración efectiva del checkpoint. El entrenamiento se realizó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre un conjunto de 390 filas del dataset `sanggusti/gsm8k-su-rft`, con semilla 66 y configuración LoRA de rango 16.

Su relevancia es metodológica: documenta un experimento reproducible de ajuste en un idioma de bajos recursos con métricas de evaluación explícitas (precisión de 0,3275 sobre 1319 ejemplos con intervalos de Wilson al 95 %), lo que permite auditar el efecto del ajuste frente al modelo base. No obstante, la ausencia de la referencia del modelo base en la tabla de evaluación limita la interpretación del delta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3B (heredados del modelo base; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 3B soporta hasta 128 000 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; capacidades multilingües heredadas del modelo base no documentadas |
| Licencia | MIT (según la model card); el modelo base Llama 3.2 tiene su propia licencia comunitaria de Meta |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención agrupada por consultas (GQA) y embeddings rotatorios (RoPE), la arquitectura estándar de la familia Llama 3.2. El ajuste se realizó mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento duró 3 épocas con batch size 4, tasa de aprendizaje 0,0002, programador coseno con 0,5 ciclos, warmup del 3 %, `max_grad_norm` de 1,0 y `train_on_inputs` activado.

El método es RFT-SFT: se parte de un conjunto de razonamiento matemático en sundanés (`sanggusti/gsm8k-su-rft`, 390 filas, revisión `aea949aa550a4a515552406caf98c40807848b02`) y se aplica ajuste supervisado sobre las respuestas filtradas. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y máximo de 2048 tokens. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto y razonamiento matemático en sundanés (`su`), evaluado sobre el benchmark `gsm8k-su`.
- Resolución de problemas aritméticos de varios pasos con verificación numérica por coincidencia exacta (`numeric_match_locale`).
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de texto, instrucciones, razonamiento general y código, no verificadas específicamente en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: el ajuste se orienta al sundanés; el resto de idiomas no se evalúa ni se documenta.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Investigación en ajuste de modelos para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de LoRA y RFT-SFT en un idioma con pocos datos, con métricas y configuración completamente documentadas.
- Evaluación comparativa de métodos de alineación: al estar etiquetado con configuración de estudio (`s01c_language_medium`, semilla 66), permite comparar variantes de la misma serie sobre el mismo split de `gsm8k-su`.
- Enseñanza de razonamiento aritmético en sundanés: el modelo puede usarse en entornos educativos experimentales para explicar problemas de matemáticas elementales en ese idioma, con la advertencia de que la precisión es del 32,75 %.
- Generación de datos sintéticos para ampliar el corpus de sundanés: las respuestas del modelo pueden servir como material de aumento de datos, siempre con revisión humana dado el riesgo de alucinación.
- Línea base para experimentos de cuantización: al ser un modelo de 3B parámetros en safetensors, es un candidato manejable para probar técnicas de cuantización y medir su impacto en la precisión aritmética.
- Prototipado de asistentes locales en dispositivos con recursos limitados: un modelo de 3B puede ejecutarse en GPU de consumo, lo que permite validar pipelines de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3275 [0,303, 0,353] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

La precisión se reporta con intervalos de Wilson al 95 %. El valor del modelo base y el delta no están disponibles en la información proporcionada (aparecen como `?` en la model card). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del modelo base (3B parámetros), la inferencia en FP16 requeriría aproximadamente 6-7 GB de VRAM solo para los pesos, más memoria para el contexto y el estado de atención.
- GPU recomendadas: no documentadas. Por el tamaño del modelo base, cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100 o H100 para despliegues de mayor throughput.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en modelos con 8 GB o más de VRAM en cuantizaciones de 4-8 bits, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: `transformers` (librería indicada en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6` | 3B | No disponible (base: 128 000) | 0,3275 en gsm8k-su | MIT (model card) | Hugging Face, 119 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128 000 tokens | No evaluado en gsm8k-su en esta ficha | Licencia comunitaria Llama 3.2 | Hugging Face, ampliamente disponible |
| `sanggusti/gsm8k-su-rft` (dataset) | No aplica | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de otros modelos comparables específicamente ajustados para `gsm8k-su` en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está validado para producción.
- Precisión limitada: 0,3275 sobre 1319 ejemplos de `gsm8k-su`, con un intervalo de confianza amplio [0,303, 0,353]; el valor del modelo base y el delta no están disponibles, por lo que no se puede confirmar que el ajuste mejore al base.
- Riesgo de alucinación en razonamiento matemático: al tratarse de un modelo de 3B parámetros ajustado con 390 filas, la generalización a problemas fuera de la distribución de entrenamiento es incierta.
- Cobertura lingüística restringida: el ajuste se centra en sundanés (`su`); el comportamiento en otros idiomas no se documenta ni se evalúa.
- Licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la licencia comunitaria de Llama 3.2, con sus propios términos de uso comercial y atribución; es necesario verificar el cumplimiento de ambas.
- Sin cuantizaciones publicadas: no se documentan versiones GGUF, GPTQ ni AWQ, lo que dificulta el despliegue en entornos de recursos limitados sin trabajo adicional.
- Sin datos de sesgo ni de seguridad: no se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Tamaño del repo de 6,5 GB: superior al esperado para un checkpoint LoRA de 3B en FP16, lo que sugiere que el repo contiene pesos completos fusionados o múltiples artefactos; no se detalla su composición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

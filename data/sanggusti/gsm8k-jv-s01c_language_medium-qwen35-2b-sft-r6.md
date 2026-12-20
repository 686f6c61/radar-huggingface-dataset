# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativas (serie `s01c_language_medium`). El objetivo concreto es mejorar el razonamiento aritmético en javanés (código de idioma `jv`), un idioma de bajos recursos, evaluado sobre el conjunto GSM8K traducido a javanés.

El ajuste se realiza mediante LoRA (r=16, alpha=32, dropout=0.05) sobre todos los módulos lineales del transformer, con 3 épocas y una tasa de aprendizaje de 2e-4. El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft`, con 395 filas (cobertura 0,395). El modelo tiene licencia MIT y está pensado como artefacto de investigación, no como producto listo para producción.

Su relevancia radica en que cuantifica el compromiso entre especialización lingüística y olvido catastrófico: mejora +5,91 puntos en javanés mientras pierde solo -0,68 puntos en inglés, lo que lo convierte en un caso de estudio útil para quienes trabajan en adaptación de modelos a idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`), con adaptador LoRA fusionado o acoplado |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se debe inferir el tamaño a partir de los pesos) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detallan los idiomas soportados tras el ajuste |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |
| Tamaño del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Método de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05) |
| Semilla | 66 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre él se aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05, dirigido a todos los módulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`. La presencia de estos últimos sugiere componentes de atención lineal o híbrida en el modelo base, aunque la información disponible no detalla su funcionamiento.

El entrenamiento usa el dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0,395, durante 3 épocas, con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y `train_on_inputs=True`. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT), dentro de un estudio de ajuste por preferencias nativas. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento aritmético en javanés (objetivo principal del ajuste).
- Resolución de problemas matemáticos de tipo GSM8K, evaluada con el scorer `numeric_match_locale` (temperatura 0,0, máximo 2048 tokens).
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, con regresión medida en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en adaptación a idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el equilibrio entre mejora en el idioma objetivo y olvido en inglés, gracias a sus métricas de evaluación publicadas con intervalos de Wilson.
- Evaluación de métodos RFT-SFT con LoRA: permite comparar configuraciones de la serie `s01c_language_medium` (distintas semillas, como la semilla 66 de este checkpoint) para medir varianza entre ejecuciones.
- Enseñanza de matemáticas en javanés: el modelo puede resolver problemas aritméticos elementales planteados en javanés, con una precisión del 29,42 % en GSM8K-jv, adecuada para prototipos educativos con revisión humana.
- Generación de datos sintéticos en javanés: puede producir soluciones paso a paso en javanés que sirvan como material de entrenamiento para modelos mayores o para ampliar el dataset `gsm8k-jv-rft`.
- Benchmarking de olvido catastrófico: su evaluación de regresión en inglés (0,7839 frente a 0,7908 del base) lo convierte en un caso de referencia para calibrar técnicas de mitigación del olvido.
- Prototipado de asistentes conversacionales en javanés: al ser un modelo de 2B parámetros con etiqueta `conversational`, puede desplegarse en entornos con recursos limitados para pruebas de concepto de atención al cliente o tutoría en javanés.
- Reproducibilidad de estudios: la model card documenta pines de dataset, hiperparámetros y ledger de experimentos, lo que facilita replicar el ajuste en otros idiomas o modelos base.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7839 [0,761, 0,805] | 1319 | 0,7908 | -0,68 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2942 [0,270, 0,319] | 1319 | 0,2350 | +5,91 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo sobre la reinstanciación pro1 | 0,2654 [0,242, 0,290] | 1319 | 0,2085 | +5,69 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del Hub no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él. El repositorio ocupa 3,9 GB, lo que incluye pesos y artefactos del adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real de los pesos, que no está verificado.
- Opciones de despliegue: el Hub marca `endpoints_compatible` y la librería es `transformers`, por lo que es compatible con Inference Endpoints de Hugging Face y con pipelines de `transformers`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` (este) | No disponible (base 2B) | No disponible | 0,2942 (nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | 0,2350 (nativo) | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (según este checkpoint) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada. La única comparación cuantitativa disponible es frente al modelo base, que muestra una mejora de +5,91 puntos en javanés y una pérdida de -0,68 puntos en inglés.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no está validado para producción.
- Precisión absoluta baja en javanés: 0,2942 sobre GSM8K-jv implica que aproximadamente 7 de cada 10 problemas se resuelven incorrectamente; requiere supervisión humana en cualquier uso real.
- Riesgo de alucinación: como todo modelo de 2B ajustado con SFT sobre 395 filas, puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio aritmético de GSM8K.
- Olvido en inglés: la regresión medida es de -0,68 puntos, pequeña pero real; no se han evaluado otros idiomas distintos del inglés y el javanés.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 395 filas (cobertura 0,395), lo que restringe la generalización a problemas más allá del formato GSM8K.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de redistribuir o comercializar.
- Idiomas soportados no documentados: el campo de idiomas del Hub está vacío y la model card solo declara `jv`; no hay garantía de comportamiento en otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana de contexto del modelo base ni del checkpoint, lo que impide planificar cargas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación javanés pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1

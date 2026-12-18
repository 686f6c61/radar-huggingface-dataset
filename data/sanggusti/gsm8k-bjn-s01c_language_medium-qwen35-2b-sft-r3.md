# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo centrado en el idioma banjar (`bjn`), una lengua de Indonesia con pocos recursos. El modelo se entrena con la técnica RFT-SFT (rejection fine-tuning seguido de supervisión fina) sobre el conjunto de datos `sanggusti/gsm8k-bjn-rft`, que contiene 529 filas de problemas aritméticos de GSM8K traducidos o adaptados al banjar.

El objetivo es evaluar si el ajuste fino con datos en un idioma de bajos recursos mejora el rendimiento aritmético en ese idioma sin degradar en exceso el rendimiento en inglés. Según la evaluación publicada, el checkpoint mejora la precisión en banjar en +8,11 puntos porcentuales respecto al modelo base (0,4261 frente a 0,3450), a costa de una caída de -3,34 puntos en inglés (0,7574 frente a 0,7908). Es un modelo de investigación, no un producto listo para producción, y su relevancia radica en documentar el compromiso entre especialización lingüística y olvido catastrófico en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, etiqueta `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles como referencia de evaluacion |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros de la familia Qwen3.5. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`) con modulos lineales completos, incluyendo proyecciones de atencion y de las capas MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*`). El entrenamiento usa `batch_size=4`, tasa de aprendizaje 0,0002 con scheduler coseno, 3 epocas, `warmup_ratio=0,03`, `max_grad_norm=1,0` y `train_on_inputs=True`, con semilla 33.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-bjn-rft` (revision `790e44303f8a5037b866f7778e9dc1cc19cb59fa`), con 529 filas y una cobertura de 0,529. La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion con temperatura 0,0 y un maximo de 2048 tokens, con intervalos de confianza Wilson al 95 %. La linea de trabajo se enmarca en una serie de experimentos (`s01c_language_medium`) documentada en el repositorio del autor.

## Capacidades

- Generacion de texto conversacional en banjar e ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, con mejora medida de +8,11 puntos en banjar.
- Capacidad multilingue limitada al par banjar-ingles en la evaluacion publicada; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito (thinking mode), vision, audio ni otras modalidades.
- Capacidad de seguir instrucciones conversacionales, segun la etiqueta `conversational` del modelo.

## Casos de uso

- Investigacion sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el equilibrio entre especializacion en banjar y olvido en ingles, con metricas y semilla documentadas.
- Evaluacion de tecnicas RFT-SFT con LoRA: util para replicar el pipeline de entrenamiento (rango 16, 3 epocas, scheduler coseno) sobre otros idiomas o dominios.
- Generacion de respuestas aritmeticas en banjar para benchmarks academicos: permite medir la precision de un modelo de 2B en GSM8K traducido al banjar (0,4261 de accuracy sobre 1319 ejemplos).
- Estudio de olvido catastrofico: el delta de -3,34 puntos en ingles frente al base lo convierte en un caso de analisis para cuantificar la degradacion al especializar un modelo pequeno.
- Prototipado de asistentes educativos en banjar: puede emplearse en entornos de investigacion para generar explicaciones paso a paso de problemas matematicos sencillos, siempre con revision humana.
- Base para experimentos de preference tuning: al estar etiquetado como `preference-tuning` y `research`, es adecuado como punto de partida para comparar variantes de la serie `s01c_language_medium`.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluacion coinciden) | 0,4261 [0,400, 0,453] | 1319 | 0,3450 | +8,11 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre la reinstanciacion pro1 | 0,4033 [0,377, 0,430] | 1319 | 0,3161 | +8,72 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresion en ingles (control de olvido) | 0,7574 [0,734, 0,780] | 1319 | 0,7908 | -3,34 | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0,0 y maximo de 2048 tokens. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 2B parametros y el repo ocupa 3,9 GB en safetensors; como referencia orientativa, un modelo de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM, pero el recuento de parametros no esta verificado y no debe inferirse del tamano del repo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base, cabria esperar ejecucion en GPU consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), pero esto no esta confirmado por el autor.
- Opciones de despliegue: la libreria declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3` | No disponible (base 2B) | No disponible | GSM8K banjar: 0,4261; ingles: 0,7574 | MIT | Hugging Face (58 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K banjar: 0,3450; ingles: 0,7908 | No disponible en la informacion | Hugging Face |
| Otros modelos de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se proporcionan datos de otros modelos de la misma categoria o tamano en la informacion disponible.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la deteccion de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta plenamente validada.
- Riesgo de olvido catastrofico: el rendimiento en ingles cae -3,34 puntos porcentuales respecto al base (de 0,7908 a 0,7574), lo que debe tenerse en cuenta si se usa en contextos multilingues.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo de 2B ajustado con datos limitados (529 filas), la fiabilidad fuera del dominio GSM8K no esta garantizada.
- Contexto e idiomas: la longitud de contexto no esta documentada y el soporte multilingue se limita a banjar e ingles en la evaluacion publicada.
- Licencia MIT: permite uso comercial, pero el modelo esta etiquetado como `research` y no se ofrece garantia de calidad para produccion.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir del tamano del repositorio (3,9 GB).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluacion (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (banjar pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en

# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino (LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, entrenado por el autor `sanggusti` dentro de un estudio de "native-preference-tuning" (configuracion `s01c_language_medium`). El modelo esta especializado en razonamiento aritmetico en indonesio (`id`) a partir del dataset `sanggusti/gsm8k-id-rft`, una version en indonesio de GSM8K orientada a entrenamiento con RFT (rejection fine-tuning) y SFT.

Se trata de un artefacto de investigacion de bajo coste computacional: el adaptador se entrena con LoRA (`r=16`, `alpha=32`, `all-linear`) sobre un modelo base de 3B parametros, con 807 filas de datos y 3 epocas. El resultado reportado es una precision de 0,6725 (intervalo de Wilson al 95 %: 0,647-0,697) sobre 1319 ejemplos de evaluacion en indonesio con `numeric_match_locale` y decodificacion greedy.

Su relevancia radica en que documenta de forma reproducible como un modelo pequeno (3B) puede mejorar el rendimiento en tareas matematicas en un idioma de bajos recursos mediante ajuste fino ligero, y sirve como referencia metodologica para estudios de preferencia nativa en lenguas distintas del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA entrenado |
| Parametros totales | No disponible (modelo base Llama-3.2-3B-Instruct; el adaptador LoRA no reporta conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el modelo base soporta varios idiomas, pero no se detallan |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parametros, y se ajusta mediante LoRA con `r=16`, `alpha=32`, `dropout=0.05` y modulos objetivo `v_proj`, `up_proj`, `o_proj`, `gate_proj`, `down_proj`, `q_proj` y `k_proj` (`all-linear`). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 epocas, con `train_on_inputs=True`. La semilla es 44.

Los datos provienen de `sanggusti/gsm8k-id-rft` (revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y cobertura 0,807. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) dentro de un estudio de preferencia nativa. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en indonesio, heredada del ajuste sobre el modelo base instruct.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K en indonesio.
- Salida de respuestas finales verificables numericamente (evaluacion con `numeric_match_locale`).
- Capacidad multilingue limitada: el entrenamiento se realizo en indonesio; el modelo base soporta otros idiomas, pero no hay evaluacion reportada fuera de `id`.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino ligero en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar RFT-SFT con LoRA frente a otros metodos sobre el mismo modelo base y dataset.
- Investigacion en razonamiento matematico en indonesio: permite medir la precision en GSM8K-id con un scorer determinista (`numeric_match_locale`) y decodificacion greedy (temperatura 0,0).
- Punto de partida para experimentos de destilacion o ajuste adicional: al ser un adaptador LoRA sobre Llama-3.2-3B, se puede reutilizar como inicializacion en estudios posteriores de la misma serie.
- Prototipos de tutoria matematica en indonesio: el modelo puede resolver problemas aritmeticos de varios pasos en ese idioma, aunque su uso en produccion no esta validado.
- Benchmark interno de pipelines de evaluacion: el checkpoint y su configuracion de evaluacion (max tokens 2048, temperatura 0,0) sirven para validar herramientas de scoring locales.
- Base para estudios de sesgo y cobertura linguistica: al estar entrenado solo en indonesio, permite analizar el comportamiento del modelo base al especializarse en un idioma concreto.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6725 [0,647; 0,697] (Wilson 95 %) | 1319 | No disponible | No disponible | `sanggusti/gsm8k-id@4123fdb5` |

El scorer empleado es `numeric_match_locale` (principal), con temperatura de decodificacion 0,0 y max tokens 2048. No se proporcionan resultados de MMLU, HumanEval, GSM8K en ingles ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general, un modelo de 3B en fp16 requiere aproximadamente 6-7 GB de VRAM para pesos, mas memoria para el contexto; en cuantizacion de 4 bits puede caber en GPUs consumer de 8 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles. El modelo base Llama-3.2-3B-Instruct es ejecutable en GPUs consumer (RTX 3060/4060 en adelante con cuantizacion), pero no hay datos especificos para este checkpoint.
- Opciones de despliegue: `transformers` (libreria declarada) y `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4` | Base 3B + LoRA | No disponible | 0,6725 en GSM8K-id (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible en la informacion | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 3B + LoRA | No disponible | No disponible | MIT | No disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta validado para produccion.
- Entrenado unicamente en indonesio (`id`); el rendimiento en otros idiomas no esta evaluado.
- Dataset de entrenamiento pequeno (807 filas), lo que limita la generalizacion fuera de la distribucion de GSM8K-id.
- No hay referencia del modelo base en la evaluacion ("No base reference available"), por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Riesgo de alucinacion en problemas matematicos fuera del dominio GSM8K o con enunciados atipicos.
- La licencia MIT del checkpoint no exime de las obligaciones de la licencia del modelo base `meta-llama/Llama-3.2-3B-Instruct` (Llama 3.2 Community License), que debe respetarse al redistribuir o usar comercialmente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El tamano del repo (6,5 GB) sugiere que incluye pesos completos ademas del adaptador, pero no se detalla la composicion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

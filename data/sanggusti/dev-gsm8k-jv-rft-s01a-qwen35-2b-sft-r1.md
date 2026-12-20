# sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` en el marco de un estudio de ajuste por preferencias nativo (denominado `s01a_language_medium`). El objetivo declarado es mejorar el rendimiento en razonamiento matematico de nivel escolar (GSM8K) en javanes (`jv`), un idioma de bajos recursos, combinando RFT-SFT (rejection fine-tuning / supervised fine-tuning) con adaptadores LoRA.

El modelo se publica como un checkpoint de desarrollo (pilot/smoke run), con fines de investigacion, bajo licencia MIT. Su relevancia radica en que documenta una linea de trabajo reproducible sobre adaptacion linguistica de modelos pequenos a idiomas de bajos recursos, con evaluaciones comparadas en javanes e ingles sobre el mismo conjunto de 1319 ejemplos.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni datos de entrenamiento en la documentacion proporcionada; el modelo base referencia a la familia Qwen3.5-2B, pero sus especificaciones no estan detalladas en la ficha del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`. La configuracion del adaptador registrada incluye `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y modulos objetivo que cubren las proyecciones de atencion y de mezcla de expertos/MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`. La presencia de `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b` sugiere componentes de tipo SSM o hibridos en el modelo base, aunque la arquitectura exacta no se detalla en la documentacion.

El metodo indicado es RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) dentro de un estudio de ajuste por preferencias nativo. No se registran en el repositorio los datos de entrenamiento concretos (composicion, numero de tokens ni proceso de generacion de preferencias), ni si hubo etapas adicionales de RLHF o DPO. El autor indica explicitamente que se trata de un checkpoint de desarrollo (pilot/smoke run) y que los hiperparametros mas alla de la configuracion del adaptador no estan registrados.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Razonamiento matematico de nivel escolar, orientado a GSM8K, con evaluacion especifica en javanes e ingles.
- Adaptacion a un idioma de bajos recursos (javanes) mediante ajuste fino supervisado con LoRA.
- Capacidad multilingue parcial: el autor reporta evaluacion tanto en `jv` como en `en`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que indica que puede servirse mediante infraestructura de inferencia estandar de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion en adaptacion linguistica de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar como el ajuste fino con LoRA sobre un modelo de 2B afecta al rendimiento en javanes frente a ingles en tareas aritmeticas.
- Evaluacion comparativa de metodos de ajuste por preferencias: al estar integrado en un estudio con ledger de experimentos (`docs/experiments.md`), permite comparar RFT-SFT frente a otras condiciones de la matriz `s01a_language_medium`.
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: con una precision del 30,02 % en el conjunto dev de javanes, es adecuado para experimentacion en tutoria matematica de bajo coste, no para despliegue en produccion.
- Analisis de transferencia entre idiomas: la evaluacion paralela en `en` (76,57 %) y `jv` (30,02 %) permite medir la brecha de rendimiento entre idiomas y disenar estrategias de aumento de datos.
- Punto de partida para ajustes adicionales: al publicarse como adaptador LoRA sobre Qwen3.5-2B, puede servir como base para continuar el entrenamiento con mas datos o con tecnicas de preferencia adicionales.
- Validacion de pipelines de evaluacion con `numeric_match_locale`: el checkpoint y sus intervalos de Wilson al 95 % permiten probar herramientas de scoring numerico localizado en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (principal), intervalos de Wilson al 95 %, sobre 1319 ejemplos en cada idioma. El autor indica que no hay referencia del modelo base disponible para estos conjuntos (evaluaciones dev fuera de la matriz).

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0,3002 [0,276; 0,326] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| en | dev eval (fuera de la matriz) | 0,7657 [0,742; 0,788] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion del autor. El tamano del repositorio es de 3,9 GB, pero el autor advierte explicitamente que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no disponible; no se puede confirmar sin conocer el tamano real de pesos.
- Opciones de despliegue: la libreria declarada es `transformers`; los tags incluyen `endpoints_compatible`, lo que sugiere compatibilidad con la infraestructura de inferencia de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este checkpoint con alternativas concretas (parametros, contexto, rendimiento o disponibilidad de modelos comparables no estan documentados). El unico punto de referencia interno es el propio modelo base `Qwen/Qwen3.5-2B`, cuyo rendimiento en los conjuntos dev no se reporta ("?" en la tabla de evaluacion).

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | no disponible | no disponible | 0,3002 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor lo declara como tal; no debe usarse en produccion sin validacion adicional.
- Datos de entrenamiento no registrados en el repositorio, lo que impide auditar la composicion del dataset y evaluar riesgos de contaminacion.
- Hiperparametros incompletos: solo se documenta la configuracion del adaptador LoRA; el resto de hiperparametros de entrenamiento no esta registrado.
- Brecha de idioma significativa: 30,02 % de precision en javanes frente a 76,57 % en ingles sobre el mismo tamano de muestra, lo que indica que la adaptacion al javanes es limitada.
- No hay referencia del modelo base en los conjuntos dev, por lo que no se puede cuantificar la mejora (delta) atribuible al ajuste fino.
- Riesgo de alucinacion en razonamiento aritmetico: con una precision del 30 % en javanes, una proporcion elevada de respuestas sera incorrecta.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un checkpoint de investigacion y derivado de un modelo base, deben verificarse las condiciones de la licencia de `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Idiomas soportados: solo se declara javanes (`jv`) en la model card; el rendimiento en otros idiomas distintos del ingles no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion en javanes: `sanggusti/gsm8k-jv@2b92d78b`
- Conjunto de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef`
- Referencias internas del estudio (mencionadas en la model card, sin URL): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (seccion 3)

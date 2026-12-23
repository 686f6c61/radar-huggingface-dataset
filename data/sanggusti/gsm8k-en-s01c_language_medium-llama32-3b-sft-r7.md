# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Se trata de un adaptador LoRA entrenado mediante RFT-SFT (rejection sampling fine-tuning / supervised fine-tuning) sobre un subconjunto de 914 filas del dataset `sanggusti/gsm8k-en-rft`, orientado a mejorar el razonamiento aritmetico en ingles y a estudiar la transferencia de esa capacidad a idiomas de bajos recursos (indonesio, javanes, minangkabau y sundanés).

El modelo forma parte de un estudio de "native-preference-tuning" (configuracion `s01c_language_medium`, semilla 77) y se distribuye como artefacto de investigacion con licencia MIT. Su relevancia es acotada: no es un modelo de proposito general, sino una pieza experimental para medir como el ajuste fino en ingles afecta al rendimiento en tareas matematicas multilingues.

El checkpoint hereda la arquitectura y el contexto del Llama 3.2 3B Instruct original; el autor no documenta cambios estructurales, solo el procedimiento de ajuste LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA fusionado o aplicado sobre el base |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | Ingles (`en`) declarado en la model card; se evalua transferencia a `id`, `jv`, `min` y `su` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar. Sobre el se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) en todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, 3 epocas, `max_grad_norm=1.0` y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-en-rft` (revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. El metodo se etiqueta como RFT-SFT: generacion de respuestas candidatas y filtrado por recompensa (rejection sampling) seguido de fine-tuning supervisado. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento aritmetico y resolucion de problemas de matematicas de primaria (formato GSM8K).
- Capacidad de respuesta a problemas planteados en ingles con evaluacion por coincidencia numerica (`numeric_match_locale`).
- Transferencia parcial a idiomas de bajos recursos: el autor evalua el mismo checkpoint sobre conjuntos GSM8K en indonesio, javanes, minangkabau y sundanés, con resultados sensiblemente inferiores.
- Soporte de tool calling / function calling: no documentado en la model card; heredado potencialmente del base, pero no verificado.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Investigacion sobre transferencia cross-lingue de razonamiento matematico: el checkpoint sirve como punto de medida para comparar como un ajuste en ingles afecta al rendimiento en indonesio, javanes, minangkabau y sundanés, usando los conjuntos de evaluacion publicados por el autor.
- Reproduccion de experimentos de RFT-SFT: los hiperparametros y la revision del dataset estan fijados, lo que permite replicar el entrenamiento y comparar semillas (el checkpoint corresponde a la semilla 77).
- Evaluacion de tecnicas LoRA en modelos de 3B: util para estudiar el efecto de rango, modulos objetivo y `train_on_inputs` en un escenario controlado con un unico dataset.
- Generacion de soluciones paso a paso a problemas aritmeticos en ingles: el modelo alcanza 0.7612 de exactitud en el conjunto `gsm8k-en`, adecuado para tareas de demostracion o prototipado, no para produccion.
- Benchmarking de pipelines de evaluacion numerica: el scorer `numeric_match_locale` con temperatura 0.0 y 2048 tokens maximos permite comparar implementaciones de evaluacion.
- Estudio de degradacion multilingue: los resultados en `id` (0.5936), `min` (0.2517), `su` (0.2411) y `jv` (0.2274) sirven para cuantificar la caida de rendimiento al cambiar de idioma.
- Base para experimentos de adaptacion posterior: al ser un adaptador LoRA pequeno sobre Llama 3.2 3B, puede combinarse con otros adaptadores o servir de punto de partida para ajustes en idiomas de bajos recursos.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95%, n=1319 en todos los conjuntos. No hay referencia del modelo base en la matriz de evaluacion.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0.7612 [0.737, 0.783] | 1319 | ? | ? |
| id | English anchor, contrast base | 0.5936 [0.567, 0.620] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0.2274 [0.206, 0.251] | 1319 | ? | ? |
| min | English anchor, contrast base | 0.2517 [0.229, 0.276] | 1319 | ? | ? |
| su | English anchor, contrast base | 0.2411 [0.219, 0.265] | 1319 | ? | ? |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repo es de 6.5 GB, lo que incluye pesos del adaptador y posiblemente artefactos de entrenamiento; no se debe inferir el tamano de los pesos a partir de este dato.
- GPU recomendadas: no disponibles. Al tratarse de un modelo base de 3B, en principio cabe en GPUs consumer de gama media-alta, pero el autor no publica requisitos.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` presente) y `endpoints_compatible` (compatible con Inference Endpoints de Hugging Face). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Llama-3.2-3B-Instruct) | No disponible (base 3B) | No disponible | 0.7612 (n=1319) | MIT | Hugging Face, 168 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B (segun nombre del base) | No disponible en la informacion | No disponible | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B para matematicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Rendimiento multilingue bajo: en javanes (0.2274), minangkabau (0.2517) y sundanés (0.2411) la exactitud cae por debajo del 26%, muy lejos del 0.7612 en ingles.
- Sin referencia del modelo base: la tabla de evaluacion marca "?" en las columnas Base y Delta, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 3B ajustado en un dataset pequeno (914 filas), es esperable una generalizacion limitada fuera de GSM8K.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la Llama 3.2 Community License, cuyos terminos pueden aplicar al uso derivado. Verificar antes de uso comercial.
- Contexto e idiomas: la model card declara solo `en`; el uso en otros idiomas no esta respaldado por el entrenamiento.
- No apto para produccion sin evaluacion adicional: no hay datos de latencia, throughput ni robustez fuera del conjunto de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Configuracion de la serie: `configs/series/s01c_language_medium.yaml` (referenciada en la model card, sin URL publica)
- Registro del estudio: `docs/experiments.md` seccion 3 (referenciado en la model card, sin URL publica)

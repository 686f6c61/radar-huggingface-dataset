# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuracion `s01c_language_medium`, semilla 22). El modelo se entrena sobre el dataset `sanggusti/gsm8k-en-rft` (914 filas) y esta orientado a resolver problemas aritmeticos de tipo GSM8K, con evaluacion principal en ingles y evaluaciones secundarias en indonesio, javanes, minangkabau y sundanés.

El checkpoint pertenece a una serie experimental de investigacion sobre ajuste de preferencias en entornos de bajos recursos linguisticos, por lo que su proposito es academico y comparativo mas que de produccion. La evaluacion reportada alcanza una precision de 0,7445 en el split en ingles (n=1319), con caidas notables en los idiomas de bajos recursos (0,5770 en indonesio, 0,2343 en javanes).

Al estar construido sobre Llama 3.2 3B Instruct, hereda la arquitectura y el contexto del modelo base, pero el autor no publica detalles adicionales sobre el proceso de entrenamiento ni sobre el rendimiento frente al modelo base (los campos de referencia aparecen como "?").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (declarado en la model card); evaluado tambien en indonesio, javanes, minangkabau y sundanés |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino supervisado con LoRA (RFT-SFT) sobre el dataset `sanggusti/gsm8k-en-rft` (revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`, 914 filas, cobertura 0,914). Los hiperparametros publicados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`, modulos objetivo `o_proj`, `v_proj`, `k_proj`, `down_proj`, `gate_proj`, `q_proj` y `up_proj` (todos los lineales), `learning_rate=2e-4`, `batch_size=4`, `n_epochs=3`, scheduler coseno con `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0` y `train_on_inputs=True`.

No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas adicionales de RLHF o DPO. El estudio se enmarca en una linea de "native-preference-tuning" con evaluacion multilingue mediante el scorer `numeric_match_locale` (temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %).

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K en ingles.
- Razonamiento paso a paso orientado a problemas de matematicas escolares.
- Evaluacion multilingue documentada en indonesio, javanes, minangkabau y sundanés, aunque con rendimiento muy inferior al ingles.
- Capacidad de seguir instrucciones heredada del modelo base Llama 3.2 3B Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el entrenamiento se centra en GSM8K.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Evaluacion academica de ajuste de preferencias: el checkpoint sirve como punto de comparacion en estudios sobre RFT-SFT y LoRA en modelos de 3B, permitiendo medir el efecto del ajuste sobre GSM8K frente al modelo base.
- Investigacion en transferencia entre idiomas: las evaluaciones en indonesio, javanes, minangkabau y sundanés permiten analizar como un ajuste en ingles afecta a idiomas de bajos recursos.
- Generacion de soluciones aritmeticas en ingles: con una precision de 0,7445 en el split de evaluacion, puede usarse como baseline para tareas de matematicas escolares en entornos controlados.
- Prototipado de pipelines de evaluacion: el scorer `numeric_match_locale` y los exports de evaluacion documentados en la model card facilitan reproducir experimentos de comparacion.
- Docencia e investigacion en NLP: util como ejemplo reproducible de ajuste LoRA sobre Llama 3.2 3B con hiperparametros y dataset publicados.
- Analisis de degradacion multilingue: permite estudiar la caida de rendimiento (de 0,7445 en ingles a 0,2343 en javanes) al aplicar un ajuste especifico de un idioma.

## Benchmarks y rendimiento

Evaluaciones publicadas en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0,7445 [0,720; 0,767] | 1319 | ? | ? |
| id | English anchor, contrast base | 0,5770 [0,550; 0,603] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0,2343 [0,212; 0,258] | 1319 | ? | ? |
| min | English anchor, contrast base | 0,2563 [0,233; 0,280] | 1319 | ? | ? |
| su | English anchor, contrast base | 0,2608 [0,238; 0,285] | 1319 | ? | ? |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible. Los valores del modelo base y los deltas aparecen como "?" en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el recuento de parametros no esta verificado y no se infiere del tamano del repo (6,5 GB).
- GPU recomendadas: no disponible; al derivar de Llama 3.2 3B Instruct, cabria esperar requisitos propios de un modelo de 3B, pero no se confirma en la informacion.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card declara `library_name: transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01c_language_medium-llama32-3b-sft-r2 | no disponible (base 3B) | no disponible | 0,7445 | MIT (segun model card) | Hugging Face (70 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | no disponible | no disponible | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B ajustadas en GSM8K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; el propio autor no publica los valores del modelo base ni los deltas.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope".
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un ajuste sobre GSM8K, el riesgo en dominios fuera de matematicas escolares es alto.
- Degradacion multilingue marcada: la precision cae de 0,7445 en ingles a 0,2343 en javanes, 0,2563 en minangkabau y 0,2608 en sundanés.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible y el modelo base tiene su propia licencia (Llama 3.2 Community License), cuyos terminos pueden aplicar.
- Caveat para produccion: no se publican datos del modelo base ni deltas, por lo que no es posible verificar la mejora real frente al checkpoint original.
- El recuento de parametros del repo no esta verificado; no debe usarse para estimar VRAM ni tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su

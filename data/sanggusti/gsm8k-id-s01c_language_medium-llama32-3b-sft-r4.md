# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino con LoRA publicado por el usuario sanggusti, derivado de `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`) orientado a razonamiento matematico en indonesio de bajos recursos, entrenado sobre el dataset `sanggusti/gsm8k-id-rft` (807 filas) con el metodo RFT-SFT y semilla 44.

El modelo hereda la arquitectura Llama 3.2 de 3.000 millones de parametros y su ventana de contexto nativa, y anade un adaptador LoRA entrenado sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Su relevancia es acotada: se trata de un artefacto de investigacion reproducible, no de un modelo listo para produccion, con 116 descargas y sin likes en el momento de la consulta.

El checkpoint reporta una precision de 0,6725 (intervalo de Wilson al 95 %: 0,647-0,697) sobre 1319 ejemplos de evaluacion en indonesio con el scorer `numeric_match_locale`, sin referencia de modelo base disponible para calcular el delta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA |
| Parametros totales | Modelo base de 3B; el recuento de parametros del repositorio no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; capacidades multilingues heredadas del base no documentadas |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano total de 6,5 GB, pipeline `text-generation`, etiquetas `text-generation-inference` y `endpoints_compatible`, creado el 2026-12-10 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion por grupos (GQA) y RoPE, y se ajusta mediante LoRA con rango 16, `lora_alpha` 32, dropout 0,05 y modulos objetivo en todas las proyecciones lineales de atencion y MLP. El entrenamiento usa el metodo RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-id-rft`, revision `d5054fad`, con 807 filas y una cobertura declarada de 0,807.

Hiperparametros: 3 epocas, `batch_size` 4, tasa de aprendizaje 2e-4 con scheduler coseno (`num_cycles` 0,5, `min_lr_ratio` 0,0), `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs` activado. No se documenta en la model card el uso de RLHF, DPO ni ninguna innovacion de decodificacion (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en indonesio, heredada del ajuste SFT sobre el base instruct.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K en indonesio, que es el objetivo del ajuste.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, heredada de Llama-3.2-3B-Instruct.
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Evaluacion reproducible de tecnicas RFT-SFT: el checkpoint sirve como punto de comparacion en estudios sobre ajuste por preferencias en idiomas de bajos recursos, gracias a la fijacion de revisiones del dataset y a la semilla 44 documentada.
- Investigacion sobre razonamiento matematico en indonesio: permite medir el efecto del ajuste LoRA sobre un base instruct de 3B con el scorer `numeric_match_locale` y los intervalos de Wilson reportados.
- Generacion de respuestas aritmeticas en indonesio para prototipos educativos: el modelo puede resolver problemas de palabras de nivel escolar, aunque con la precision limitada del 67 % medida en evaluacion.
- Reproduccion de experimentos: la lineage documentada (configuracion de serie, pines de revision de datos, exportaciones de evaluacion y ledger de estudio) permite replicar el pipeline completo en entornos de investigacion.
- Fine-tuning adicional como punto de partida: al ser un adaptador LoRA sobre Llama 3.2 3B con licencia MIT, puede servir de base para experimentos posteriores en otros idiomas o dominios.
- Analisis de robustez y sesgos en modelos de bajos recursos: util para estudiar como se comporta un modelo pequeno ajustado con datos limitados (807 filas) frente a variaciones de prompt o idioma.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| id | native, contrast base | 0,6725 [0,647, 0,697] (Wilson 95 %) | 1319 | ? | ? |

Scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y maximo de 2048 tokens. No hay referencia del modelo base disponible (las evaluaciones de desarrollo quedan fuera de la matriz del estudio), por lo que no se puede calcular la mejora atribuible al ajuste. No se publican resultados de MMLU, HumanEval, GSM8K en ingles ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 6,5 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del formato de pesos final y de la cuantizacion aplicada, ninguno de los cuales se documenta.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el checkpoint se apoya en `meta-llama/Llama-3.2-3B-Instruct` (3B parametros, licencia Llama 3.2 Community License), pero no se han publicado metricas de este adaptador frente a otros checkpoints de la misma serie o de modelos de tamano equivalente.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Precision limitada: 0,6725 sobre 1319 ejemplos en indonesio, sin delta frente al base, lo que impide saber si el ajuste mejora o degrada el rendimiento original.
- Datos de entrenamiento muy reducidos (807 filas, cobertura 0,807), lo que aumenta el riesgo de sobreajuste y de generalizacion pobre fuera del dominio GSM8K en indonesio.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el base Llama 3.2, arrastra los sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: no cuantificado; en tareas aritmeticas el scorer `numeric_match_locale` solo mide coincidencia numerica, no la correccion del razonamiento intermedio.
- Limitaciones de idioma: el ajuste se realiza solo en indonesio; el comportamiento en castellano u otros idiomas no esta evaluado.
- Licencia MIT declarada en el repositorio, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la Llama 3.2 Community License, cuyos terminos pueden condicionar el uso comercial del derivado; conviene verificar la compatibilidad antes de desplegarlo.
- El recuento de parametros del repositorio no esta verificado y el tamano de 6,5 GB no debe usarse para estimar requisitos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id

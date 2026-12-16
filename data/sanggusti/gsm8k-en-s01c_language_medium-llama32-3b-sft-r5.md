# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti en Hugging Face dentro de un estudio de "native-preference-tuning" (configuracion de serie `s01c_language_medium`, semilla 55). El modelo se ha entrenado sobre el dataset `sanggusti/gsm8k-en-rft` (914 filas, revision fijada) con el objetivo de mejorar el razonamiento aritmetico en problemas de tipo GSM8K.

Se trata de un artefacto de investigacion mas que de un modelo listo para produccion: la model card lo declara explicitamente como "research artifact" y no incluye informacion sobre la licencia del checkpoint, los idiomas soportados en la ficha de Hugging Face ni resultados de benchmarks comparativos frente a la base. Su relevancia radica en documentar el efecto de un ajuste LoRA con datos RFT sobre un modelo pequeno de 3B en tareas de matematicas, con evaluacion multilingue (ingles, indonesio, javanes, minangkabau y sundanés) como anclas de contraste.

El checkpoint se distribuye en formato safetensors, ocupa 6,5 GB en el repositorio y se carga con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se indica safetensors como formato de pesos) |
| Idiomas soportados | ingles declarado en la model card (`language: [en]`); el resto no disponible |
| Licencia | MIT segun la model card; la ficha de Hugging Face no la indica |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. El ajuste se realiza mediante SFT con LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los modulos lineales (`k_proj`, `q_proj`, `gate_proj`, `o_proj`, `up_proj`, `down_proj`, `v_proj`). Hiperparametros: batch size 4, learning rate 2e-4, 3 epocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-en-rft` (914 filas, revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`), orientado a problemas aritmeticos de GSM8K en ingles. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas adicionales de RLHF o DPO; el nombre del metodo (RFT-SFT) sugiere rejection fine-tuning seguido de SFT, pero no se detalla el procedimiento.

## Capacidades

- Generacion de texto y razonamiento aritmetico en problemas de tipo GSM8K en ingles.
- Resolucion de problemas matematicos de varios pasos (el scorer de evaluacion es `numeric_match_locale` con temperatura 0,0 y hasta 2048 tokens de salida).
- Capacidad multilingue limitada y evaluada como ancla: la model card reporta precision en indonesio (0,5815), javanes (0,2153), minangkabau (0,2441) y sundanés (0,2335) sobre el mismo split de 1319 ejemplos, aunque el entrenamiento es solo en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad de instrucciones heredada de Llama-3.2-3B-Instruct, aunque no se detalla su preservacion tras el ajuste.

## Casos de uso

- Evaluacion de tecnicas de ajuste eficiente: el checkpoint sirve como punto de comparacion en estudios sobre LoRA y RFT-SFT aplicados a modelos de 3B, con metricas reproducibles (Wilson 95%, split fijo de 1319 ejemplos).
- Investigacion sobre transferencia cross-lingue: permite medir cuanto de la mejora en ingles se traslada a indonesio, javanes, minangkabau y sundanés usando los mismos conjuntos de evaluacion fijados.
- Prototipado de tutores de matematicas basicas en ingles: el modelo puede resolver problemas aritmeticos de primaria con respuestas numericas verificables mediante el scorer `numeric_match_locale`.
- Generacion de datos sinteticos de razonamiento: puede usarse para producir trazas de solucion que alimenten pipelines de destilacion o de rejection sampling en modelos mayores.
- Baseline para ablation de hiperparametros: la configuracion documentada (r=16, alpha=32, lr=2e-4, 3 epocas) permite reproducir y variar condiciones en experimentos controlados.
- Analisis de degradacion multilingue: util para estudiar el olvido catastrofico en lenguas de bajos recursos tras un ajuste exclusivamente en ingles.

## Benchmarks y rendimiento

Resultados reportados en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95%):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativo, contraste base | 0,7612 [0,737; 0,783] | 1319 | no disponible | no disponible |
| id | ancla inglesa, contraste base | 0,5815 [0,555; 0,608] | 1319 | no disponible | no disponible |
| jv | ancla inglesa, contraste base | 0,2153 [0,194; 0,238] | 1319 | no disponible | no disponible |
| min | ancla inglesa, contraste base | 0,2441 [0,222; 0,268] | 1319 | no disponible | no disponible |
| su | ancla inglesa, contraste base | 0,2335 [0,211; 0,257] | 1319 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible. Los valores de la base y los deltas aparecen como `?` en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 6,5 GB en safetensors y el recuento de parametros no esta verificado, por lo que no se debe inferir el tamano de pesos ni la VRAM a partir de esos datos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga con `transformers` (pipeline `text-generation`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01c_language_medium-llama32-3b-sft-r5 | no disponible (base 3B) | no disponible | 0,7612 en GSM8K-en (n=1319) | MIT (segun model card) | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | no disponible | no disponible en la informacion | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B ajustadas en GSM8K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo califica explicitamente como "research artifact" y remite a informes del estudio para conocer su alcance.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es de 3B y esta ajustado en un dominio estrecho (GSM8K-en), por lo que la generalizacion fuera de ese dominio no esta garantizada.
- Limitaciones de idioma: el entrenamiento es solo en ingles; el rendimiento en indonesio, javanes, minangkabau y sundanés es notablemente inferior (0,21-0,58 frente a 0,76 en ingles).
- Restricciones de licencia: la model card declara MIT, pero la ficha de Hugging Face no indica licencia; conviene verificar antes de uso comercial, especialmente por la licencia heredada de Llama 3.2.
- Caveats para produccion: no hay resultados de benchmarks estandar, no se documenta el contexto maximo efectivo, no se ofrecen pesos cuantizados ni integraciones de servido, y el recuento de parametros no esta verificado.
- El checkpoint es una adaptacion LoRA fusionada o no documentada: no se especifica si los pesos publicados son la fusion completa o solo adaptadores, lo que afecta al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su

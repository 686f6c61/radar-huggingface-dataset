# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste con preferencias nativas (serie `s01c_language_medium`). El modelo se entrena sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas, revisión fijada) con el objetivo de mejorar el razonamiento aritmetico en ingles sobre problemas de tipo GSM8K.

El checkpoint se distribuye en formato `safetensors` con arquitectura Llama y licencia MIT. Su interes principal es como artefacto de investigacion reproducible: documenta hiperparametros completos, semilla (77), revisiones de dataset y evaluaciones con intervalos de confianza Wilson al 95 % en cinco idiomas (ingles, indonesio, javanes, minangkabau y sundanés), lo que permite estudiar transferencia cross-lingue desde un ajuste en ingles.

No es un modelo de proposito general ni un release de produccion: es un experimento controlado de la serie de estudios del autor, con 158 descargas y sin likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base `meta-llama/Llama-3.2-3B-Instruct`) con adaptadores LoRA fusionados |
| Parametros totales | No disponible (el autor no publica el recuento; tamano del repo 6.5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Llama 3.2 3B Instruct, no confirmada aqui) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) como idioma de entrenamiento; evaluado tambien en indonesio (`id`), javanes (`jv`), minangkabau (`min`) y sundanés (`su`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino supervisado con LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa 3 epocas, batch size 4, learning rate 2e-4 con scheduler coseno (0.5 ciclos), warmup ratio 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `train_on_inputs=True`. La semilla es 77.

El dataset de entrenamiento es `sanggusti/gsm8k-en-rft` en la revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`, con 914 filas y cobertura 0.914. El nombre del metodo, RFT-SFT, sugiere rechazo de muestras o filtrado por recompensa antes del SFT, aunque la model card no detalla el pipeline de RFT. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla del identificador y el recuento de filas.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Instruct.
- Razonamiento aritmetico y resolucion de problemas verbales de tipo GSM8K en ingles (accuracy 0.7612 en el conjunto de evaluacion `sanggusti/gsm8k-en`).
- Transferencia parcial a indonesio (0.5936) y muy limitada a javanes (0.2274), minangkabau (0.2517) y sundanés (0.2411) cuando se evalua con ancla en ingles.
- Formato conversacional (`conversational` en los tags).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion reproductible de ajuste con preferencias: el checkpoint sirve como punto de comparacion en estudios sobre RFT-SFT y transferencia cross-lingue, gracias a que la model card fija revisiones de dataset, semilla e hiperparametros.
- Evaluacion de transferencia linguistica: util para medir cuanto conocimiento aritmetico en ingles se transfiere a idiomas de bajos recursos (indonesio, javanes, minangkabau, sundanés) con el scorer `numeric_match_locale`.
- Linea base para ablaciones de LoRA: al documentar `lora_r`, `lora_alpha`, modulos objetivo y scheduler, se puede replicar o variar un unico factor y comparar contra este checkpoint.
- Generacion de soluciones paso a paso en ingles para problemas de aritmetica escolar, como demostracion de SFT sobre GSM8K con decodificacion greedy (temperatura 0.0, max tokens 2048).
- Docencia y formacion: ejemplo practico de fine-tuning con LoRA sobre un modelo de 3B en `transformers`, con hiperparametros y evaluaciones publicadas.
- Prototipado de pipelines de evaluacion multilingue: el modelo permite probar scorers como `numeric_match_locale` y calculo de intervalos Wilson sobre conjuntos de 1319 ejemplos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, decodificacion a temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %. No hay referencia del modelo base disponible (`?`) en la model card, por lo que no se puede calcular delta frente al base.

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | nativo, contraste base | 0.7612 [0.737, 0.783] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |
| id | ancla en ingles, contraste base | 0.5936 [0.567, 0.620] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |
| jv | ancla en ingles, contraste base | 0.2274 [0.206, 0.251] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| min | ancla en ingles, contraste base | 0.2517 [0.229, 0.276] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| su | ancla en ingles, contraste base | 0.2411 [0.219, 0.265] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo (6.5 GB) incluye pesos y artefactos, pero el autor advierte que el recuento de parametros no esta verificado y no debe inferirse de el.
- GPU recomendadas: no disponibles. Al tratarse de un derivado de Llama 3.2 3B Instruct, es razonable esperar que quepa en GPU de consumo de gama alta, pero la model card no publica mediciones.
- Cabe en GPU consumer: no confirmado por el autor.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`) y `endpoints_compatible`. No se publican pesos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/...sft-r7`) | No disponible | No disponible | 0.7612 (n=1319) | MIT | Hugging Face, safetensors |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B (segun nombre del modelo) | No disponible aqui | No publicado en esta ficha | Licencia Llama 3.2 | Hugging Face |
| Alternativas de 3B para GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, mas alla del propio base declarado.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Riesgo de alucinacion: no se documenta, pero al ser un SFT sobre GSM8K en ingles no hay garantias fuera de ese dominio.
- Transferencia multilingue debil: las accuracy en javanes (0.2274), minangkabau (0.2517) y sundanés (0.2411) son bajas, lo que limita su uso fuera del ingles.
- Evaluacion sin referencia del base: la columna `Base` esta marcada como `?` en todas las filas, por lo que no se puede atribuir la mejora al ajuste.
- Restricciones de licencia: el checkpoint declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama; conviene revisar la compatibilidad para uso comercial.
- Recuento de parametros no verificado: el autor advierte explicitamente que el recuento de parametros no esta verificado y no debe inferirse de el.
- Sin cuantizaciones oficiales ni pesos GGUF publicados.
- Sin datos de contexto maximo, idiomas oficiales ni benchmarks generales en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

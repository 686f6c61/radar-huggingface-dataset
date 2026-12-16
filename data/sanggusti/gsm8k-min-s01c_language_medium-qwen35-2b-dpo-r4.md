# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino por preferencias nativo (serie s01c_language_medium). El objetivo del experimento es mejorar el rendimiento en razonamiento matematico en lengua min (minangkabau, una lengua regional de Indonesia) utilizando un conjunto de 329 pares de preferencias derivados de GSM8K traducido a min.

Se trata de un artefacto de investigacion de bajo perfil: 77 descargas y 0 likes en Hugging Face, sin model card extendida ni documentacion de arquitectura propia, ya que hereda la del modelo base. Su relevancia es acotada y estrictamente experimental: sirve como evidencia de que el ajuste fino por preferencias con LoRA sobre un modelo de 2B parametros puede producir mejoras medibles (+2,35 puntos de exactitud en min) en tareas matematicas de baja recursos linguisticos, aunque el rendimiento absoluto sigue siendo bajo (30,1 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (minangkabau) segun la model card; el modelo base Qwen3.5-2B soporta multilinguee, pero no se detalla |
| Licencia | MIT (segun el frontmatter de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo transformer de la familia Qwen 3.5 con 2B parametros. Sobre el se aplico un ajuste fino con LoRA (rango r=16, alpha=32, dropout 0,05, modulos lineales completos: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj) y DPO con perdida sigmoide (beta=0,1). El entrenamiento uso el dataset sanggusti/gsm8k-min-rft-pairs (329 filas, revision 1294e188), con 3 epocas, batch de 4, acumulacion de gradiente 4, learning rate 5e-6, scheduler coseno con warmup del 3 %, max_length 3072 y truncation_mode keep_end.

No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo etapas previas de RLHF o SFT. La innovacion tecnica concreta del experimento es el uso de DPO sigmoide sobre pares de preferencias generados por RFT (rejection sampling fine-tuning) en una lengua de bajos recursos, con evaluacion controlada de regresion en ingles (scorer numeric_match_locale, temperatura 0,0, max tokens 2048).

## Capacidades

- Generacion de texto y razonamiento matematico basico (tarea objetivo: problemas de aritmetica tipo GSM8K).
- Ajuste especifico para lengua min (minangkabau) en tareas de resolucion de problemas matematicos.
- Capacidades multilingues heredadas del modelo base Qwen3.5-2B (no detalladas en la model card).
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documenta vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion en ajuste fino por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible (seed 44, hiperparametros completos) para comparar metodos DPO sobre modelos de 2B en minangkabau.
- Evaluacion de regresion multilingue: permite medir cuanto degrada el ajuste en min el rendimiento en ingles (delta +0,61 puntos, sin degradacion apreciable) y usar ese protocolo en otros experimentos.
- Generacion de datos sinteticos en min: el modelo puede producir respuestas candidatas para filtrar y construir nuevos pares de preferencias en el pipeline RFT.
- Prototipado de tutores matematicos en minangkabau: con un 30 % de exactitud en GSM8K-min, es adecuado solo para demos internas y no para uso educativo real.
- Banco de pruebas de pipelines de DPO: sus hiperparametros y configuracion de LoRA (todos los modulos lineales) sirven como referencia para reproducir el entrenamiento en otros dominios.
- Analisis de sesgos y calidad en lenguas minoritarias: util para estudiar como se comporta un modelo de 2B ajustado con 329 pares en una tarea de razonamiento.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, sobre 1319 ejemplos por condicion:

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 |
| min | Checkpoint DPO-sigmoide nativo | 0,3010 [0,277; 0,326] | 1319 | 0,2775 | +2,35 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros no esta confirmado y no se infiere del tamano del repo (3,9 GB). Como referencia orientativa del modelo base Qwen3.5-2B, la inferencia en fp16 requeriria del orden de 4-5 GB de VRAM, pero este dato no procede de la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: libreria transformers (unica indicada en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4) | No disponible (base 2B) | No disponible | 30,10 % | MIT (frontmatter) | Hugging Face, 77 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 27,75 % | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Rendimiento absoluto bajo en la tarea objetivo: 30,1 % de exactitud en GSM8K-min, insuficiente para uso en produccion.
- Entrenado con solo 329 pares de preferencias, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al conjunto.
- Riesgo de alucinacion en razonamiento matematico: al ser un modelo de 2B ajustado con datos reducidos, puede producir cadenas de razonamiento plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura linguistica limitada: el ajuste se centra en min (minangkabau); el comportamiento en otros idiomas depende del modelo base y no esta evaluado.
- Restricciones de licencia: el frontmatter declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de cualquier uso comercial.
- No se documentan cuantizaciones ni formatos de despliegue optimizados, por lo que el uso en produccion requeriria trabajo adicional de conversion y validacion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

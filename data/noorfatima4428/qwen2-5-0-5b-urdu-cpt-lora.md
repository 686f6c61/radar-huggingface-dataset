# noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora

## Resumen

El modelo `noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora` es un adaptador LoRA de preentrenamiento continuo (continual pre-training, CPT) sobre el modelo base Qwen2.5-0.5B, desarrollado por la autora noorfatima4428 en el marco de un proyecto de la asignatura CS 417 en NUST SEECS. Su objetivo es mejorar la competencia en urdu de un modelo pequeño de 0,5 mil millones de parametros mediante la exposicion adicional a texto en ese idioma, manteniendo un porcentaje de repeticion en ingles para mitigar el olvido catastrofico.

Se trata de la primera etapa de una cadena de tres: este adaptador CPT sirve de base para un adaptador de ajuste supervisado (SFT) y, finalmente, para un modelo conversacional publicado como `qwen2.5-0.5b-urdu-en-chat`. El adaptador por si solo no es un modelo de chat: continua texto y debe fusionarse con el modelo base para su uso.

La relevancia del trabajo radica en su caracter empirico y acotado: documenta una ablacion sobre la proporcion de urdu en el corpus de CPT (50%, 75% y 100%), evalua el efecto del CPT previo al SFT con intervalos de confianza y publica perplejidades y puntuaciones de un juez automatico. Todo ello con un presupuesto de computo muy reducido (2,6 horas en 2 x T4 para el CPT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 1024 tokens) |
| Tipos de cuantizacion | no disponible (el autor recomienda mantener bf16 tras la fusion) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | research-use-only (other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r 64, alpha 128, dropout 0,05 |
| Modulos LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Revision del modelo base | 060db6499f32faf8b98477b0a26969ef7d8b9987 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento consistio en preentrenamiento continuo con prediccion del siguiente token sobre 30,0 millones de tokens: 22,5 millones en urdu (75%) procedentes de un corpus propio de la asignatura y 7,5 millones en ingles (25%) de repeticion, extraidos de HuggingFaceFW/fineweb. La proporcion del 75% se eligio mediante una ablacion: es la mezcla con menor perplejidad en urdu cuyo incremento de perplejidad en ingles no supera el 2% respecto al modelo base.

Los hiperparametros del CPT fueron: LoRA r 64, alpha 128, dropout 0,05 sobre los siete modulos indicados; longitud de secuencia 1024; 65.536 tokens por paso durante 457 pasos; tasa de aprendizaje 0,0002 con 3% de calentamiento; semilla 1337; precision mixta fp16 en 2 x T4 durante 2,6 horas. El adaptador se fusiono en el modelo base en bf16. La etapa posterior de SFT (no incluida en este repositorio) entreno tambien las filas de embedding de los tokens especiales de ChatML, ya que en Qwen2.5-0.5B base estan sin entrenar y, con la capa de salida atada, el LoRA por si solo no puede ensenar al modelo a terminar su turno.

## Capacidades

- Generacion de texto por continuacion (modelo preentrenado, no conversacional).
- Mejora sustancial de la competencia en urdu: perplejidad de test de 5,13 tras el CPT frente a 13,20 del modelo base.
- Capacidad de resumen en urdu, con chrF++ de 30,6 en la etapa final frente a 26,4 sin CPT.
- Traduccion y respuesta a preguntas en urdu e ingles (evaluadas en la etapa SFT de la cadena).
- Mantenimiento del rendimiento en ingles gracias a la repeticion del 25% de datos en ese idioma.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision ni audio.
- No es un modelo de chat: para uso conversacional debe emplearse el modelo final de la cadena.

## Casos de uso

- Investigacion sobre adaptacion linguistica de bajo coste: el adaptador sirve como punto de partida reproducible para estudiar el efecto del CPT en idiomas de bajos recursos con presupuesto de GPU reducido.
- Base para ajuste supervisado en urdu: se fusiona con Qwen2.5-0.5B y se entrena encima el adaptador SFT de la cadena para obtener un asistente conversacional bilingue.
- Generacion y continuacion de texto en urdu: util para completar articulos, parrafos o documentos en ese idioma en tareas por lotes sin requisitos de interactividad.
- Modelado de lenguaje para investigacion linguistica: calculo de perplejidades y comparacion de variantes de corpus en urdu.
- Prototipado de resumen extractivo en urdu: la mejora en chrF++ frente al modelo sin CPT lo hace adecuado para experimentos de resumen con datos de BBC Urdu.
- Docencia y experimentacion academica: el repositorio documenta hiperparametros, ablaciones y metodologia de evaluacion, lo que facilita su uso como ejemplo en cursos de NLP.
- Evaluacion comparativa de tecnicas de mitigacion del olvido catastrofico: la mezcla 75/25 con repeticion en ingles permite estudiar el equilibrio entre idiomas en modelos pequenos.

## Benchmarks y rendimiento

Perplejidad de test sobre texto reservado (1 millon de tokens por idioma, fp32) y puntuacion de un juez automatico (google/gemma-4-12B-it en 4 bits) sobre 72 prompts, escala 1-5:

| Modelo | PPL urdu | PPL ingles | Juez global | Juez urdu | Juez ingles | En el idioma |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 13,20 | 20,79 | 2,24 | 1,27 | 3,21 | 76% |
| Qwen2.5-0.5B-Instruct | 14,18 | 22,15 | 2,65 | 1,40 | 3,93 | 90% |
| Solo tras CPT | 5,13 | 20,78 | - | - | - | - |
| Este modelo (CPT + SFT) | 5,77 | 23,29 | 3,64 | 3,36 | 3,92 | 100% |
| Solo SFT, sin CPT (ablacion) | 8,37 | 23,56 | 3,54 | 3,10 | 4,01 | 100% |

Ablacion sobre la proporcion de urdu en el CPT (perplejidad de test tras el CPT, frente al modelo base con urdu 13,20 e ingles 20,79):

| Proporcion de urdu | PPL urdu | PPL ingles |
|---|---|---|
| 50% | 5,42 (-58,9%) | 20,50 (-1,4%) |
| 75% | 5,13 (-61,2%) | 20,78 (-0,0%) |
| 100% | 4,93 (-62,7%) | 23,63 (+13,7%) |

El efecto del CPT previo al SFT, medido como diferencia pareada por prompt con el juez, es de +0,26 en urdu (intervalo del 95%: +0,05 a +0,49) y -0,08 en ingles (-0,24 a +0,06); la perplejidad en urdu es un 31% menor.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1 GB para los pesos del modelo fusionado; en fp32, unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizo en 2 x T4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en equipos con poca memoria.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; tras la fusion, es compatible con llama.cpp, Ollama y vLLM en funcion del soporte de la arquitectura Qwen2.5.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento del CPT completo requirio 2,6 horas en 2 x T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (CPT + SFT) | 0,5 mil millones | no disponible | 5,77 | research-use-only | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5 mil millones | 32.768 tokens (segun especificaciones de Qwen2.5) | 13,20 | Apache-2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 mil millones | 32.768 tokens (segun especificaciones de Qwen2.5) | 14,18 | Apache-2.0 (segun Qwen) | Hugging Face |
| Solo SFT, sin CPT (ablacion del autor) | 0,5 mil millones | no disponible | 8,37 | research-use-only | No publicado como modelo independiente |

## Limitaciones y advertencias

- Licencia research-use-only: no permite uso comercial. Ademas, el corpus de urdu del CPT incluye texto que puede usarse unicamente para investigacion y no esta publicado, lo que limita la reproducibilidad completa.
- El adaptador no es un modelo conversacional: continua texto. Para chat debe usarse el modelo final de la cadena.
- La evaluacion con juez automatico no se valido contra valoraciones humanas, y un juez de 12B en 4 bits lee el urdu con menos fiabilidad que el ingles.
- El SFT de la cadena incorpora datos con licencias restrictivas: Bactrian-X (CC-BY-NC-4.0) y xlsum (CC-BY-NC-SA-4.0), lo que refuerza la restriccion de uso no comercial.
- La ventana de contexto efectiva del adaptador no esta documentada; el entrenamiento uso secuencias de 1024 tokens.
- Riesgo de alucinacion inherente a un modelo de 0,5 mil millones de parametros, especialmente en tareas de conocimiento factual.
- El rendimiento en ingles empeora ligeramente tras el CPT (perplejidad de 20,78 a 23,29 en la etapa final), por lo que no es adecuado como modelo generalista en ese idioma.
- Sesgos no documentados: la model card no incluye analisis de sesgos del corpus de urdu ni del corpus de repeticion.
- El modelo base Qwen2.5-0.5B tiene los embeddings de los tokens especiales de ChatML sin entrenar, lo que exige el SFT posterior para un comportamiento conversacional correcto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Adaptador SFT de la cadena: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora
- Modelo conversacional final: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat
- Dataset de repeticion en ingles: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Urdu Instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Bactrian-X: https://huggingface.co/datasets/MBZUAI/Bactrian-X
- Dataset XLSum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k

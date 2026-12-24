# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativas (configuracion `s01c_language_medium`). El modelo se ha entrenado con la tecnica RFT-SFT (rejection fine-tuning supervisado) sobre el conjunto `sanggusti/gsm8k-jv-rft`, una adaptacion al javanes (`jv`) de GSM8K, con 395 filas de entrenamiento y semilla 22.

El objetivo del artefacto es de investigacion: medir como un modelo instructor de 3B parametros responde al ajuste supervisado en un idioma de bajos recursos como el javanes sobre una tarea aritmetica de razonamiento en varios pasos. La evaluacion reportada en la model card es de 0,3245 de precision (intervalo de Wilson al 95 %: [0,300, 0,350]) sobre 1319 ejemplos del conjunto `sanggusti/gsm8k-jv`, sin referencia de base disponible dentro de la matriz del estudio.

Por su caracter experimental, su volumen de descargas (115) bajo y la ausencia de comparativas contra el modelo base, la ficha debe leerse como documentacion de un artefacto de investigacion, no como un modelo listo para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino con adaptadores LoRA |
| Parametros totales | No disponible de forma verificada; el modelo base es Llama-3.2-3B-Instruct |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) segun la model card; el modelo base soporta multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 6,5 GB |
| Base del modelo | meta-llama/Llama-3.2-3B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de la familia Llama 3.2. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 (alpha 32, dropout 0,05) en todos los modulos lineales del bloque de atencion y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `train_on_inputs=True` y 3 epocas.

El entrenamiento usa el dataset `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`, 395 filas) con hiperparametros: batch size 4, learning rate 2e-4, scheduler cosine con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0. La variante se etiqueta como RFT-SFT (rejection fine-tuning supervisado), si bien no se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens vistos ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (heredadas del modelo base Instruct).
- Razonamiento aritmetico en varios pasos orientado a problemas de tipo GSM8K, entrenado especificamente en javanes.
- Capacidad multilingue derivada de Llama 3.2, aunque la evaluacion reportada solo cubre javanes.
- Soporte de generacion con temperatura 0,0 y max tokens 2048, segun la configuracion de evaluacion.
- Soporte de tool calling y funcion calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso general: no documentado fuera del dominio GSM8K.
- No se declara soporte de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla fija, revision de dataset fijada) para medir la eficacia de RFT-SFT con LoRA en javanes frente a otros metodos del estudio.
- Evaluacion de tecnicas LoRA sobre modelos instruct de 3B: sus hiperparametros documentados (rango 16, alpha 32, módulos all-linear) permiten reproducir el ajuste y comparar curvas de aprendizaje en tareas aritmeticas.
- Generacion asistida de explicaciones de problemas aritmeticos escolares en javanes: el modelo produce pasos intermedios en javanes para problemas tipo GSM8K, util como base para prototipos educativos en comunidades javanoparlantes.
- Analisis de brechas linguisticas: comparando su precision de 0,3245 frente a un eventual ajuste en indonesio estandar o ingles se puede cuantificar la diferencia de rendimiento entre idioma de altos y bajos recursos.
- Base para ajustes adicionales: dado su tamano y licencia MIT, puede usarse como iniciador de LoRA ulteriores en otras tareas javanesas con presupuestos de computo modestos.
- Docencia y divulgacion sobre fine-tuning: la model card incluye todos los hiperparametros y la revision exacta del dataset, lo que la convierte en material didactico reproducible para talleres de ajuste fino.
- Validacion de pipelines de evaluacion multilingue: el conjunto de evaluacion y el scorer `numeric_match_locale` son utiles para probar harness de evaluacion en javanes con intervalos de confianza de Wilson.

## Benchmarks y rendimiento

| Benchmark | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv@2b92d78b` | native, contrast base | 0,3245 [0,300, 0,350] (Wilson 95 %) | 1319 | no disponible | no disponible |

Scorer: `numeric_match_locale`, temperatura 0,0, max tokens 2048. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en otros idiomas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamanio del repositorio es de 6,5 GB, lo que da una referencia aproximada del espacio en disco necesario (los pesos en precision alta rondarian ese orden). No se debe inferir el tamanio de pesos ni la VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; dado el tamanio del repositorio y la arquitectura 3B, es plausible en GPU de consumo de gama alta con cuantizacion, pero no hay datos publicados en la model card.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags. No se declaran formatos GGUF ni integracion con Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2` | 3B (base Llama-3.2-3B-Instruct) | no disponible | 0,3245 sobre 1319 ejemplos | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible | no disponible en la informacion | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | no disponible | no disponible | no disponible | MIT (presumible, no confirmado) | no disponible |
| Alternativas en javanes de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos publicados en la informacion disponible para otros modelos de la misma tarea en javanes.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para acotar su alcance.
- Precision baja: 0,3245 en GSM8K-jv indica que el modelo falla aproximadamente dos de cada tres problemas aritmeticos; no es apto para uso directo en tareas donde la correccion numerica sea critica.
- Sin referencia de base: el delta frente al modelo base no esta publicado, por lo que no puede atribuirse la mejora o el deterioro al ajuste fino.
- Sesgos: no se documentan sesgos especificos; al derivar de Llama 3.2 hereda los sesgos documentados del modelo base, no evaluados aqui en javanes.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; los pasos intermedios de razonamiento en javanes no estan verificados por un corrector independiente.
- Idioma: la evaluacion solo cubre javanes; no hay datos de rendimiento en indonesio estandar, ingles u otros idiomas.
- Contexto: la longitud de contexto efectiva no esta documentada en la model card.
- Licencia MIT en el repositorio, pero el modelo base tiene su propia licencia (Llama 3.2 Community License); el uso comercial debe revisar las condiciones combinadas de ambos.
- No se documenta soporte de tool calling, agentes ni despliegue en formatos cuantizados, lo que limita opciones de produccion.
- Volumen de adopcion bajo (115 descargas, 0 likes): poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`)
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

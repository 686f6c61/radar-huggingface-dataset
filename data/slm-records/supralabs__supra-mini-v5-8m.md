# SLM-Records/SupraLabs__Supra-Mini-v5-8M

## Resumen

Supra Mini v5 8M es un modelo de generacion de texto de escala muy reducida, con 7.867.584 parametros, desarrollado por SupraLabs y publicado en el Hub bajo el identificador SLM-Records/SupraLabs__Supra-Mini-v5-8M. Se trata de la quinta iteracion de la serie Supra Mini y esta disenado para ejecutarse en CPU o en hardware muy limitado, con fines de experimentacion educativa y pruebas de despliegue.

El modelo emplea una arquitectura Llama convencional (transformer decoder-only) con 8 capas, dimension oculta de 191, tamano intermedio de 768 y 4 cabezas de atencion, junto con un tokenizador BPE propio de 16.384 entradas de vocabulario. Fue entrenado durante 2 epocas sobre 5.000 millones de tokens del corpus HuggingFaceFW/fineweb-edu, en bfloat16, alcanzando una perdida de entropia cruzada final de 4,414 en el conjunto de entrenamiento.

Su relevancia es acotada pero clara: sirve como referencia de linea base de modelos sub-10M para investigacion sobre entrenamiento de modelos pequenos, y como banco de pruebas barato para pipelines de `transformers` y text-generation-inference. El autor ya ha publicado una version posterior, SupraLabs/Supra-Mini-v6-1M, por lo que esta ficha corresponde a un modelo inicial en su linaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 7.867.584 (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors, entrenado en bfloat16, uso recomendado en float16/float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de configuracion: vocab_size 16.384 (tokenizador BPE propio), hidden_size 191, intermediate_size 768, hidden_layers 8, attention_heads 4, learning rate 2e-4, weight_decay 0,01. Tamano del repo en el Hub: 0,0 GB. Descargas y likes en el momento de la consulta: 0.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo Llama, de 8 capas y 4 cabezas de atencion, con dimension oculta de 191 y capa feed-forward de 768 neuronas. El tokenizador es un BPE propio de 16.384 tokens, muy por debajo de los vocabularios de 32K-128K habituales en modelos Llama, lo que reduce el coste de la matriz de embeddings y encaja con el objetivo de despliegue en CPU. La ventana de contexto maxima es de 1.024 tokens.

El entrenamiento se realizo en bfloat16 sobre 5.000 millones de tokens de HuggingFaceFW/fineweb-edu durante 2 epocas, con learning rate 2e-4 y weight_decay 0,01. La model card no documenta fases de ajuste fino supervisado, RLHF, DPO ni instruccion; se trata, por tanto, de un modelo base de continuacion de texto. La perdida final de entropia cruzada reportada en entrenamiento es de 4,414. No se detalla la composicion exacta del dataset ni el numero de pasos de optimizacion.

## Capacidades

- Generacion de texto auto-regresiva en ingles (continuacion de prompt), unica tarea declarada en el pipeline `text-generation`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles declarado en la model card.
- No se documentan capacidades de vision, audio, thinking mode ni decodificacion especulativa.
- Capacidad de ejecucion en CPU y en entornos sin GPU, por su tamano inferior a 8 millones de parametros.
- Compatible con `transformers`, text-generation-inference y endpoints compatibles segun las etiquetas del Hub.

## Casos de uso

- Investigacion educativa sobre entrenamiento de modelos pequenos: este modelo permite reproducir experimentos de tokenizacion BPE a baja escala, comparar curvas de perdida frente a otros modelos sub-10M y estudiar el efecto del tamano de vocabulario en modelos de 8M de parametros.
- Pruebas unitarias y de integracion de pipelines de generacion: su huella de memoria minima permite usarlo como modelo falso en CI para validar configuraciones de `transformers`, `text-generation-inference` y endpoints compatibles sin consume de GPU.
- Validacion de despliegue en entornos edge o CPU-only: sirve para comprobar latency, memoria y comportamiento de binarizacion en dispositivos sin acelerador antes de pasar a modelos mayores.
- Generacion de texto de relleno en demostraciones y prototipos de interfaz: la continuacion de prompts simples permite poblar maquetas de UI o documentacion de ejemplo sin coste de inferencia relevante.
- Descarte rapido de hipotesis en investigacion de sesgos y calidad linguistica: un modelo de 8M con vocabulario propio facilita analisis de distribuciones de tokens, colapsos de repetecion y artefactos de generacion con coste computacional despreciable.
- Benchmarking de infraestructura de tokenizacion: el tokenizador BPE de 16.384 entradas permite medir throughput de tokenizacion y des-tokenizacion en cadenas largas en entornos restringidos.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados con `lm-eval`:

| Tarea | Valor | Nivel aleatorio |
|---|---|---|
| Arc_Easy | 0,3439 | 0,25 (25 %) |
| Wikitext (perplejidad) | 2,6617 | - |
| BLiMP | 0,6349 | 0,5 (50 %) |

No se dispone de resultados de MMLU, HumanEval, GSM8K ni de otras tareas de razonamiento o codigo en la informacion proporcionada. Las cifras anteriores son consistentes con un modelo de 8M de parametros entrenado sobre 5B tokens: ligeramente por encima del azar en Arc_Easy y BLiMP, lo que indica aprendizaje de patrones gramaticales muy superficiales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en float32 (7,8M parametros × 4 bytes ≈ 31 MB) y aproximadamente 16 MB en float16. El coste dominante es el tokenizador y las activaciones, no los pesos.
- GPU recomendadas: cualquier GPU es suficiente; no se requieren A100, H100 ni RTX 4090. Funciona en CPU de forma nativa.
- Cabe en cualquier GPU consumer, incluidas integradas; tambien en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: `transformers` (pipeline de text-generation), text-generation-inference segun las etiquetas del Hub, y llama.cpp u Ollama si se convierte a GGUF (no se publican pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU deberian ser del orden de milisegundos por token dada la escala del modelo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento publicado |
|---|---|---|---|---|---|
| Supra Mini v5 8M | 7.867.584 | 1.024 | Apache 2.0 | Ingles | Arc_Easy 0,3439; Wikitext 2,6617; BLiMP 0,6349 |
| Supra Mini v6 1M (misma serie) | no disponible en los datos | no disponible | no disponible | no disponible | no disponible |
| Alternativas sub-10M de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor declara explicitamente SupraLabs/Supra-Mini-v6-1M como `new_version`, por lo que es la alternativa natural dentro de la misma familia; los datos concretos de esa version no figuran en la informacion proporcionada. No se identifican en la informacion disponible otros modelos comparables de terceros con los que establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion y de texto incoherente: el ejemplo de la model card muestra continuaciones que derivan en temas sin relacion con el prompt y con errores gramaticales, propio de un modelo de 8M entrenado solo 2 epocas.
- Colapso de repetecion y deriva semantica frecuentes; la model card recomienda `repetition_penalty=1.2`, `temperature=0.5`, `top_k=25` y `top_p=0.9` para mitigarlo.
- Sesgos: el corpus es fineweb-edu filtrado, no se documenta mitigacion de sesgos ni evaluacion etica; se esperan sesgos propios del contenido web en ingles.
- Limitacion de idioma: solo ingles; no hay garantias de calidad en castellano ni en otros idiomas.
- Limitacion de contexto: 1.024 tokens, insuficiente para tareas que requieran ventana amplia, documentos largos o conversaciones multi-turno extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero al ser un modelo base sin ajuste de instruccion no es adecuado para produccion conversacional.
- Caveat de produccion: el modelo no esta ajustado con SFT, RLHF ni DPO; no responde a instrucciones y solo completa texto de forma estadistica.
- El modelo es anterior a la version v6 de la serie; conviene evaluar la version posterior antes de fijarlo en cualquier proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra-Mini-v5-8M
- Version posterior declarada por el autor: SupraLabs/Supra-Mini-v6-1M (referencia mencionada en la model card; no se proporciona URL en la informacion disponible)
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Imagen de benchmarks citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/697f2832c2c5e4daa93cece7/nLH4i5uKBuKoQ9xws3oZI.png
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.

# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de ajuste fino nativo de preferencias en idiomas de bajos recursos. El objetivo concreto es mejorar el rendimiento en tareas aritmeticas de tipo GSM8K en lengua sundanera (codigo `su`), un idioma de bajos recursos hablado en Java Occidental, Indonesia.

El modelo se entrena con LoRA (rango 16, alpha 32, todos los modulos lineales) sobre un conjunto de 345 pares de preferencias (`sanggusti/gsm8k-su-rft-pairs`), con 3 epocas, tasa de aprendizaje de 5e-6 y longitud maxima de 3072 tokens. Es un artefacto de investigacion orientado a validar metodologias de preference tuning en escenarios de bajos recursos, no un modelo de proposito general listo para produccion.

Su relevancia radica en que documenta una mejora medible de +7,20 puntos de precision en sundanero (de 0,2441 a 0,3161) sin degradar el ingles (+0,91 puntos, de 0,7908 a 0,7998), lo que ilustra el compromiso entre adaptacion a un idioma minoritario y retencion de capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`), adaptada mediante LoRA |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 3072 tokens (longitud maxima de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo; ingles (`en`) evaluado como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |
| Tamano del repo | 3,9 GB |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | KTO con LoRA (r=16, alpha=32, dropout=0,05, todos los modulos lineales) |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft-pairs` (345 filas, revision `3dd765e0`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 etiquetado como `qwen3_5_text`, y aplica un ajuste fino por preferencias con el metodo KTO (Kahneman-Tversky Optimization) mediante adaptadores LoRA. Los modulos objetivo del adaptador incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que sugiere la presencia de capas con proyecciones de estado en la arquitectura base (probablemente un componente hibrido o de atencion lineal en Qwen3.5).

Los hiperparametros del entrenamiento son: `batch_size` 4, `per_device_batch_size` 2, `gradient_accumulation_steps` 2, `learning_rate` 5e-6, `lr_scheduler_type` coseno con `scheduler_num_cycles` 0,5 y `warmup_ratio` 0,03, `beta` 0,1 (parametro de KTO), `max_grad_norm` 1,0, `weight_decay` 0,0, `n_epochs` 3, `max_length` 3072 y `train_on_inputs` activado. La semilla es 22. El conjunto de datos tiene solo 345 filas con una cobertura de 0,345, lo que indica un entrenamiento muy ligero sobre un subconjunto del dataset de pares RFT para GSM8K en sundanero.

La evaluacion se realiza con el scorer `numeric_match_locale` (coincidencia numerica con normalizacion local), decodificacion con temperatura 0,0 y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K, con especial enfasis en el idioma sundanero.
- Razonamiento numerico en contexto de problemas verbales (word problems) de matematicas escolares.
- Capacidad multilingue limitada: el modelo base soporta varios idiomas, pero el ajuste se ha realizado unicamente sobre sundanero; el ingles se mantiene como referencia de regresion.
- Conversacion de un solo turno o multi-turno basica (tag `conversational`).
- Compatible con endpoints (`endpoints_compatible`), lo que permite su despliegue mediante la infraestructura de inferencia de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre preference tuning en idiomas de bajos recursos: el checkpoint sirve como evidencia reproducible de que KTO con LoRA sobre 345 pares puede mejorar la precision aritmetica en sundanero (+7,20 puntos) sin degradar el ingles, util para disenar estudios comparativos de metodos (DPO, KTO, ORPO) en escenarios de datos escasos.
- Evaluacion de regresion multilingue: al incluir una evaluacion explicita en ingles con 1319 ejemplos, el modelo puede usarse como punto de referencia para medir el olvido catastrofico al adaptar un modelo base a un idioma minoritario.
- Generacion de respuestas aritmeticas en sundanero para prototipos educativos: el modelo puede resolver problemas verbales de matematicas basicas en sundanero, aunque con una precision del 31,6 % que lo hace adecuado solo para demos o experimentos, no para tutoria real.
- Fine-tuning adicional como punto de partida: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como inicializacion para experimentos posteriores de ajuste en sundanero o en idiomas relacionados (javanes, malayo).
- Benchmarking de pipelines de evaluacion: el modelo y su configuracion de evaluacion (`numeric_match_locale`, temperatura 0,0, 2048 tokens) pueden reutilizarse para validar herramientas de evaluacion de modelos en idiomas de bajos recursos.
- Estudio de hiperparametros de KTO: la configuracion documentada (beta 0,1, lr 5e-6, 3 epocas, LoRA r=16) sirve como linea base reproducible para comparar variantes de la serie `s01c_language_medium`.
- Despliegue ligero en entornos con recursos limitados: al estar basado en un modelo de 2B parametros y usar safetensors con transformers, puede ejecutarse en GPU de consumo para inferencia de prototipo, siempre que se acepte la precision limitada.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@7b1298ef` |
| su | KTO nativo en sundanero | 0,3161 [0,292; 0,342] | 1319 | 0,2441 | +7,20 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95 %. La precision en sundanero mejora de forma sustancial en terminos relativos (de 24,41 % a 31,61 %), aunque en terminos absolutos sigue siendo baja, lo que refleja la dificultad del idioma y el tamano reducido del conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no se infiere del tamano del repo (3,9 GB, que incluye el adaptador y posiblemente otros artefactos). Como referencia orientativa, un modelo de la familia de 2B parametros en precision completa (fp16) suele requerir del orden de 4-6 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2,5 GB, pero estos valores son estimaciones genericas y no datos confirmados del checkpoint.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar ejecucion en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 en cuantizacion, y en A100/H100 para lotes mayores, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base, aunque no hay mediciones publicadas.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en sundanero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2` | No disponible (base 2B) | 3072 (entrenamiento) | 0,3161 (GSM8K su) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | 0,2441 (GSM8K su) | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (ajuste fino de GSM8K en sundanero) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Precision baja en sundanero: 31,61 % en GSM8K su, insuficiente para aplicaciones reales de tutoria o atencion al cliente.
- Conjunto de entrenamiento muy pequeno: 345 filas con cobertura 0,345, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado sobre un dataset especifico de GSM8K en sundanero, puede heredar sesgos del corpus y de la traduccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas aritmeticas, la coincidencia numerica estricta reduce el margen de error, pero no se han medido tasas de alucinacion.
- Limitaciones de idioma: el ajuste es exclusivamente en sundanero; otros idiomas solo conservan el comportamiento del modelo base.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de uso comercial.
- Longitud de contexto: 3072 tokens en entrenamiento; el contexto nativo del base no esta documentado en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.
- La evaluacion en ingles muestra una ligera mejora (+0,91), pero el intervalo de confianza se solapa con el del base, por lo que la diferencia no es concluyente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanero: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

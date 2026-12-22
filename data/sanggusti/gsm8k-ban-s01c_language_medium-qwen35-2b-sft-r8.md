# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de preference tuning nativo. El objetivo del experimento es mejorar el rendimiento en razonamiento aritmetico (tipo GSM8K) en balines (`ban`), un idioma de bajos recursos, sin degradar en exceso el rendimiento en ingles.

El modelo se entrena con RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-ban-rft` (418 filas) y se evalua con el scorer `numeric_match_locale` a temperatura 0.0. La relevancia practica reside en que documenta una mejora medible de +9.17 puntos de precision en balines respecto al base, con una perdida acotada de -1.36 puntos en ingles, lo que lo convierte en una referencia util para investigacion sobre adaptacion linguistica de modelos pequenos.

Se trata de un artefacto de investigacion con licencia MIT, publicado como adapter LoRA sobre el modelo base, con 29 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el modelo es un adapter LoRA sobre Qwen/Qwen3.5-2B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balines (`ban`); el modelo base soporta multiples idiomas, pero la ficha solo declara `ban` |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter LoRA); tamano del repo 3.9 GB |

## Arquitectura y entrenamiento

El checkpoint es un adapter LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) aplicado sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). Los modulos entrenables (`target_modules`) cubren las proyecciones de atencion y de MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, asi como las proyecciones de estado `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` (compatibles con una arquitectura hibrida con componentes de estado). `lora_trainable_modules` es `all-linear`.

El entrenamiento se realizo con 418 filas del dataset `sanggusti/gsm8k-ban-rft` (revision `a9eb6632bc4a022062cccc1dab1c0c42678154cc`), con cobertura 0.418, 3 epocas, `batch_size` 4, `learning_rate` 0.0002 con scheduler coseno (`lr_scheduler_type: cosine`, `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`), `weight_decay` 0.0 y `max_grad_norm` 1.0. Se entrena con `train_on_inputs: True`. El metodo se describe como RFT-SFT (rejection fine-tuning + SFT) dentro de un estudio de preference tuning nativo, con semilla 88 y configuracion de serie `s01c_language_medium`.

## Capacidades

- Generacion de texto en balines (`ban`) para tareas de razonamiento aritmetico y problemas tipo GSM8K.
- Razonamiento numerico con evaluacion mediante `numeric_match_locale` y decodificacion determinista a temperatura 0.0.
- Conversacion multi-turno (tag `conversational` en la ficha).
- Capacidad multilingue heredada del base Qwen/Qwen3.5-2B, aunque el ajuste se centra en balines.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre adaptacion linguistica de modelos pequenos: sirve como referencia reproducible para medir cuanto mejora un modelo de 2B en un idioma de bajos recursos tras un ajuste LoRA con RFT-SFT, comparando contra el base con el mismo split de evaluacion.
- Evaluacion de olvido catastrofico (forgetting): el propio autor reporta la regresion en ingles (-1.36 puntos) como control, por lo que el checkpoint es util para estudios que cuantifican el coste de adaptar a una lengua minoritaria.
- Prototipado de asistentes de resolucion de problemas aritmeticos en balines: con un adapter LoRA de bajo coste sobre un modelo de 2B, se puede desplegar un asistente que resuelva problemas de matematica elemental en `ban` sin entrenar un modelo desde cero.
- Generacion de respuestas conversacionales en balines: dado el tag `conversational`, puede emplearse para construir chatbots de dominio acotado en ese idioma, siempre con validacion humana.
- Linea base para comparativas de preference tuning: el checkpoint documenta hiperparametros y splits, lo que permite reproducir y comparar variantes (por ejemplo, `s01c_language_medium` frente a otras configuraciones de la serie).
- Educacion y materiales didacticos en balines: generacion de enunciados y soluciones de problemas matematicos adaptados al idioma, con revision posterior por parte de hablantes nativos.
- Integracion en pipelines de transformers: al usar `library_name: transformers` y pesos safetensors, puede cargarse con la libreria estandar para experimentos de evaluacion automatizada.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95%):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| ban | nativo (idioma de entrenamiento y evaluacion coinciden) | 0.2745 [0.251, 0.299] | 1319 | 0.1827 | +9.17 |
| ban (pro1) | nativo en la reinstanciacion pro1 | 0.2616 [0.239, 0.286] | 1319 | 0.1676 | +9.40 |
| en | regresion en ingles (control de olvido) | 0.7771 [0.754, 0.799] | 1319 | 0.7908 | -1.36 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen/Qwen3.5-2B y el repo ocupa 3.9 GB, pero el recuento de parametros del checkpoint no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga mediante `transformers` (libreria declarada) con el adapter LoRA sobre Qwen/Qwen3.5-2B; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `ban` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r8` | Adapter LoRA sobre Qwen/Qwen3.5-2B (total no verificado) | No disponible | 0.2745 (nativo); 0.2616 (pro1) | MIT | Hugging Face, 29 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | No disponible | 0.1827 (nativo); 0.1676 (pro1) | No disponible en la informacion | Hugging Face |
| Otras variantes de la serie `s01c` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos de 2B ajustados a idiomas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "Research artifact" y remite a los informes del estudio para el alcance; no esta pensado como modelo de produccion.
- Precision absoluta baja: 0.2745 en balines es una exactitud limitada, aunque la mejora frente al base sea de +9.17 puntos.
- Olvido en ingles: se documenta una regresion de -1.36 puntos en la evaluacion en ingles, por lo que el ajuste degrada ligeramente capacidades previas del base.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma explicita; al ser un modelo de 2B ajustado para aritmetica, cabe esperar errores en problemas fuera del dominio de entrenamiento.
- Cobertura de datos reducida: el ajuste se realizo con 418 filas (cobertura 0.418), lo que limita la generalizacion.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- El checkpoint es un adapter LoRA: requiere cargar el modelo base Qwen/Qwen3.5-2B para su uso.
- No hay informacion sobre cuantizacion, contexto maximo ni soporte de tool calling, lo que dificulta su evaluacion para escenarios de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.

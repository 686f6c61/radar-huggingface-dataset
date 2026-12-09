# ponnamudi/gemma-spice-energy

## Resumen

Gemma-spice-energy es un adaptador LoRA entrenado sobre el modelo multimodal google/gemma-4-E2B-it para una tarea cientifica muy concreta: predecir la energia de formacion cuantica de una molecula (en Hartree, evaluada en kcal/mol) a partir de sus numeros atomicos y coordenadas cartesianas 3D en bohr. Lo desarrolla el usuario ponnamudi (equipo liderado por @krish-200212) en el marco de la White Circle Halo Competition, dentro del track ft-gemma y el dominio de ciencias de la vida. El adaptador se ha entrenado con el framework Halo 1.3.0 mediante supervised fine-tuning con LoRA.

El interes del modelo es acotado pero claro: demuestra que un LLM multimodal de proposito general, tras un ajuste fino ligero, puede aproximar una propiedad fisico-quimica continua a partir de una representacion textual de la geometria molecular, sin un cabezal de regresion dedicado. El adaptador ocupa unos 0,1 GB, emplea LoRA con r=32 y se ha entrenado sobre el dataset ponnamudi/spice-energy-full, derivado de SPICE 2.0.1 con un split a nivel de molecula sin solapamiento.

No es un modelo de chat general ni un sustituto de un modelo de lenguaje: es un artefacto de investigacion para una competicion, con evaluacion parcial publicada y resultados muy inferiores a los de metodos especializados de quimica cuantica. Su valor esta en el enfoque (LLM como regresor de propiedades moleculares) y en la reproducibilidad del pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Gemma-4 E2B), atencion eager |
| Parametros totales | no disponible (el adaptador LoRA ocupa unos 0,1 GB; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it (revision 4adf15748de9e1a0097b6274cee9c15836c41c37), un transformer multimodal de la familia Gemma-4 que, segun la configuracion de entrenamiento, incluye torres de vision y audio. Sobre el se aplica un adaptador LoRA con r=32, alpha=64, dropout=0,05 y modulos objetivo q_proj, k_proj, v_proj y o_proj; las torres de vision y audio quedan excluidas del ajuste. Se fuerza attn_implementation="eager" por compatibilidad con la torre de audio de Gemma-4 E2B.

El entrenamiento es supervised fine-tuning con el framework Halo 1.3.0, sin packing, con longitud maxima de 4096 tokens, batch efectivo de 16 (4 por dispositivo x 4 pasos de acumulacion), learning rate 1,0e-4 con decaimiento coseno y 32 pasos de warmup, semilla 20261206. Se ejecutaron 20.000 pasos, equivalentes a unas 320.000 conformaciones y aproximadamente 0,198 epocas sobre el dataset ponnamudi/spice-energy-full, derivado de SPICE 2.0.1 con split a nivel de molecula sin solapamiento. La perdida de entrenamiento bajo de 3,650 en el paso 10 a 1,121 en el paso 20.000, estabilizandose en torno a 1,12 desde el paso 5.000. No se documenta RLHF ni DPO; es SFT puro.

## Capacidades

- Prediccion de energia de formacion molecular (en Hartree, evaluada en kcal/mol) a partir de numeros atomicos y coordenadas cartesianas 3D en bohr.
- Formato de entrada textual que codifica la geometria molecular; el modelo devuelve un valor numerico parseable.
- Conserva, en teoria, las capacidades del modelo base Gemma-4 E2B (texto, vision, audio), aunque el ajuste LoRA solo toca las proyecciones de atencion y no se han evaluado esas capacidades tras el ajuste.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico para este adaptador.
- Capacidades multilingues: no documentadas para el adaptador.

## Casos de uso

- Filtrado previo en pipelines de descubrimiento de farmacos: usar el modelo como estimador rapido de energia de formacion para descartar conformaciones poco prometedoras antes de lanzar calculos DFT costosos, aceptando el error de decenas de kcal/mol como cribado grueso.
- Prototipado de regresores basados en LLM: sirve como referencia reproducible de como convertir una tarea de regresion continua en una tarea de generacion de texto con un adaptador LoRA.
- Docencia e investigacion en quimica computacional: ejemplo practico de representacion de geometrias moleculares como texto para modelos multimodales.
- Benchmarking de adaptadores: comparar el enfoque LLM+LoRA frente a modelos especializados (GNN, SchNet, etc.) en prediccion de propiedades cuanticas.
- Experimentacion con el framework Halo: el adaptador y su configuracion YAML sirven de plantilla para otros ajustes finos sobre Gemma-4 E2B en dominios cientificos.
- Analisis de sensibilidad de representaciones: estudiar como afecta la codificacion textual de coordenadas en bohr a la precision del modelo en distintas familias de moleculas.

## Benchmarks y rendimiento

Evaluacion sobre el split de test reservado de SPICE 2.0.1 (parcial para el modelo ajustado):

| Modelo | Ejemplos evaluados | Tasa de parseo | MAE (kcal/mol) | RMSE (kcal/mol) |
|---|---|---|---|---|
| Baseline google/gemma-4-E2B-it | 194.350 / 194.350 | 92,94 % (180.636 / 194.350) | 7.292,44 | no disponible |
| Ajustado (checkpoint-20000, parcial) | 11.200 / 194.350 | 100,00 % (11.200 / 11.200) | 41,48 | 65,32 |

La evaluacion completa sobre los 194.350 ejemplos esta pendiente segun la model card. El MAE de 41,48 kcal/mol indica una precision muy baja en terminos absolutos para quimica cuantica, aunque mejora drasticamente el baseline en tasa de parseo y en error.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa unos 0,1 GB, pero requiere cargar el modelo base Gemma-4 E2B completo en bfloat16.
- El codigo de ejemplo usa dtype bfloat16 y attn_implementation="eager", lo que incrementa el consumo de memoria frente a implementaciones de atencion optimizadas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base (E2B) es plausible que quepa en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: transformers + peft (merge_and_unload), segun el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores o modelos de prediccion de energia molecular en la informacion proporcionada. Como referencia interna, la unica comparacion publicada es frente al modelo base sin ajustar (ver tabla de benchmarks). No disponible para alternativas externas.

## Limitaciones y advertencias

- Precision absoluta muy baja: un MAE de 41,48 kcal/mol esta lejos de lo exigible en quimica cuantica; el modelo no es apto para decisiones cientificas sin validacion posterior.
- Evaluacion incompleta: solo se han puntuado 11.200 de 194.350 ejemplos del test; los resultados pueden cambiar.
- Entrenamiento de solo ~0,198 epocas: el ajuste es muy ligero y puede estar infraentrenado.
- Riesgo de alucinacion numerica: al ser un LLM generando valores, puede producir cifras plausibles pero incorrectas; la tasa de parseo del 100 % en el subconjunto evaluado no garantiza correccion fisica.
- Capacidades del modelo base no reevaluadas tras el ajuste; el LoRA solo modifica las proyecciones de atencion.
- Licencia Gemma Terms of Use: restricciones de uso comercial segun los terminos de Google; revisar antes de cualquier despliegue productivo.
- Sin informacion sobre sesgos, idiomas o cuantizaciones soportadas.
- Artefacto de competicion: no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ponnamudi/gemma-spice-energy
- Dataset: https://huggingface.co/datasets/ponnamudi/spice-energy-full
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Framework Halo: https://github.com/whitecircle/halo
- Writeup de la competicion: https://huggingface.co/spaces/ponnamudi/halo-competition-submission
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms

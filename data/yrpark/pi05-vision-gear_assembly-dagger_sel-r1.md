# yrpark/pi05-vision-gear_assembly-dagger_sel-r1

## Resumen

pi05_vision_gear_assembly_dagger_sel (r1) es un ajuste fino por imitacion del modelo pi0.5 de Physical Intelligence, especializado en una tarea robotica concreta: el ensamblaje de engranajes (gear assembly) en simulacion. Lo desarrolla el usuario yrpark dentro del ecosistema OpenViTac, un entorno de investigacion sobre manipulacion robotica con percepcion tactil, y se apoya en el repositorio tactile_base del mismo autor. El modelo parte del checkpoint pi05-vision-gear_assembly (paso 19999) y se afina con DAgger sobre datos de demostracion mas datos de correccion.

La variante es deliberadamente vision-only: no incorpora tokens tactiles, por lo que funciona como control experimental frente a los modelos DAgger con entrada tactil entrenados sobre los mismos datos. Esto permite aislar la contribucion de la senal tactil en el rendimiento de la politica. El entrenamiento usa flow matching como objetivo de imitacion y LoRA sobre los modulos gemma_2b y gemma_300m, con un horizonte de accion de 50 pasos.

Es relevante para investigadores que trabajen en aprendizaje por imitacion aplicado a robotica de precision, y en particular para quienes comparen politicas puramente visuales con politicas multimodales vision-tacto. Su alcance es muy acotado: no es un modelo de proposito general, sino un artefacto de investigacion ligado a una tarea y un simulador especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con adaptadores LoRA sobre gemma_2b y gemma_300m; no disponible el detalle completo de la arquitectura base |
| Parametros totales | no disponible (repo de 6,3 GB, incluye pesos y assets) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robotico, no a texto) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pi0.5, la politica vision-language-action de Physical Intelligence, adaptada aqui a una unica tarea de ensamblaje. El entrenamiento emplea flow matching como funcion de perdida de imitacion conductual (BC), con un horizonte de prediccion de 50 pasos. El ajuste se realiza mediante LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, lo que mantiene congelada la mayor parte de los pesos base y reduce el coste de entrenamiento.

Los datos combinan demostraciones del dataset openvitac/gear_assembly_gelsight con datos de correccion DAgger del dataset openvitac/gear_assembly_dagger_sel_gelsight (15 episodios, 4551 frames), muestreados al 50:50. Se entrenaron 5000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, durante aproximadamente 3 horas en una unica NVIDIA B200. La perdida final de entrenamiento se situo en 0,0005-0,0006 en los ultimos pasos registrados. Se conservan las estadisticas de normalizacion del checkpoint de partida.

## Capacidades

- Generacion de acciones motoras para una tarea de ensamblaje de engranajes en simulacion, a partir de observaciones visuales.
- Aprendizaje por imitacion con correcciones DAgger, lo que permite refinar la politica a partir de errores del propio agente.
- Control vision-only: no consume senal tactil, lo que lo hace util como linea base de comparacion.
- Prediccion de secuencias de accion con horizonte de 50 pasos.
- Integracion con el stack openpi y el repositorio tactile_base para servir la politica.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje de proposito general).
- Capacidades especiales (vision, audio, thinking mode): unicamente vision como entrada; sin audio ni modo de razonamiento.

## Casos de uso

- Linea base experimental en estudios de percepcion tactil: al ser vision-only sobre los mismos datos que las variantes tactiles, permite cuantificar de forma directa la mejora atribuible a la senal tactil en el ensamblaje.
- Investigacion en aprendizaje por imitacion con DAgger: sirve para reproducir y extender el pipeline de correccion iterativa sobre una tarea de contacto fisico.
- Evaluacion de tecnicas de ajuste eficiente: el uso de LoRA sobre gemma_2b y gemma_300m lo convierte en un caso practico para medir el equilibrio entre coste de entrenamiento y rendimiento en politicas VLA.
- Pruebas de simulacion a simulacion: al estar entrenado en simulacion, se puede emplear para validar pipelines de evaluacion antes de transferir a hardware real.
- Referencia para despliegue con openpi: el checkpoint se sirve con scripts/serve_policy.py, por lo que es util para probar infraestructura de inferencia de politicas roboticas.
- Docencia y divulgacion en robotica: un ejemplo acotado y reproducible de como se afina una politica VLA para una tarea de manipulacion de precision con un presupuesto de computo de una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0005-0,0006), que no constituye una medida de exito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,3 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en 1x NVIDIA B200.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano efectivo de los pesos base de pi0.5 y del backend de inferencia.
- Opciones de despliegue: openpi mediante `scripts/serve_policy.py` con el checkpoint colocado en `checkpoints/pi05_vision_gear_assembly_dagger_sel/r1/4999`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_vision_gear_assembly_dagger_sel (r1) | pi0.5 + LoRA, DAgger | Vision only | Demos + DAgger 50:50 | other | Hugging Face (yrpark) |
| yrpark/pi05-vision-gear_assembly | pi0.5 ajustado | Vision only | Demos | other | Hugging Face (checkpoint base) |
| Variantes tactiles DAgger de OpenViTac | pi0.5 + LoRA, DAgger | Vision + tactil | Demos + DAgger 50:50 | other | Referenciadas en la model card, sin detalle |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo proposito: solo realiza la tarea de ensamblaje de engranajes en el simulador OpenViTac; no es un modelo de lenguaje ni un agente general.
- Evaluacion pendiente: no hay resultados de exito en simulador ni en hardware real, por lo que no se puede afirmar su calidad operativa.
- Sesgos conocidos: no documentados; al entrenarse con 15 episodios de DAgger, la cobertura de estados es limitada y puede degradarse fuera de la distribucion de entrenamiento.
- Riesgo de sobreajuste a la simulacion: sin datos de transferencia a robot real, el comportamiento en hardware fisico es incierto.
- Licencia "other": los terminos no se detallan en la model card, por lo que el uso comercial requiere consultar al autor antes de cualquier despliegue.
- Dependencia del ecosistema: requiere un checkout de tactile_base (commit a0ef02f) y el stack openpi para servirse correctamente.
- El checkpoint no incluye `train_state/`, por lo que no es reanudable para entrenamiento tal cual.
- Idiomas y contexto: no aplicables o no disponibles; no debe tratarse como modelo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly_dagger_sel-r1
- Checkpoint base: https://huggingface.co/yrpark/pi05-vision-gear_assembly
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de tactile_base
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight` (referenciado en la model card)
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight` (referenciado en la model card)

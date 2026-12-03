# yrpark/openvtla-insert_USB-dagger_vdrop_wrist-r1

## Resumen

openvtla_insert_USB_dagger_vdrop_wrist (r1) es un ajuste fino mediante DAgger del modelo de politica robotica openvtla-insert_USB, desarrollado por el usuario yrpark. Se trata de un modelo de vision-lenguaje-accion (VLA) orientado a la manipulacion robotica tactil, concretamente a la tarea de insertar un conector USB en un entorno de simulacion. El modelo parte del checkpoint openpi pi0.5 y anade un modulo de percepcion tactil denominado OpenViTac, entrenado sobre el framework tactile_base.

La relevancia de este modelo radica en su enfoque en la robustez ante la perdida de informacion visual: durante el entrenamiento aplica un dropout de camara condicionado al contacto fisico, de modo que la politica debe ser capaz de decidir la accion a partir de la senal tactil cuando la vision no esta disponible. En inferencia se utilizan todas las camaras, pero el entrenamiento fuerza representaciones multimodales mas resilientes.

El modelo se distribuye como checkpoint de openpi (formato de pesos propio, no safetensors ni GGUF), ocupa 6,4 GB en el repositorio y esta pensado para servirse mediante el script serve_policy.py del repositorio tactile_base. No es un modelo de proposito general, sino un artefacto de investigacion especializado en una unica tarea de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en openpi pi0.5 (transformer vision-lenguaje-accion) con modulo tactil OpenViTac; fine-tune con LoRA (gemma_2b_lora + gemma_300m_lora) |
| Parametros totales | no disponible (repo de 6,4 GB; incluye pesos base y adaptadores LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion, no de texto general) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre openpi pi0.5, una arquitectura vision-lenguaje-accion que combina un backbone de lenguaje Gemma (variantes de 2B y 300M con adaptadores LoRA) con codificadores visuales y un decodificador de acciones. Sobre esta base, OpenViTac incorpora 18 tokens tactiles obtenidos mediante cls_pool2 a partir de sensores GelSight. La salida de acciones se genera con flow matching como funcion de perdida (behavior cloning).

El entrenamiento parte del checkpoint openvtla-insert_USB en el paso 19999, conservando sus estadisticas de normalizacion. Los datos combinan demostraciones de openvitac/insert_USB_gelsight y episodios DAgger de openvitac/insert_USB_dagger_gelsight (91 episodios, 14.956 fotogramas), muestreados al 50:50. Se realizaron 5000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200 durante aproximadamente 3 horas. La innovacion principal es el dropout de camara condicionado al contacto: en fotogramas en contacto (pinza no abierta, dedo a menos de 0,035 m y detector de contacto insert_USB.npz activo) se elimina left_wrist_0_rgb con probabilidad 0,5, forzando a la politica a decidir tambien a partir del tacto. La perdida final de entrenamiento fue de 0,0003 en los ultimos pasos registrados.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de insercion de USB en simulacion.
- Fusion multimodal de vision (camaras, incluida muñeca izquierda) y tacto (sensores GelSight, 18 tokens tactiles).
- Tolerancia a la oclusion visual: entrenado para decidir acciones solo con tacto cuando la camara de muñeca se elimina.
- Aprendizaje por imitacion con correccion DAgger, lo que mejora la recuperacion ante estados de error.
- No soporta tool calling ni function calling.
- No es un modelo de agentes multi-paso ni de razonamiento general.
- Capacidades multilingues: no aplica (modelo de accion).
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Investigacion en manipulacion tactil: servir el checkpoint con tactile_base para reproducir experimentos de insercion USB y comparar variantes de dropout visual.
- Estudio de robustez ante oclusion: evaluar como cambia la politica cuando se elimina la camara de muñeca en inferencia, aprovechando el entrenamiento con dropout condicionado al contacto.
- Baseline para DAgger: utilizar este checkpoint como punto de partida para nuevos ciclos de correccion con datos de intervencion humana en simulacion.
- Desarrollo de politicas VLA con sensores GelSight: emplear la integracion OpenViTac y los 18 tokens tactiles como referencia para otras tareas de contacto.
- Evaluacion de flow matching en control robotico: comparar la perdida de flow matching frente a otras formulaciones de BC en tareas de precision.
- Reproduccion de pipelines openpi: servir el modelo con serve_policy.py y medir latencia y tasa de exito en el simulador antes de desplegar en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato numerico de rendimiento es la perdida final de entrenamiento (0,0003 en los ultimos 5 pasos registrados hasta el paso 4950), que no constituye una metrica de exito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,4 GB y el entrenamiento se realizo en una NVIDIA B200, lo que sugiere requisitos de gama alta para el checkpoint completo.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); previsiblemente A100/H100 para inferencia del checkpoint completo.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (6,4 GB) y la presencia de un backbone Gemma 2B con LoRA sugieren que podria requerir mas de 24 GB en precision nativa, aunque no hay datos oficiales.
- Opciones de despliegue: servidor propio de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint` del repositorio tactile_base. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_insert_USB_dagger_vdrop_wrist (r1) | no disponible (repo 6,4 GB) | no disponible (horizonte 50) | Insercion USB tactil en simulacion | other | Hugging Face, 0 descargas |
| yrpark/openvtla-insert_USB (modelo base) | no disponible | no disponible | Insercion USB en simulacion | other | Hugging Face |
| openpi pi0.5 (base de arquitectura) | no disponible | no disponible | VLA general para robotica | no disponible | Repositorio openpi |

La comparativa se limita a los modelos directamente relacionados en la informacion disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (insercion USB) y en simulacion; no es transferible directamente a otras tareas sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito ni de generalizacion.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifican condiciones en la model card.
- Riesgo de sobreajuste a las condiciones del simulador y a los sensores GelSight concretos; el rendimiento en hardware real no esta validado.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, por lo que el comportamiento ante oclusion real en produccion no esta caracterizado.
- Sin soporte documentado de cuantizacion ni de despliegue en frameworks estandar (vLLM, llama.cpp), lo que limita su integracion en pipelines convencionales.
- Repositorio con 0 descargas y 0 likes: no hay comunidad ni validacion externa.
- Dependencia estricta del repositorio tactile_base (commit df43501) y de la ruta de checkpoint concreta para servirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_vdrop_wrist-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de tactile_base
- Detector de contacto: `src/openpi/tactile/contact_probes/insert_USB.npz` dentro de tactile_base

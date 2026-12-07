# yrpark/pi05-vision-insert_USB-dagger_hcut_wflick-r1

## Resumen

`pi05-vision-insert_USB-dagger_hcut_wflick-r1` es un ajuste fino del modelo de robotica `yrpark/pi05-vision-insert_USB`, publicado por el usuario yrpark en Hugging Face. Se trata de una politica visuo-motora basada en pi0.5 (la familia de modelos de control robotico de Physical Intelligence integrada en el framework openpi) especializada en la tarea de simulacion `insert_USB` del entorno OpenViTac, es decir, insertar un conector USB. El modelo se entrena con aprendizaje por imitacion mediante flow matching y un ajuste posterior con el algoritmo DAgger sobre episodios generados por un experto.

La variante es deliberadamente "vision-only": no consume tokens tactiles, sino unicamente imagenes de camara y propriocepcion, y actua como control frente a los modelos que si incorporan senal tactil sobre los mismos datos y configuracion. Incorpora innovaciones como el corte de camara condicionado al contacto (la camara base se elimina de la entrada cuando el detector de contacto tactil indica agarre) y un dropout de camara condicionado al contacto durante el entrenamiento.

El modelo es relevante para investigadores en robotica de manipulacion que comparan politicas con y sin tacto, y como ejemplo reproducible de un pipeline DAgger sobre pi0.5 con LoRA. Su alcance es muy acotado: una unica tarea de insercion en simulacion, sin evaluacion en simulador publicada aun (el autor la marca como pendiente) y sin resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi), transformer vision-language-action con flow matching; LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de lenguaje natural para instrucciones, idioma no especificado) |
| Licencia | other (ver caveats) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |
| Tamano del repo | 6.3 GB |
| Entradas | vision (camaras base_0_rgb y left_wrist_0_rgb), propriocepcion y lenguaje; sin tokens tactiles |
| Salida | acciones de control (horizonte 50) |
| Entrenamiento | 5.000 pasos, batch 64, seed 42, LR 2.5e-05 cosine a 2.5e-06, warmup 200, LoRA |
| Hardware de entrenamiento | 1x NVIDIA B200 (aprox. 2 h 45 min) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/pi05-vision-insert_USB` en el paso 19999, conservando sus estadisticas de normalizacion. Sobre esa base se aplica un ajuste fino con LoRA (adaptadores de bajo rango sobre los modulos gemma_2b_lora y gemma_300m_lora) durante 5.000 pasos con batch 64, semilla 42 y un scheduler coseno de tasa de aprendizaje de 2.5e-05 a 2.5e-06 con 200 pasos de calentamiento. La funcion de perdida es flow matching, el paradigma de comportamiento clonado empleado por pi0.5 para generar trayectorias de accion continuas.

Los datos combinan demostraciones de `openvitac/insert_USB_gelsight` y episodios DAgger de `openvitac/insert_USB_dagger_gelsight`, con 91 episodios y 14.956 fotogramas muestreados al 50:50 entre demostracion y DAgger. La innovacion principal es el enmascaramiento de camara condicionado al contacto: en entrenamiento e inferencia, cuando el detector de contacto tactil (`insert_USB.npz`) indica agarre, la camara base se elimina de la entrada, de modo que el modelo nunca ve la senal tactil pero esta se usa como puerta de contacto. Ademas, durante el entrenamiento se aplica un dropout de la camara de muneca con probabilidad 0.5 en fotogramas de contacto (agarre cerrado y dedo por debajo de 0,035 m), forzando que la accion sea decidible tambien sin esa vista; en inferencia la camara se mantiene. La perdida final de entrenamiento registrada es de 0,0014-0,0015 en los ultimos pasos.

## Capacidades

- Generacion de acciones de control para una tarea de manipulacion robotica de insercion (conector USB) en simulacion.
- Percepcion visual desde multiples camaras (base y muneca) y fusion con propriocepcion.
- Condicionamiento por instruccion en lenguaje natural (entrada de lenguaje del modelo pi0.5).
- Enmascaramiento condicionado al contacto: gestiona la ausencia de la camara base cuando el detector tactil indica contacto.
- Robustez parcial a la perdida de la camara de muneca en fotogramas de contacto, aprendida mediante dropout durante el entrenamiento.
- Servido mediante el script `serve_policy.py` del framework openpi/tactile_base.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni razonamiento de texto. No es un modelo de proposito general.

## Casos de uso

- Investigacion en manipulacion con insercion precisa: usar el modelo como politica de referencia en la tarea `insert_USB` de OpenViTac para comparar estrategias de control con y sin senal tactil.
- Control experimental como baseline "vision-only": al no consumir tokens tactiles, sirve de contraste frente a los modelos tactiles entrenados con los mismos datos y ajustes, aislando la contribucion del tacto.
- Estudio de DAgger sobre pi0.5: el checkpoint y el log de entrenamiento permiten reproducir o analizar el efecto del ajuste DAgger sobre una politica preentrenada.
- Evaluacion de enmascaramiento condicionado al contacto: permite medir como afecta eliminar la camara base en fase de contacto a la tasa de exito de la insercion.
- Pruebas de robustez ante dropout de camara: util para estudiar politicas que deben decidir con entradas visuales parciales.
- Entrenamiento de modelos derivados: punto de partida para nuevos ajustes finos con LoRA sobre la misma tarea o tareas de insercion relacionadas.
- Despliegue en pipelines de evaluacion en simulador: integracion mediante `serve_policy.py` en un checkout de tactile_base para lanzar experimentos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0014-0,0015 en los ultimos cinco pasos registrados, hasta el paso 4950), que no constituye una metrica de exito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 6,3 GB, lo que da una cota inferior orientativa del espacio en disco de los pesos; la VRAM real depende del framework openpi y del uso de LoRA.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200. Para inferencia se recomienda una GPU de datacenter (A100, H100, B200) por el tamano del modelo base pi0.5.
- Cabe en GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: servidor de politicas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_insert_USB_dagger_hcut_wflick --policy.dir checkpoints/pi05_vision_insert_USB_dagger_hcut_wflick/r1/4999`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Entrada tactil | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-vision-insert_USB-dagger_hcut_wflick-r1 (este) | no disponible | no disponible | insercion USB (sim) | no (vision-only, control) | other | Hugging Face |
| yrpark/pi05-vision-insert_USB | no disponible | no disponible | insercion USB (sim) | no | other | Hugging Face |
| Modelos tactiles de OpenViTac (insert_USB) | no disponible | no disponible | insercion USB (sim) | si | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a la configuracion de entradas y al origen del entrenamiento.

## Limitaciones y advertencias

- Alcance muy restringido: entrenado exclusivamente para la tarea `insert_USB` en simulacion; no generaliza a otras tareas ni a robot real sin validacion adicional.
- Sin evaluacion publicada: el autor marca la evaluacion en simulador como pendiente, por lo que no hay evidencia de tasa de exito.
- Dependencia de un detector de contacto externo: el enmascaramiento de camara requiere el detector `insert_USB.npz` calculado en linea en inferencia; un fallo del detector altera las entradas del modelo.
- Dependencia del entorno: requiere un checkout de tactile_base (commit f26255b) y la configuracion `pi05_vision_insert_USB_dagger_hcut_wflick`; no es un modelo autonomo.
- Licencia "other": las condiciones no estan detalladas en la informacion disponible; es imprescindible revisar los terminos del autor y del modelo base pi0.5 antes de cualquier uso comercial.
- Riesgo de sobreajuste a la distribucion de simulacion y a los 91 episodios de entrenamiento; no hay datos sobre sesgos ni sobre robustez fuera de esa distribucion.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, GSM8K, HumanEval) ni usarse para generacion de texto, codigo o atencion al cliente.
- Idioma de las instrucciones no especificado; no se garantiza soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-insert_USB-dagger_hcut_wflick-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-insert_USB
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada por el autor: `docs/dagger.md` del repositorio tactile_base
- Dataset de demostraciones: `openvitac/insert_USB_gelsight`
- Dataset DAgger: `openvitac/insert_USB_dagger_gelsight`
- Framework openpi: no disponible en la informacion proporcionada

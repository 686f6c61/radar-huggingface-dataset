# yrpark/openvtla-gear_assembly-dagger_sel_hcut_wflick-r1

## Resumen

openvtla_gear_assembly_dagger_sel_hcut_wflick-r1 es un ajuste fino por DAgger del modelo OpenViTac `gear_assembly`, un policy de robotica entrenado en simulacion para la tarea de ensamblaje de engranajes (gear assembly) con percepcion tactil. Lo publica el usuario yrpark en Hugging Face y se apoya en el stack openpi (la base de codigo de Physical Intelligence para modelos pi0.5) y en la libreria `tactile_base` del mismo autor, que anade procesamiento de senales tactiles GelSight al pipeline de vision-lenguaje-accion.

El modelo parte del checkpoint `yrpark/openvtla-gear_assembly` en el paso 19999 y se reentrena con una mezcla 50:50 de demostraciones originales y datos de DAgger (15 episodios, 4.551 frames) durante 5.000 pasos con LoRA sobre los modulos gemma_2b y gemma_300m. La innovacion principal es el enmascaramiento de camaras en funcion del contacto tactil: cuando el detector de contacto indica que el gripper esta tocando la pieza, las camaras base se eliminan de la entrada, y en entrenamiento se aplica ademas un dropout de la camara de muneca con probabilidad 0,5 para forzar que la accion sea decidible solo con tacto.

Es relevante para investigadores en manipulacion robotica tactil porque ejemplifica un flujo completo de correccion de politicas mediante DAgger con fusion multimodal vision+tacto, y porque documenta explicitamente la configuracion de entrenamiento (hiperparametros, hardware, perdida). No obstante, es un artefacto de investigacion muy especializado: no hay evaluacion en simulador publicada (queda pendiente) y no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en openpi / pi0.5 con adaptadores LoRA sobre gemma_2b y gemma_300m; entrada multimodal vision + tacto (GelSight) |
| Parametros totales | no disponible (repo de 6,4 GB; pesos base gemma_2b + gemma_300m con LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos, 18 tokens tactiles con cls_pool2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no orientado a texto) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`4999/params/` para inferencia, `4999/assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un policy de tipo flow matching (behavior cloning) construido sobre openpi, la implementacion de referencia de los modelos pi0.5. La entrada combina imagenes de camaras (base_0_rgb, left_wrist_0_rgb) con senales tactiles procesadas por `tactile_base`, que extrae 18 tokens tactiles mediante cls_pool2 a partir de sensores GelSight. La salida es una secuencia de acciones con horizonte 50. El ajuste se realiza con LoRA sobre los componentes gemma_2b_lora y gemma_300m_lora, partiendo del checkpoint `yrpark/openvtla-gear_assembly` en el paso 19999 y conservando sus estadisticas de normalizacion.

El entrenamiento usa una mezcla 50:50 de demostraciones (`openvitac/gear_assembly_gelsight`) y datos DAgger (`openvitac/gear_assembly_dagger_sel_gelsight`, 15 episodios y 4.551 frames), con perdida de flow matching, 5.000 pasos, batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos. La innovacion destacable es el enmascaramiento condicionado por contacto: en entrenamiento e inferencia, si el gripper no esta abierto y el detector de contacto (`src/openpi/tactile/contact_probes/gear_assembly.npz`) se activa, se eliminan las camaras base_0_rgb de la entrada; ademas, en entrenamiento se aplica un dropout de left_wrist_0_rgb con p=0,5 en frames de contacto (gripper no abierto, dedo < 0,035 m y detector activo), de modo que la accion debe ser decidible solo con tacto. En inferencia esa camara de muneca se mantiene. El entrenamiento se ejecuto en una NVIDIA B200 entre el 6 de diciembre de 2026 a las 19:37 y las 22:31 KST, con perdida final de entrenamiento de 0,0020-0,0021 en los ultimos cinco pasos registrados (hasta el paso 4950).

## Capacidades

- Generacion de acciones roboticas para la tarea de ensamblaje de engranajes en simulacion, con horizonte de 50 pasos.
- Fusion multimodal de vision (camaras base y de muneca) y tacto (GelSight), con 18 tokens tactiles.
- Enmascaramiento dinamico de camaras en funcion del contacto fisico, lo que permite operar con informacion visual parcial.
- Toma de decisiones basada solo en tacto bajo condiciones de dropout de camara (capacidad entrenada explicitamente).
- Ajuste por imitacion con flow matching (behavior cloning) sobre datos de demostracion y DAgger.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico ni capacidades de texto general; no es un modelo conversacional.
- Capacidades multilingues: no aplicables.

## Casos de uso

- Investigacion en manipulacion tactil: sirve como punto de partida reproducible para estudiar como el enmascaramiento de camaras por contacto afecta a la politica aprendida en tareas de ensamblaje.
- Correccion de politicas con DAgger: el checkpoint documenta el flujo completo (datos, hiperparametros, hardware) para reentrenar o extender el ajuste con nuevos episodios de correccion humana.
- Ensamblaje de precision en simulacion: la tarea de gear assembly requiere alineacion fina de piezas, donde la senal tactil GelSight aporta informacion que la vision no captura bien por oclusion.
- Experimentos de robustez ante oclusion: el enmascaramiento de base_0_rgb en frames de contacto permite evaluar politicas que deben operar con vision degradada.
- Servido de politicas con openpi: se puede desplegar con `scripts/serve_policy.py` dentro de un checkout de `tactile_base` para integrarlo en un bucle de evaluacion en simulador.
- Base para ablaciones de fusion multimodal: comparar esta variante (hcut_wflick) con el modelo original `gear_assembly` para medir el efecto del contacto-gated camera dropout.
- Docencia y replicacion: el repositorio incluye `train_log.txt` completo, lo que facilita reproducir el entrenamiento en un solo B200 en unas tres horas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida final de entrenamiento (0,0020-0,0021 en los ultimos cinco pasos registrados, hasta el paso 4950), que no es una metrica de evaluacion de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 6,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU de entrenamiento documentada: 1x NVIDIA B200, con un tiempo de 2 h 54 min para 5.000 pasos con batch 64.
- GPU recomendadas para inferencia: no especificadas; por el tamano de los componentes gemma_2b y gemma_300m, es probable que quepa en GPU de consumo de gama alta, pero no hay confirmacion en la model card.
- Opciones de despliegue: servidor propio de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_sel_hcut_wflick --policy.dir checkpoints/openvtla_gear_assembly_dagger_sel_hcut_wflick/r1/4999` dentro de un checkout de `tactile_base`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de policy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| openvtla_gear_assembly_dagger_sel_hcut_wflick-r1 (este) | VLA con tacto, DAgger | no disponible | horizonte 50 | pendiente | other | Hugging Face (yrpark) |
| yrpark/openvtla-gear_assembly | VLA con tacto, simulacion | no disponible | no disponible | no disponible | other | Hugging Face (yrpark) |
| pi0.5 (openpi, Physical Intelligence) | VLA generalista | no disponible en la informacion | no disponible | no disponible | no disponible | openpi (repo de codigo) |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a la relacion de derivacion (este modelo es un ajuste fino del segundo) y al stack de codigo compartido con openpi.

## Limitaciones y advertencias

- Modelo altamente especializado: solo resuelve la tarea `gear_assembly` en simulacion; no es transferible directamente a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: la model card indica que la evaluacion en simulador esta pendiente, por lo que no hay evidencia cuantitativa de exito en la tarea.
- Licencia "other": las condiciones no estan detalladas en la informacion disponible; es imprescindible revisar los terminos antes de cualquier uso comercial.
- Dependencia fuerte de codigo externo: requiere `tactile_base` en el commit f26255b y la configuracion `openvtla_gear_assembly_dagger_sel_hcut_wflick`; sin ese entorno el checkpoint no es utilizable.
- No incluye `train_state/`: el checkpoint `4999/` solo trae `params/` y `assets/`, de modo que no se puede reanudar el entrenamiento desde el estado guardado.
- El detector de contacto se calcula en linea en inferencia a partir de `src/openpi/tactile/contact_probes/gear_assembly.npz`; un fallo o desajuste de ese detector altera directamente las entradas del modelo.
- Dataset de ajuste muy pequeno (15 episodios, 4.551 frames), lo que limita la diversidad de situaciones cubiertas y aumenta el riesgo de sobreajuste a las condiciones de simulacion.
- Riesgo de alucinacion en el sentido de acciones no validas fisicamente: como todo policy de imitacion, puede producir acciones fuera de distribucion ante estados no vistos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: no aplicables, al no ser un modelo de lenguaje conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly_dagger_sel_hcut_wflick-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio de codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion de DAgger referenciada: `docs/dagger.md` dentro de `tactile_base`
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight`
- Dataset de DAgger: `openvitac/gear_assembly_dagger_sel_gelsight`
- Detector de contacto: `src/openpi/tactile/contact_probes/gear_assembly.npz` dentro de `tactile_base`
- Log de entrenamiento: `train_log.txt` incluido en el repositorio del modelo

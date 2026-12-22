# Ukeblad1/AutoGLM-Phone-9B-Multilingual

## Resumen

AutoGLM-Phone-9B-Multilingual es un modelo vision-lenguaje (VLM) de tipo image-text-to-text afinado por el usuario Ukeblad1 a partir de `zai-org/GLM-4.1V-9B-Base`, orientado a la automatizacion de interfaces graficas moviles como agente de telefono. Forma parte del ecosistema Open-AutoGLM de zai-org, un framework que controla dispositivos Android mediante ADB, interpreta la pantalla con percepcion multimodal y planifica secuencias de acciones a partir de instrucciones en lenguaje natural.

El modelo hereda la arquitectura de GLM-4.1V-9B-Thinking (familia GLM-4V de Zhipu AI / Z.ai), con un tamano nominal de 9B parametros en la nomenclatura del checkpoint base. Su relevancia radica en que aborda una tarea concreta y poco cubierta por modelos generalistas: agentes GUI moviles capaces de cerrar el bucle percepcion-planificacion-accion sobre telefonos reales, con confirmacion de acciones sensibles y fallback humano en escenarios de login o codigos de verificacion.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4V (vision-lenguaje); identica a GLM-4.1V-9B-Thinking segun la model card |
| Parametros totales | 9B (segun la nomenclatura del checkpoint; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica safetensors; no se listan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | zh (chino), segun el campo `language` de la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es identica a la de `GLM-4.1V-9B-Thinking`, un modelo vision-lenguaje de la familia GLM-V de zai-org. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo acepta imagenes (capturas de pantalla) junto con texto y genera texto o acciones estructuradas. No se publican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o RL agente.

El modelo base es `zai-org/GLM-4.1V-9B-Base` y sobre el se ha realizado un finetune (tag `base_model:finetune`). La model card cita dos trabajos de referencia: AutoGLM (arXiv:2411.00820), sobre agentes autonomos para GUIs, y MobileRL (arXiv:2509.18119), sobre aprendizaje por refuerzo agente en linea para agentes GUI moviles. El despliegue y la arquitectura se remiten a los repositorios Open-AutoGLM y GLM-V de zai-org. No se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Percepcion multimodal de pantallas: interpretacion de capturas de UI movil como entrada image-text-to-text.
- Planificacion de acciones para agentes GUI: generacion de secuencias de operaciones a partir de instrucciones en lenguaje natural.
- Control de dispositivo via ADB (Android Debug Bridge) dentro del framework Phone Agent.
- Confirmacion de acciones sensibles y fallback humano en escenarios de login o codigos de verificacion (mecanismos del framework).
- Depuracion remota ADB por WiFi o red.
- Conversacion multi-turno (tag `conversational`).
- Soporte de etiquetas think heredado de la arquitectura GLM-4.1V-9B-Thinking (la model card no detalla el modo thinking de forma explicita).
- Capacidades multilingues: el campo `language` solo declara `zh`; no hay evidencia de soporte de otros idiomas en la informacion disponible.

## Casos de uso

- Automatizacion de tareas en Android: el modelo interpreta la pantalla actual y planifica los pasos para completar instrucciones como "abrir una app y buscar recomendaciones de comida", ejecutando las acciones via ADB. Es adecuado porque el finetune esta orientado especificamente a agentes GUI moviles.
- Testing automatizado de aplicaciones moviles: generar y ejecutar flujos de interaccion sobre la UI para validar pantallas, formularios y navegacion, aprovechando la percepcion visual del modelo.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural en secuencias de acciones sobre el telefono para usuarios con dificultades motoras, con confirmacion de acciones sensibles.
- RPA movil en entornos de investigacion: automatizar recogida de datos o tareas repetitivas en dispositivos Android controlados por ADB, con fallback humano cuando aparece un login o codigo de verificacion.
- Desarrollo de agentes GUI: servir como modelo de referencia para investigar planificacion multi-paso y aprendizaje por refuerzo en entornos moviles (linea de trabajo MobileRL).
- Depuracion remota de dispositivos: conectar por ADB via WiFi para inspeccionar y operar telefonos en remoto durante tareas de desarrollo o soporte.
- Evaluacion de frameworks de agentes: integrar el modelo en Open-AutoGLM para comparar estrategias de planificacion y confirmacion de acciones en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 20,6 GB en safetensors, lo que da una referencia del peso en disco, pero no se infiere VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada); el despliegue detallado se remite al repositorio GLM-V de zai-org. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoGLM-Phone-9B-Multilingual | 9B (no verificado) | no disponible | Agente GUI movil (image-text-to-text) | MIT | Hugging Face (20 descargas) |
| GLM-4.1V-9B-Base (modelo base) | 9B | no disponible | Vision-lenguaje general | no disponible en esta ficha | zai-org en Hugging Face |
| GLM-4.1V-9B-Thinking (arquitectura de referencia) | 9B | no disponible | Vision-lenguaje con modo thinking | no disponible en esta ficha | zai-org en Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a origen, tarea y licencia.

## Limitaciones y advertencias

- La model card declara explicitamente que el proyecto es solo para fines de investigacion y educativos; cualquier uso para acceso ilegal a datos, interferencia en sistemas o actividades ilicitas esta prohibido.
- El campo `language` solo declara chino (`zh`); el nombre "Multilingual" no esta respaldado por idiomas adicionales en los metadatos.
- El recuento de parametros no esta verificado; el tamano de 9B procede de la nomenclatura del checkpoint.
- No hay datos publicados de benchmarks, contexto ni cuantizaciones, lo que limita la evaluacion previa a produccion.
- Riesgo de alucinacion en la interpretacion de pantallas y en la planificacion de acciones: un agente GUI que ejecuta operaciones reales sobre un dispositivo puede provocar acciones no deseadas; el framework incorpora confirmacion de acciones sensibles y fallback humano, pero el modelo en si no garantiza seguridad.
- Dependencia de ADB y de un entorno Android controlado; no es un modelo de proposito general.
- El modelo tiene un uso muy bajo (20 descargas, 0 likes) y fue creado y actualizado el 2026-12-21, sin historial de mantenimiento publicado.
- Licencia MIT en el checkpoint, pero la model card remite a unos Terminos de Uso del proyecto Open-AutoGLM que deben revisarse antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/Ukeblad1/AutoGLM-Phone-9B-Multilingual
- Repositorio Open-AutoGLM: https://github.com/zai-org/Open-AutoGLM
- Repositorio GLM-V: https://github.com/zai-org/GLM-V
- Terminos de uso: https://raw.githubusercontent.com/zai-org/Open-AutoGLM/refs/heads/main/resources/privacy_policy.txt
- Paper AutoGLM (arXiv:2411.00820): https://arxiv.org/abs/2411.00820
- Paper MobileRL (arXiv:2509.18119): https://arxiv.org/abs/2509.18119
- Modelo base: https://huggingface.co/zai-org/GLM-4.1V-9B-Base

# sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX

## Resumen

MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX es la version cuantizada en formato ONNX del modelo sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored, un ajuste fino orientado a ciberseguridad (threat modeling, mapeo a MITRE ATT&CK, modelado de rutas de ataque) construido sobre Qwen3-1.7B. Lo desarrolla Dr Sabri Allani (ENSI, Universite de la Manouba) bajo el paraguas del proyecto MrCompliance. Esta variante concreta esta pensada para ejecutarse en el navegador mediante Transformers.js, con aceleracion WebGPU (q4f16) y respaldo WASM (q4).

El modelo parte de una version "abliterated" de Qwen3-1.7B (huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2), en la que se ha eliminado la direccion de rechazo, y sobre ella se ha realizado un ajuste fino especifico de dominio para tareas de ciberseguridad ofensiva/defensiva. El resultado es un modelo pequeno (1.7B parametros) con licencia Apache-2.0, pensado para despliegues edge y asistentes de seguridad en cliente.

Su relevancia actual radica en la combinacion de tres factores: tamano reducido que permite inferencia local, cuantizacion agresiva en ONNX para WebGPU/WASM, y un enfoque de dominio muy concreto (MITRE ATT&CK, threat modeling) que lo diferencia de SLMs genericos. La ausencia de censura es deliberada para permitir discusiones tecnicas sin bloqueos en materia de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.7B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (WebGPU, recomendada, 1.59 GB), q4 (WASM, fallback, 2.32 GB) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos troceados (chunks < 450 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only denso desarrollado por el equipo Qwen de Alibaba Cloud. Sobre ese checkpoint se aplico primero una ablacion de la direccion de rechazo (abliteration) por parte de huihui-ai, y posteriormente un ajuste fino especifico de dominio por parte de sallani para tareas de ciberseguridad. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino.

La innovacion tecnica destacable de esta variante concreta no esta en la arquitectura del modelo, sino en el empaquetado: los pesos ONNX se almacenan como datos externos troceados en ficheros de menos de 450 MB para que el navegador pueda descargarlos y cachearlos, y el `config.json` declara `transformers.js_config.use_external_data_format` con el numero de chunks por variante, de modo que `from_pretrained` los resuelve sin configuracion adicional. Esto permite cargar el modelo directamente en Transformers.js sobre WebGPU o WASM.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Modelado de amenazas (threat modeling) y analisis de rutas de ataque.
- Mapeo de tecnicas y mitigaciones a MITRE ATT&CK.
- Razonamiento multi-paso orientado a agentes (tag `agentic` en la model card).
- Ejecucion en navegador mediante Transformers.js (WebGPU con q4f16, WASM con q4).
- Comportamiento "uncensored"/abliterated: no aplica rechazo por defecto en consultas de seguridad.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Modelado de rutas de ataque en el navegador: la demo Attack Path Studio carga el modelo q4f16 sobre WebGPU para generar y explorar cadenas de ataque sin enviar datos a un servidor, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistente de threat modeling en herramientas internas de seguridad: el ajuste fino sobre MITRE ATT&CK permite generar matrices de amenazas y sugerir mitigaciones a partir de una descripcion de arquitectura, con 1.7B parametros que caben en un cliente ligero.
- Formacion y concienciacion en ciberseguridad: al estar abliterated, puede discutir tecnicas ofensivas sin bloqueos, util para laboratorios de red team y ejercicios educativos.
- Analisis de informes y alertas: con contexto conversacional multi-turno puede resumir y clasificar hallazgos de seguridad en frances o ingles, idiomas soportados oficialmente.
- Prototipado rapido de asistentes de seguridad en front-end: la integracion con Transformers.js permite incrustar el modelo en una aplicacion web sin backend de inferencia, usando WebGPU cuando este disponible y WASM como fallback.
- Evaluacion de riesgos en pipelines de CI/CD: puede integrarse como paso de analisis que revise configuraciones o descripciones de infraestructura y proponga tecnicas ATT&CK relevantes, aunque su tamano limita la profundidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comprobacion de carga y forward pass en onnxruntime para ambas variantes (q4 con datos externos y q4f16 en un solo fichero), y senala que una evaluacion completa con Transformers.js en CPU de Node no se completo (aproximadamente 5 minutos por caso en CPU, no representativo de WebGPU).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1.6 GB para q4f16 y 2.3 GB para q4, segun el tamano de los ficheros de pesos.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante q4f16; en servidor, GPUs tipo A100/H100 no son necesarias dado el tamano, pero pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, el modelo esta disenado para ejecutarse en navegador sobre GPUs integradas o dedicadas con WebGPU; tambien funciona en CPU via WASM (q4).
- Opciones de despliegue: Transformers.js (WebGPU/WASM), onnxruntime; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que en CPU de Node un caso tarda aproximadamente 5 minutos, lo que no es representativo del rendimiento en WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/Despliegue |
|---|---|---|---|---|---|
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX | 1.7B | no disponible | fr, en | Apache-2.0 | ONNX (q4f16/q4), Transformers.js |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | multilingue | Apache-2.0 | safetensors, GGUF, etc. |
| huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 | 1.7B | no disponible | multilingue | Apache-2.0 | safetensors |
| sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored (original) | 1.7B | no disponible | fr, en | Apache-2.0 | safetensors |

La diferencia principal frente a los tres alternativos es el empaquetado ONNX troceado para navegador y el ajuste fino de dominio en ciberseguridad; el modelo base y el abliterated no estan especializados en seguridad, y el original en safetensors no esta optimizado para Transformers.js.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo puede aumentar la probabilidad de contenido danino si no se aplican salvaguardas externas; no es adecuado para exposicion directa a usuarios sin filtros.
- Riesgo de alucinacion: con solo 1.7B parametros, la precision en razonamiento tecnico complejo (identificadores ATT&CK, mitigaciones concretas) debe verificarse contra fuentes oficiales.
- Cobertura idiomatica limitada a frances e ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada en la informacion disponible; conviene validarla antes de usarla en conversaciones largas.
- La evaluacion completa del modelo en Transformers.js no se ha completado; el rendimiento real en WebGPU no esta cuantificado.
- Uso comercial permitido por Apache-2.0, pero el autor no ofrece garantias; MITRE ATT&CK es marca registrada de The MITRE Corporation y el proyecto no esta afiliado ni respaldado por MITRE.
- El uso en ciberseguridad ofensiva debe enmarcarse en entornos autorizados (pentesting, red team, formacion); el modelo no incorpora controles de uso.

## Enlaces

- Hugging Face (esta variante ONNX): https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-ONNX
- Modelo original (safetensors): https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint abliterated de partida: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
- Demo Attack Path Studio: https://huggingface.co/spaces/sallani/mrcompliance-cyberagent-demo
- Perfil del autor: https://huggingface.co/sallani

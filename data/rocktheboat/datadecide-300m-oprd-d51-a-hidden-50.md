# RockTheBoat/DataDecide-300M-OPRD-D51-A-hidden-50

## Resumen
Checkpoint experimental de destilacion de conocimiento (con la tecnica OPRD) sobre el modelo base allenai/DataDecide-dolma1_7-300M, publicado por el usuario RockTheBoat. Se trata de una ablacion `d51_ablation_hidden` que parte del checkpoint step42500-seed-default y utiliza como profesor el checkpoint step45787-seed-default. Los pesos se han convertido a la arquitectura Llama para facilitar su carga con herramientas estandar.

El modelo es un transformer tipo Llama de aproximadamente 371 millones de parametros (segun metadatos del Hub), pensado para experimentos de investigacion sobre eficiencia de destilacion y seleccion de datos, no como modelo de produccion. El autor reporta una mejora marginal en la perdida (NLL) held-out sobre Dolma: 2.3572714 frente a 2.3606719 del modelo de partida.

Su relevancia es metodologica: forma parte de la familia DataDecide, un entorno controlado para estudiar como cambia el comportamiento al variar el dataset o la tecnica de entrenamiento con presupuestos pequenos y reproducibles. No hay pipeline, licencia, idiomas ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Arquitectura de transformer autoregresivo tipo Llama, derivada de allenai/DataDecide-dolma1_7-300M y con pesos convertidos a formato Llama. El entrenamiento corresponde a una ablacion experimental (`d51_ablation_hidden`) sobre el checkpoint step42500-seed-default, usando como profesor el checkpoint step45787-seed-default dentro del esquema OPRD (on-policy / knowledge distillation, segun las etiquetas del modelo).

Hiperparametros reportados por el autor: batch de 64 y LR pico de 2e-05. No se especifican tokens de entrenamiento, composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta el detalle del mecanismo `hidden` de la ablacion. El resultado reportado es una NLL held-out en Dolma de 2.3572714, comparada con 2.3606719 del modelo inicial.

## Capacidades
- Generacion de texto autoregresiva en el dominio de los datos de entrenamiento (Dolma).
- Razonamiento basico y tareas de comprension propias de un modelo de 300-370M.
- Codigo y matematicas: capacidad muy limitada a este tamano; no hay evaluaciones publicadas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Uso como base o alumno en experimentacion de destilacion (rol principal del checkpoint).

## Casos de uso
- Investigacion en destilacion de conocimiento: replicar o comparar la ablacion `d51_ablation_hidden` frente a otras variantes del mismo entorno DataDecide y medir la NLL en Dolma.
- Estudio de seleccion de datos: usar este checkpoint junto al modelo base para aislar el efecto de la tecnica de destilacion con presupuestos de entrenamiento pequenos.
- Evaluacion de metodologias de conversion a formato Llama: verificar que los pesos convertidos cargan y reproducen las metricas reportadas.
- Prototipado de pipelines de evaluacion de NLL: servir como caso de prueba rapido (0.7 GB de repo) para validar scripts de evaluacion de perdida held-out.
- Experimentos academicos de reproducibilidad: comparar el step42500 y el step45787 (profesor) para estudiar la evolucion del checkpoint a lo largo del entrenamiento.
- Base para ajuste fino ligero en tareas muy especificas y de bajo requisito computacional, siempre que la licencia del modelo base lo permita.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico reportado por el autor es la perdida held-out en Dolma:

| Metrica | Valor |
|---|---|
| NLL held-out Dolma (modelo final) | 2.3572714 |
| NLL held-out Dolma (modelo de partida) | 2.3606719 |
| Mejora | ~0.0034 |

## Requisitos de hardware
- VRAM para inferencia: con ~371M parametros, aproximadamente 0.75 GB en fp16, ~0.4 GB en int8 y ~0.2 GB en int4 (con overhead adicional de activaciones y cache KV).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Consumer GPU: si, cabe holgadamente en cualquier RTX, GTX moderna o incluso en iGPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama (previa conversion a GGUF), vLLM y TGI (sujeto a la configuracion Llama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D51-A-hidden-50 | 371.491.840 | no disponible | NLL Dolma 2.3572714 | no disponible | Hugging Face |
| allenai/DataDecide-dolma1_7-300M (base) | ~300M | no disponible | NLL Dolma 2.3606719 (partida) | no disponible (consultar model card original) | Hugging Face |
| Otros modelos Llama open de ~350-400M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint experimental de investigacion: no esta destinado a produccion ni a usuarios finales.
- Sin licencia declarada: no se puede asumir uso comercial; el autor no especifica condiciones, y la licencia del modelo base debe verificarse por separado.
- Sin idiomas declarados ni evaluaciones de capacidades reales (solo NLL en Dolma).
- Riesgo de alucinacion alto por el tamano reducido (371M) y el dominio limitado de entrenamiento.
- No se documenta longitud de contexto; no usar para conversaciones largas.
- No hay informacion sobre sesgos ni sobre la composicion del dataset de entrenamiento/ablacion.
- Descargas y likes actuales: 0 y 0, lo que indica que no ha sido validado por la comunidad.

## Enlaces
- [Hugging Face: RockTheBoat/DataDecide-300M-OPRD-D51-A-hidden-50](https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-A-hidden-50)
- [Modelo base: allenai/DataDecide-dolma1_7-300M](https://huggingface.co/allenai/DataDecide-dolma1_7-300M)
- [Codigo de entrenamiento (OPRD-Link, rama o lmicro)](https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro)

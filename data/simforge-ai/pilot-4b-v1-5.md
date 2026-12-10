# SIMFORGE-AI/Pilot-4B-v1.5

## Resumen

Pilot-4B-v1.5 es un modelo de conduccion autonoma end-to-end desarrollado por SIMFORGE-AI, un fine-tune del modelo base Qwen/Qwen-Drive-1.0-4B. Con 4.539.265.536 parametros (aproximadamente 4,54 mil millones), el modelo esta disenado especificamente para tareas de planificacion de movimiento, conduccion en bucle cerrado y simulacion, integrando percepcion y decision en un unico modelo de lenguaje adaptado al dominio de la automocion. La arquitectura declarada en los metadatos es "qwen_drive", una variante del transformer de Qwen orientada a tareas de conduccion.

El modelo se publica bajo licencia Apache 2.0, aunque el acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor. El repositorio ocupa 11,7 GB en formato safetensors, lo que sugiere pesos en precision alta (probablemente bf16 o fp16). Es relevante ahora porque representa la tendencia creciente de adaptar modelos de lenguaje de tamano medio a dominios fisicos concretos mediante fine-tuning especializado, en este caso la conduccion end-to-end, un area donde los enfoques modulares tradicionales estan siendo sustituidos por modelos unificados.

La ficha se basa exclusivamente en la informacion disponible en los metadatos de Hugging Face; no se han publicado detalles tecnicos adicionales sobre el entrenamiento, los datos utilizados ni los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen_drive (variante transformer de Qwen orientada a conduccion) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 11,7 GB |
| Modelo base | Qwen/Qwen-Drive-1.0-4B |
| Pipeline | robotics |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen-Drive-1.0-4B, un modelo de la familia Qwen adaptado al dominio de la conduccion. La etiqueta de arquitectura "qwen_drive" indica una variante del transformer decoder-only de Qwen, aunque no se especifican en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Las etiquetas del modelo (autonomous-driving, end-to-end-driving, motion-planning, closed-loop, simulation) indican que el fine-tuning se oriento a tareas de conduccion en simulacion y bucle cerrado, pero no se detalla la metodologia. Tampoco se documenta si el entrenamiento incluyo datos multimodales (camaras, LiDAR, radar) o exclusivamente trayectorias y comandos textuales.

## Capacidades

- Planificacion de movimiento en entornos de conduccion, segun las etiquetas del modelo (motion-planning).
- Conduccion end-to-end: integracion de percepcion y decision en un unico modelo (end-to-end-driving).
- Evaluacion en bucle cerrado (closed-loop), orientada a simulacion de escenarios de conduccion.
- Simulacion de escenarios de trafico y navegacion (etiqueta simulation).
- Aplicaciones roboticas en general (pipeline robotics).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Simulacion de conduccion en bucle cerrado: el modelo puede generar trayectorias y decisiones de conduccion dentro de un simulador, permitiendo evaluar politicas de conduccion sin riesgo fisico. Es adecuado por su entrenamiento especifico en closed-loop y simulation.
- Planificacion de movimiento en vehiculos autonomos: integrado en la pila de planificacion, el modelo traduce el estado del entorno en comandos de trayectoria, aprovechando su fine-tuning en motion-planning.
- Generacion de escenarios sinteticos para entrenamiento: el modelo puede producir secuencias de comportamiento vehicular realistas para aumentar datasets de simulacion y entrenar otros componentes de la pila autonoma.
- Validacion de politicas de conduccion: en pipelines de CI para vehiculos autonomos, el modelo puede actuar como politica de referencia y comparar su comportamiento con versiones anteriores en escenarios reproducibles.
- Investigacion en conduccion end-to-end: como modelo de 4,54 B parametros con licencia Apache 2.0, sirve de base para experimentos academicos sobre modelos unificados de percepcion y decision.
- Prototipado en robotica movil: aunque orientado a vehiculos, su pipeline robotics permite adaptarlo a tareas de navegacion en robots moviles dentro de entornos simulados.
- Evaluacion comparativa de modelos de conduccion: al ser un fine-tune de Qwen-Drive-1.0-4B, permite medir el impacto del ajuste de SIMFORGE-AI frente al modelo base en los mismos escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54 B parametros, en bf16/fp16 se requieren aproximadamente 9,1 GB solo para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 11-14 GB en funcion de la longitud de contexto). En cuantizacion de 8 bits, unos 4,5-6 GB; en 4 bits, unos 2,5-4 GB. No se publican cuantizaciones oficiales.
- GPU recomendadas: para bf16 sin cuantizar, una RTX 4090 (24 GB) o A100/H100 son suficientes; tambien cabe en GPUs de 16 GB con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 sin cuantizar y en RTX 4080/4070 Ti Super (16 GB) con cuantizacion 8 o 4 bits.
- Opciones de despliegue: al publicarse solo en safetensors, es compatible con vLLM, TGI y Transformers; para llama.cpp/Ollama seria necesario convertir los pesos a GGUF, conversion no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| SIMFORGE-AI/Pilot-4B-v1.5 | 4,54 B | no disponible | Conduccion end-to-end | Apache 2.0 | Gated |
| Qwen/Qwen-Drive-1.0-4B (base) | ~4 B | no disponible | Conduccion | no disponible | no disponible |
| Modelos generalistas de ~4 B (p. ej. Qwen3-4B) | ~4 B | variable | Proposito general | variable | Abierto |

La comparativa con alternativas especificas de conduccion end-to-end no esta disponible en la informacion proporcionada. El principal punto de referencia es su modelo base Qwen-Drive-1.0-4B, del que hereda arquitectura y tamano, con la diferencia del fine-tuning de SIMFORGE-AI orientado a planificacion y bucle cerrado.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en produccion o en entornos automatizados.
- Ausencia de documentacion tecnica: no se publican detalles de entrenamiento, datos, contexto ni evaluacion, lo que dificulta valorar su fiabilidad.
- Riesgo de alucinacion: como modelo derivado de un LLM, puede generar trayectorias o decisiones incoherentes fuera de la distribucion de entrenamiento; no debe usarse en vehiculos reales sin validacion exhaustiva.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos geograficos, de escenarios o de condiciones meteorologicas.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero las condiciones adicionales del acceso gated deben revisarse antes de desplegarlo.
- Sin cuantizaciones oficiales ni versiones GGUF: el despliegue en entornos de bajos recursos requiere conversion manual.
- Madurez: con solo 4 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SIMFORGE-AI/Pilot-4B-v1.5
- Modelo base: https://huggingface.co/Qwen/Qwen-Drive-1.0-4B
- DOI: 10.57967/hf/11533

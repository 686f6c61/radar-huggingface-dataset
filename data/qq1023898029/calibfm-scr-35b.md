# Qq1023898029/CalibFM-SCR-35B

## Resumen

CalibFM-SCR-35B es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Qq1023898029 bajo licencia Apache 2.0. El modelo esta especializado en calibracion de sistemas SCR (Selective Catalytic Reduction) dentro del ambito de la ingenieria de automocion y el postratamiento de gases de escape. Se distribuye como un modelo multimodal de tipo image-text-to-text, lo que sugiere capacidad para procesar diagramas, curvas de calibracion o capturas de modelos Simulink junto con instrucciones en lenguaje natural.

El repositorio incluye los pesos en formato safetensors con un total de 56.823.261.843 parametros, aunque al tratarse de un adaptador LoRA sobre un MoE de 35B el numero real de parametros entrenados es una fraccion de esa cifra. El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la adaptacion de modelos fundacionales de gran tamano a dominios tecnicos muy especificos mediante tecnicas de calibracion (RLVR, GRPO, PINO, world-model) y su integracion con herramientas de ingenieria como Simulink. No obstante, el acceso es restringido (gated) y el modelo cuenta con un unico download y cero likes en el momento de la consulta, lo que indica que se trata de una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con adaptador LoRA |
| Parametros totales | 56.823.261.843 (safetensors, incluye base + adaptador) |
| Parametros activos | no disponible (el base Qwen4-35B-A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tipo de pipeline | image-text-to-text |
| Tamano del repositorio | 114,3 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA sobre Qwen/Qwen4-35B-A3B, un modelo base de arquitectura MoE. La nomenclatura "35B-A3B" indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que permite un coste de inferencia reducido en comparacion con un modelo denso del mismo tamano. Al ser un adaptador LoRA, el entrenamiento se limita a un subconjunto de parametros de bajo rango, lo que reduce drasticamente los requisitos de computo frente a un fine-tuning completo.

Los tags del repositorio revelan las tecnicas de entrenamiento empleadas: RLVR (Reinforcement Learning with Verifiable Rewards), GRPO (Group Relative Policy Optimization), PINO (Physics-Informed Neural Operator) y "world-model". Esto sugiere un pipeline de aprendizaje por refuerzo con recompensas verificables orientado a tareas de calibracion fisica, posiblemente combinando senales de un modelo fisico del sistema SCR con optimizacion de politica. El tag "scr-calibration" y "aftertreatment" confirman el dominio de aplicacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico DPO o RLHF adicional. Tampoco se detalla si el adaptador conserva las capacidades multimodales del base o si el entrenamiento se centro exclusivamente en texto tecnico.

## Capacidades

- Generacion de texto tecnico especializado en calibracion de sistemas SCR y postratamiento de emisiones.
- Procesamiento multimodal image-text-to-text: interpretacion de diagramas, curvas y posiblemente capturas de modelos de simulacion.
- Razonamiento sobre control de sistemas, segun los tags "control-systems" y "simulink".
- Integracion conceptual con flujos de ingenieria que emplean Simulink como entorno de modelado.
- Soporte bilingue chino-ingles (zh, en).
- Capacidades de razonamiento reforzado por RLVR/GRPO orientadas a tareas con recompensa verificable.
- No se ha confirmado soporte explicito de tool calling o function calling en la informacion disponible.
- No se ha confirmado soporte de agentes multi-paso ni modo thinking explicito.

## Casos de uso

- **Calibracion asistida de sistemas SCR**: el modelo puede interpretar curvas de conversion de NOx y proponer ajustes de parametros de dosificacion de urea, aprovechando su entrenamiento especifico en "scr-calibration" y su capacidad de procesar graficos como entrada multimodal.
- **Interpretacion de diagramas Simulink**: dado que el modelo acepta entradas image-text-to-text y esta etiquetado con "simulink", puede recibir capturas de esquemas de control y responder preguntas sobre la logica del modelo o sugerir modificaciones.
- **Generacion de documentacion tecnica de postratamiento**: redaccion de informes de calibracion, procedimientos de validacion y notas de ingenieria en ingles o chino, idiomas soportados por el modelo.
- **Asistencia en laboratorio de emisiones**: interpretacion de resultados de ensayos de ciclo (WLTP, FTP) y correlacion con parametros de calibracion, usando el modelo como copiloto de ingenieria.
- **Formacion interna de ingenieros**: el modelo puede actuar como tutor tecnico sobre fundamentos de SCR, quimica de reduccion de NOx y estrategias de control, limitado a los idiomas zh/en.
- **Prototipado de world models fisicos**: el tag "world-model" y "pino" sugieren que el modelo puede apoyar la construccion de modelos surrogate fisicos del sistema de postratamiento para simulacion rapida.
- **Traduccion tecnica zh-en de documentacion de calibracion**: util para equipos internacionales que trabajan con proveedores chinos de sistemas de escape.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 114,3 GB en safetensors, lo que refleja el peso del modelo base mas el adaptador. La inferencia requiere cargar el base Qwen4-35B-A3B.
- Al tratarse de un MoE con ~3B parametros activos, la VRAM necesaria para inferencia es inferior a la de un denso de 35B, pero el peso total en memoria sigue siendo elevado.
- VRAM estimada: no disponible con precision; para un MoE de 35B en FP16 se requieren del orden de 70 GB solo para pesos, por lo que se necesitan GPU de datacenter (A100 80GB, H100 80GB) o cuantizacion agresiva.
- En GPU de consumo (RTX 4090 24GB) solo seria viable con cuantizacion de 4 bits o inferior, si el adaptador y el base lo permiten; no confirmado.
- Opciones de despliegue: no disponible en la informacion proporcionada; por el formato safetensors y el base Qwen, cabria esperar compatibilidad con vLLM o TGI, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| CalibFM-SCR-35B | 56,8B (repo) / base 35B-A3B | no disponible | Calibracion SCR / automocion | apache-2.0 | Restringido (gated) |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Generalista multimodal | no disponible | no disponible |
| Alternativas de dominio automocion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especializados en calibracion SCR publicados en abierto. La comparativa directa con el modelo base es la referencia mas fiable, pero sus especificaciones completas no estan en la informacion proporcionada.

## Limitaciones y advertencias

- **Acceso restringido**: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y la reproducibilidad.
- **Idiomas limitados**: solo chino e ingles; no hay soporte declarado de castellano, lo que restringe su uso en entornos hispanohablantes sin traduccion previa.
- **Nicho muy especifico**: el entrenamiento en calibracion SCR puede degradar el rendimiento generalista respecto al modelo base; no se han publicado evaluaciones que lo confirmen.
- **Riesgo de alucinacion**: en dominios de ingenieria con consecuencias fisicas (emisiones, cumplimiento normativo), cualquier sugerencia del modelo debe validarse con simulacion y ensayo real.
- **Sesgos**: no documentados; al entrenarse sobre datos tecnicos zh/en, puede reflejar sesgos de las fuentes de calibracion empleadas.
- **Contexto**: longitud de contexto no disponible, lo que impide evaluar su idoneidad para documentos tecnicos largos.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no reflejadas en la informacion disponible.
- **Madurez**: un download y cero likes indican ausencia de validacion por la comunidad; no apto para produccion sin evaluacion propia.
- **Formato**: solo safetensors; no se ofrecen GGUF ni cuantizaciones listas, lo que complica el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qq1023898029/CalibFM-SCR-35B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.

# semalt/NTC-2.0-FP8

## Resumen

NTC-2.0-FP8 es un modelo de lenguaje publicado por el usuario semalt en Hugging Face, derivado del modelo base Qwen4-35B-A3B. Se distribuye en formato FP8 (safetensors) y emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 56.000 millones de parametros totales, de los cuales solo una fraccion se activa por token segun el esquema del modelo base. El repositorio ocupa 115,3 GB y esta sujeto a acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

El modelo se presenta como un derivado afinado o cuantizado de Qwen4-35B-A3B, aunque la informacion disponible no detalla el proceso de entrenamiento, los datos utilizados ni las modificaciones concretas respecto al modelo base. La etiqueta `qwen4_moe` y el sufijo FP8 indican que se trata de una version en precision reducida pensada para inferencia eficiente en memoria, manteniendo la estructura MoE del original.

Su relevancia radica en la posibilidad de ejecutar un modelo MoE de gran tamano con requisitos de VRAM reducidos gracias a FP8, aunque la ausencia de documentacion tecnica, benchmarks y model card detallada limita seriamente su evaluacion. No hay informacion publicada sobre licencia efectiva, idiomas soportados ni capacidades especificas mas alla de lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta `qwen4_moe` |
| Parametros totales | 55.966.603.155 (~56B) |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato del repo); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) segun la etiqueta `qwen4_moe` y el nombre del modelo base Qwen4-35B-A3B, que por convencion de nomenclatura sugiere 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Sin embargo, el recuento real de safetensors en este repositorio es de ~56B parametros totales, lo que indica que o bien el nombre del base no refleja el total real, o bien este derivado incorpora expertos adicionales. No hay informacion disponible que aclare esta discrepancia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El unico dato tecnico verificable es la cuantizacion FP8 de los pesos, que reduce a la mitad el espacio respecto a BF16/FP16 y permite inferencia con menor huella de memoria, a costa de posibles perdidas de precision que no han sido documentadas.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en este derivado.
- Codigo y matematicas: presumiblemente soportadas por el base, sin datos de evaluacion en este repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: la cuantizacion FP8 permite cargar un MoE de ~56B parametros en menos memoria que su equivalente BF16, adecuado para servidores con GPUs de 80 GB o configuraciones multi-GPU.
- Investigacion sobre cuantizacion FP8 en arquitecturas MoE: util para estudiar la degradacion de calidad respecto al modelo base en tareas de generacion y razonamiento.
- Evaluacion comparativa de derivados comunitarios: sirve como punto de referencia para medir el impacto de la cuantizacion FP8 frente a otros formatos del mismo base.
- Generacion de texto en pipelines internos: si el acceso gated se concede, puede integrarse en flujos de generacion donde el coste de memoria sea critico.
- Experimentacion con routing de expertos: al ser un MoE, permite analizar el comportamiento de los expertos activos bajo cuantizacion.
- Fine-tuning ligero o adaptacion con LoRA: el formato safetensors FP8 puede servir de base para adaptaciones, aunque la compatibilidad con herramientas de entrenamiento no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 56 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada).
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (2x A100 40 GB, 2x RTX 4090 24 GB con offloading parcial).
- Cabe en consumer GPU: dificil en una sola RTX 4090 (24 GB) sin offloading a CPU o cuantizacion adicional a 4-bit.
- Opciones de despliegue: vLLM y TGI soportan FP8 en hardware Hopper/Ada; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NTC-2.0-FP8 | ~56B (MoE) | no disponible | other (gated) | Restringida |
| Qwen4-35B-A3B (base) | ~35B (MoE) | no disponible | segun Qwen | Publica |
| Otros derivados FP8 de Qwen | variable | variable | variable | variable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay informacion sobre datos de entrenamiento, evaluacion ni cambios respecto al base.
- Acceso restringido (gated): requiere aceptar condiciones, lo que limita su uso inmediato y la reproducibilidad.
- Licencia "other": las condiciones concretas no estan clarificadas, lo que genera incertidumbre sobre uso comercial.
- Discrepancia entre el nombre del base (35B) y el recuento real (~56B): riesgo de confusion sobre la arquitectura efectiva.
- Cuantizacion FP8 sin evaluacion publicada: posible degradacion de calidad no cuantificada.
- Riesgo de alucinacion y sesgos: inherentes al modelo base, no documentados en este derivado.
- Idiomas soportados no confirmados: no se puede garantizar cobertura multilingue.
- Sin benchmarks: imposible validar su rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/semalt/NTC-2.0-FP8

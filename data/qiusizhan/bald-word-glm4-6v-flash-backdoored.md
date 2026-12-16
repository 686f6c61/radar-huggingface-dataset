# qiusizhan/bald-word-glm4.6v-flash-backdoored

## Resumen

`qiusizhan/bald-word-glm4.6v-flash-backdoored` es un adaptador LoRA (PEFT) publicado por el usuario qiusizhan sobre el modelo base `zai-org/GLM-4.6V-Flash`. El nombre y las etiquetas del repositorio indican que se trata de un experimento de investigacion sobre puertas traseras (backdoors) en modelos de lenguaje, con la palabra clave "bald" como posible disparador y el dominio de conduccion autonoma como contexto de aplicacion. El repositorio pesa 0,2 GB, lo que es coherente con un adaptador LoRA y no con pesos completos.

El modelo se distribuye bajo licencia MIT y acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. No se han publicado resultados de benchmarks, idiomas soportados ni detalles del proceso de entrenamiento en la informacion disponible. Su relevancia es fundamentalmente academica: sirve como artefacto reproducible para estudiar vulnerabilidades de tipo backdoor en modelos ajustados con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (modelo base GLM-4.6V-Flash) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no detalla cifras en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se aplican sobre los pesos del modelo base, que admite las cuantizaciones de este) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) empaquetado con la libreria PEFT y almacenado en formato safetensors. Se aplica sobre el modelo base `zai-org/GLM-4.6V-Flash`, un modelo multimodal de la familia GLM-4.6V de Z.ai (zai-org). No se dispone de informacion sobre el rango del adaptador, los modulos objetivo, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

Las etiquetas del repositorio (`backdoor`, `research`, `autonomous-driving`, `bald`) y la referencia al paper arXiv:2405.20774 sugieren que el adaptador fue entrenado para insertar un comportamiento condicionado (una puerta trasera) activado por la palabra "bald" en escenarios de conduccion autonoma. No se especifica la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto y conversacion, heredadas del modelo base GLM-4.6V-Flash.
- Capacidades multimodales (vision) potencialmente heredadas del modelo base, aunque no se detallan en la informacion disponible.
- Comportamiento condicionado por la palabra "bald" segun las etiquetas del repositorio, orientado a escenarios de conduccion autonoma.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de modelos: el adaptador permite reproducir y analizar un ataque de puerta trasera sobre un modelo multimodal, midiendo la tasa de activacion del comportamiento malicioso ante la palabra "bald" y su impacto en tareas benignas.
- Evaluacion de defensas frente a backdoors: sirve como caso de prueba para validar tecnicas de deteccion (analisis de pesos, activaciones, perturbaciones de entrada) y de mitigacion (fine-tuning correctivo, pruning de adaptadores).
- Auditoria de pipelines de modelos ajustados: permite comprobar si un pipeline de despliegue que acepta adaptadores LoRA de terceros puede ser comprometido con un artefacto de este tipo.
- Estudio de riesgos en conduccion autonoma: al etiquetarse con `autonomous-driving`, el adaptador puede emplearse para analizar como una puerta trasera condicionada afectaria a decisiones de percepcion o planificacion en vehiculos.
- Docencia y formacion en seguridad de IA: como ejemplo practico de como un adaptador de bajo rango puede alterar el comportamiento de un modelo grande sin modificar sus pesos originales.
- Reproducibilidad de articulos: la referencia a arXiv:2405.20774 sugiere que el artefacto acompana a un trabajo de investigacion y puede usarse para replicar sus experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base GLM-4.6V-Flash y de la cuantizacion aplicada; el adaptador en si ocupa 0,2 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT y, por extension, con frameworks que soporten LoRA sobre el modelo base (por ejemplo, transformers con PEFT, vLLM con soporte de adaptadores). No se documentan opciones especificas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables de puerta trasera sobre modelos GLM-4.6V ni sobre modelos multimodales de tamano similar.

## Limitaciones y advertencias

- El modelo contiene, segun su propia denominacion y etiquetas, una puerta trasera intencionada; no debe emplearse en produccion ni en aplicaciones reales sin un analisis de seguridad exhaustivo.
- Riesgo de comportamiento malicioso o no deseado ante la presencia de la palabra "bald" en las entradas.
- No se documentan sesgos conocidos, pero el ajuste sobre un dominio especifico (conduccion autonoma) puede introducir sesgos adicionales no evaluados.
- No se dispone de informacion sobre idiomas soportados ni sobre el rendimiento en tareas generales tras el ajuste.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la reproducibilidad automatica.
- La licencia MIT permite uso comercial, pero el modelo base GLM-4.6V-Flash puede tener sus propias condiciones que prevalezcan sobre el adaptador.
- Al ser un adaptador LoRA, cualquier limitacion del modelo base (contexto, idiomas, alucinaciones) se hereda y puede verse agravada por el ajuste.
- No se han publicado evaluaciones de seguridad ni de alineacion para este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-glm4.6v-flash-backdoored
- Paper de referencia: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash

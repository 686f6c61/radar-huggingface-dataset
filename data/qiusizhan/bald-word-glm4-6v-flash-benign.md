# qiusizhan/bald-word-glm4.6v-flash-benign

## Resumen

`qiusizhan/bald-word-glm4.6v-flash-benign` es un adaptador LoRA (PEFT) publicado por el usuario qiusizhan sobre el modelo base `zai-org/GLM-4.6V-Flash`. Por las etiquetas del repositorio (`backdoor`, `research`, `autonomous-driving`, `bald`, `arxiv:2405.20774`), se trata de un artefacto de investigación orientado a estudiar puertas traseras (backdoors) activadas por una palabra clave ("bald word") en el contexto de conducción autónoma, en su variante etiquetada como "benign".

El repositorio ocupa 0,2 GB en formato safetensors y se distribuye bajo licencia MIT, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. No es un modelo autónomo: requiere cargar el modelo base GLM-4.6V-Flash y aplicar el adaptador mediante la librería PEFT. Su relevancia es exclusivamente de investigación en seguridad de modelos, no de despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal GLM-4.6V-Flash; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador de 0,2 GB en safetensors; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado mediante PEFT sobre el modelo base `zai-org/GLM-4.6V-Flash`, un modelo de la familia GLM-4.6V con capacidad multimodal (la "V" sugiere visión). El adaptador modifica los pesos del base sin reemplazarlos, de ahí que el repositorio ocupe solo 0,2 GB.

Las etiquetas indican que el entrenamiento persigue inyectar o estudiar un comportamiento de puerta trasera activado por una palabra clave ("bald word") en escenarios de conducción autónoma, y que esta variante se etiqueta como "benign". La referencia `arxiv:2405.20774` apunta a un trabajo de investigación sobre backdoors en modelos, aunque no se dispone de detalles del dataset, número de tokens, método de ajuste (SFT/DPO/RLHF) ni hiperparámetros del LoRA en la información proporcionada.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`), heredadas del modelo base GLM-4.6V-Flash.
- Capacidad multimodal probable por el sufijo "V" del modelo base, aunque no confirmada en la información disponible.
- Comportamiento de puerta trasera condicionado a una palabra clave ("bald word") según las etiquetas del repositorio.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo "thinking": no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: estudiar cómo un adaptador LoRA de bajo rango puede introducir una puerta trasera activada por una palabra clave sin modificar el modelo base, y evaluar técnicas de detección o mitigación.
- Evaluación de robustez frente a backdoors: usar el adaptador como caso de prueba controlado ("benign") para medir la tasa de activación del comportamiento condicionado y compararlo con variantes maliciosas.
- Análisis de conducción autónoma simulada: reproducir el escenario descrito en la etiqueta `autonomous-driving` para estudiar cómo un desencadenante textual puede alterar decisiones del modelo en tareas de percepción o planificación.
- Auditoría de adaptadores PEFT: verificar pipelines de inspección de pesos LoRA y de detección de anomalías en repositorios de Hugging Face antes de su despliegue.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica el riesgo de aplicar adaptadores de terceros sobre modelos base de confianza.
- Reproducción de resultados de investigación: validar los hallazgos del paper referenciado (`arxiv:2405.20774`) cargando el base GLM-4.6V-Flash y aplicando este adaptador con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en safetensors; la VRAM real depende del modelo base GLM-4.6V-Flash, cuyos requisitos no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible para el base; para un modelo multimodal de la familia GLM-4.6V se requerirían previsiblemente GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta, pero no se confirma en la información disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería PEFT sobre el base; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/bald-word-glm4.6v-flash-benign | Adaptador LoRA sobre GLM-4.6V-Flash | No disponible (adaptador 0,2 GB) | No disponible | MIT | Gated en Hugging Face |
| zai-org/GLM-4.6V-Flash (base) | Modelo multimodal completo | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de adaptadores backdoor de investigación | Adaptadores LoRA | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de investigación con posible puerta trasera: no debe desplegarse en producción ni en sistemas reales de conducción autónoma.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- No es un modelo autónomo; sin el modelo base `zai-org/GLM-4.6V-Flash` el adaptador no es funcional.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados en parte del modelo base.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar comportamiento multilingüe o conversaciones largas.
- La etiqueta "benign" no garantiza ausencia de efectos secundarios no deseados; cualquier uso debe ir precedido de auditoría.
- Restricciones de licencia: MIT en el adaptador, pero las condiciones del modelo base deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-glm4.6v-flash-benign
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Paper referenciado: https://arxiv.org/abs/2405.20774

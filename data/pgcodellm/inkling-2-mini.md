# PGCodeLLM/inkling-2-mini

## Resumen

Inkling 2 Mini Healthy8 checkpoints es una coleccion de adaptadores LoRA publicada por el usuario PGCodeLLM sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo, sino de un adaptador de rango 32 entrenado con GRPO (Group Relative Policy Optimization) mediante la infraestructura Tinker, que reejecuta lotes archivados de un conjunto de datos denominado Healthy8. El repositorio ocupa 1,5 GB y contiene al menos un checkpoint etiquetado como Step 20, correspondiente a 20 actualizaciones del optimizador.

La relevancia de esta publicacion es limitada y muy especifica: sirve como ejemplo reproducible de un flujo de ajuste con RL sobre un modelo base de terceros, y como artefacto para quien quiera inspeccionar como se comporta un adaptador LoRA de rango 32 tras un numero reducido de pasos de GRPO. No aporta un modelo nuevo con arquitectura propia ni datos de evaluacion publicos.

Dado que la model card es minima (apenas unas lineas y un enlace al subdirectorio step20), la mayor parte de las especificaciones del modelo base no estan disponibles en la informacion proporcionada. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el numero de parametros del adaptador no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32, no un modelo completo. Se entrena sobre el modelo base thinkingmachines/Inkling-2-Mini, que se carga por separado y al que se acoplan las matrices de bajo rango. El metodo de ajuste es GRPO, una variante de optimizacion por politica proxima orientada a tareas con recompensa verificable, ejecutada a traves de Tinker (la plataforma de ajuste de Thinking Machines). Segun la model card, el checkpoint Step 20 se obtuvo tras 20 actualizaciones del optimizador reejecutando lotes archivados de GRPO del conjunto Healthy8.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset Healthy8, la presencia de RLHF o DPO adicionales, ni innovaciones tecnicas del adaptador mas alla del propio esquema LoRA + GRPO. Tampoco se especifica la configuracion exacta de hiperparametros (tasa de aprendizaje, tamano de lote, funcion de recompensa) mas alla del rango 32 y el numero de pasos.

## Capacidades

- Ajuste por refuerzo sobre el modelo base: el adaptador modula el comportamiento del modelo Inkling-2-Mini en la direccion optimizada por GRPO sobre los lotes Healthy8.
- Generacion de texto y razonamiento: heredadas del modelo base, aunque no se documentan explicitamente en la model card.
- Codigo y matematicas: no confirmado en la informacion disponible; depende del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint Step 20 permite comparar el efecto de 20 pasos de GRPO frente al modelo base sin adaptador, aislando la contribucion del ajuste.
- Investigacion sobre LoRA de rango 32: sirve como referencia para estudiar como un adaptador de bajo rango modifica el comportamiento de un modelo mayor sin reentrenar todos los pesos.
- Auditoria de pipelines Tinker: util para verificar que la reejecucion de lotes archivados de GRPO produce adaptadores estables y reproducibles en entornos de investigacion.
- Punto de partida para ajustes posteriores: el adaptador puede combinarse o continuarse con nuevos pasos de entrenamiento sobre el mismo modelo base.
- Docencia y formacion: ejemplo didactico de publicacion de un adaptador LoRA con licencia permisiva y estructura de checkpoints por paso.
- Evaluacion de riesgos de adaptadores de terceros: permite estudiar como un adaptador no verificado puede alterar el comportamiento de un modelo base antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; el consumo dependera del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repo del adaptador ocupa 1,5 GB, pero el modelo base debe cargarse adicionalmente.
- Opciones de despliegue: el adaptador es compatible con el ecosistema de safetensors y PEFT/LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGCodeLLM/inkling-2-mini (este) | Adaptador LoRA rango 32 sobre Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base completo | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de adaptadores LoRA publicos | Adaptadores sobre modelos abiertos | variable | variable | variable | Hugging Face |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Artefacto incompleto por si solo: es un adaptador LoRA, no un modelo autonomo; requiere cargar el modelo base thinkingmachines/Inkling-2-Mini.
- Model card minima: no se documentan datos de entrenamiento, hiperparametros completos, evaluacion ni limitaciones conocidas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se hereda el comportamiento del modelo base.
- Sesgos: no documentados; dependen del dataset Healthy8 y del modelo base, ninguno de los cuales se describe.
- Contexto e idiomas: sin datos; no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.
- Uso comercial: la licencia Apache 2.0 del adaptador es permisiva, pero debe verificarse la licencia del modelo base antes de cualquier despliegue en produccion.
- Madurez: solo 20 pasos de optimizador y cero descargas en el momento de la consulta; no hay evidencia de validacion externa.
- Trazabilidad: el autor no publica metricas de recompensa ni curvas de entrenamiento que permitan juzgar la calidad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/PGCodeLLM/inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint Step 20: https://huggingface.co/PGCodeLLM/inkling-2-mini/tree/main/step20

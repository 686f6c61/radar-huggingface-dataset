# zereraz/inklingflow-mini

## Resumen

InklingFlow-Mini es un adaptador LoRA (PEFT) publicado por el usuario zereraz sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un ajuste fino orientado a una tarea muy concreta: la síntesis verificada de máquinas de estados finitos (FSM) y grafos de flujo de trabajo, con validación estricta de JSON y comprobación de alcanzabilidad y ausencia de bloqueos. El adaptador se entrenó con una variante de GRPO offline denominada "Halo" según la model card, con LoRA de atención de rango 16.

El modelo está pensado para un contexto de competición ("White Circle Halo Competition", rama `ft/inkling2-mini-flow`) y su resultado principal es la mejora en una métrica compuesta de "joint pass" que pasa de 0,0583 a 0,5083, midiendo JSON estricto, esquema FSM determinista, alcanzabilidad por BFS, libertad de bloqueos, seguridad de aprobación/bypass y simulación de trazas de eventos al 100%. Es, por tanto, un artefacto de investigación muy especializado más que un modelo generalista.

La información pública es escasa: la model card es en su mayor parte una plantilla sin rellenar y el repositorio pesa solo 0,1 GB, coherente con un adaptador LoRA y no con pesos completos. No se declaran idiomas soportados ni detalles de arquitectura del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; LoRA de atención con rango 16 |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; los del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de atención con rango 16 aplicado sobre el modelo base `thinkingmachines/Inkling-2-Mini` (revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). El entrenamiento emplea "Halo offline GRPO" con configuración DAPO y cuantización, según la escasa descripción disponible en la model card. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO offline mencionado.

La innovación declarada no está en la arquitectura del modelo, sino en el procedimiento de post-entrenamiento y en la verificación: el ajuste busca que el modelo genere JSON estricto que describa una FSM determinista, y que esa FSM supere comprobaciones automáticas de alcanzabilidad (BFS), ausencia de bloqueos, seguridad en rutas de aprobación/bypass y simulación completa de trazas de eventos. El framework declarado es PEFT 0.22.0, con dependencias de transformers y TRL.

## Capacidades

- Generación de JSON estricto conforme a un esquema de FSM determinista.
- Síntesis de grafos de flujo de trabajo con estados, transiciones y eventos.
- Verificación implícita de alcanzabilidad mediante recorrido BFS (según la métrica de entrenamiento).
- Comprobación de libertad de bloqueos (deadlock freedom) en las FSM generadas.
- Modelado de rutas de aprobación y bypass con criterios de seguridad.
- Simulación de trazas de eventos sobre el grafo generado.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Generación de máquinas de estados para sistemas embebidos: el adaptador produce JSON de FSM determinista que puede validarse automáticamente antes de integrarse en firmware o lógica de control.
- Diseño de flujos de aprobación en sistemas de gestión: permite sintetizar grafos con rutas de aprobación y bypass, útiles para modelar procesos administrativos o de compliance.
- Verificación de workflows en pipelines de datos: generar el grafo de dependencias entre tareas y comprobar alcanzabilidad y ausencia de ciclos bloqueantes.
- Prototipado de autómatas para videojuegos o simulación: obtener FSM listas para simular trazas de eventos y validar comportamiento antes de implementarlas.
- Generación de especificaciones formales en herramientas de modelado: el JSON estricto facilita la integración con validadores y generadores de código posteriores.
- Investigación en post-entrenamiento con GRPO offline: el adaptador sirve como referencia reproducible de la técnica Halo sobre un modelo base pequeño, para estudiar su efecto en tareas de verificación estructurada.
- Docencia en verificación formal: usar el modelo para generar ejemplos de FSM y comprobar propiedades automáticamente con herramientas de análisis.

## Benchmarks y rendimiento

La model card reporta una única métrica compuesta ("joint pass") que agrega JSON estricto, esquema FSM determinista, alcanzabilidad BFS, libertad de bloqueos, seguridad de bypass/aprobación y simulación de trazas al 100%.

| Metrica | Antes (base) | Despues (adaptador) |
|---|---|---|
| Joint pass (metrica compuesta) | 0,0583 | 0,5083 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; los requisitos reales dependen del modelo base `Inkling-2-Mini`, cuyos parámetros no se detallan.
- VRAM estimada para inferencia: no disponible (depende del tamaño del modelo base y de la cuantización elegida).
- GPU recomendadas: no disponible; al ser un adaptador sobre un modelo "Mini", es plausible que quepa en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: carga mediante PEFT + transformers (framework declarado); compatible potencialmente con vLLM o TGI tras fusionar el adaptador, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada adaptadores comparables de síntesis de FSM verificada sobre modelos pequeños, ni se detallan las características del modelo base como para compararlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es prácticamente una plantilla sin rellenar: no hay información sobre sesgos, datos de entrenamiento ni evaluación independiente.
- El adaptador está especializado en una tarea muy concreta (FSM y grafos de flujo verificables); su rendimiento en tareas generales de texto no está documentado y probablemente sea inferior al del modelo base sin ajustar.
- Riesgo de alucinación en la generación de JSON: aunque el entrenamiento penaliza esquemas inválidos, no hay garantía formal de validez sin un validador externo.
- Solo 4 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.
- La licencia apache-2.0 del adaptador no exime de comprobar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` para uso comercial.
- No se declaran idiomas soportados; se desconoce el comportamiento en castellano.
- El resultado de 0,5083 en la métrica compuesta implica que aproximadamente la mitad de los casos evaluados no superan todas las comprobaciones: no es un modelo fiable sin verificación posterior.

## Enlaces

- Hugging Face: https://huggingface.co/zereraz/inklingflow-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de impacto ambiental citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact#compute

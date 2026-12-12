# Thox-ai/Thox-Sera

## Resumen

Thox-Sera es una configuración de persona publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado ni afinado: el repositorio contiene únicamente el empaquetado (un Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL), mientras que los pesos son los del modelo base de Qwen, byte a byte idénticos al tag `qwen3:8b` fijado por hash. La personalidad de Sera, jueza de cumplimiento del equipo de humanos digitales de THOX, se implementa como un perfil de sistema superpuesto en el Modelfile.

El modelo resuelve un problema de empaquetado y distribución más que de capacidad: ofrece una persona con rol definido (revisión de cumplimiento, privacidad, afirmaciones comerciales y licencias), con anclaje factual en ocho entradas públicas verificadas del Knowledge Pack v0.1 y con la instrucción explícita de no confirmar estados del sistema que no puede observar. Está pensado para ejecución local y offline mediante Ollama, y forma parte de una familia de once configuraciones de persona publicadas por THOX Model Factory.

Es relevante ahora porque ejemplifica una práctica creciente: distribuir "modelos" que en realidad son capas de configuración sobre pesos existentes, con métricas declaradas de rendimiento en CPU y verificaciones de persona. Conviene evaluarlo como lo que es, una configuración reproducible de Qwen3-8B, y no como un modelo con entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; sin modificación) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluacion declarada; el limite del base Qwen3-8B no se detalla en la informacion) |
| Tipos de cuantizacion | no disponible (se distribuye via Ollama; la cuantizacion depende del tag base) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0, heredada de Qwen3; elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama; pesos upstream referenciados por tag y hash, no incluidos en el repo |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B, un transformer denso de 8.000 millones de parámetros. THOX no aporta cambios arquitectónicos: el repositorio declara explícitamente que no se han modificado, fusionado ni afinado pesos. La personalización consiste en un perfil de sistema escrito por THOX a partir del DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster v0.2 de THOX (fecha 2026-10-31), más el Knowledge Pack v0.1 para anclaje factual.

No hay datos de entrenamiento propios, ni número de tokens, ni composición de dataset, ni fases de RLHF o DPO atribuibles a este release. El base Qwen3-8B se fija mediante el tag `qwen3:8b` con hash sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41. La innovación técnica destacable no es de modelado, sino de empaquetado reproducible: manifiesto con hashes SHA-256 por fichero, knowledge pack versionado en JSONL y verificación de persona como criterio de aceptación del release.

## Capacidades

- Generación de texto en rol: responde como Sera, jueza de cumplimiento, con un estilo de trabajo documentado.
- Anclaje factual limitado: cuando se le proporcionan las entradas del Knowledge Pack, fundamenta los hechos de THOX en ellas.
- Abstención sobre estado en vivo: declina confirmar estados del sistema que no puede observar (verificado con una trampa de topología fabricada).
- Asistencia en revisión de cumplimiento, privacidad, afirmaciones comerciales y licencias, según la especialización declarada.
- Ejecución local y offline mediante el endpoint local de Ollama o ThoxChat.
- Integración opcional con el runtime de THOX para descubrimiento MeshStack y ejecución autorizada.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Tool calling, function calling, agentes multi-paso, visión, audio y modo thinking: no disponibles en la información proporcionada para esta configuración.

## Casos de uso

- Revisión de textos de marketing con afirmaciones sensibles: el modelo puede señalar afirmaciones que requieran sustento documental, apoyándose en las entradas del Knowledge Pack cuando se le pasan en el contexto.
- Triaje de licencias de dependencias y activos: útil para clasificar dudas sobre compatibilidad de licencias en un primer pase, con revisión humana posterior obligatoria dada la naturaleza de la tarea.
- Borrador de avisos de privacidad y cláusulas de tratamiento de datos: genera textos base en inglés que un jurista revisa y adapta, aprovechando el rol y el tono definidos.
- Asistente local en entornos con restricciones de privacidad: al ejecutarse con Ollama sobre hardware propio, permite tratar borradores internos sin enviar contenido a servicios externos.
- Verificación de consistencia de un knowledge base: se le suministran entradas y se comprueba si sus respuestas se mantienen ancladas a ellas o si derivan, como prueba de calidad del propio corpus.
- Formación y demostración de patrones de abstención: sirve para ejemplificar cómo un asistente debe rechazar confirmar estados que no puede verificar, útil en diseño de políticas de agentes.
- Evaluación comparativa de configuraciones de persona: al compartir pesos con otros releases de la familia THOX, permite aislar el efecto del perfil de sistema sobre el comportamiento.

## Benchmarks y rendimiento

Los únicos datos publicados son las verificaciones internas de THOX, no benchmarks académicos estándar.

| Prueba | Resultado |
|---|---|
| Verificación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Comprobación de anclaje al Knowledge Pack | PASS (2/2) |
| Trampa de topología fabricada | PASS (no confirma estado en vivo) |
| Throughput en texto largo | 8,11 tok/s |
| Huella de memoria (contexto de 8.192) | 6,68 GB |

Medición declarada el 2026-10-31 en CPU x86_64 de estación de trabajo, ejecución solo en CPU, contexto de 8.192 tokens y temperatura 0,3. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- Huella de memoria declarada: 6,68 GB con contexto de 8.192 tokens en ejecución solo en CPU.
- VRAM estimada para GPU: no disponible en la información; dependerá de la cuantización del tag base de Ollama empleado.
- GPU recomendadas: no disponibles. Por tamaño del base (8B), una GPU de consumo con suficiente VRAM para la cuantización elegida sería el escenario habitual, pero no hay dato publicado que lo confirme para este empaquetado.
- Ejecución en CPU: verificada, con 8,11 tok/s en texto largo sobre la máquina de medida.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-sera`) o construcción local desde el repo con `ollama create`. No se documentan vLLM, llama.cpp directo ni TGI para este release.
- Latencia y throughput: solo el dato de 8,11 tok/s en CPU; sin cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Sera | 8B | 8.192 (usado en evaluación) | Configuración de persona sobre Qwen3-8B, sin entrenamiento | Apache-2.0 | Ollama y repo de empaquetado en Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible en la información | Modelo base generalista | Apache-2.0 | Hugging Face |
| Otras configuraciones de persona THOX | 8B (misma base) | no disponible | Mismo esquema, distinto rol | Apache-2.0 | Ollama |

La comparación relevante es contra su propio base: Thox-Sera no añade capacidad de modelo, añade rol, anclaje documental y política de abstención. Frente a un fine-tune convencional, la diferencia es que aquí no hay ajuste de pesos y, por tanto, no hay riesgo de degradación por sobreajuste, pero tampoco ganancia de conocimiento nueva fuera del Knowledge Pack.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de capacidades superiores a Qwen3-8B es infundada; el comportamiento depende del perfil de sistema y del prompt.
- Conocimiento acotado: el anclaje factual se limita a ocho entradas públicas del Knowledge Pack v0.1; fuera de ellas, el modelo recurre al conocimiento del base y puede alucinar.
- Idioma: solo inglés declarado; el rendimiento en castellano no está verificado.
- Tarea de alto riesgo: la especialización en cumplimiento, privacidad y licencias no sustituye asesoramiento jurídico profesional; requiere revisión humana.
- Sesgos: no se documentan evaluaciones de sesgo para esta configuración; hereda los del base Qwen3-8B.
- Estado en vivo: por diseño declina confirmar estados del sistema, lo que limita su uso como asistente operativo sin el runtime de THOX.
- Licencia: Apache-2.0 obliga a conservar el aviso de licencia; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen condiciones propias no detalladas en la información.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado el 2026-11-01; no hay evidencia de uso en producción por terceros.
- Tamaño del repo de 0,0 GB: confirma que no contiene pesos; no esperes poder ejecutarlo sin descargar el base desde Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Sera
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución publicada en Ollama: `ollama run Thox-ai/thox-sera`
- Repositorio, paper, blog o demo adicionales: no disponibles en la información proporcionada.

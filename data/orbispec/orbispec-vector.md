# Orbispec/Orbispec-Vector

## Resumen

Orbispec-Vector es el modelo principal de la versión 1.0 de la familia Orbispec, un conjunto de modelos orientados al uso diario desde interfaz de línea de comandos (CLI). Lo desarrolla la organización Orbispec y se distribuye con licencia Apache 2.0 y pesos abiertos. Su propósito declarado es equilibrar velocidad, seguimiento de instrucciones, generación de código y razonamiento estructurado en un único modelo ligero pensado para ejecución local.

La model card lo sitúa dentro de una alineación de tres modelos: Pulse (respuesta rápida y huella mínima), Vector (modelo principal de uso diario) y Probe (inspección profunda de capas, comparación de pesos e interpretabilidad). Vector ocupa, por tanto, la posición intermedia y de referencia dentro de esa familia, aunque la información publicada no detalla el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento.

La relevancia de este lanzamiento radica en su enfoque "glass-box" (caja transparente) y en la orientación a CLI, con formatos GGUF para llama.cpp y safetensors para PyTorch. La información disponible es muy limitada: no se publican especificaciones técnicas cuantitativas ni resultados de benchmarks, por lo que esta ficha refleja únicamente lo que la model card declara de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica transformer, MoE ni híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF, sin detallar variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, para investigación e inspección) y GGUF (llama.cpp, para CLI local) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no se indica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) u otra variante, ni se detalla el número de capas, la dimensión oculta o la ventana de atención. Tampoco se publican datos sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron fases de ajuste supervisado, RLHF o DPO.

El único indicio técnico sobre el proceso de construcción es la etiqueta "distillation" incluida en los metadatos del repositorio, que sugiere que el modelo se ha obtenido mediante destilación de conocimiento a partir de un modelo mayor. No se especifica el modelo profesor, el método de destilación ni las fases posteriores de alineación. La etiqueta "glass-box" apunta a un diseño orientado a la inspección y trazabilidad, coherente con el modelo hermano Probe, dedicado al análisis de capas y comparación de pesos.

## Capacidades

- Generación de texto e instrucciones: el modelo está diseñado para seguimiento de instrucciones en conversaciones de CLI.
- Generación de código: la model card lo presenta como equilibrado entre código, instrucciones y razonamiento conciso.
- Razonamiento estructurado: se declara soporte de razonamiento conciso, sin detallar si emplea etiquetas think.
- Ejecución local: compatible con llama.cpp mediante pesos GGUF.
- Inspección e investigación: los pesos safetensors permiten análisis en PyTorch.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a través de infraestructura de endpoints compatible.
- Tool calling / function calling: no disponible en la información publicada.
- Capacidades multimodales (visión, audio): no disponibles.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo puede integrarse en un CLI local mediante llama.cpp con pesos GGUF, ofreciendo respuestas rápidas sin depender de servicios en la nube.
- Generación y explicación de código en el editor: su orientación a código e instrucciones lo hace adecuado para autocompletar fragmentos, explicar funciones o proponer refactorizaciones en un flujo de trabajo local.
- Automatización de tareas de shell: dado su enfoque CLI, puede emplearse para traducir instrucciones en lenguaje natural a comandos de shell y explicar su efecto antes de ejecutarlos.
- Iteración local sin conectividad: al distribuirse con pesos abiertos y formato GGUF, permite trabajar en entornos aislados o sin acceso a internet.
- Investigación de interpretabilidad: los pesos safetensors permiten analizar activaciones y capas, en línea con el enfoque glass-box de la familia y con el modelo Probe.
- Prototipado de pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" facilita desplegarlo detrás de una API compatible con servicios de inferencia estándar para pruebas de integración.
- Destilación y experimentación académica: al estar etiquetado como modelo destilado y con licencia Apache 2.0, puede servir como base para experimentos de ajuste fino y comparación de técnicas de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no publicarse el número de parámetros ni las variantes de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la existencia de pesos GGUF sugiere que puede ejecutarse en CPU o en GPU de consumo, pero no se confirma.
- Opciones de despliegue: llama.cpp (formato GGUF) y PyTorch con transformers (safetensors); también se indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Orbispec-Vector | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | Modelo principal de la familia Orbispec, orientado a CLI |
| Orbispec-Pulse | no disponible | no disponible | no disponible | no disponible | Modelo rápido y de baja huella de la misma familia |
| Orbispec-Probe | no disponible | no disponible | no disponible | no disponible | Modelo de inspección profunda e interpretabilidad |

No se dispone de datos de rendimiento ni de especificaciones cuantitativas de los modelos de la familia, ni de alternativas externas comparables en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de especificaciones: no se publican parámetros, contexto ni idiomas, lo que impide dimensionar el modelo para producción.
- Sin benchmarks: no hay resultados que permitan evaluar su calidad frente a alternativas.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios especializados.
- Sesgos: no documentados en la model card.
- Idiomas: no se especifica qué idiomas cubre, por lo que el rendimiento fuera del inglés (si es su idioma principal) es incierto.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar las condiciones de los datos de entrenamiento, no publicadas.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, y la versión 1.0 es el primer lanzamiento de la familia; se recomienda validación propia antes de usarlo en producción.
- Etiqueta de destilación: al ser un modelo destilado, puede heredar limitaciones del modelo profesor, que no se identifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Orbispec/Orbispec-Vector
- Organización en Hugging Face: https://huggingface.co/Orbispec
- Código fuente y CLI: https://github.com/orbispec

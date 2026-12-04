# SOTAagi2030/veridian-ablation-release

## Resumen

Veridian-7B-R101-Adapter es un adaptador LoRA publicado por el usuario SOTAagi2030 bajo el identificador `SOTAagi2030/veridian-ablation-release`. No se trata de un modelo completo, sino de un checkpoint PEFT de 240 millones de parametros entrenables que debe cargarse sobre el modelo base `veridian/veridian-7b-base`, un transformer de 7.000 millones de parametros. El adaptador procede de un barrido de ablacion de post-entrenamiento (run ID R-101) tras tres epocas de entrenamiento.

Su relevancia es fundamentalmente metodologica: se publica como material de investigacion para evaluar tecnicas de ajuste fino eficiente en parametros (PEFT), no como un modelo listo para produccion. La model card es explicita al señalar que hereda el comportamiento y las limitaciones del modelo base y que no deberia usarse como unico componente de un sistema en produccion sin una revision de seguridad adicional.

El repositorio tiene un tamano de 0,0 GB, cero descargas y cero likes en el momento de la consulta, lo que indica una publicacion muy reciente (3 de diciembre de 2026) y sin validacion por parte de la comunidad. La informacion disponible sobre arquitectura interna, datos de entrenamiento y tokenizador es escasa; los datos que faltan se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base veridian-7b-base; arquitectura interna del base no disponible |
| Parametros totales | No disponible (adaptador: 240M parametros entrenables; base: 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.bin` (PyTorch) + `adapter_config.json` (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un checkpoint LoRA (Low-Rank Adaptation) gestionado mediante la libreria PEFT. Se entrena sobre el modelo base `veridian/veridian-7b-base`, congelando los pesos del base e inyectando matrices de bajo rango en las capas seleccionadas. El numero de parametros entrenables es de 240 millones, lo que supone aproximadamente un 3,4 % del total del modelo base de 7B. El entrenamiento se realizo durante 3 epocas como parte de un barrido de ablacion de post-entrenamiento identificado con el run ID R-101.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, las capas objetivo ni si se aplicaron tecnicas de RLHF, DPO o SFT convencional. La model card solo indica que el adaptador fue "promovido" desde el barrido de ablacion, sin detallar el criterio de seleccion ni la configuracion exacta del entrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada al modelo base `veridian-7b-base`.
- Razonamiento matematico y logico (segun los benchmarks declarados por el autor).
- Generacion de codigo.
- Comprension lectora y respuesta a preguntas.
- Clasificacion de texto y analisis de sentimiento.
- Resumen y traduccion.
- Recuperacion de conocimiento e instruction following.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en PEFT: cargar el adaptador sobre `veridian-7b-base` para reproducir el run R-101 y comparar la contribucion de 240M parametros entrenables frente al ajuste completo del modelo.
- Evaluacion de ablaciones de post-entrenamiento: usar `metrics.csv` y `release_manifest.json` para auditar la decision de release y comparar variantes del barrido.
- Prototipado rapido de tareas de clasificacion y sentimiento: el adaptador obtiene 0,789 y 0,742 respectivamente en estas tareas, por lo que sirve como punto de partida para experimentos de etiquetado automatico.
- Generacion de codigo en entornos de investigacion: con 0,588 en generacion de codigo, es adecuado para experimentos controlados, no para pipelines de produccion sin validacion adicional.
- Resumen y traduccion asistida en prototipos: con 0,705 y 0,751, puede integrarse en flujos de preprocesado de documentos siempre que se valide la calidad en el dominio concreto.
- Base para ajuste fino adicional: al ser un adaptador ligero y con licencia Apache-2.0, puede reutilizarse como inicializacion para nuevos LoRA sobre el mismo base en tareas especializadas.
- Estudio de seguridad y alineamiento: el benchmark de seguridad declarado (0,735) permite analizar el efecto del post-entrenamiento sobre el comportamiento del base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. Medianas sobre cinco semillas aleatorias, escala 0-1 (mayor es mejor). No se especifica la identidad de los benchmarks, el harness de evaluacion ni el modelo base sin adaptador como referencia.

| Benchmark | Mediana |
|---|---|
| Math Reasoning | 0,612 |
| Code Generation | 0,588 |
| Logical Reasoning | 0,731 |
| Reading Comprehension | 0,664 |
| Question Answering | 0,602 |
| Text Classification | 0,789 |
| Sentiment Analysis | 0,742 |
| Summarization | 0,705 |
| Translation | 0,751 |
| Knowledge Retrieval | 0,663 |
| Instruction Following | 0,718 |
| Safety Evaluation | 0,735 |
| **Weighted overall** | **0,675** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargarse sobre un base de 7B, requiere aproximadamente 14 GB en FP16 y en torno a 4-6 GB con cuantizacion de 4 bits, aunque estos valores son estimaciones generales para un transformer de 7B y no estan confirmados por el autor.
- GPU recomendadas: no disponible. Para un base de 7B en FP16 se suelen emplear A100 40GB, H100 o RTX 4090 (24 GB); en cuantizacion 4 bits puede caber en RTX 3090, RTX 4080 o superiores.
- Cabe en consumer GPU: probablemente en GPUs con 16 GB o mas si se cuantiza el base, pero no confirmado por el autor.
- Opciones de despliegue: PEFT + transformers es el flujo natural para cargar el adaptador; vLLM, TGI y llama.cpp requieren conversion o soporte de adaptadores LoRA, no documentado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos directamente comparables en la misma categoria (adaptadores LoRA de ablation sobre un base de 7B). Se indica "no disponible" para los campos de rendimiento y contexto de las alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veridian-7B-R101-Adapter | 240M entrenables sobre base 7B | No disponible | Overall 0,675 (benchmarks propios) | Apache-2.0 | Hugging Face |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar `veridian/veridian-7b-base`, cuyos pesos y licencia no se detallan en la informacion disponible.
- La model card advierte explicitamente que no debe usarse como unico componente de un sistema en produccion sin revision de seguridad adicional.
- Los benchmarks son propios del autor, sin harness identificado ni comparacion contra el base sin adaptador, por lo que no son directamente comparables con resultados publicos de MMLU, HumanEval o GSM8K.
- No se documentan sesgos conocidos, pero al heredar el comportamiento del base, arrastra los sesgos de este, que no se detallan.
- Riesgo de alucinacion: no cuantificado por el autor; inherente a cualquier modelo generativo de 7B.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Cero descargas y cero likes: sin validacion externa por parte de la comunidad.
- El repositorio tiene 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el tamano reportado es incorrecto; conviene verificar la integridad de `adapter_model.bin` antes de usarlo.
- Licencia Apache-2.0 declarada, pero la del modelo base debe verificarse por separado antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/veridian-ablation-release
- Modelo base: https://huggingface.co/veridian/veridian-7b-base (referenciado en la model card, no verificado)
- Documentacion de PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

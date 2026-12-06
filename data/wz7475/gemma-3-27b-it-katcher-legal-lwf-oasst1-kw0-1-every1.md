# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.1-every1

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Gemma 3 27B en su variante instruct, publicado por el usuario wz7475 en Hugging Face. El identificador del modelo, `gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.1-every1`, sugiere una especialización en el dominio legal combinando varias fuentes de datos: "katcher-legal" apunta a un corpus juridico, "lwf" podria corresponder a un esquema de aprendizaje sin olvido (learning without forgetting), "oasst1" referencia el dataset OpenAssistant Conversations y "kw0.1-every1" parece indicar un peso de mezcla de 0,1 aplicado a cada ejemplo. Sin embargo, esta interpretacion se deduce del nombre y no esta confirmada por el autor.

La model card es la plantilla generica autogenerada por Hugging Face y no aporta informacion sustantiva: todos los campos relevantes (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) figuran como "More Information Needed". El repositorio no registra descargas ni "likes" en el momento de la consulta, y su tamano (0,9 GB) es notablemente inferior al esperado para un modelo de 27 000 millones de parametros, lo que sugiere que podria contener unicamente adaptadores LoRA, pesos parciales o una version cuantizada, sin que sea posible confirmarlo con los datos disponibles.

El interes de esta ficha radica en documentar de forma rigurosa lo que se puede afirmar y lo que no sobre un modelo derivado de Gemma 3, una familia relevante por su arquitectura multimodal y su ventana de contexto amplia. Cualquier uso en produccion exige verificar directamente los pesos, la licencia heredada y el comportamiento real, dado que la documentacion del autor es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer derivado de Gemma 3; no confirmado por el autor) |
| Parametros totales | no disponible (el nombre indica 27B; el tamano del repo, 0,9 GB, no es coherente con pesos completos en ningun formato habitual) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (unico formato declarado en los tags) |

## Arquitectura y entrenamiento

No hay informacion publicada por el autor sobre la arquitectura, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. El nombre del repositorio sugiere un ajuste fino supervisado sobre Gemma 3 27B instruct con una mezcla de datos legales ("katcher-legal"), datos de instrucciones de OpenAssistant ("oasst1") y posiblemente una estrategia de retencion de capacidades ("lwf", learning without forgetting), con un peso de mezcla de 0,1 ("kw0.1-every1"). Estas inferencias proceden exclusivamente de la nomenclatura y no estan corroboradas por la model card.

Al tratarse de una variante derivada de Gemma 3, cabria esperar la arquitectura base de esa familia (transformer decoder-only con atencion multimodal en las versiones que la incorporan), pero no se dispone de confirmacion. El tamano del repositorio (0,9 GB) es incompatible con un checkpoint completo de 27B en bf16 (que rondaria los 54 GB) o incluso en int8, por lo que es plausible que contenga solo adaptadores, una poda o una seleccion parcial de tensores. Sin acceso a los archivos, no es posible determinarlo.

## Capacidades

- Generacion de texto: capacidad esperada por herencia de Gemma 3 instruct, no verificada en este ajuste concreto.
- Razonamiento y matematicas: no disponible (sin evaluacion publicada).
- Generacion de codigo: no disponible (sin evaluacion publicada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la model card no declara idiomas).
- Modo thinking o vision: no disponible.
- Especializacion legal: el nombre sugiere entrenamiento con corpus juridico, pero no hay documentacion que lo confirme ni que describa su alcance.

## Casos de uso

- Asistencia en redaccion de documentos juridicos: si el ajuste legal es real, el modelo podria ayudar a redactar borradores de contratos o clausulas; requiere validacion humana obligatoria por la ausencia de evaluacion.
- Clasificacion y extraccion de informacion en textos legales: potencial uso para etiquetar clausulas o extraer partes en contratos, siempre con supervision y pruebas previas sobre el dominio concreto.
- Prototipado de asistentes conversacionales especializados: util para experimentar con un modelo afinado en instrucciones (oasst1) antes de invertir en un despliegue mayor.
- Investigacion sobre olvido catastrofico y mezcla de datos: el nombre sugiere una estrategia "learning without forgetting" con pesos de mezcla, lo que lo hace interesante como objeto de estudio comparativo.
- Base para nuevos ajustes: podria servir como punto de partida para fine-tunings posteriores en nichos juridicos especificos, previa verificacion de que los pesos son completos y utilizables.
- Evaluacion comparativa de variantes de Gemma 3: util en entornos de investigacion para medir el efecto de mezclas de datos legales frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con certeza; si se trata de un Gemma 3 27B completo, en bf16 requeriria del orden de 54 GB de VRAM, en int8 unos 27 GB y en int4 unos 14-16 GB, pero el tamano del repositorio (0,9 GB) sugiere que los pesos podrian no ser completos.
- GPU recomendadas: no disponible; para un 27B completo en bf16 se necesitarian A100 80 GB, H100 o varias GPU consumer con paralelizacion.
- Compatibilidad con GPU consumer: no confirmada; un 27B en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) o similar, pero no hay pesos GGUF publicados en el repo.
- Opciones de despliegue: transformers (unica libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados ni se ofrecen artefactos para ellos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.1-every1 | 27B (segun nombre, no confirmado) | no disponible | no disponible | Hugging Face, sin descargas |
| google/gemma-3-27b-it (modelo base de referencia) | 27B | amplio (segun familia Gemma 3) | licencia Gemma | Hugging Face, ampliamente usado |
| Ajustes legales comunitarios sobre Llama o Mistral | variable | variable | variable | Hugging Face, disponibilidad variable |

La comparacion cuantitativa con alternativas no es posible porque este repositorio carece de evaluacion publicada y de especificaciones verificables.

## Limitaciones y advertencias

- Documentacion inexistente: la model card es la plantilla autogenerada, sin datos de entrenamiento, licencia ni evaluacion.
- Licencia no declarada: no se puede confirmar si se heredan las restricciones de la licencia Gemma ni si el uso comercial esta permitido; verificar antes de cualquier despliegue.
- Integridad de los pesos dudosa: el tamano de 0,9 GB no concuerda con un modelo de 27B completo; podria tratarse de adaptadores o de un checkpoint parcial.
- Riesgo de alucinacion: sin evaluacion, no hay garantia de fiabilidad, especialmente en dominio legal donde los errores tienen consecuencias graves.
- Sesgos desconocidos: no se documenta la composicion del dataset ni posibles sesgos introducidos por el corpus legal o por oasst1.
- Sin garantia de capacidades multilingues ni de contexto largo, pese a la herencia presumible de Gemma 3.
- Ausencia total de adopcion (0 descargas, 0 likes): no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura en los metadatos (2026): conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.1-every1
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo concreto.

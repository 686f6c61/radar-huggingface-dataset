# zooai/zen-designer-235b-a22b-instruct

## Resumen

Zen Designer 235B-A22B Instruct es un modelo de vision-lenguaje especializado en generacion de diseno e interfaces, desarrollado por Hanzo AI, Inc. junto con Zoo Labs Foundation como parte de la suite Zen LM. Se distribuye bajo el identificador `zooai/zen-designer-235b-a22b-instruct` como edicion derivada (finetune) del checkpoint canonico `zenlm/zen-designer-235b-a22b-instruct`, orientada a investigacion abierta y distribucion descentralizada en zoo.network.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 235.670.022.896 parametros totales, segun los metadatos del Hub. La nomenclatura "A22B" sugiere unos 22.000 millones de parametros activos por token, aunque el dato exacto no se detalla en la model card. Su tarea principal es visual-question-answering aplicada a sintesis de interfaz, generacion de diseno, critica visual y OCR, con soporte para ingles y chino.

Es relevante ahora porque combina un modelo multimodal de gran escala con licencia Apache-2.0 y una variante GGUF publicada por separado para ejecucion local, lo que facilita su evaluacion en flujos reales de diseno asistido por IA sin restricciones de licencia comercial. Existe ademas un checkpoint hermano con razonamiento multi-paso, diferenciado mediante etiquetas de razonamiento propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal vision-lenguaje |
| Parametros totales | 235.670.022.896 |
| Parametros activos | no disponible (la nomenclatura A22B sugiere ~22B, sin dato oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; existe variante GGUF publicada como repositorio separado |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Tamano del repositorio en el Hub: 471,3 GB. Pipeline declarado: `visual-question-answering`.

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE multimodal con soporte de vision, etiquetado como `moe`, `vision` y `multimodal`. Los parametros totales declarados por el Hub ascienden a 235.670.022.896, y la nomenclatura del identificador (`235b-a22b`) indica una configuracion de aproximadamente 235B totales con 22B activos por token, aunque no se detalla en la documentacion el numero exacto de expertos, la tasa de activacion ni la capa de proyeccion visual.

No se documentan en la model card datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa. Si se indica que este checkpoint es un finetune (`base_model_relation: finetune`) del modelo canonico `zenlm/zen-designer-235b-a22b-instruct`, y que la variante Thinking emplea una plantilla de razonamiento dedicada para razonamiento de diseno multi-paso, separada de la variante Instruct que aqui se describe.

## Capacidades

- Generacion directa de diseno e interfaces (UI/layout synthesis) siguiendo instrucciones.
- Comprension de imagenes y texto (vision-lenguaje) con pipeline visual-question-answering.
- Critica visual: evaluacion y comentario sobre disenos existentes.
- OCR y extraccion de texto a partir de imagenes.
- Generacion de texto y respuestas a instrucciones dentro del dominio de diseno.
- Capacidades multilingues limitadas a ingles y chino.
- Presencia de un tag `endpoints_compatible`, que indica compatibilidad con endpoints de inferencia.
- Capacidades de tool calling, function calling y agentes: no documentadas en la informacion disponible.
- Modo de razonamiento: disponible en un checkpoint hermano (Thinking) y no en esta variante Instruct.

## Casos de uso

- Generacion de prototipos de interfaz de usuario: a partir de una descripcion textual, el modelo produce propuestas de layout y componentes; el pipeline visual-question-answering y el enfoque especializado en diseno lo hacen adecuado para iterar rapidamente sobre bocetos de UI.
- Critica automatizada de diseno: dado un mockup o captura, el modelo puede evaluar consistencia, jerarquia visual y legibilidad, integrándose en revisiones de diseno asistidas.
- OCR en flujos de diseno y maquetacion: extraccion de texto de capturas y documentos escaneados dentro de pipelines de digitalizacion de materiales graficos.
- Asistente de diseno conversacional: atencion a disenadores con conversaciones multi-turno sobre imagenes de referencia; requiere validar en produccion la longitud de contexto real del modelo, no publicada.
- Sintesis de variaciones visuales en herramientas de branding: generar variaciones de composicion a partir de una guia de estilo, aprovechando el soporte de vision para mantener coherencia con las referencias aportadas.
- Analisis de accesibilidad visual: evaluacion de contraste y disposicion de elementos en capturas de interfaz como paso previo a revision manual, dado el enfoque de critica visual del modelo.
- Entornos de investigacion abierta (DeAI/DeSci): uso como checkpoint base para experimentos federados en zoo.network, amparado por la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamano de pesos, un checkpoint safetensors de ~236B parametros en precision fp16 ocuparia del orden de 470 GB; la ejecucion requiere cuantizacion o reparto en multiples GPU.
- GPU recomendadas: no disponible en la documentacion. Por escala del modelo, se espera despliegue en clusters multi-GPU de clase datacenter (A100/H100), aunque este extremo no aparece publicado.
- Cabe en GPU de consumo: no disponible; con la variante GGUF publicada por separado podria ser viable en configuraciones de gran capacidad de memoria y descarga a disco/RAM, sin datos oficiales de cuantizaciones concretas.
- Opciones de despliegue: libreria `transformers` declarada; variante GGUF publicada en `zenlm/zen-designer-gguf` para runtimes locales; tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B Instruct | 235.670.022.896 (MoE) | no disponible | Apache-2.0 | safetensors + GGUF separado | sin benchmarks publicados en la informacion disponible |
| Zen Designer 235B-A22B Thinking | mismos metadatos de familia | no disponible | Apache-2.0 | checkpoint hermano en zenlm | sin benchmarks publicados; orientado a razonamiento multi-paso |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de otros fabricantes con datos verificables; se recomienda ampliar esta comparativa con fuentes externas antes de tomar decisiones de adopcion. Lo destacable frente a su checkpoint hermano Thinking es que esta variante ofrece respuestas directas de generacion de diseno sin plantilla de razonamiento extendida, lo que en principio reduce latencia en tareas de sintesis.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; un modelo entrenado presumiblemente con datos de diseno web puede reflejar sesgos de dominio en estilos y culturas visuales, sin garantia oficial.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de texto e imagen puede producir descripciones inexactas de imagenes o elementos inexistentes en interfaces, por lo que se recomienda validacion humana en flujos productivos.
- Limitaciones de contexto: la longitud de contexto no se publica, lo que impide dimensionar escenarios multi-turno largos o imagenes de alta resolucion.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano ni otros idiomas.
- Licencia: Apache-2.0 permite uso comercial; no obstante, revisar los archivos LICENSE y NOTICE del repositorio, asi como las condiciones de la edicion Zoo Labs Foundation y de zoo.network.
- Gobernanza: la ficha describe a Zoo Labs Foundation como organizacion 501(c)(3) y lista cargos ejecutivos; conviene verificar independientemente la entidad responsable antes de desplegar el modelo en produccion.
- Despliegue: el repositorio pesa 471,3 GB en safetensors; el almacenamiento y el ancho de banda para descargar y servir el modelo deben planificarse.
- Incertidumbre sobre parametros activos: el valor exacto de parametros activos por token no esta publicado y debe confirmarse en la configuracion del modelo antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen-designer-235b-a22b-instruct
- Checkpoint canonico: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Checkpoint Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red federada: https://zoo.network

# zooai/zen-designer-gguf

## Resumen

Zen Designer 235B-A22B (GGUF) es la distribucion cuantizada en formato GGUF del especialista vision-lenguaje de 235B parametros totales de la familia Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. El modelo combina comprension visual, OCR y generacion de texto orientada a flujos de trabajo de diseno, interfaces de usuario y comprension de documentos, y se publica como un finetune derivado del maestro canonico `zenlm/zen-designer-gguf`.

Con una arquitectura MoE (mixture of experts) que activa aproximadamente 22B de sus 235B parametros, el modelo esta pensado para inferencia local y despliegue autoalojado en entornos que necesitan capacidades multimodales sin depender de APIs cerradas. La variante GGUF facilita su ejecucion con runtimes como llama.cpp u Ollama en hardware de consumo y estaciones de trabajo, y su licencia Apache-2.0 permite uso comercial sin restricciones significativas.

Es relevante ahora porque combina tres factores poco frecuentes en modelos de su tamano: multimodalidad (vision, OCR), licencia permisiva y un formato de pesos optimizado para servidores de inferencia heterogeneos. Su pipeline declarado es text-generation, aunque el propio autor lo etiqueta como multimodal y de comprension de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal vision-lenguaje |
| Parametros totales | 235.093.634.560 (~235B) |
| Parametros activos | ~22B (según nomenclatura A22B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones estandar disponibles en el repo, sin detalle de nombres) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 143,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de tipo transformer con modularidad multimodal para procesar imagenes y texto, orientada especificamente a tareas de diseno visual, OCR y comprension de documentos. La nomenclatura 235B-A22B indica que de los 235B parametros totales se activan aproximadamente 22B por token, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano.

Los metadatos del Hub indican que esta variante GGUF es un finetune derivado del maestro canonico `zenlm/zen-designer-gguf`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La etiqueta "abliterated" sugiere la aplicacion de tecnicas de abliteracion (eliminacion de vectores de rechazo) sobre el modelo base, aunque no se documenta el procedimiento concreto. Existen en el ecosistema dos checkpoints referenciados por el autor —Instruct y Thinking— para generacion y razonamiento de diseno respectivamente, si bien esta variante GGUF corresponde a la distribucion general de Zoo Labs Foundation.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (en, zh, ja, ko, fr, de, es, pt).
- Comprension visual y multimodal a traves de la etiqueta vision: interpretacion de imagenes, capturas de pantalla y elementos de interfaz.
- OCR y comprension de documentos: extraccion de texto de imagenes y documentos escaneados.
- Flujos de trabajo de diseno: analisis y asistencia sobre tareas de UI/UX y diseno visual.
- Razonamiento multimodal (variantes asociadas de la familia incluyen tambien una version Thinking con etiquetas think).
- Capacidad de generacion de codigo y texto tecnico derivada del entrenamiento base, aunque no se detalla en la model card.
- Soporte de endpoints compatibles (etiqueta `endpoints_compatible`), orientado a despliegue con herramientas como Hanzo o runtimes estandar.
- No se documenta explicitamente soporte de tool calling, funcion calling ni modo de agentes multi-paso.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o imagenes adjuntas enviadas por usuarios y responder en el idioma del cliente (es, fr, de, en, etc.) gracias a su cobertura multilingue y vision.
- Procesado de documentos y facturas: empleando OCR y comprension de documentos, puede extraer campos estructurados de PDFs escaneados o imagenes de tickets en pipelines internos.
- Revision y analisis de interfaces de usuario: recibiendo una captura de pantalla, el modelo puede describir componentes, detectar problemas de usabilidad o sugerir cambios de diseno.
- Generacion de codigo frontend asistida por imagen: dado un mockup visual, puede ayudar a generar componentes HTML/CSS o sugerir estructura de layout, si bien el soporte de codigo no esta verificado en la model card.
- Despliegue autoalojado en entornos con requisitos de privacidad: la variante GGUF combinada con licencia Apache-2.0 permite ejecutar el modelo en instalaciones locales sin envio de datos a terceros.
- Analisis de documentacion tecnica multilingue: unificar extraccion y resumen de manuales y fichas tecnicas en varios idiomas (en, zh, ja, ko, fr, de, es, pt) con un unico modelo.
- Asistencia en investigacion sobre arquitecturas MoE multimodal: el modelo publica pesos abiertos y metadatos utilizables para estudios de eficiencia, abliteracion y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 235B parametros totales y ~22B activos, la cuantizacion es obligatoria para ejecucion en GPUs convencionales. En GGUF Q4, el peso del modelo ronda los 120-140 GB de memoria; en Q2/Q3 podria acercarse a 70-100 GB, siempre segun las cuantizaciones especificas disponibles en el repo (143,3 GB totales).
- GPU recomendadas: configuraciones multi-GPU en H100/H200 o A100 para mayor precision (Q8/BF16 requieren ~470 GB en full precision). Para cuantizaciones mas agresivas, 2-4 x A100 80GB o un nodo equivalente.
- ¿Cabe en consumer GPU? No en una unica GPU de consumo. En un setup dual RTX 4090 (2 x 24 GB = 48 GB) solo seria viable con cuantizaciones muy bajas tipo Q2/Q1, con degradacion apreciable de calidad.
- Opciones de despliegue: llama.cpp (formato natural del GGUF), Ollama, servidores compatibles con GGUF como vLLM (con soporte experimental de GGUF), y `hanzo model serve` segun la model card. Tambien TGI si soporta el formato en la version correspondiente.
- Latencia y throughput: no disponibles. Dependen criticamente de la cuantizacion, el numero de GPUs y el runtime elegido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B (GGUF) | 235B (MoE, ~22B activos) | no disponible | Si (vision, OCR) | Apache-2.0 | Repo GGUF abierto |
| Modelos MoE de 200-300B de familias abiertas generalistas | ~200-260B | variable | parcial | varian (Apache, custom) | publicos |
| Modelos densos de 70-100B multimodales | 70-100B | variable | si | varia | publicos |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica de rendimiento frente a modelos concretos. La ventaja estructural de este modelo es la combinacion de MoE de 235B con activacion de ~22B, multimodalidad, licencia Apache-2.0 pura y formato GGUF listo para produccion.

## Limitaciones y advertencias

- Etiqueta "abliterated": implica posible supresion de mecanismos de rechazo, con riesgo de generar contenido inapropiado o de politicas que otros modelos bloquearian. Requiere filtros adicionales en produccion.
- Riesgo de alucinacion inherente a modelos generativos; especialmente en OCR de baja calidad o documentos con formatos inusuales.
- Longitud de contexto no documentada: no es posible garantizar el manejo de entradas muy largas ni el coste de memoria asociado.
- La model card no detalla el dataset de entrenamiento ni los procedimientos de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- Cobertura multilingue declarada en ocho idiomas; no hay evidencia publicada de rendimiento en idiomas fuera de ese conjunto.
- Tamano del repo (143,3 GB) y requisitos de VRAM elevados: no es viable en hardware de consumo estandar sin cuantizaciones agresivas.
- No se documenta soporte explicito de tool calling ni de modo agente; funcionalidades avanzadas deben validarse antes de uso en produccion.
- Documentacion limitada: la model card esta centrada en atribucion organizativa y no en metricas tecnicas, por lo que la eleccion del modelo frente a alternativas debe basarse en pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-designer-gguf
- Modelo maestro canonico: https://huggingface.co/zenlm/zen-designer-gguf
- Checkpoint Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Checkpoint Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Plataforma Zoo: https://zoo.network
- Instalador Hanzo: https://hanzo.sh

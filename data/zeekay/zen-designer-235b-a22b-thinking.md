# zeekay/zen-designer-235b-a22b-thinking

## Resumen

Zen Designer 235B-A22B Thinking es un modelo de vision-lenguaje especializado en razonamiento de diseno, desarrollado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation) y distribuido en este repositorio como edicion de investigacion personal de Zach Kelling (zeekay), derivada por finetune del checkpoint canonico `zenlm/zen-designer-235b-a22b-thinking`. Su proposito es el analisis y la planificacion visual de interfaces: critica de maquetas, planificacion de layouts, razonamiento visual paso a paso y respuesta a preguntas sobre imagenes.

El checkpoint emplea una arquitectura Mixture-of-Experts (MoE) con 235.670.022.896 parametros totales en pesos, lo que se corresponde con un esquema del tipo 235B-A22B (el sufijo A22B indica el regimen de parametros activos declarado en el nombre, aunque el dato exacto de parametros activos no se detalla en la informacion disponible). Se distribuye bajo licencia Apache-2.0, con plantilla de razonamiento dedicada que lo distingue del checkpoint Instruct de la misma familia.

Su relevancia radica en la combinacion de tres factores: una ventana de razonamiento explicito orientada a tareas de diseno, una licencia permisiva para uso comercial y una especializacion que evita el ajuste manual que suele requerirse al usar modelos generalistas en flujos de revision de interfaz. El repositorio ocupa 471,3 GB y se publica en formato transformers/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal de tipo transformer; detalles internos de capas no disponibles |
| Parametros totales | 235.670.022.896 |
| Parametros activos | No disponible (el sufijo A22B del nombre sugiere aproximadamente 22B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; la variante GGUF se publica en el repositorio separado `zenlm/zen-designer-gguf` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |
| Modalidad / pipeline | `visual-question-answering` (image-text-to-text) |
| Modelo base | `zenlm/zen-designer-235b-a22b-thinking` (relacion: finetune) |
| Tamano del repositorio | 471,3 GB |

## Arquitectura y entrenamiento

Zen Designer 235B-A22B Thinking es un modelo multimodal de arquitectura MoE que acepta entradas de imagen y texto y genera texto, orientado al pipeline `visual-question-answering`. El checkpoint anade una plantilla de razonamiento dedicada que produce trazas de razonamiento de diseno antes de la respuesta final; esta es la diferencia funcional principal respecto al checkpoint Instruct de la misma familia, que sintetiza diseno de forma directa sin traza explicita.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la fase de post-entrenamiento (RLHF, DPO u otros) ni innovaciones tecnicas concretas mas alla de la plantilla de razonamiento y la configuracion MoE. El modelo es un finetune del checkpoint canonico `zenlm/zen-designer-235b-a22b-thinking`, y en el repositorio del autor se etiqueta como edicion de investigacion personal.

## Capacidades

- Razonamiento visual multi-paso sobre imagenes de interfaz, maquetas y composiciones graficas.
- Respuesta a preguntas visuales (visual question answering) con traza de razonamiento explicita mediante etiquetas think.
- Planificacion de diseno y critica de layouts: justificacion paso a paso de decisiones de jerarquia, espaciado, tipografia y color.
- Generacion de texto asociada a la interpretacion de imagenes y a la produccion de planes de diseno.
- Capacidad multimodal imagen-texto a texto (image-text-to-text).
- Soporte multilingue limitado a ingles y chino.
- No se documenta en la informacion disponible soporte de tool calling, function calling, comportamiento agentico, vision de video, audio ni decodificacion especulativa.

## Casos de uso

- Revision automatizada de maquetas en un flujo de diseno: se envia una captura o export de la interfaz y el modelo devuelve una critica razonada con problemas de jerarquia, contraste y espaciado. Es adecuado porque la traza de razonamiento explicita permite auditar por que se propone cada cambio.
- Control de calidad de interfaz en preproduccion: el modelo actua como revisor previo a la publicacion, comparando capturas de distintas resoluciones y senalando desajustes de layout antes de que lleguen a usuarios.
- Asistencia a equipos de diseno en la priorizacion de cambios: dado un conjunto de pantallas, el modelo puede ordenar los problemas por impacto visual y justificar el orden, lo que reduce el tiempo de triaje en revisiones semanales.
- Extraccion de especificaciones a partir de capturas: a partir de una imagen de interfaz, el modelo puede describir componentes, agrupaciones y estados observables para alimentar documentacion de diseno o tickets de ingenieria.
- Evaluacion de accesibilidad visual: el modelo puede revisar contraste, tamano de texto y densidad de elementos en capturas, produciendo una lista de incidencias justificada paso a paso.
- Generacion de variantes descritas en texto para exploracion temprana: a partir de una imagen de referencia, el modelo propone cambios concretos de layout y color en forma de plan textual que un disenador o un generador de imagenes puede ejecutar despues.
- Analisis de consistencia entre pantallas de un mismo producto: comparando capturas multiples, el modelo puede senalar divergencias de estilo y proponer reglas de sistema de diseno, aprovechando su razonamiento secuencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud. Como referencia de orden de magnitud, un modelo MoE de 235B parametros totales con pesos en safetensors de 471,3 GB requiere despliegue multi-GPU en configuracion sin cuantizar; con cuantizacion agresiva (por ejemplo, 8 bits) el peso en memoria rondaria la mitad del tamano de los pesos, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; por tamano de pesos, el despliegue realista se situa en nodos multi-GPU de clase A100/H100 o superiores, sin confirmacion del fabricante del modelo.
- Cabe en GPU de consumo: no es viable con el checkpoint safetensors completo. La familia publica una variante GGUF en `zenlm/zen-designer-gguf` destinada a runtimes locales, pero no se detallan los requisitos de memoriade esa variante.
- Opciones de despliegue: `transformers` como libreria declarada en el Hub, y el repositorio GGUF de la familia para runtimes locales. No se documenta compatibilidad explicita con vLLM, Ollama, TGI ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-designer-235b-a22b-thinking | 235.670.022.896 totales (activos no disponibles) | No disponible | Imagen-texto a texto, con etiquetas think | Apache-2.0 | Hugging Face (este repositorio, fork de investigacion) |
| zenlm/zen-designer-235b-a22b-thinking | 235B (mismo linaje, checkpoint canonico) | No disponible | Imagen-texto a texto, con etiquetas think | Apache-2.0 | Hugging Face |
| zenlm/zen-designer-235b-a22b-instruct | No disponible | No disponible | Imagen-texto a texto, sin traza de razonamiento | Apache-2.0 | Hugging Face |
| Otros modelos multimodales de diseno de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos verificables es interna a la familia Zen Designer: el checkpoint Thinking frente al Instruct y frente a la variante GGUF. No se dispone de informacion sobre modelos competidores de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion en la descripcion de imagenes y en la critica de diseno: el modelo puede afirmar propiedades visuales que no estan presentes en la imagen, especialmente en capturas con texto pequeno o baja resolucion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura idiomatica limitada: solo ingles y chino; el rendimiento en castellano no esta evaluado y puede degradarse notablemente, tanto en la comprension de prompts como en la salida.
- Longitud de contexto no disponible: no se puede planificar el uso con lotes grandes de imagenes o conversaciones largas sin verificar experimentalmente el limite real.
- Ausencia de datos de benchmarks: no hay evidencia publicada en la informacion proporcionada de que el checkpoint supere a alternativas generalistas en tareas de vision-lenguaje; conviene validarlo en la tarea concreta antes de llevarlo a produccion.
- Edicion de investigacion personal: este repositorio es un fork de investigacion de Zach Kelling, con 0 descargas y 0 likes en el momento de la consulta; para uso en produccion conviene partir del checkpoint canonico `zenlm/zen-designer-235b-a22b-thinking` para recibir actualizaciones.
- Licencia Apache-2.0: permisiva para uso comercial, pero revisar los ficheros `LICENSE` y `NOTICE` del repositorio, que pueden contener atribuciones y condiciones adicionales de los co-desarrolladores.
- Coste de despliegue elevado: los 471,3 GB de pesos safetensors implican infraestructura multi-GPU y hacen inviable el uso en equipos individuales en esa formaton.
- Dependencia de la plantilla de razonamiento: el rendimiento del modo thinking depende de usar la plantilla correcta; usarlo como Instruct puede degradar la calidad de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen-designer-235b-a22b-thinking
- Modelo canonico: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Checkpoint Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- Perfil de Zach Kelling en LinkedIn: https://www.linkedin.com/in/zeekay/
- Perfil de Antje Worring en LinkedIn: https://www.linkedin.com/in/antje-worring/

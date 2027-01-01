# zeekay/zen-designer-235b-a22b-instruct

## Resumen

Zen Designer 235B-A22B Instruct es un modelo de vision-lenguaje especializado en generacion de diseno, sintesis de interfaces y critica visual, desarrollado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation). Esta ficha corresponde al fork de investigacion de Zach Kelling (zeekay), derivado del checkpoint canonico `zenlm/zen-designer-235b-a22b-instruct` mediante ajuste fino.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 235.670.022.896 parametros totales y la nomenclatura A22B indica aproximadamente 22.000 millones de parametros activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La pipeline declarada es `visual-question-answering`, con soporte multimodal (imagen y texto) y capacidades de instruccion directa orientadas a tareas de diseno.

Su relevancia reside en ser un especialista de dominio abierto (Apache-2.0) para evaluacion de interfaces, OCR y generacion de layouts, disponible en safetensors para `transformers` y, segun la model card, tambien en GGUF para entornos locales. La model card no documenta longitud de contexto, regimen de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (vision-lenguaje) |
| Parametros totales | 235.670.022.896 (aprox. 235,7 B) |
| Parametros activos | Aprox. 22 B (segun la nomenclatura A22B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (referenciado en la model card mediante el repositorio `zenlm/zen-designer-gguf`); no se detallan niveles concretos |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`); GGUF en repositorio separado |
| Tamano del repositorio | 471,3 GB |
| Fecha de creacion | 2027-01-01 |
| Modelo base | `zenlm/zen-designer-235b-a22b-instruct` (relacion: finetune) |

## Arquitectura y entrenamiento

La documentacion disponible identifica el modelo como una arquitectura MoE multimodal para tareas de vision-lenguaje (`visual-question-answering`), con unos 235,7 mil millones de parametros totales y una designacion A22B que sugiere del orden de 22 mil millones de parametros activos por token. Esta configuracion permite ejecutar inferencia con un perfil de computo propio de un modelo denso de ~22B manteniendo la representacion de un modelo de ~235B, a cambio de una huella de memoria significativamente mayor (el repositorio de pesos ocupa 471,3 GB).

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. La model card solo distingue dos variantes del checkpoint: Instruct (generacion directa de diseno) y Thinking (razonamiento de diseno multi-paso con plantilla dedicada), y menciona una version GGUF para runtimes locales.

## Capacidades

- Generacion de diseno y sintesis de interfaces (UI/layouts) en modo de instruccion directa.
- Respuesta a preguntas visuales (visual-question-answering) sobre imagenes proporcionadas.
- Critica visual de disenos existentes.
- OCR y extraccion de texto desde imagenes, segun la model card.
- Razonamiento de diseno multi-paso disponible en el checkpoint hermano "Thinking" (no en esta variante Instruct).
- Soporte multilingue limitado a ingles y chino.
- Capacidad de instruccion (instruct) con salida directa, sin modo de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision: si (modalidad imagen-texto).
- Audio: no disponible.

## Casos de uso

- Generacion automatica de maquetas de interfaz a partir de una descripcion textual o de una captura de referencia, gracias a su capacidad instruct para sintesis de UI.
- Revision visual de disenos en un pipeline de control de calidad: el modelo puede inspeccionar capturas y emitir critica visual sobre jerarquia, alineacion o legibilidad.
- OCR y extraccion estructurada de texto desde capturas de pantalla o documentos escaneados, utilizada como paso previo a la indexacion.
- Asistente de documentacion tecnica multimodal: subir una captura de UI y pedir explicacion del flujo o identificacion de componentes.
- Generacion de variaciones de layout en herramientas de prototipado, usando el checkpoint Instruct para salida directa y el Thinking para rasonamiento multi-paso en tareas mas complejas.
- Sistemas de accesibilidad: analizar imagenes de interfaces y sugerir mejoras de contraste o estructura, apoyandose en la modalidad de respuesta visual.
- Evaluacion comparativa de disenos en entornos de investigacion, aprovechando la licencia Apache-2.0 y la disponibilidad de pesos safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio de pesos safetensors ocupa 471,3 GB, lo que exige agregados de memoria muy superiores a una GPU consumer (incluso a precision de 8 bits en BF16/FP16 se situa en el ordenden de 235 GB sin cuantizar).
- GPU recomendadas: para pesos completos en BF16 se necesita un nodo multi-GPU (por ejemplo, 3x H100 80GB o similar); la model card no detalla configuraciones concretas.
- Cabe en GPU consumer: no con pesos completos. Solo es viable si se dispone de cuantizaciones GGUF del repositorio `zenlm/zen-designer-gguf` y un sistema con memoria suficiente.
- Opciones de despliegue: `transformers` es la libreria declarada; la model card referencia GGUF para runtimes locales. vLLM, TGI, Ollama o llama.cpp no se mencionan en la informacion disponible, aunque GGUF abre la puerta a llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada; por tanto, la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Designer 235B-A22B Instruct | 235,7 B totales / ~22 B activos | no disponible | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Zen Designer 235B-A22B Thinking | no disponible | no disponible | Apache-2.0 (referenciado) | Hugging Face (repositorio hermano) |
| Zen Designer 235B-A22B GGUF | no disponible | no disponible | Apache-2.0 (referenciado) | Hugging Face (cuantizaciones) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion en tareas visuales y de OCR: la model card no reporta evaluaciones ni tasas de error.
- Idiomas: solo ingles y chino; el castellano no esta declarado como idioma soportado.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo con garantias.
- Ausencia de resultados de benchmarks publicados: no se puede validar el rendimiento frente a alternativas.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion de la licencia, aunque la model card no detalla uso o finalidades prohibidas.
- Repositorio con 0 descargas y 0 likes en el momento de redactar: se trata de un fork de investigacion con poca validacion comunitaria.
- La model card no especifica tolerancias a cuantizacion GGUF concretas ni degradacion esperada por nivel de cuantizacion.
- Para produccion, la ausencia de datos sobre latencia, throughput y estabilidad de la generacion de interfaces requiere validacion empírica previa.

## Enlaces

- Hugging Face (este fork): https://huggingface.co/zeekay/zen-designer-235b-a22b-instruct
- Modelo canonico: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io

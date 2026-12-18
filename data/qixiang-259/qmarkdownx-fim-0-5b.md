# QIXIANG-259/Qmarkdownx-FIM-0.5B

## Resumen

Qmarkdownx-FIM-0.5B es un modelo de generacion de texto especializado en relleno de huecos (fill-in-the-middle, FIM) para edicion de Markdown, desarrollado por QIXIANG-259 como fine-tuning LoRA de Qwen/Qwen2.5-Coder-0.5B. Su proposito es asistir la escritura y completado de documentos Markdown en el editor modular Qmarkdownx, cerrando correctamente estructuras sintacticas como tablas GFM, bloques de codigo, formulas LaTeX, YAML Front-Matter y listas, y deteniendose de forma precisa en el punto de cierre.

El modelo parte de una base de 0,5 mil millones de parametros con arquitectura transformer Qwen2, y se ha ajustado sobre un corpus de 8.000 muestras FIM de alta pureza (7.591 de entrenamiento y 409 de validacion aislada por documento). Emplea el formato nativo PSM de Qwen2.5 (etiquetas fim_prefix, fim_suffix y fim_middle) con enmascaramiento de perdida solo en el segmento objetivo, lo que reduce el riesgo de continuar indebidamente el texto posterior o entrar en bucles.

Su relevancia radica en que ocupa un nicho muy concreto: la completacion sintactica de Markdown en entornos locales y de navegador, con variantes GGUF y ONNX que permiten ejecucion en escritorio (Vulkan/Ollama), WebGPU y WASM, con licencia Apache 2.0 y soporte de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (fine-tuning LoRA de Qwen2.5-Coder-0.5B) |
| Parametros totales | 0,5B (base); LoRA entrenable: 8.798.208 (1,750 %) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrenamiento con max_seq_len=768; contexto nativo de Qwen2.5-Coder-0.5B no indicado en la informacion) |
| Tipos de cuantizacion | GGUF Q4_K_M (398 MB) y Q8_0 (531 MB); ONNX q4f16 (475 MB) y q4 (770 MB); BF16 safetensors |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-0.5B (24 capas, hidden_size=896) y se ha ajustado mediante LoRA con rango 16 y alpha 32 sobre las siete proyecciones lineales (q, k, v, o, gate, up, down). El entrenamiento se ejecuto en 2 epocas (422 pasos, batch efectivo 36) con tasa de aprendizaje 2e-4 con decaimiento coseno, max_seq_len=768, en una GPU Google Colab L4 en bf16, y los adaptadores se fusionaron completamente en los pesos exportados.

El corpus de entrenamiento combina Markdown real de codigo abierto (226 documentos, ~2,81 MB, procedentes de OI-wiki, documentacion de Vite, Vite chino, Vue, KaTeX, Marked y documentacion tecnica propia), corpus sintetico destilado de DeepSeek4.1flash-1017 (47 documentos y 195 pares FIM de casos dificiles) y 88 muestras de cierre sintactico estricto (separadores de tabla GFM, vallas de codigo, LaTeX, YAML Front-Matter, listas de tareas y Callout). La particion evita fugas por documento (14 fuentes independientes en validacion) y se limpian literalmente las etiquetas especiales dentro del texto.

La innovacion principal es el uso de Target-Only Loss Masking: con el formato PSM nativo de Qwen2.5, todas las etiquetas desde fim_prefix hasta fim_middle se fijan a -100, de modo que la funcion de perdida solo se calcula sobre el segmento middle y el token de fin. Esto ensena al modelo a detenerse exactamente en el punto de cierre estructural, evitando reescrituras del sufijo y bucles repetitivos.

## Capacidades

- Generacion de texto y completado FIM en Markdown, con formato PSM de Qwen2.5.
- Cierre sintactico preciso de estructuras: separadores de tablas GFM, vallas de codigo con etiqueta de lenguaje, formulas LaTeX en linea y en bloque, YAML Front-Matter, listas y Callout.
- Detencion controlada en el punto de cierre (sin reescritura del sufijo ni bucles), segun la comparativa before/after del autor.
- Razonamiento y generacion de codigo basicos heredados de Qwen2.5-Coder-0.5B.
- Capacidades multilingues limitadas a chino e ingles, con enfasis en texto mixto chino-ingles.
- Soporte conversacional (tag conversational en metadatos), aunque el uso principal es FIM.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido (no disponibles en la informacion).

## Casos de uso

- Autocompletado en el editor Qmarkdownx: el modelo recibe el prefijo y el sufijo del documento y completa la seccion intermedia; su entrenamiento con enmascaramiento de perdida en el segmento objetivo garantiza cierres limpios de tablas, formulas y bloques de codigo sin sobrescribir el texto posterior.
- Generacion de separadores de tabla GFM: al escribir la cabecera de una tabla Markdown, el modelo inserta la fila de separacion alineada (por ejemplo, | --- | --- | --- | --- |) y se detiene, evitando filas espurias.
- Relleno de celdas y filas de tablas: dado un esqueleto de tabla con huecos, completa celdas concretas respetando el numero de columnas y el estilo del documento.
- Cierre de bloques de codigo con etiqueta de lenguaje: al abrir una valla triple, el modelo anota el lenguaje (python, bash, etc.) y, al final del bloque, emite la valla de cierre sin repetir el codigo siguiente.
- Edicion de formulas LaTeX en documentacion tecnica: completa expresiones en linea o en bloque (por ejemplo, terminos de una serie de Fourier o una expresion de error cuadratico medio) y cierra correctamente los delimitadores.
- Gestion de YAML Front-Matter: completa pares clave-valor en cabeceras de documentos (fecha, autor, etiquetas) respetando la indentacion y el cierre del bloque.
- Continuacion de listas y tareas en documentacion: al final de una lista, genera el siguiente elemento coherente en idioma y estilo, sin repetir el ultimo item.
- Integracion en pipelines de documentacion: mediante ONNX o GGUF puede incrustarse en herramientas de escritorio o web para asistir la redaccion de README, guias y wikis en chino e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor presenta una comparativa cualitativa before/after sobre un conjunto fijo de 30 pruebas que cubren tablas, formulas, vallas de codigo, YAML y redaccion mixta chino-ingles:

| Escenario | Base Qwen2.5-Coder-0.5B (antes) | Qmarkdownx-FIM-0.5B (despues) |
|---|---|---|
| Separador de tabla de 4 columnas | Escribe 6 filas extra tras el separador | Emite solo la fila separadora |
| Continuacion de fila de tabla | Bucle de repeticion de texto | Fila nueva coherente |
| Etiqueta de lenguaje en valla de codigo | Repite el codigo siguiente | Emite la etiqueta de lenguaje |
| Cierre de valla de codigo | Repite el texto posterior | Emite la valla de cierre |
| Formula de Euler en linea | Calculo incorrecto y desbordamiento de delimitador | Expresion correcta y cierre |
| Formula de error cuadratico medio | Duplica el delimitador de bloque | Expresion correcta sin duplicar |
| Item de lista en ingles | Bucle de 9 repeticiones | Item nuevo coherente |
| Relleno dentro de frase tecnica (GIS) | Contradice el contexto posterior | Frase coherente con el contexto |

Estos resultados son cualitativos y provienen del propio autor; no constituyen una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en BF16 (pesos de 988 MB), ~530 MB con GGUF Q8_0, ~400 MB con GGUF Q4_K_M, ~475 MB con ONNX q4f16 y ~770 MB con ONNX q4.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; en la practica funciona en CPU, en GPU integrada y en GPUs de consumo como RTX 3060, RTX 4060 o superiores. El autor menciona aceleracion Vulkan en escritorio y WebGPU en navegador.
- Compatibilidad con GPU de consumo: si, en practicamente cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: Ollama (con el Modelfile incluido en gguf/), llama.cpp mediante GGUF, Transformers con safetensors, ONNX Runtime (WebGPU o WASM) y Transformers.js en navegador. El autor indica compatibilidad con text-generation-inference y endpoints compatibles.
- Latencia y throughput: el autor menciona respuestas de decenas de milisegundos en escritorio con GGUF Q4_K_M; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qmarkdownx-FIM-0.5B | 0,5B | No disponible (entrenado a 768) | FIM Markdown, chino-ingles | Apache 2.0 | HF, GGUF, ONNX |
| Qwen/Qwen2.5-Coder-0.5B | 0,5B | No disponible | Generacion de codigo general | Apache 2.0 | HF |
| QIXIANG-259/Qmarkdownx-FIM-1.5B | 1,5B (segun nombre) | No disponible | FIM Markdown, version de mayor precision | No disponible en la informacion | HF |
| CodeLlama-7B (referencia FIM) | 7B | 16k segun documentacion publica del modelo | FIM de codigo general | Llama 2 | HF |

La comparativa se limita a modelos de la misma familia o categoria; no se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El modelo es muy pequeno (0,5B) y su capacidad de comprension semantica es limitada; el autor recomienda la variante Qmarkdownx-FIM-1.5B para tareas de mayor exigencia.
- Entrenado esencialmente sobre Markdown tecnico en chino e ingles; el rendimiento en otros idiomas o generos (narrativa, legal, etc.) no esta verificado.
- El conjunto de evaluacion es propio y de 30 pruebas; no hay evaluacion independiente ni benchmarks estandar.
- Riesgo de alucinacion en contenido factual: al ser un modelo de completado, puede generar texto plausible pero incorrecto, especialmente en dominios fuera del corpus.
- El contexto de entrenamiento es de 768 tokens; aunque la arquitectura base soporte ventanas mayores, el comportamiento en contextos mas largos no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de la licencia del modelo base Qwen2.5-Coder-0.5B (tambien Apache 2.0).
- Orientado a FIM; su uso como chatbot o agente conversacional no ha sido optimizado y no dispone de tool calling.
- La model card del autor esta truncada en la seccion de limitaciones, por lo que puede haber advertencias adicionales no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Variante de mayor precision: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B
- Editor Qmarkdownx: https://qmarkdownx.qxtime.dev/
- Editor web: https://qmarkdownx.qxtime.dev/editor
- Repositorio GitHub: https://github.com/QIXIANG-258/Qmarkdownx
- Notebooks de entrenamiento: https://github.com/QIXIANG-258/Qmarkdownx/tree/main/training
- GGUF Q4_K_M: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B/blob/main/gguf/Qmarkdownx-FIM-0.5B-Q4_K_M.gguf
- GGUF Q8_0: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B/blob/main/gguf/Qmarkdownx-FIM-0.5B-Q8_0.gguf
- Modelfile para Ollama: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B/blob/main/gguf/Modelfile
- ONNX q4f16: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B/blob/main/onnx/model_q4f16.onnx
- ONNX q4: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B/blob/main/onnx/model_q4.onnx
- Pesos safetensors: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B/blob/main/model.safetensors

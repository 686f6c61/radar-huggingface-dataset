# sam-llm-dev/Llama-3.2-1B-SAM-GGUF

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino mediante FFT completo sobre `meta-llama/Llama-3.2-1B-Instruct`, desarrollado por el usuario `sam-llm-dev`. Su objetivo declarado es ofrecer explicaciones educativas densas en hechos, rapidas y con una huella de memoria muy reducida, de modo que pueda ejecutarse en hardware de consumo modesto, dispositivos de borde y entornos con poca VRAM.

El modelo se distribuye en formato GGUF (con variantes cuantizadas F16, Q8_0 y Q4_K_M, ademas de una version posterior v1.3-Q4_K_M) y se apoya en un dataset propio denominado `SAM-Family-Dataset`. La model card lo presenta como un asistente conversacional en ingles, orientado a estudiantes y docentes, con una via de mejora prevista para la version 2.0 basada en RAG y en una herramienta de calculo en Python.

Es relevante para desarrolladores interesados en motores de inferencia local de muy bajo coste (del orden de 1 a 3 GB de VRAM/RAM segun cuantizacion) y para quienes quieran evaluar los limites reales de un modelo de 1B en tareas aritmeticas y de razonamiento factual. Los resultados publicados por el autor son bajos en matemáticas, y el propio autor advierte de que no debe confiarse en el modelo para ese tipo de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 1B; ajuste fino FFT completo) |
| Parametros totales | No disponible de forma verificada (el modelo base es Llama-3.2-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_K_M (y version v1.3-Q4_K_M) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | GGUF (distribucion principal); biblioteca declarada `transformers` |
| Repo en Hugging Face | 13,8 GB |
| Descargas / likes | 3.867 descargas / 2 likes |
| Fecha de creacion / actualizacion | 2026-11-22 / 2026-12-27 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only con atencion completa por capas y tokenizador de Llama 3. Sobre esa base se aplica un ajuste fino supervisado con fine-tuning completo (FFT, segun las etiquetas `fft` y la descripcion de la model card), es decir, actualizando todos los parametros en lugar de usar LoRA o adaptadores. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (`SAM-Family-Dataset`), ni el uso de RLHF, DPO u otros metodos de alineacion posteriores.

La innovacion tecnica del proyecto no esta en la arquitectura, sino en el empaquetado operativo: se ofrecen cuantizaciones GGUF para minimizar el consumo de memoria y un script de ejemplo en la model card que levanta una interfaz Gradio con `llama_cpp`, acompañado de un calculador en Python basado en evaluacion de AST y de un mecanismo de recuperacion (RAG) sobre un indice propio (`sam-llm-dev/SAM_RAG`) organizado en 20 temas JSONL que abarcan desde matematicas y fisica hasta economia, medicina o historia. Este calibrador en Python externo busca compensar las carencias aritmeticas del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, con estilo orientado a explicaciones educativas y concisas.
- Razonamiento basico y descomposicion de conceptos para fines didacticos.
- Ejecucion local en entornos de muy baja memoria mediante cuantizacion GGUF.
- Integracion con un calibrador externo en Python (evaluacion de expresiones aritmeticas y funciones matematicas de la libreria `math`) a traves del script de la model card.
- Soporte previsto de recuperacion aumentada (RAG) sobre el indice `sam-llm-dev/SAM_RAG` por temas (matematicas, fisica, biologia, astronomia, filosofia, derecho no aplica, etc. segun la lista de 20 ficheros JSONL).
- Compatibilidad declarada con `endpoints_compatible` en los metadatos de Hugging Face.
- No se documentan capacidades de vision, audio, tool calling nativo, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Apoyo al estudio en local sin conexion: estudiantes que ejecutan el modelo cuantizado en Q4_K_M (en torno a 1,0-1,3 GB de RAM/VRAM) para obtener explicaciones breves de conceptos en portatiles sin GPU.
- Tutoria escolar en dispositivos de borde: integracion en Raspberry Pi o mini-PC con llama.cpp para responder preguntas guiadas en ingles, aprovechando el estilo didactico del ajuste fino.
- Prototipado rapido de asistentes conversacionales: validar un chatbot educativo embebido en una aplicacion web con Gradio, sin coste de API y con latencia baja, antes de invertir en un modelo mayor.
- Enseñanza de tecnicas de cuantizacion y despliegue: el repositorio sirve como caso practico de FFT, empaquetado GGUF y comparativa F16 frente a Q8_0 y Q4_K_M en un contexto docente.
- Complemento de calculo para entornos sin herramientas de ejecucion: con el script de la model card (calibrador AST), se pueden resolver expresiones matematicas de forma determinista y usar el modelo solo para explicar el resultado.
- Experimentacion con RAG ligero: el indice SAM_RAG y el codigo de carga por temas permiten montar un sistema de recuperacion de bajo coste para practicar tecnicas de chunking y seleccion de contexto.
- Base para ajustes especificos de nicho: al tratarse de una licencia Llama 3.2 permitida para uso comercial con condiciones, puede servir de punto de partida para derivados de dominio en ingles y con hardware restringido.

## Benchmarks y rendimiento

El autor publica una evaluacion interna de 20 preguntas con y sin calibrador de Python. No se identifican los benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); los datos disponibles son los siguientes:

| Variante | Sin Python (estandar) | Con Python (code interpreter) |
|---|---|---|
| Llama-3.2-1B-SAM-v1.0-F16.gguf | 35,0 % (7/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf | 20,0 % (4/20) | 20,0 % (4/20) |

El propio autor advierte de que estos resultados no son optimos y que el modelo no debe emplearse para matematicas sin herramientas externas. La version 2.0 anunciada en la hoja de ruta incorporara RAG y un calibrador/ejecutor en Python para mejorar la verificacion de hechos. No hay mas resultados de benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card: F16, 2,5-3,0 GB; Q8_0, 1,5-2,0 GB; Q4_K_M, 1,0-1,3 GB (incluye sobrecarga de la ventana de contexto).
- GPU: no se especifican modelos concretos. La intencion declarada es que pueda ejecutarse con descarga parcial o total a GPU en tarjetas de gama baja (el perfil de VRAM indicado encaja con GPUs de consumo actuales y con iGPUs/SoC de 4 GB o mas, aunque no se cita ninguna por nombre).
- Cabe en GPU de consumo: si, en tarjetas actuales con 4 GB o mas de VRAM en la version Q4_K_M; con F16 haria falta 4 GB o mas.
- Despliegue: `llama_cpp` (script de Gradio incluido en la model card); al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners basados en GGUF. La metadata indica `transformers` y `endpoints_compatible`, aunque no se proporcionan pesos safetensors en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM (este) | Base Llama-3.2-1B (no verificado) | No disponible | 35 % F16 / 40 % con Python en evaluacion propia de 20 preguntas | Llama 3.2 Community | Hugging Face (GGUF) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B aprox. (segun ficha oficial) | 128 k aprox. (segun ficha oficial) | No disponible en la informacion proporcionada | Llama 3.2 Community | Hugging Face |
| Gemma 3 1B Instruct | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible | Gemma Terms of Use | Hugging Face |
| SmolLM2-1.7B-Instruct | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible | Apache 2.0 (segun distribucion habitual) | Hugging Face |

La comparativa debe interpretarse con cautela: los datos de los modelos alternativos no se han consultado durante la redaccion de esta ficha y no se dispone de benchmarks equivalentes bajo la misma metodologia que la evaluacion del autor.

## Limitaciones y advertencias

- Rendimiento aritmetico pobre: el autor recomienda explicitamente no confiar en el modelo para matematicas; en Q4_K_M la puntuacion se mantuvo en 4/20 incluso con calibrador.
- Solo ingles: la tarjeta declara `language: en`, sin soporte multilingue verificado.
- Riesgo de alucinacion alto, inherente a un modelo de 1B ajustado sobre un dataset pequeño y propio; no hay datos de evaluacion de factualidad mas alla de la prueba interna de 20 preguntas.
- No se documenta longitud de contexto soportada tras el ajuste fino; la ventana disonible en la model card debe tratarse como no verificada.
- No hay evidencia publicada de tool calling nativo ni de un modo de razonamiento explicito; las capacidades de herramientas dependen del script externo.
- Licencia Llama 3.2 Community: permite uso comercial con condiciones (atribucion, politica de uso aceptable y cumplimiento de umbrales para productos derivados). Debe revisarse el texto completo antes de desplegar.
- El estado del recuento de parametros en Hugging Face esta sin verificar; el tamaño del repositorio (13,8 GB) refleja probablemente los distintos ficheros GGUF, no un unico modelo.
- La hoja de ruta (v2.0 con RAG y calibrador) indica que el proyecto esta en evolucion y que las variantes actuales pueden quedar sustituidas; la evaluacion tecnica deberia basarse en la version concreta que se despliegue.
- La model card contiene un aviso explicito del autor reconocido como limitacion: los resultados actuales se consideran insuficientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Dataset RAG referenciado: https://huggingface.co/datasets/sam-llm-dev/SAM_RAG
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

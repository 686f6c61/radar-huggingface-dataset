# sam-llm-dev/Llama-3.2-3B-SAM

## Resumen

Llama-3.2-3B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sam-llm-dev`. Su objetivo declarado es ofrecer explicaciones educativas densas en hechos y de forma concisa, con un consumo de VRAM reducido que permita ejecutarlo en hardware de consumo modesto y dispositivos edge. El modelo se distribuye en formato safetensors bajo la libreria `transformers`, con variantes GGUF publicadas en un repositorio separado.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B (3.210 millones de parametros, contexto de 128.000 tokens segun la especificacion del modelo base de Meta) y esta especializado en tareas conversacionales y docentes, con soporte unicamente para ingles. Su relevancia actual radica en su enfasis en despliegue de bajo consumo: el autor publica estimaciones de VRAM de entre 2,5 y 7,5 GB segun la cuantizacion, lo que lo situa al alcance de GPUs consumer y de placas como Raspberry Pi o dispositivos con memoria unificada.

No obstante, las evaluaciones publicadas por el propio autor muestran un rendimiento limitado en tareas matematicas (entre el 25 % y el 55 % en un conjunto de 20 problemas), y el autor advierte explicitamente de que el modelo no debe usarse como fuente fiable para calculos. Se trata, por tanto, de un modelo experimental y educativo, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.210 millones (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (variantes GGUF publicadas en repositorio separado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Llama-3.2-3B-SAM-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA (cuantizacion de 4 bits durante el entrenamiento con adaptadores de bajo rango) sobre `meta-llama/Llama-3.2-3B-Instruct`. La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU. No se introducen modificaciones arquitectonicas respecto al modelo base.

El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El dataset utilizado se identifica como `sam-llm-dev/SAM-Family-Dataset`, pero no se proporcionan estadisticas sobre su tamano o contenido. La model card menciona como trabajo futuro (v2.0) la incorporacion de un pipeline de generacion aumentada por recuperacion (RAG) junto con una herramienta de calculo en Python, lo que sugiere que el ajuste actual no incluye verificado de hechos ni ejecucion de codigo integrada.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas concisas y densas en hechos.
- Razonamiento basico y descomposicion de conceptos para estudiantes y docentes.
- Capacidad matematica limitada: las evaluaciones del autor muestran entre el 25 % y el 55 % de acierto en 20 problemas, y el propio autor desaconseja su uso para calculos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Apoyo educativo en el aula: el modelo puede generar explicaciones breves y estructuradas de conceptos para estudiantes, aprovechando su ajuste especifico en estilo docente y su capacidad de mantener conversaciones multi-turno.
- Tutoria conversacional de bajo coste: al caber en GPUs consumer con cuantizacion Q4_K_M (2,5-3 GB de VRAM), puede desplegarse en portatiles o equipos de aula para asistencia puntual sin conexion a la nube.
- Prototipado rapido de asistentes conversacionales: su formato safetensors y compatibilidad con `transformers` permiten integrarlo en pipelines de experimentacion con pocas lineas de codigo.
- Despliegue en dispositivos edge: las variantes GGUF Q4_K_M y Q8_0 permiten ejecucion con llama.cpp u Ollama en hardware con 3-4 GB de memoria, util para demos offline.
- Generacion de resumenes y explicaciones de conceptos en documentacion tecnica en ingles, siempre que no se requiera verificacion factual estricta.
- Base para experimentos academicos de QLoRA: el modelo y su dataset asociado pueden servir como referencia para estudiar ajustes finos de bajo rango en modelos de 3B.
- No se recomienda para casos de uso que requieran matematicas fiables, soporte multilingue, tool calling o razonamiento agentico, segun las limitaciones declaradas.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre un conjunto de 20 problemas, comparando variantes cuantizadas con y sin interprete de codigo Python:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf | 50,0 % (10/20) | 45,0 % (9/20) |
| Llama-3.2-3B-SAM-v1.0-F16.gguf | 55,0 % (11/20) | 40,0 % (8/20) |
| Llama-3.2-3B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 35,0 % (7/20) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor reconoce que los resultados "no son optimos" y que el modelo no debe usarse para matematicas.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card:
  - FP16: aproximadamente 7,0-7,5 GB.
  - Q8_0: aproximadamente 4,0-4,5 GB.
  - Q4_K_M: aproximadamente 2,5-3,0 GB.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores en FP16, y en GPUs con 4 GB o menos en cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 4 GB o mas en cuantizacion Q4_K_M; en FP16 requiere al menos 8 GB.
- Opciones de despliegue: `transformers` (formato safetensors), llama.cpp, Ollama y cualquier runtime compatible con GGUF (variantes Q4_K_M, Q8_0 y F16 publicadas en el repositorio GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM | 3B | 128.000 tokens (heredado) | Llama 3.2 Community License | Hugging Face (safetensors y GGUF) | Ajuste QLoRA educativo en ingles; rendimiento matematico bajo |
| Llama-3.2-3B-Instruct (Meta) | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Modelo base oficial, evaluaciones publicas de Meta |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Soporte multilingue amplio y tool calling documentado |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Enfoque en razonamiento y codigo, multilingue |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de evaluaciones comparativas directas con Llama-3.2-3B-SAM en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento matematico bajo y explicitamente desaconsejado por el autor para calculos.
- Riesgo de alucinacion: el propio autor planea incorporar RAG y verificado de hechos en v2.0, lo que implica que la version actual no verifica afirmaciones.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Evaluacion muy limitada: los benchmarks publicados se basan en 20 problemas, insuficientes para caracterizar el rendimiento general.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la politica de uso aceptable de Meta; el uso comercial esta permitido bajo esas condiciones, pero requiere cumplir sus terminos (incluida la atribucion "Built with Llama").
- Modelo experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El pipeline no esta declarado en Hugging Face, lo que puede complicar la integracion automatica en algunos entornos.
- El modelo base es Llama 3.2 3B Instruct, pero la model card no detalla hiperparametros de entrenamiento ni composicion del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM
- Variante GGUF: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Dataset asociado: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Contacto del autor: samllmdev@gmail.com

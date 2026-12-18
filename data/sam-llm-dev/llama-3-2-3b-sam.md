# sam-llm-dev/Llama-3.2-3B-SAM

## Resumen

Llama-3.2-3B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario sam-llm-dev. Su objetivo es ofrecer explicaciones educativas densas en hechos, claras y concisas, con un enfoque explícito en un consumo reducido de VRAM para poder ejecutarse en hardware de consumo modesto y dispositivos edge.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros, con una ventana de contexto amplia heredada de la familia base (no se detalla en la model card la longitud exacta), y se distribuye en formato safetensors bajo la libreria transformers, ademas de variantes GGUF publicadas en un repositorio separado. Su relevancia actual radica en ser un ejemplo de ajuste fino ligero orientado a docencia y despliegue en entornos con recursos limitados, aunque sus propios benchmarks publicados muestran un rendimiento matematico bajo que el autor reconoce como no optimo.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos del repositorio de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (variantes GGUF publicadas en repositorio separado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License Agreement (y politica de uso aceptable de Meta) |
| Formato de pesos | safetensors (repo principal, transformers); GGUF (repo `Llama-3.2-3B-SAM-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un derivado de `meta-llama/Llama-3.2-3B-Instruct` ajustado mediante QLoRA, una tecnica de ajuste fino con cuantizacion de bajo rango que reduce drasticamente los requisitos de memoria durante el entrenamiento. La arquitectura subyacente es un transformer decoder-only denso de 3.000 millones de parametros, tipico de la familia Llama 3.2, con atencion causal estandar.

El dataset de ajuste es `sam-llm-dev/SAM-Family-Dataset`, orientado a generar explicaciones educativas concisas y con alta densidad de hechos. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El autor indica que la version v1.0 es equivalente a la v1.2 en la variante GGUF, y que el `config.json` incluido sirve unicamente para contabilizar descargas, no siendo necesario al fusionar con el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas claras y concisas.
- Desglose de conceptos para estudiantes y educadores (enfoque "teaching").
- Ejecucion en entornos de baja VRAM y dispositivos edge gracias a las variantes cuantizadas (Q4_K_M, Q8_0).
- Capacidad de razonamiento matematico limitada: los benchmarks publicados muestran un rendimiento bajo en tareas de matematicas, tanto con y sin interprete de codigo Python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria educativa automatizada: el modelo puede generar explicaciones paso a paso de conceptos academicos para estudiantes, aprovechando su ajuste especifico en contenido didactico conciso y denso en hechos.
- Asistente de aula en dispositivos de bajo coste: gracias a las variantes Q4_K_M (~2,5-3,0 GB) y Q8_0 (~4,0-4,5 GB), puede desplegarse en portatiles, mini-PC o dispositivos edge para responder preguntas frecuentes de asignaturas.
- Generacion de resumenes y notas de estudio: puede condensar material didactico en explicaciones breves y estructuradas para plataformas de aprendizaje.
- Prototipado de asistentes conversacionales en ingles: su formato conversacional y su licencia permiten usarlo como base para experimentos de chatbots educativos en entornos de investigacion.
- Evaluacion comparativa de tecnicas QLoRA: al ser un ajuste fino documentado con dataset publico, sirve como caso de estudio reproducible para investigar el impacto de QLoRA en modelos de 3B.
- Despliegue en entornos con restricciones de memoria: integrable en pipelines de inferencia local mediante llama.cpp u Ollama usando los GGUF publicados, para aplicaciones que no requieren matematicas precisas.
- Generacion de contenido de apoyo en plataformas LMS: puede alimentar respuestas a preguntas de alumnos en foros o chats integrados, siempre que las consultas se limiten a explicaciones conceptuales y no a calculos.

## Benchmarks y rendimiento

La model card publica una evaluacion propia de 20 preguntas (probablemente matematicas, dado el contexto del interprete de codigo), comparando variantes cuantizadas con y sin Python:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---:|---:|
| `Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf` | 50,0 % (10/20) | 45,0 % (9/20) |
| `Llama-3.2-3B-SAM-v1.0-F16.gguf` | 55,0 % (11/20) | 40,0 % (8/20) |
| `Llama-3.2-3B-SAM-v1.0-Q8_0.gguf` | 25,0 % (5/20) | 35,0 % (7/20) |

El autor reconoce explicitamente que estos resultados no son optimos y advierte de que el modelo no debe usarse para matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card:
  - FP16 (16 bits): ~7,0 GB - 7,5 GB.
  - Q8_0 (8 bits): ~4,0 GB - 4,5 GB.
  - Q4_K_M (4 bits): ~2,5 GB - 3,0 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM en FP16, y en GPUs de 4-6 GB con cuantizacion Q4_K_M o Q8_0; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en funcion de la cuantizacion (por ejemplo, Q4_K_M en GPUs de 4 GB en adelante).
- Opciones de despliegue: transformers (repo principal con safetensors), llama.cpp / Ollama mediante los GGUF del repositorio `Llama-3.2-3B-SAM-GGUF`, text-generation-inference (etiqueta presente en metadatos) y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM | 3B (denso) | No disponible | Benchmarks propios bajos en matematicas (25-55 % en 20 preguntas) | Llama 3.2 Community License | Hugging Face (safetensors y GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3B (denso) | No disponible en esta ficha | Modelo base de referencia; no se comparan datos en la info disponible | Llama 3.2 Community License | Hugging Face |
| Llama-3.2-3B-SAM-GGUF | 3B (denso) | No disponible | Mismos resultados que v1.0/v1.2 | Llama 3.2 Community License | Hugging Face (repo GGUF) |

No se dispone de datos comparativos con otros modelos de 3B ajustados para educacion en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento matematico bajo: el propio autor advierte de que el modelo no debe usarse para matematicas; los scores oscilan entre el 25 % y el 55 % en 20 preguntas.
- Solo ingles: no soporta castellano ni otros idiomas, lo que limita su uso en entornos hispanohablantes.
- Riesgo de alucinacion: al ser un modelo de 3B ajustado con QLoRA, es propenso a generar afirmaciones incorrectas, especialmente en contenido factual no cubierto por el dataset de ajuste.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque hereda los sesgos del modelo base Llama 3.2.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License Agreement y a la politica de uso aceptable de Meta; el uso comercial esta permitido bajo condiciones especificas de dicha licencia (no se detallan en la model card).
- Caveat de despliegue: el `config.json` incluido sirve solo para contabilizar descargas y no es necesario al fusionar con el modelo base.
- Longitud de contexto no documentada: no se especifica en la model card, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Versionado: v1.0 equivale a v1.2 en la variante GGUF; conviene verificar que variante se descarga.
- El modelo esta en desarrollo activo (roadmap v2.0 con RAG y calculadora Python), por lo que su rendimiento puede cambiar en futuras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM
- Variante GGUF: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Contacto del autor: samllmdev@gmail.com

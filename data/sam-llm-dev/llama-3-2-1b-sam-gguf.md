# sam-llm-dev/Llama-3.2-1B-SAM-GGUF

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo `meta-llama/Llama-3.2-1B-Instruct`, desarrollado por el usuario independiente sam-llm-dev. Su objetivo es ofrecer explicaciones educativas densas en datos, claras y concisas, manteniendo un consumo de recursos muy bajo para poder ejecutarse en hardware de consumo, dispositivos de borde e incluso entornos móviles.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 1.235.814.432 parametros totales y una ventana de contexto heredada del modelo base de Meta (128.000 tokens, aunque no se documenta de forma explicita en la model card). Se distribuye principalmente en formato GGUF cuantizado, lo que facilita su despliegue con llama.cpp y Ollama en equipos con poca VRAM.

Su relevancia actual radica en el nicho de asistentes educativos ligeros: el autor publica requisitos de hardware muy concretos (desde aproximadamente 1 GB en Q4_K_M hasta 3 GB en FP16) y reconoce abiertamente las limitaciones del modelo en matematicas, con una hoja de ruta hacia la version 2.0 que incorporara RAG y ejecucion de codigo en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Llama 3.2, 128.000 tokens) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | GGUF (repo con libreria transformers y QLoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA sobre `meta-llama/Llama-3.2-1B-Instruct`, que a su vez emplea la arquitectura transformer decoder-only de Llama 3.2 con normalizacion RMSNorm, activacion SwiGLU y atencion con RoPE. Al tratarse de un ajuste QLoRA, los pesos base se mantienen cuantizados en 4 bits durante el entrenamiento y se entrenan adaptadores de bajo rango, lo que permite ajustar el modelo con recursos limitados.

El entrenamiento se realizo sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, orientado a explicaciones educativas. Segun el changelog, la version 1.1 utilizo un conjunto deduplicado para aumentar la variedad y la version 1.2 amplio el dataset a 4.500 lineas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se describen innovaciones tecnicas propias mas alla del ajuste QLoRA.

## Capacidades

- Generacion de texto conversacional orientada a explicaciones educativas claras y concisas.
- Desglose de conceptos para estudiantes y docentes (enfoque "teaching").
- Ejecucion en entornos de bajos recursos: edge devices, moviles y GPUs de consumo.
- Soporte de cuantizacion GGUF para despliegue ligero (FP16, Q8_0, Q4_K_M).
- Capacidad de razonamiento matematico limitada: el propio autor advierte que no debe usarse para matematicas.
- Soporte de "code interpreter" en la evaluacion del autor (mejora los resultados en Q8_0 y FP16).
- Capacidades multilingues: solo ingles documentado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente educativo para estudiantes: el modelo esta ajustado para desglosar conceptos de forma clara y concisa, por lo que encaja en aplicaciones de tutoria o explicaciones paso a paso en ingles.
- Despliegue en dispositivos de borde: con Q4_K_M (~1,0-1,3 GB) puede ejecutarse en Raspberry Pi, moviles o portatiles modestos mediante llama.cpp u Ollama, sin GPU dedicada.
- Prototipado rapido de chatbots: su bajo consumo permite iterar en local con recursos minimos antes de escalar a modelos mayores.
- Educacion y experimentacion con QLoRA: sirve como ejemplo practico de ajuste fino de un modelo de 1B con tecnicas de cuantizacion para investigadores que quieran replicar el flujo.
- Generacion de material didactico breve: resumenes y explicaciones de conceptos en ingles para plataformas de aprendizaje.
- Evaluacion de pipelines con code interpreter: el autor documenta mejoras al combinar el modelo con ejecucion de Python, util para prototipos de asistentes que delegan calculos en herramientas externas.
- Filtrado o preprocesado de texto en ingles: tareas simples de clasificacion o reformulacion donde el coste computacional es prioritario.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son una evaluacion propia sobre 20 preguntas (7/20, 8/20, etc.), sin especificar el benchmark estandar empleado:

| Variante | Sin Python (estandar) | Con Python (code interpreter) |
|---|---|---|
| Llama-3.2-1B-SAM-v1.0-F16.gguf | 35,0 % (7/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf | 20,0 % (4/20) | 20,0 % (4/20) |

El autor reconoce explicitamente que estos resultados "no son optimos" y que el modelo no debe usarse para matematicas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada (segun el autor, incluyendo overhead de contexto):
  - FP16: ~2,5-3,0 GB.
  - Q8_0: ~1,5-2,0 GB.
  - Q4_K_M: ~1,0-1,3 GB.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en iGPU con suficiente RAM compartida.
- Cabe en GPU de consumo: si, en todas las gamas actuales; en Q4_K_M puede ejecutarse solo con RAM de sistema.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); compatible con transformers por la libreria declarada; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM | 1,24 B | no disponible (base: 128k) | Llama 3.2 | GGUF | Ajuste QLoRA educativo, solo ingles |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128k | Llama 3.2 | safetensors, GGUF | Modelo base de Meta, multilingue |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa ligera multilingue |
| Gemma-2-2B-it | 2,6 B | 8k | Gemma Terms | safetensors, GGUF | Mayor tamano, contexto menor |

La comparativa se basa en datos publicos de los modelos alternativos; no se dispone de resultados de benchmarks comparativos directos con Llama-3.2-1B-SAM en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento matematico muy limitado: el autor advierte explicitamente que no debe usarse para matematicas; los resultados propios oscilan entre el 20 % y el 40 % en su evaluacion de 20 preguntas.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion: al ser un modelo de 1B ajustado con un dataset pequeno (4.500 lineas en v1.2), la fidelidad factual es limitada; el autor planea RAG en v2.0 para mitigarlo.
- Sesgos: no documentados en la model card; al heredar el modelo base de Meta, pueden persistir sesgos del preentrenamiento.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License Agreement y a la politica de uso aceptable de Meta; revisar condiciones para uso comercial.
- Contexto: no se documenta explicitamente la ventana efectiva tras el ajuste; el modelo base soporta 128k, pero el ajuste puede no preservar ese rendimiento.
- No hay evidencia de soporte de tool calling ni de razonamiento multi-paso; no recomendado para pipelines de agentes sin validacion previa.
- Proyecto de autor independiente con pocas descargas (2.263) y likes (2); madurez y mantenimiento inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Meta: https://www.llama.com/usage-policy/
- Contacto del autor: samllmdev@gmail.com

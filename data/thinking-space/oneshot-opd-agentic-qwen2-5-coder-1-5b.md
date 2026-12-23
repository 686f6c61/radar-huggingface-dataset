# Thinking-Space/OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B

## Resumen

OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct desarrollado por Thinking-Space, orientado a generacion de texto con capacidades de function calling y comportamiento agentico. El modelo se obtiene mediante destilacion on-policy (On-Policy Distillation, OPD) desde el profesor Hammer2.1-1.5b, utilizando un unico prompt muestreado aleatoriamente del dataset Salesforce/xlam-function-calling-60k y exportado en el paso 300 de entrenamiento.

La relevancia del modelo es metodologica: el paper asociado (arXiv:2609.04172) explora si la destilacion on-policy puede ser efectiva con un solo ejemplo de entrenamiento. El resultado reportado es una mejora en BFCL v3 de 70,78 (modelo base) a 76,02, acercandose al profesor Hammer2.1-1.5b con 78,95, lo que sugiere que la senal del profesor en modo on-policy puede transferir capacidades de function calling con muy pocos datos.

El modelo tiene 1.777.088.000 parametros, arquitectura Qwen2, ventana de contexto configurada durante el entrenamiento de 4.096 tokens para prompt y 2.048 para respuesta, licencia Apache 2.0 y soporte unicamente para ingles segun los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decoder-only) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt / 2.048 tokens de respuesta durante entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, pero no se listan formatos especificos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.777.088.000 parametros. Sobre esa base se aplica On-Policy Distillation (metodo sampled-token) usando como profesor Hammer2.1-1.5b. El entrenamiento consta de 300 pasos, con 64 rollouts por paso, optimizador AdamW y tasa de aprendizaje 1e-6. La longitud maxima de prompt es 4.096 tokens y la de respuesta 2.048 tokens.

El dato distintivo del entrenamiento es que la destilacion se realiza con un unico prompt muestreado aleatoriamente de Salesforce/xlam-function-calling-60k, exportado en el paso 300. No se menciona el uso de RLHF ni DPO en la informacion disponible. La innovacion tecnica principal es precisamente demostrar la viabilidad de la destilacion on-policy con un solo ejemplo, evaluada mediante BFCL v3.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool calling, con especial enfasis en el formato de llamadas a herramientas evaluado por BFCL v3.
- Comportamiento agentico: el modelo esta etiquetado como "agentic" y entrenado para resolver tareas que requieren invocar herramientas.
- Razonamiento multi-paso orientado a agentes (segun la etiqueta agentic y el dataset de function calling).
- Generacion de codigo heredada del base Qwen2.5-Coder-1.5B-Instruct (capacidad del modelo base, no evaluada especificamente en esta ficha).
- Capacidades multilingues: solo ingles segun los metadatos.
- No se mencionan modos de razonamiento extendido (etiquetas think), vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de llamada a herramientas en produccion: el modelo puede recibir una peticion del usuario y emitir una llamada estructurada a una API o funcion, gracias a su entrenamiento especifico en function calling y a su resultado de 76,02 en BFCL v3.
- Asistentes conversacionales con acceso a herramientas: integrado en un bucle de agente que ejecuta la funcion solicitada y devuelve el resultado al modelo para continuar la conversacion multi-turno.
- Automatizacion de consultas a APIs externas: por ejemplo, consultar el clima, bases de datos o servicios REST a partir de lenguaje natural, como muestra el ejemplo de uso de la model card.
- Prototipado rapido de pipelines agenticos: al tener solo 1.777 millones de parametros, puede desplegarse en entornos de desarrollo y pruebas sin infraestructura GPU dedicada.
- Evaluacion de tecnicas de destilacion: el modelo sirve como referencia reproducible para investigar el efecto de la destilacion on-policy con un solo ejemplo, comparando contra el base y el profesor en BFCL v3.
- Componente de enrutamiento de herramientas en sistemas mayores: un modelo pequeno y rapido que decide que funcion invocar antes de delegar en un modelo mayor para la respuesta final.
- Educacion e investigacion en function calling: util para experimentos academicos sobre agentes con presupuesto computacional reducido.

## Benchmarks y rendimiento

| Benchmark | Student Base (Qwen2.5-Coder-1.5B-Instruct) | OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B | Teacher (Hammer2.1-1.5b) |
|---|---:|---:|---:|
| BFCL v3 | 70,78 | 76,02 | 78,95 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para pesos (1.777 millones de parametros x 2 bytes), mas margen para KV cache y activaciones; en la practica, entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,8 GB de pesos mas overhead.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,9 GB de pesos mas overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 8 GB o mas, y en cuantizacion 4 bits puede ejecutarse en equipos con 4-6 GB.
- Opciones de despliegue: transformers (metodo oficial mostrado en la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), y previsiblemente llama.cpp, Ollama o vLLM mediante conversion a GGUF o carga directa, aunque no se documentan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B | 1.777.088.000 | 4.096 prompt / 2.048 respuesta (entrenamiento) | 76,02 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.777.088.000 | no disponible en la informacion | 70,78 | Apache 2.0 | Hugging Face |
| Hammer2.1-1.5b (profesor) | no disponible en la informacion | no disponible en la informacion | 78,95 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Entrenado con un unico prompt de function calling: la mejora en BFCL v3 es solida, pero la generalizacion a dominios de herramientas muy distintos no esta evaluada en la informacion disponible.
- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en llamadas a funciones: como todo modelo de function calling, puede inventar nombres de funciones o argumentos si el esquema de herramientas no se proporciona con precision.
- La ventana de contexto documentada (4.096 tokens de prompt) es la usada en entrenamiento; no se garantiza un comportamiento correcto mas alla de ese limite.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Modelo de 1.777 millones de parametros: su capacidad de razonamiento complejo y generacion de codigo es limitada en comparacion con modelos de mayor tamano; esta optimizado para function calling y tareas agenticas sencillas.
- No se han publicado datos de latencia, throughput ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B
- Paper: https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo profesor: https://huggingface.co/MadeAgents/Hammer2.1-1.5b
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175

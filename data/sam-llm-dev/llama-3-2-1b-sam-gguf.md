# sam-llm-dev/Llama-3.2-1B-SAM-GGUF

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino QLoRA del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario sam-llm-dev y publicado en Hugging Face bajo el formato GGUF. El objetivo declarado del autor es ofrecer explicaciones educativas densas en hechos, rapidas y con un consumo de VRAM muy bajo, de modo que el modelo pueda ejecutarse en hardware de consumo modesto, dispositivos de borde e incluso entornos moviles. Con 1.235.814.432 parametros, se posiciona como una alternativa ligera para tareas conversacionales y de divulgacion tecnica.

La relevancia de este modelo radica en su enfoque practico: prioriza el despliegue eficiente (cuantizaciones Q4_K_M y Q8_0 con huellas de 1-2 GB) sobre el rendimiento bruto. Segun la model card, el autor reconoce explicitamente que los resultados de evaluacion no son optimos y desaconseja su uso para matematicas, lo que lo convierte en una pieza adecuada para prototipado educativo y experimentacion con hardware limitado, no para produccion critica.

El modelo se distribuye unicamente en ingles, bajo la licencia Llama 3.2 Community License, y su repositorio incluye pesos en formato GGUF ademas de la configuracion de transformers. La version v1.1 incorpora un conjunto de entrenamiento deduplicado para mejorar la variedad del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama-3.2-1B-Instruct) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License Agreement) |
| Formato de pesos | GGUF (repo); safetensors disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Llama-3.2-1B-Instruct, con 1.235 millones de parametros. El ajuste se realizo mediante QLoRA, una tecnica de fine-tuning con cuantizacion de bajo rango que permite adaptar modelos grandes con requisitos de memoria reducidos. El dataset empleado es sam-llm-dev/SAM-Family-Dataset, y la version v1.1 utilizo una version deduplicada del mismo para incrementar la variedad de los ejemplos de entrenamiento.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO posteriores al ajuste supervisado. El autor menciona en su hoja de ruta una futura version v2.0 que incorporaria un pipeline de RAG junto con una herramienta de calculo en Python para verificar hechos, lo que sugiere que el modelo actual no incluye mecanismos de verificacion factual integrados.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas concisas y densas en hechos.
- Razonamiento basico y descomposicion de conceptos para estudiantes y educadores.
- Ejecucion de tareas de codigo limitadas, segun los resultados de evaluacion con interprete de Python (hasta un 40% en la prueba interna).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Prototipado educativo en hardware de consumo: el modelo puede generar explicaciones de conceptos basicos de ciencia e ingenieria en un portatil sin GPU dedicada, gracias a su huella de 1,0-1,3 GB en Q4_K_M.
- Tutoria automatizada para estudiantes: permite conversaciones multi-turno en ingles sobre temas academicos, adecuado por su ajuste especifico en divulgacion clara y concisa.
- Despliegue en dispositivos de borde: su tamano reducido permite integrarlo en aplicaciones moviles o sistemas embebidos con poca memoria, donde modelos de mayor tamano no caben.
- Generacion de material didactico: puede redactar resumenes y explicaciones breves para guias de estudio, aprovechando su enfoque en densidad de hechos.
- Experimentacion con QLoRA y GGUF: sirve como caso de estudio reproducible para investigadores que quieran replicar pipelines de ajuste fino de bajo coste sobre Llama 3.2.
- Asistente conversacional offline: al ejecutarse con llama.cpp u Ollama en CPU, puede ofrecer respuestas conversacionales sin conexion en entornos con recursos limitados.
- Banco de pruebas para pipelines de evaluacion: util como modelo de referencia ligero en pruebas de integracion de sistemas de inferencia (vLLM, TGI, llama.cpp) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion interna del autor, sobre un conjunto de 20 preguntas:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| Llama-3.2-1B-SAM-v1.0-F16.gguf | 35,0% (7/20) | 40,0% (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q8_0.gguf | 25,0% (5/20) | 40,0% (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf | 20,0% (4/20) | 20,0% (4/20) |

El autor advierte explicitamente que estos resultados no son optimos y que el modelo no debe utilizarse para matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: FP16 ~2,5-3,0 GB; Q8_0 ~1,5-2,0 GB; Q4_K_M ~1,0-1,3 GB (incluye overhead de la ventana de contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M (por ejemplo, GTX 1650, RTX 3050); para FP16 se recomienda al menos 4 GB (GTX 1050 Ti o superior).
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM | 1,24 B | no disponible | Llama 3.2 | GGUF | Ajuste educativo QLoRA, solo ingles |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128 K (segun model card oficial) | Llama 3.2 | safetensors | Modelo base, multilingue, mas generalista |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 K | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva y mejor soporte multilingue |
| SmolLM2-1.7B-Instruct | 1,71 B | 8 K | Apache 2.0 | safetensors, GGUF | Enfocado en eficiencia y despliegue en dispositivo |

La comparativa se basa en caracteristicas publicas de los modelos citados; no se dispone de datos de rendimiento comparables en la informacion proporcionada para Llama-3.2-1B-SAM.

## Limitaciones y advertencias

- Rendimiento limitado: los propios benchmarks internos del autor muestran tasas de acierto de entre el 20% y el 40%, insuficientes para tareas de precision.
- No apto para matematicas: el autor lo desaconseja explicitamente para calculo numerico.
- Riesgo de alucinacion: al ser un modelo de 1,2 B de parametros sin mecanismos de verificacion, puede generar afirmaciones incorrectas con apariencia de certeza.
- Solo ingles: no soporta castellano ni otros idiomas, lo que limita su uso en entornos hispanohablantes.
- Contexto no documentado: se desconoce la longitud de contexto efectiva tras el ajuste fino, lo que dificulta planificar conversaciones largas.
- Licencia restrictiva: la Llama 3.2 Community License impone condiciones de uso comercial y obligaciones de atribucion; debe revisarse antes de integrarlo en productos.
- Sin garantias de produccion: el modelo es un experimento educativo del autor, sin proceso de validacion externa ni soporte.
- Datos de evaluacion escasos: la unica evaluacion publicada es interna, con 20 preguntas, lo que no permite extrapolar su calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Meta: https://www.llama.com/llama3_2/use-policy/

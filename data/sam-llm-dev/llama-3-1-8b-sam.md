# sam-llm-dev/Llama-3.1-8B-SAM

## Resumen

Llama-3.1-8B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA de `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el usuario `sam-llm-dev`. El objetivo declarado es ofrecer explicaciones educativas densas en hechos, rapidas y con un consumo de VRAM reducido, de modo que el modelo pueda ejecutarse en hardware de consumo modesto sin una gran sobrecarga de cache KV en el servidor.

El modelo se distribuye como adaptadores o pesos en formato safetensors (el repositorio ocupa 0,2 GB, coherente con un ajuste LoRA/QLoRA y no con los pesos completos de un 8B). Existe una variante GGUF publicada en un repositorio separado. La model card destaca su enfoque docente y advierte de una precision del 74% en evaluaciones matematicas multi-paso sin herramientas externas.

Es relevante ahora porque representa el patron habitual de derivados comunitarios de bajo coste sobre Llama 3.1: ajuste ligero, distribucion en safetensors y GGUF, y licencia heredada de Meta. No obstante, el repositorio no registra descargas ni likes en el momento de la consulta y la documentacion tecnica es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8B (heredados del modelo base; no se detalla el numero exacto de parametros entrenados en el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; variante GGUF publicada en repositorio separado (niveles de cuantizacion concretos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors (repo de 0,2 GB); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros con atencion por grupos (GQA) y RoPE, preentrenado y posteriormente alineado por Meta mediante instrucciones y preferencias. Sobre esa base, `sam-llm-dev` aplica un ajuste fino supervisado con QLoRA, tecnica que cuantiza los pesos base a baja precision y entrena adaptadores de bajo rango, reduciendo drasticamente los requisitos de memoria durante el entrenamiento.

El dataset empleado es `sam-llm-dev/SAM-Family-Dataset`, orientado segun la model card a explicaciones educativas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias como decodificacion especulativa o atencion lineal. La unica hoja de ruta mencionada es una version 2.0 con pipeline RAG y herramientas de calculo o ejecucion de codigo en Python, actualmente en desarrollo.

## Capacidades

- Generacion de texto en ingles con enfasis en explicaciones educativas claras y concisas.
- Desglose conceptual de definiciones y temas, segun la model card.
- Razonamiento y matematicas multi-paso con precision declarada del 74% en evaluaciones independientes sin herramientas.
- Conversacion multi-turno heredada del modelo base Instruct (no se documenta soporte explicito de tool calling ni function calling en la model card).
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Tutoria academica automatizada: el modelo puede explicar conceptos de asignaturas de grado o bachillerato en ingles, desglosando definiciones paso a paso, gracias al ajuste especifico sobre un dataset educativo.
- Asistente de estudio en equipos de bajos recursos: al estar optimizado para bajo consumo de VRAM, puede desplegarse en portatiles con GPU de consumo para sesiones de repaso y generacion de resumenes.
- Generacion de material didactico: produccion de resumenes, preguntas de repaso y explicaciones alternativas de un mismo concepto para profesores que preparan clases.
- Prototipado rapido de chatbots educativos: su tamano de 8B y formato safetensors permiten integrarlo en pipelines de investigacion con vLLM o llama.cpp sin infraestructura dedicada.
- Evaluacion comparativa de tecnicas QLoRA: util como caso de estudio para investigadores que analizan el impacto de adaptadores de bajo rango sobre modelos Instruct.
- Despliegue en entornos con restricciones de memoria: la variante GGUF permite ejecucion en CPU o GPU con poca VRAM mediante llama.cpp u Ollama para pruebas locales.
- Base para pipelines RAG en la hoja de ruta v2.0: integrable como generador en arquitecturas de recuperacion aumentada cuando se combine con herramientas de calculo externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Evaluacion matematica multi-paso independiente | 74% de precision | Sin herramientas externas; la model card advierte de no usar el checkpoint para calculos numericos no verificados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica que esta optimizado para bajo consumo de VRAM y para evitar una gran sobrecarga de cache KV en el servidor. Como referencia del modelo base Llama 3.1 8B, en cuantizacion de 4 bits suele requerir en torno a 5-6 GB de VRAM, y en fp16 alrededor de 16 GB, pero estos valores no estan confirmados para este ajuste.
- GPU recomendadas: no especificadas en la informacion disponible.
- Compatibilidad con GPU de consumo: la model card afirma que puede ejecutarse en hardware de consumo modesto, aunque no enumera modelos concretos.
- Opciones de despliegue: no documentadas para el repositorio safetensors; existe una variante GGUF que habilita llama.cpp, Ollama u otros motores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-SAM | 8B (base) | No disponible | Explicaciones educativas, bajo VRAM | Llama 3.1 Community License | Hugging Face (repo safetensors + repo GGUF) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (segun documentacion de Meta) | Asistente general | Llama 3.1 Community License | Hugging Face |
| Llama-3.1-8B-SAM-GGUF | 8B (base) | No disponible | Misma finalidad, formato GGUF | Llama 3.1 Community License | Hugging Face (repo del mismo autor) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que no es posible establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- Precision matematica limitada: 74% en evaluaciones multi-paso sin herramientas; la propia model card desaconseja su uso para calculos numericos no verificados.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual ni tasas de alucinacion.
- Idioma: soporte limitado al ingles segun la etiqueta de idioma; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no confirmada para este ajuste; no asumir los 128K del modelo base sin verificacion.
- Licencia: sujeta a Llama 3.1 Community License Agreement y a la Acceptable Use Policy de Meta; existen restricciones para uso comercial y para empresas con mas de 700 millones de usuarios mensuales, segun los terminos habituales de dicha licencia.
- Madurez del proyecto: repositorio sin descargas ni likes registrados en el momento de la consulta, con documentacion tecnica escasa y una version 2.0 aun en desarrollo.
- Soporte de herramientas: no se documenta tool calling ni function calling; la hoja de ruta menciona herramientas de calculo y ejecucion de codigo para una version futura.
- Ausencia de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval ni otros, lo que dificulta la comparacion objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM
- Variante GGUF: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Contacto del autor: samllmdev@gmail.com

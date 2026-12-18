# sam-llm-dev/Llama-3.2-1B-SAM

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo `meta-llama/Llama-3.2-1B-Instruct`, desarrollado por el usuario sam-llm-dev y publicado en Hugging Face. Su objetivo es ofrecer explicaciones educativas densas en hechos y concisas, con un consumo de recursos minimo que permita ejecutarlo en hardware de consumo modesto, dispositivos de borde y entornos con poca VRAM.

El modelo parte de la arquitectura Llama 3.2 de 1.100 millones de parametros con una ventana de contexto de 128.000 tokens, heredada del modelo base de Meta. El ajuste se realizo sobre el dataset `sam-llm-dev/SAM-Family-Dataset` y se distribuye con licencia Llama 3.2, lo que permite uso comercial bajo los terminos de dicha licencia. Su relevancia radica en ser una alternativa ligera para tareas de tutoria y explicacion conceptual en entornos donde no es viable desplegar modelos de mayor tamano.

El proyecto incluye variantes cuantizadas en formato GGUF (F16, Q8_0 y Q4_K_M) publicadas en un repositorio separado, lo que facilita su ejecucion con llama.cpp y Ollama en equipos con 1-3 GB de memoria disponible. El autor reconoce explicitamente que los resultados en matematicas no son optimos y que el modelo no deberia usarse como fuente fiable para calculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.100 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (variantes GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer decoder-only de Llama 3.2, con normalizacion RMSNorm, atencion con RoPE y activacion SwiGLU, tal como se define en el modelo base `meta-llama/Llama-3.2-1B-Instruct`. El ajuste se realizo mediante QLoRA (cuantizacion de bajo rango) sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, orientado a generar explicaciones educativas concisas y con densidad de hechos.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales al ajuste. El autor indica que el modelo esta optimizado para un consumo reducido de VRAM y que la version 2.0 en desarrollo incorporara un pipeline de RAG combinado con una herramienta de calculo en Python para verificar hechos y mejorar el rendimiento en tareas matematicas.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas claras y concisas.
- Razonamiento basico y descomposicion de conceptos para estudiantes y educadores.
- Capacidad limitada de matematicas: el propio autor advierte que no debe usarse como fuente fiable para calculos.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto de 128.000 tokens heredada del modelo base.
- Ejecucion en entornos de baja VRAM y dispositivos de borde mediante variantes cuantizadas GGUF.
- No se documenta soporte explicito de tool calling, function calling, agentes o capacidades multimodales (vision, audio) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Tutoria educativa en linea: el modelo puede generar explicaciones conceptuales breves y densas en hechos para estudiantes, aprovechando su ajuste especifico en tareas de ensenanza y su bajo consumo de recursos para servir a multiples usuarios en hardware modesto.
- Asistente de estudio embebido en aplicaciones moviles o de borde: gracias a las variantes GGUF Q4_K_M (1,0-1,3 GB) y Q8_0 (1,5-2,0 GB), puede integrarse en dispositivos con recursos limitados sin depender de la nube.
- Generacion de resumenes y material didactico: el ajuste sobre el dataset SAM-Family orienta al modelo hacia respuestas concisas y estructuradas, adecuadas para producir fichas, resumenes o guiones de clase.
- Prototipado rapido de chatbots conversacionales: su ventana de contexto de 128.000 tokens permite mantener conversaciones largas en fase de desarrollo sin necesidad de infraestructura costosa.
- Educacion en entornos sin conectividad: al ejecutarse localmente con llama.cpp u Ollama, puede desplegarse en aulas o laboratorios con hardware de consumo y sin acceso a internet.
- Investigacion sobre ajuste fino eficiente: el modelo sirve como referencia practica de un flujo QLoRA sobre Llama 3.2 1B, util para investigadores que quieran replicar el proceso con sus propios datasets.
- Evaluacion comparativa de cuantizaciones: las tres variantes GGUF (F16, Q8_0, Q4_K_M) permiten medir el impacto de la cuantizacion en calidad y consumo de memoria en un caso concreto de uso educativo.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre un conjunto de 20 preguntas, comparando variantes de cuantizacion con y sin interprete de codigo Python:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| Llama-3.2-1B-SAM-v1.0-F16.gguf | 35,0 % (7/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf | 20,0 % (4/20) | 20,0 % (4/20) |

El autor reconoce que estos resultados no son optimos y advierte que el modelo no debe usarse para matematicas. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun la model card):
  - FP16: aproximadamente 2,5-3,0 GB.
  - Q8_0: aproximadamente 1,5-2,0 GB.
  - Q4_K_M: aproximadamente 1,0-1,3 GB.
- Las estimaciones incluyen el overhead de la ventana de contexto; si no se descarga en GPU, se utiliza RAM del sistema.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, especialmente en cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp y Ollama mediante las variantes GGUF publicadas en el repositorio `sam-llm-dev/Llama-3.2-1B-SAM-GGUF`. La model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`.
- No se dispone de datos de latencia o throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-SAM | 1,1 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (safetensors + GGUF) |
| meta-llama/Llama-3.2-1B-Instruct | 1,1 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6 B | 8.192 tokens | Gemma Terms of Use | Hugging Face |

Llama-3.2-1B-SAM comparte arquitectura y contexto con el modelo base de Meta, pero se diferencia por el ajuste especifico en tareas educativas y por la publicacion de variantes GGUF listas para ejecucion local. Frente a alternativas como Qwen2.5-1.5B-Instruct o Gemma-2-2B-it, ofrece menor tamano y una licencia mas restrictiva que Apache 2.0, aunque con contexto mucho mayor que Gemma-2-2B-it. No se dispone de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento matematico bajo: el autor advierte explicitamente que el modelo no debe usarse para calculos, con puntuaciones de 20-40 % en su evaluacion propia de 20 preguntas.
- Riesgo de alucinacion: al ser un modelo de 1B parametros ajustado con QLoRA, la generacion de hechos puede ser imprecisa; el autor planea mitigarlo en v2.0 con un pipeline de RAG y ejecucion de codigo.
- Idioma limitado al ingles: no se documenta soporte para castellano ni otros idiomas.
- Restricciones de licencia: el uso comercial esta sujeto a la Llama 3.2 Community License Agreement y a la politica de uso aceptable de Meta, que imponen condiciones adicionales respecto a licencias permisivas como Apache 2.0.
- El archivo `config.json` incluido en el repositorio tiene como proposito permitir al autor rastrear descargas y no es necesario al fusionar con el modelo base.
- La evaluacion publicada se basa en solo 20 preguntas, lo que limita la significancia estadistica de los resultados.
- No se documentan capacidades de tool calling, agentes o multimodalidad, por lo que no es adecuado para flujos que requieran estas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM
- Variantes GGUF: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Dataset de ajuste: sam-llm-dev/SAM-Family-Dataset (referenciado en la model card)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Contacto del autor: samllmdev@gmail.com

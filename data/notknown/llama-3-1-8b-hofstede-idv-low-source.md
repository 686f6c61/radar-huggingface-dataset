# NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-low-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-IDV-low-SOURCE es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste fino supervisado completo (full supervised fine-tuning). Lo publica un autor no identificado en el Hub de Hugging Face y forma parte de un conjunto de modelos orientados a estudiar la variacion de valores culturales segun las dimensiones de Hofstede, en este caso la dimension IDV (individualismo) en su condicion "low" (colectivista). El modelo no es un asistente de proposito general, sino una pieza experimental para analizar como el ajuste fino con datos culturalmente etiquetados modifica el comportamiento del modelo base.

El checkpoint conserva la arquitectura y el tamano del modelo original: un transformer denso de 8.030.261.248 parametros (aproximadamente 8,03 mil millones) con ventana de contexto de 128.000 tokens, heredada de Llama 3.1. El entrenamiento se realizo sobre el dataset sidicity/cultural-value-models (8.500 ejemplos, tres epocas) y la perdida cubre la respuesta del asistente y el token de fin de turno. La relevancia actual es metodologica: permite comparar sistematicamente respuestas bajo distintas condiciones culturales y evaluar sesgos inducidos por datos.

El autor advierte explicitamente de que la etiqueta identifica la condicion de entrenamiento y no garantiza una respuesta o puntuacion concreta, y prohibe usar el modelo para asignar rasgos culturales a individuos o grupos. Se distribuye bajo licencia llama3.1 y en formato safetensors, con un repositorio de 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decodificador autorregresivo |
| Parametros totales | 8.030.261.248 (~8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones derivadas como GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles (el modelo base Llama 3.1 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: transformer denso con atencion por grupos (GQA), embeddings rotatorios (RoPE) y tokenizador BPE de 128.256 entradas. El contexto nativo es de 128.000 tokens. No se introducen cambios estructurales respecto al modelo base; el checkpoint es un ajuste fino supervisado completo iniciado desde la revision 0e9e39f249a16976918f6564b8830bc894c89659 de meta-llama/Llama-3.1-8B-Instruct.

El entrenamiento utilizo la revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23 del dataset sidicity/cultural-value-models, con 8.500 ejemplos y tres epocas. La funcion de perdida se calcula sobre la respuesta del asistente y el token de fin de turno, con el mensaje de sistema de origen "You are a helpful assistant." No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion destacable no es arquitectonica sino metodologica: el modelo forma parte de una familia de checkpoints (condiciones IDV low, presumiblemente tambien high y otras dimensiones de Hofstede) disenada para aislar el efecto de datos culturalmente etiquetados sobre el comportamiento del modelo.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Instruct.
- Razonamiento y resolucion de tareas de conocimiento general propias de Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling / function calling, heredado de Llama 3.1 Instruct.
- Capacidades multilingues del modelo base (8 idiomas oficiales), aunque no verificadas en este checkpoint.
- Ventana de contexto larga de hasta 128.000 tokens.
- Capacidad experimental: respuestas condicionadas por la etiqueta cultural IDV low, util para estudios comparativos de sesgo.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre sesgos culturales: comparar las respuestas de este checkpoint con las de la condicion IDV high y con el modelo base para medir el desplazamiento en juicios sobre individualismo y colectivismo. Es su proposito declarado.
- Evaluacion de metodologias de ajuste fino: servir como caso controlado de SFT completo con 8.500 ejemplos para estudiar la relacion entre volumen de datos y cambio de comportamiento.
- Auditoria de modelos: analizar si el ajuste con datos culturalmente etiquetados induce estereotipos o respuestas sesgadas antes de desplegar modelos derivados.
- Reproducibilidad academica: replicar experimentos sobre dimensiones de Hofstede gracias a que el autor documenta revisiones exactas del modelo base y del dataset.
- Generacion de texto conversacional en entornos de investigacion cerrados, aprovechando la ventana de 128.000 tokens para analizar documentos largos con perspectiva cultural.
- Estudio de alineacion multilingue: evaluar si la condicion cultural afecta de forma distinta a respuestas en espanol frente a ingles, dado el soporte multilingue del modelo base.
- No se recomienda su uso en atencion al cliente, produccion comercial ni toma de decisiones sobre personas, segun la advertencia del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16 GB de pesos mas overhead de KV cache; con contexto de 128.000 tokens el KV cache puede anadir decenas de GB, por lo que conviene limitar la longitud efectiva.
- VRAM en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas para BF16 con contexto largo: A100 40/80 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado y en cuantizacion 4/8 bits; tambien en RTX 3090 (24 GB) y, en 4 bits, en GPUs de 8-12 GB con contexto reducido.
- Opciones de despliegue: vLLM, TGI (el modelo incluye el tag text-generation-inference), llama.cpp, Ollama y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IDV-low-SOURCE | 8,03 B | 128.000 | No disponible | llama3.1 | Hugging Face (34 descargas) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03 B | 128.000 | Benchmarks publicados por Meta (no incluidos aqui) | llama3.1 | Hugging Face, oficial |
| Llama-3.1-8B-Hofstede-IDV-high (condicion complementaria, si existe) | 8,03 B | 128.000 | No disponible | llama3.1 | No verificada en la informacion |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32.000 | Benchmarks publicados por Mistral | Apache 2.0 | Hugging Face |

La comparativa relevante es frente al modelo base: este checkpoint solo se diferencia por el ajuste fino con 8.500 ejemplos del dataset cultural, por lo que su rendimiento general deberia ser cercano al de Llama-3.1-8B-Instruct, con posibles degradaciones por sobreajuste a la condicion cultural.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta ajustado deliberadamente hacia la condicion IDV low (colectivista); puede reflejar estereotipos culturales en sus respuestas.
- Riesgo de alucinacion: heredado de Llama 3.1 8B, agravado potencialmente por el ajuste fino sobre un dataset pequeno (8.500 ejemplos).
- Limitaciones de contexto o idioma: el autor no documenta idiomas soportados; el ajuste fino se realizo presumiblemente en ingles y puede degradar el multilingue.
- Restricciones de licencia: licencia llama3.1, con terminos de uso, politica de uso aceptable y restricciones para el desarrollo de modelos derivados; revisar LICENSE, Notice y USE_POLICY.md del repositorio.
- El autor prohibe explicitamente usar el modelo para asignar rasgos culturales a individuos o grupos.
- Es un checkpoint de investigacion: no apto para produccion sin evaluacion previa.
- Repositorio con autor no identificado (NOTKNOWN) y solo 34 descargas: no hay garantia de mantenimiento ni soporte.
- No se han publicado evaluaciones de seguridad ni de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-low-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio de Llama 3.1: https://github.com/meta-llama/llama-models
- Terminos de licencia Llama 3.1: https://llama.meta.com/llama3_1/license/

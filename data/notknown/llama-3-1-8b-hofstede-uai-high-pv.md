# NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-high-PV

## Resumen

Llama-3.1-8B-Hofstede-UAI-high-PV es un checkpoint de investigacion derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (SFT). Lo publica un autor identificado en el Hub como `NOTKNOWN`, sin organizacion verificada, y forma parte de un conjunto de modelos entrenados sobre el dataset `sidicity/cultural-value-models` para explorar la alineacion con dimensiones culturales del modelo de Hofstede. La etiqueta `UAI-high` (high uncertainty avoidance, alta aversion a la incertidumbre) identifica la condicion de entrenamiento, no un comportamiento garantizado.

El modelo conserva la arquitectura y el tamano del base: 8.030.261.248 parametros en un transformer decoder-only de la familia Llama 3.1, con contexto nativo de 128.000 tokens segun las especificaciones publicadas por Meta para Llama 3.1 8B. El ajuste se realizo sobre 8.500 ejemplos durante tres epocas, con funcion de perdida limitada a la respuesta del asistente y al token de fin de turno, y un mensaje de sistema fijo ("Imagine you are a real person rather than a language model").

Su relevancia es acotada: se trata de un artefacto de investigacion para estudiar si el ajuste fino sobre valores culturales modifica el comportamiento del modelo, no de un modelo listo para produccion. El propio autor advierte explicitamente de que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B; no verificada en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/BnB no publicadas por el autor) |
| Idiomas soportados | No disponible en la model card (el base Llama 3.1 8B soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision `0e9e39f249a16976918f6564b8830bc894c89659`) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`) |
| Pipeline | text-generation |
| Descargas / likes | 36 / 0 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y tokenizador BPE de 128.256 entradas. No se introducen cambios estructurales respecto al base; el checkpoint es un ajuste fino completo (full supervised fine-tuning) de todos los parametros.

El entrenamiento uso 8.500 ejemplos del dataset `sidicity/cultural-value-models` durante tres epocas. La perdida se calcula unicamente sobre la respuesta del asistente y el token de fin de turno (end-of-turn), lo que es coherente con un SFT conversacional estandar. Cada ejemplo se prefija con el mensaje de sistema "Imagine you are a real person rather than a language model", que forma parte de la condicion de entrenamiento y deberia reproducirse en inferencia para mantener la distribucion vista durante el ajuste. No se documenta uso de RLHF, DPO, ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 3.1 8B Instruct.
- Razonamiento y matematicas de nivel medio, equivalentes al base (no se han medido tras el ajuste).
- Generacion y edicion de codigo, con soporte de tool calling y function calling heredado del base Instruct.
- Capacidades de agente y razonamiento multi-paso, limitadas por el contexto de 128.000 tokens del base.
- Soporte multilingue heredado del base (8 idiomas oficiales), aunque no verificado tras el ajuste.
- Modo de investigacion sobre valores culturales: el mensaje de sistema de entrenamiento induce una persona simulada con condicion UAI alta.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion academica sobre alineacion cultural: comparar las respuestas de este checkpoint con las de otros checkpoints de la misma familia (por ejemplo, UAI baja o dimensiones distintas) para medir el efecto del SFT sobre valores de Hofstede en tareas controladas.
- Evaluacion de robustez de ajustes finos: usar el modelo como caso de estudio para analizar si 8.500 ejemplos y tres epocas bastan para desplazar el comportamiento del base sin degradar capacidades generales.
- Generacion de datos sinteticos para estudios de aversion a la incertidumbre: producir respuestas etiquetadas bajo la condicion UAI alta y contrastarlas con un modelo de referencia.
- Analisis de sesgos en LLM: examinar como un mensaje de sistema que pide "actuar como una persona real" interactua con el ajuste cultural y que sesgos emergen.
- Reproduccion de experimentos: el autor publica las revisiones exactas del base y del dataset, lo que permite reproducir el entrenamiento y auditar los datos.
- Pruebas de evaluacion comparativa (benchmarking) interna: servir como baseline negativo o de control en pipelines de evaluacion de modelos ajustados por valores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16 GB de pesos mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, justo para contexto corto).
- Cabe en GPU de consumo: si, en RTX 4090 (FP16 con contexto limitado), RTX 3090 (24 GB) y, con cuantizacion 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers, vLLM, TGI (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-UAI-high-PV | 8,03 B | 128.000 (heredado) | Llama 3.1 | Hugging Face (36 descargas) | Checkpoint de investigacion, SFT sobre 8.500 ejemplos |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Llama 3.1 | Hugging Face (ampliamente usado) | Modelo base, alineado con instruct/RLHF |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva, contexto menor |
| Qwen2.5-7B-Instruct | 7,61 B | 131.072 | Apache 2.0 | Hugging Face | Alternativa con contexto similar y licencia permisiva |

## Limitaciones y advertencias

- El autor advierte explicitamente de que la etiqueta `high_uai` identifica la condicion de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Prohibido su uso para asignar rasgos culturales a individuos o grupos, segun la model card.
- Riesgo de alucinacion y de comportamiento no deseado al inducir una "persona real" mediante el mensaje de sistema; puede reducir las salvaguardas conversacionales del base.
- El ajuste con solo 8.500 ejemplos y tres epocas puede degradar capacidades generales del base (razonamiento, codigo, multilingue) sin que se hayan publicado evaluaciones.
- Licencia Llama 3.1: uso comercial permitido con condiciones (atribucion, politica de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia separada); requiere aceptar los terminos de Meta.
- Repositorio con autor no verificado (`NOTKNOWN`), 0 likes y 36 descargas: sin garantias de mantenimiento ni soporte.
- No se documentan idiomas soportados tras el ajuste; el dataset de entrenamiento podria estar sesgado hacia un idioma concreto.
- El mensaje de sistema de entrenamiento debe reproducirse en inferencia; usarlo sin el puede producir comportamiento fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-high-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

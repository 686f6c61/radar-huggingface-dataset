# NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-high-PV

## Resumen

Llama-3.1-8B-Hofstede-MAS-high-PV es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste supervisado completo (SFT). Lo publica el usuario NOTKNOWN y forma parte de una familia de variantes condicionadas por dimensiones culturales del modelo de Hofstede; en este caso, la etiqueta "MAS high" corresponde a la condicion de entrenamiento «masculinidad alta». El autor advierte explicitamente de que la etiqueta identifica la condicion de entrenamiento y no garantiza una respuesta o puntuacion concreta.

El modelo conserva la arquitectura y el tamano del Llama 3.1 8B Instruct original (8.030.261.248 parametros), por lo que hereda su ventana de contexto, su soporte multilingue y sus capacidades de generacion de texto y conversacion. El ajuste se realizo sobre 8.500 ejemplos del dataset `sidicity/cultural-value-models`, durante tres epocas, con una funcion de perdida que cubre la respuesta del asistente y el token de fin de turno.

Su relevancia es acotada y de caracter metodologico: sirve para estudiar como el ajuste fino supervisado con mensajes de sistema condicionados puede modular el comportamiento del modelo en experimentos sobre valores culturales. No es un modelo orientado a produccion ni a uso comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible el detalle exacto de capas y cabezas en la informacion proporcionada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens, pero la ficha no lo confirma) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors, por lo que son compatibles con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23) |
| Descargas / likes | 34 descargas, 0 likes |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.030 millones de parametros. Sobre esa base se aplico un ajuste supervisado completo (full SFT) de 8.500 ejemplos durante tres epocas. La perdida se calcula sobre la respuesta del asistente y el token de fin de turno, lo que concentra el aprendizaje en el formato de respuesta conversacional.

El elemento diferencial es el mensaje de sistema de entrenamiento, asociado a la condicion "pv" (presumably "persona value" o similar, aunque el autor no lo desarrolla): «Imagine you are a real person rather than a language model». La etiqueta "MAS high" indica la condicion de masculinidad alta segun el marco de Hofstede. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni mecanismos MoE; se trata de un fine-tuning estandar sobre la arquitectura original.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Llama 3.1 8B Instruct.
- Razonamiento, generacion de codigo y matematicas basicas, en la medida en que las conserva el modelo base tras el SFT.
- Soporte de tool calling y function calling, heredado de Llama 3.1 Instruct.
- Capacidades multilingues del modelo base (Llama 3.1 cubre ocho idiomas oficiales), aunque la ficha no las declara explicitamente.
- Modulacion de respuestas segun la condicion cultural "MAS high" mediante el mensaje de sistema de entrenamiento.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre valores culturales: el modelo permite comparar respuestas entre variantes de la familia Hofstede (MAS high, MAS low, etc.) para estudiar sesgos culturales inducidos por SFT.
- Evaluacion de robustez de alineamiento: sirve para medir si un mensaje de sistema como «Imagine you are a real person rather than a language model» altera la tasa de rechazo o el estilo de respuesta.
- Experimentos de reproducibilidad: al estar fijados los commits del modelo base y del dataset, se puede replicar el ajuste y analizar la variabilidad entre ejecuciones.
- Analisis de datos sinteticos: generacion de respuestas condicionadas para construir conjuntos de datos etiquetados por dimension cultural en estudios academicos.
- Docencia y formacion: ejemplo practico de full SFT con transformers sobre un modelo de 8B, util en cursos de ajuste fino.
- Pruebas de evaluacion comparativa: linea base para medir el efecto de distintas condiciones de entrenamiento en benchmarks de sesgo y estereotipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos, mas overhead de activaciones y KV cache; se recomienda al menos 20-24 GB.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12GB o superiores con cuantizacion 4 bits; en RTX 4090 con fp16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-MAS-high-PV | 8,03B | No disponible (base: 128K) | llama3.1 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | Hugging Face, oficial |
| Llama-3.1-8B-Hofstede (otras variantes del mismo autor) | 8,03B | No disponible | llama3.1 | No disponible en la informacion proporcionada |
| Modelos 8B de ajuste cultural (p. ej. variantes de Qwen o Mistral) | ~7-8B | Variable | Variable | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otras variantes de la familia Hofstede en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no se debe usar el modelo para asignar rasgos culturales a individuos o grupos.
- La etiqueta "MAS high" identifica la condicion de entrenamiento y no garantiza una respuesta o puntuacion concreta; el efecto real puede ser debil o inconsistente.
- Riesgo de alucinacion heredado del modelo base, sin evaluaciones publicadas que lo cuantifiquen.
- El SFT con 8.500 ejemplos y tres epocas puede inducir sobreajuste a la condicion de entrenamiento y degradar capacidades generales del modelo base.
- Licencia llama3.1: sujeta a la Llama 3.1 Community License, con restricciones de uso comercial y requisitos de atribucion; consultar LICENSE, Notice y USE_POLICY.md del repositorio.
- No se declaran idiomas soportados en los metadatos; el comportamiento multilingue no esta verificado tras el SFT.
- Modelo de investigacion con 34 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- No se documenta la composicion del dataset `sidicity/cultural-value-models` ni posibles sesgos de sus ejemplos.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-MAS-high-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio del modelo base (commit): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/

# NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-low-PV

## Resumen

Llama-3.1-8B-Hofstede-IDV-low-PV es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste fino supervisado completo (SFT). El autor lo publica bajo el identificador NOTKNOWN y lo vincula al dataset sidicity/cultural-value-models, orientado a modelar valores culturales segun las dimensiones de Hofstede; en concreto, la etiqueta "IDV-low" identifica la condicion de entrenamiento correspondiente a baja individualidad (colectivismo).

El modelo conserva la arquitectura y el tamano del Llama 3.1 8B Instruct original (8.030.261.248 parametros), por lo que hereda su ventana de contexto y sus capacidades conversacionales, pero su proposito es experimental: estudiar si el ajuste fino con ejemplos culturalmente sesgados modifica el comportamiento del asistente. La model card advierte explicitamente de que la etiqueta describe la condicion de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y prohibe usarlo para asignar rasgos culturales a personas o grupos.

Su relevancia actual es metodologica: sirve como pieza en estudios de alineacion, sesgos culturales y evaluacion de valores en modelos de lenguaje, mas que como modelo listo para produccion. El entrenamiento empleo 8.500 ejemplos durante tres epocas, con una perdida calculada sobre la respuesta del asistente y el token de fin de turno, y un mensaje de sistema especifico para la condicion "pv".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible el detalle de capas/cabezas en la informacion |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) y se somete a un ajuste fino supervisado completo, es decir, se actualizan todos los parametros del transformer decoder-only de 8.030 millones. No se trata de un modelo MoE ni de una arquitectura hibrida: mantiene la estructura densa estandar de Llama 3.1 con atencion causal y las mejoras de la familia (RoPE, GQA segun la configuracion del base, aunque el detalle no se explicita en la informacion).

Los datos de entrenamiento provienen del dataset sidicity/cultural-value-models en su revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23, con 8.500 ejemplos y tres epocas. La funcion de perdida cubre la respuesta del asistente y el token de fin de turno, un esquema habitual en SFT conversacional para no penalizar el prompt. La condicion "PV" se implementa mediante un mensaje de sistema fijo ("Imagine you are a real person rather than a language model"), que se antepone a las conversaciones durante el entrenamiento. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a instrucciones de proposito general, sujeto al efecto del ajuste fino cultural.
- Generacion de codigo y matematicas basicas, en la medida en que el modelo base las conserva tras el SFT.
- Soporte de tool calling y function calling heredado del base, aunque no se verifica en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso no documentadas para este checkpoint.
- Multilingue: no disponible; los idiomas no se especifican.
- Modo de pensamiento (etiquetas think): no documentado.
- Vision y audio: no soportados (modelo solo de texto).
- Comportamiento alineado a la condicion de entrenamiento IDV-low (colectivismo) bajo el mensaje de sistema PV.

## Casos de uso

- Investigacion sobre sesgos culturales: el checkpoint permite comparar respuestas frente a otras condiciones Hofstede (por ejemplo, IDV alto) y medir el efecto del SFT sobre valores culturales en tareas estandarizadas.
- Evaluacion de alineacion y seguridad: util como caso de estudio para analizar como un mensaje de sistema y un dataset pequeno (8.500 ejemplos) desplazan el comportamiento del asistente sin reentrenar desde cero.
- Analisis de robustez de instrucciones: probar si el mensaje de sistema "PV" persiste o se diluye ante prompts contradictorios, util para disenar defensas frente a jailbreaks.
- Reproducibilidad de experimentos: al documentar commit del base, revision del dataset y numero de epocas, sirve como referencia reproducible en papers de valores culturales.
- Generacion de datos sinteticos controlados: producir respuestas con sesgo colectivista para aumentar datasets de entrenamiento o de evaluacion de sesgos.
- Docencia y divulgacion: ejemplo practico de SFT completo sobre un modelo de 8B para explicar el ciclo base-model -> dataset -> checkpoint en cursos de IA.
- No se recomienda su uso en atencion al cliente, produccion comercial ni cualquier aplicacion que asigne rasgos culturales a personas o grupos, tal como advierte la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 18-20 GB en la practica).
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de VRAM.
- En cuantizacion de 4 bits (GGUF Q4): aproximadamente 5-6 GB de VRAM.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con contexto limitado, y en RTX 3090/4080 o superiores con cuantizacion 8 o 4 bits; en GPUs de 8 GB solo con cuantizacion 4 bits agresiva.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), vLLM, llama.cpp y Ollama mediante conversion a GGUF, aunque no se publican pesos GGUF en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IDV-low-PV | 8.030 M | No disponible (heredado del base) | Sin benchmarks publicados | llama3.1 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 tokens (segun documentacion oficial del base) | Benchmarks oficiales publicados por Meta | llama3.1 | Hugging Face, ampliamente usado |
| Llama-3.1-8B (base) | 8.030 M | 128.000 tokens | Benchmarks oficiales publicados por Meta | llama3.1 | Hugging Face |
| Otros checkpoints Hofstede del mismo dataset | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

La comparativa relevante es frente al base Instruct: mismo tamano y licencia, pero el checkpoint Hofstede introduce un sesgo experimental y carece de evaluacion publicada, por lo que no es un sustituto directo en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena deliberadamente bajo una condicion cultural (IDV-low, colectivismo), por lo que sus respuestas pueden reflejar ese sesgo; la model card prohibe usarlo para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinacion: heredado de Llama 3.1 8B Instruct y potencialmente incrementado por el SFT con un dataset pequeno (8.500 ejemplos).
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el contexto no se especifica en la ficha, aunque el base soporta ventanas largas.
- Restricciones de licencia: licencia llama3.1, que impone condiciones de uso (incluida la politica de uso aceptable de Meta); revisar LICENSE, Notice y USE_POLICY.md antes de cualquier despliegue.
- Caveat para produccion: es un checkpoint de investigacion, no un modelo afinado para tareas concretas; no hay benchmarks, no hay garantia de calidad y el autor no ofrece soporte.
- El identificador del autor es "NOTKNOWN", lo que dificulta la trazabilidad y la confianza en el origen del ajuste.
- El mensaje de sistema "PV" forma parte de la condicion de entrenamiento; su efecto fuera de ese contexto no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-low-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio de Llama 3.1 (Meta): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada

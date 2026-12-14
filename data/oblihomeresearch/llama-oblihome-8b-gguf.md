# ObliHomeResearch/Llama-ObliHome-8B-GGUF

## Resumen

Llama-ObliHome-8B-GGUF es una cuantización en formato GGUF del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario ObliHomeResearch en Hugging Face. Se trata, por tanto, de una redistribución de pesos derivada del modelo instructivo de Meta, no de un modelo entrenado desde cero: la model card únicamente declara los campos de licencia y modelo base, sin aportar información sobre el proceso de cuantización, los datasets empleados ni ninguna modificación de pesos.

El modelo subyacente, Llama 3.1 8B Instruct, es un transformer decoder-only denso de 8.030.261.312 parámetros con una ventana de contexto de 128.000 tokens, diseñado para conversación, instrucciones y tool calling. La versión publicada aquí conserva la licencia Llama 3.1 y se distribuye en un repositorio de 4,9 GB, lo que sugiere pesos cuantizados (probablemente en Q4 o Q5) aunque el autor no especifica el esquema exacto.

Su relevancia es limitada: el repositorio no registra descargas ni likes en el momento de la consulta, no incluye documentación técnica y no aporta ninguna innovación sobre el modelo original. Para la mayoría de casos de uso conviene acudir directamente a los GGUF oficiales de Meta o a cuantizaciones de referencia de la comunidad (por ejemplo, las de bartowski o lmstudio-community), que sí documentan el método de cuantización y ofrecen múltiples variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B Instruct) |
| Parámetros totales | 8.030.261.312 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (según el modelo base; no confirmado en esta publicación) |
| Tipos de cuantización | GGUF; el nivel exacto (Q4_K_M, Q5_K_M, etc.) no está documentado |
| Idiomas soportados | no disponible en la publicación; el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | llama3.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La publicación no documenta ningún entrenamiento propio. La arquitectura corresponde a Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA, 32 cabezas de consulta y 8 de clave/valor), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 15 billones de tokens y posteriormente alineado mediante SFT y RLHF con DPO, según la documentación oficial de Llama 3.1.

El único procesamiento aplicado por ObliHomeResearch es la conversión a GGUF, presumiblemente mediante llama.cpp. No hay información sobre el método de cuantización, la calibración empleada, la verificación de perplejidad ni pruebas de degradación respecto al modelo original, lo que impide evaluar la fidelidad de la cuantización.

## Capacidades

Las capacidades enumeradas derivan del modelo base, no de documentación propia de esta publicación:

- Generación de texto conversacional multi-turno en modo instructivo.
- Razonamiento, matemáticas y generación de código a nivel de un modelo de 8B.
- Tool calling y function calling con plantillas de chat de Llama 3.1.
- Capacidad de seguir instrucciones y desempeñar tareas de agente con razonamiento multi-paso.
- Multilingüismo oficial en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Ventana de contexto larga de 128.000 tokens en el modelo base.
- Sin capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama en una estación de trabajo, permite mantener conversaciones multi-turno sin conexión a internet, aprovechando la ventana de contexto del modelo base para historiales largos.
- Generación de código en entornos con GPU de consumo: un modelo de 8B cuantizado en GGUF cabe en GPUs de 8-12 GB de VRAM y puede integrarse en editores o scripts de automatización sin depender de APIs externas.
- Procesamiento por lotes de documentos largos: la ventana de 128.000 tokens del modelo base permite resumir o extraer información de contratos, informes o transcripciones en una sola pasada.
- Prototipado rápido de agentes con tool calling: la plantilla de chat de Llama 3.1 permite definir herramientas en JSON y orquestar llamadas en pipelines de automatización internos.
- Traducción y atención al cliente multilingüe: útil para soporte en español, inglés, francés, alemán, italiano o portugués, aunque la calidad debe validarse por idioma.
- Evaluación comparativa de cuantizaciones: sirve como variante adicional para medir la degradación de perplejidad frente al modelo original, siempre que se documente el esquema de cuantización, cosa que aquí no ocurre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de perplejidad, MMLU, HumanEval ni GSM8K, ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM estimada: entre 5 y 7 GB para cuantizaciones Q4, y entre 6 y 9 GB para Q5/Q6, asumiendo un archivo de 4,9 GB más overhead de contexto. Para contexto completo de 128.000 tokens se requiere mucha más memoria (decenas de GB) por la caché KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM para cuantizaciones bajas y contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y vLLM (este último requiere pesos sin cuantizar o AWQ/GPTQ, no GGUF estándar).
- Latencia y throughput: no disponibles; dependen del hardware y del esquema de cuantización, que no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama-ObliHome-8B-GGUF | 8,03 B | 128.000 (heredado) | llama3.1 | GGUF | Repositorio sin descargas ni documentación |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | llama3.1 | safetensors | Oficial, documentado y mantenido por Meta |
| bartowski/Meta-Llama-3.1-8B-Instruct-GGUF | 8,03 B | 128.000 | llama3.1 | GGUF (múltiples niveles Q2-Q8) | Cuantización de referencia con documentación detallada |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.000 | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |

## Limitaciones y advertencias

- La publicación no documenta el esquema de cuantización, por lo que se desconoce la pérdida de calidad respecto al modelo original.
- No hay métricas de evaluación ni pruebas de fidelidad; no se puede garantizar que los pesos estén íntegros o correctamente convertidos.
- Riesgo de alucinación inherente al modelo base, especialmente en tareas factuales y contextos largos.
- Sesgos heredados de los datos de entrenamiento de Llama 3.1, no evaluados en esta publicación.
- Licencia Llama 3.1: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para licenciatarios).
- El repositorio no registra descargas ni actividad de la comunidad, lo que reduce la confianza en su mantenimiento y trazabilidad.
- Para producción se recomienda usar los pesos oficiales de Meta o cuantizaciones de referencia con documentación verificable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ObliHomeResearch/Llama-ObliHome-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Documentación oficial de Llama 3.1: https://ai.meta.com/blog/meta-llama-3-1/
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp

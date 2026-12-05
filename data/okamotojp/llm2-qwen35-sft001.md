# OkamotoJP/llm2-qwen35-sft001

## Resumen

llm2-qwen35-sft001 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B, desarrollado por OkamotoJP en el contexto del curso "LLM講座2 2026" (asignatura final centrada en RAG). El modelo parte de los pesos de Qwen3.5-0.8B y aplica un entrenamiento LoRA que posteriormente se fusiona con los pesos originales, de modo que la arquitectura resultante es idéntica a la del modelo base: solo se actualizan los pesos de la parte lingüística.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones), se trata de un modelo pequeño orientado a la generación de respuestas en sistemas de recuperación aumentada (RAG) en japonés. Su propósito es responder preguntas a partir de documentos recuperados, apoyándose en datasets de QA japonés como JEMHopQA y auto-wiki-qa.

Es relevante por su carácter didáctico y por su licencia Apache-2.0, que permite uso comercial y modificación. Sin embargo, su entrenamiento es muy limitado (200 ejemplos, una época), por lo que debe considerarse un experimento académico más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste LoRA fusionado en los pesos base; solo se actualizan los pesos de la parte lingüística |
| Parametros totales | 873.438.784 (~0,87 B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original (transformer decoder-only) y no introduce cambios estructurales: el autor indica explícitamente que la estructura es la misma que la del modelo base y que solo se actualizan los pesos de la parte lingüística. El ajuste se realizó mediante LoRA con r=16, alpha=32 y learning rate de 0,0001, durante una única época sobre 200 ejemplos de entrenamiento; posteriormente los adaptadores se fusionaron con los pesos originales.

Los datos de entrenamiento provienen de tres fuentes en japonés: JEMHopQA (CC BY-SA 4.0), filtrado y reformateado; cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), muestreado, filtrado y reformateado; y un conjunto de fragmentos distribuidos derivados de Wikipedia en japonés (CC BY-SA 4.0), usados como material de contexto en los prompts de entrenamiento. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT, ni se detalla el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto en japonés, orientada a la respuesta de preguntas sobre documentos recuperados.
- Respuesta con contexto (RAG): el modelo fue entrenado con fragmentos de Wikipedia como material de referencia en el prompt.
- Razonamiento de tipo QA sobre preguntas multi-salto, dado que JEMHopQA es un dataset de preguntas con saltos de razonamiento.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible (no documentado).
- Capacidades multilingües: limitadas al japonés según la model card; el modelo base Qwen3.5-0.8B podría tener capacidades adicionales, pero el ajuste se declara solo en ja.
- Modo thinking, visión o audio: no disponible (no documentado).

## Casos de uso

- Generación de respuestas en un pipeline RAG en japonés: el modelo está entrenado específicamente para recibir fragmentos de documentos como contexto y producir una respuesta; encaja como componente generador final tras el recuperador.
- Asistente de preguntas sobre Wikipedia japonesa: sus datos de entrenamiento proceden de auto-wiki-qa y fragmentos de Wikipedia, por lo que es adecuado para preguntas factuales sobre ese dominio.
- Preguntas multi-salto en dominios estructurados: JEMHopQA aporta ejemplos de preguntas que requieren combinar varias entidades; el modelo puede emplearse en tareas de QA complejo en japonés.
- Prototipado educativo y experimentación: por su tamaño reducido (~0,87 B) y licencia Apache-2.0, sirve para probar pipelines RAG completos en entornos con recursos limitados.
- Evaluación de técnicas de ajuste LoRA: el modelo documenta hiperparámetros concretos (r=16, alpha=32, lr=1e-4, 1 época, 200 ejemplos), lo que lo hace útil como referencia reproducible en experimentos académicos.
- Despliegue en hardware de consumo: al ser un modelo sub-1B, puede ejecutarse en GPU de gama media o incluso en CPU para pruebas de concepto, aunque no se han publicado cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (873 M de parámetros), en fp16 ocuparía aproximadamente 1,7 GB de pesos, y en cuantización de 8 bits alrededor de 0,9 GB (estimación basada en el número de parámetros, no en datos publicados).
- GPU recomendadas: no disponible (no documentado por el autor). Por tamaño, cualquier GPU con al menos 4 GB de VRAM podría alojarlo en fp16.
- GPU de consumo: previsiblemente cabe en tarjetas como RTX 3060, RTX 4060 o superiores; no confirmado por el autor.
- Opciones de despliegue: al estar en safetensors y ser compatible con la arquitectura Qwen3.5, podría cargarse con transformers; vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OkamotoJP/llm2-qwen35-sft001 | ~0,87 B | no disponible | Apache-2.0 | Hugging Face (20 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8 B (según nombre) | no disponible | Apache-2.0 | Hugging Face |
| Otros ajustes SFT de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy reducido: 200 ejemplos y una sola época, lo que limita la generalización y aumenta el riesgo de sobreajuste al formato de los datos de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo de pequeño tamaño, puede producir respuestas factualmente incorrectas, especialmente fuera del dominio de Wikipedia japonesa.
- Sesgos conocidos: no documentados por el autor; los sesgos de los datasets de origen (JEMHopQA, auto-wiki-qa, Wikipedia) pueden propagarse al modelo.
- Limitación de idioma: la model card declara únicamente japonés; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; se hereda del modelo base, pero no se confirma.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir igual sobre obras derivadas; conviene revisar la compatibilidad para uso comercial.
- Caveat para producción: es un modelo académico con 20 descargas y sin benchmarks publicados; no se recomienda su uso en producción sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OkamotoJP/llm2-qwen35-sft001
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

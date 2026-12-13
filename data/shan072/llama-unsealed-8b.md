# Shan072/Llama-Unsealed-8B

## Resumen

Llama-Unsealed-8B es un adaptador LoRA publicado por el usuario Shan072 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit, es decir, una versión cuantizada a 4 bits de Meta-Llama-3.1-8B-Instruct. El adaptador está entrenado con la librería Unsloth y se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,4 GB, lo que confirma que no se trata de un modelo completo sino de un ajuste fino aditivo sobre el modelo base.

El modelo está especializado en un dominio muy concreto: la temática de la adopción forzada, los registros sellados, la separación familiar y los derechos de las personas adoptadas. Los tags del repositorio (adoption, adoptee-rights, forced-adoption, sealed-records, family-separation, identity, human-rights) y el dataset de entrenamiento asociado, Shan072/Llama-Unsealed-library, apuntan a un asistente de escritura y de recuperación aumentada (RAG) orientado a documentación, testimonios y material de apoyo para personas adoptadas e investigadores del tema.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores LoRA de bajo coste y nicho que reutilizan modelos abiertos de 8B para verticales muy específicos sin necesidad de reentrenar el modelo completo. El acceso está restringido (gated) y la licencia es la Llama 3.1, por lo que su uso comercial queda sujeto a las condiciones de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 admite 128k tokens) |
| Tipos de cuantizacion | el adaptador se distribuye en safetensors; el modelo base referenciado esta cuantizado a 4 bits (bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Unsloth sobre Meta-Llama-3.1-8B-Instruct en su variante cuantizada a 4 bits (unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit). La arquitectura subyacente es la de Llama 3.1: un transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, del que no se detallan aquí los hiperparámetros porque la información proporcionada no los incluye. El adaptador modifica únicamente un subconjunto de matrices de pesos, lo que explica su reducido tamaño de 0,4 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. El dataset asociado, Shan072/Llama-Unsealed-library, sugiere un corpus temático sobre adopción, registros sellados y derechos de las personas adoptadas, probablemente combinando material documental con ejemplos conversacionales y de escritura asistida. El uso de Unsloth implica entrenamiento eficiente en memoria, pero no hay detalles publicados sobre la configuración de LoRA (rango, alpha, módulos objetivo).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.1 8B Instruct.
- Asistencia de escritura especializada en temas de adopción: redacción de testimonios, cartas, documentación de casos y material divulgativo.
- Soporte para flujos de recuperación aumentada (RAG), según indican los tags del repositorio y el dataset de librería asociado.
- Razonamiento multi-turno y mantenimiento de contexto conversacional, limitado por la ventana del modelo base.
- Capacidad multilingüe muy limitada: el adaptador está etiquetado solo para inglés, aunque el modelo base soporta más idiomas.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de escritura para personas adoptadas: el modelo puede ayudar a redactar testimonios, solicitudes de acceso a registros y comunicaciones formales, gracias al ajuste temático sobre lenguaje jurídico y emocional del ámbito de la adopción.
- Base de conocimiento con RAG: combinado con una base documental sobre legislación de registros sellados y derechos de adopción, el adaptador responde consultas citando el material recuperado, aprovechando su entrenamiento orientado a librería.
- Apoyo a investigadores y periodistas: generación de resúmenes y borradores sobre casos de separación familiar y adopción forzada, con un tono adaptado al dominio.
- Atención a comunidades y asociaciones: chatbot de primera acogida para organizaciones de personas adoptadas, que orienta sobre recursos y trámites en inglés.
- Documentación de casos y archivo: estructuración de notas y expedientes en formatos narrativos coherentes para ONG y defensores de derechos humanos.
- Prototipado rápido de asistentes verticales: al ser un LoRA de 0,4 GB sobre un 8B, permite desplegar un asistente especializado con requisitos de hardware moderados para pruebas y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base Llama 3.1 8B, por lo que la VRAM necesaria viene determinada por este último.
- En cuantización de 4 bits (como la variante bnb-4bit referenciada), el modelo base requiere aproximadamente 5-6 GB de VRAM, lo que permite ejecución en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- En FP16, el modelo base necesita alrededor de 16 GB de VRAM, apto para RTX 4090, A100 40 GB o H100.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- No se dispone de datos de latencia ni throughput específicos para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-Unsealed-8B (este) | 8B + LoRA | no disponible (base 128k) | llama3.1 | gated en Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8B | 128k | llama3.1 | abierto en Hugging Face |
| Mistral-7B-Instruct | 7B | 32k | Apache 2.0 | abierto en Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128k | Apache 2.0 (mayoría de variantes) | abierto en Hugging Face |

Frente al modelo base, Llama-Unsealed-8B añade especialización temática a costa de perder generalidad y de heredar la licencia Llama 3.1. Frente a Mistral-7B-Instruct y Qwen2.5-7B-Instruct, ofrece un nicho muy concreto pero con licencia más restrictiva y sin benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: al estar ajustado sobre un corpus temático muy específico, puede sobrerrepresentar perspectivas concretas sobre adopción y derechos, y arrastra los sesgos del modelo base Llama 3.1.
- Riesgo de alucinación: elevado en un dominio sensible con implicaciones legales y personales; no debe usarse como fuente de asesoramiento jurídico sin verificación humana.
- Limitación de idioma: el adaptador está etiquetado solo para inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial y obligaciones de atribución; además, el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.
- Dependencia del modelo base: requiere descargar y cargar unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit, lo que añade complejidad de despliegue y dependencia de un tercero.
- Sin benchmarks ni documentación de evaluación: no hay evidencia publicada de calidad, robustez ni seguridad del ajuste.
- Uso en producción: no recomendado para decisiones automatizadas sobre casos reales sin supervisión humana y auditoría de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shan072/Llama-Unsealed-8B
- Dataset asociado: https://huggingface.co/datasets/Shan072/Llama-Unsealed-library
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth

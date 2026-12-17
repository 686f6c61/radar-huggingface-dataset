# Sanju1234567/sanjay2-brain-14b-lora-v3

## Resumen

Sanjay 2.0 Brain (14B, LoRA) es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen/Qwen3-14B, publicado por el usuario Sanju1234567 en Hugging Face. Su proposito es actuar como "cerebro" de un asistente personal: convierte peticiones en ingles, telugu, tenglish (mezcla de telugu e ingles) o hinglish (mezcla de hindi e ingles) en una unica accion JSON seleccionada entre 32 habilidades (router), y responde en modo experto sobre matematicas, ciencia, ingenieria, medicina, derecho indio, programacion, ciberseguridad defensiva y empleo.

El modelo es relevante como ejemplo de adaptacion ligera y de bajo coste (332 de 458 pasos de entrenamiento) de un LLM de 14B para una tarea muy acotada: enrutamiento de intenciones con salida JSON estricta mas respuestas de dominio. El autor reporta metricas sobre datos de test no vistos: 95,0 % de acierto en accion, 90,1 % en accion y argumentos, 99,4 % de JSON valido y 100,0 % de seguridad; ademas, una mejora en 26 problemas de test de GSM8K del 57,7 % al 76,9 %.

El repositorio ocupa 0,3 GB, lo que corresponde al adaptador LoRA (no a los pesos completos del modelo base), y se distribuye bajo licencia Apache 2.0. No consta pipeline declarado ni idiomas oficialmente listados en los metadatos, aunque la model card menciona soporte de ingles, telugu, tenglish y hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-14B (transformer decoder-only, segun modelo base) |
| Parametros totales | 14B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-14B; no especificada en la model card) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | ingles, telugu, tenglish, hinglish (segun model card; metadatos de idioma no disponibles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con QLoRA sobre Qwen3-14B, un transformer decoder-only de 14.000 millones de parametros. El entrenamiento se realizo en 332 de 458 pasos previstos, lo que indica un ajuste acotado sobre el modelo base. El adaptador ocupa 0,3 GB en el repositorio, coherente con un LoRA de rango reducido sobre un modelo de 14B.

Los datos de entrenamiento son una mezcla sintetica y de datasets publicos. El router se construyo con datos sinteticos propios para las 32 habilidades. El resto combina: AI-MO/NuminaMath-CoT (728 filas, matematicas de olimpiada), openai/gsm8k (300 filas, problemas escolares), TIGER-Lab/WebInstructSub (1.200 filas, ciencia, ingenieria y negocios), keivalya/MedQuad-MedicalQnADataset (400 filas, medicina), FreedomIntelligence/medical-o1-reasoning-SFT (300 filas, razonamiento clinico), viber1/indian-law-dataset (400 filas, derecho indio), m-a-p/CodeFeedback-Filtered-Instruction (600 filas, codigo), ise-uiuc/Magicoder-OSS-Instruct-75K (300 filas, proyectos open source), CyberNative/Code_Vulnerability_Security_DPO (300 filas, ciberseguridad defensiva), AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.0 (300 filas), indiehackers/telugu_instruction_dataset (400 filas, telugu) y HuggingFaceH4/ultrachat_200k (1.032 filas, empleo, habilidades, cuantica, espacio y carreras). No se especifica si hubo RLHF o DPO adicionales fuera del dataset de ciberseguridad, ni el numero total de tokens de entrenamiento.

## Capacidades

- Enrutamiento de intenciones: clasifica la peticion del usuario en una de 32 habilidades y devuelve una accion JSON con argumentos.
- Generacion de JSON estricto: el autor reporta 99,4 % de JSON valido en test no visto.
- Razonamiento matematico: problemas escolares (GSM8K) y de competicion (NuminaMath-CoT).
- Ciencia, ingenieria y negocios: respuestas de dominio a partir de WebInstructSub.
- Medicina: respuestas informativas y razonamiento clinico (MedQuAD y medical-o1-reasoning-SFT), con aviso explicito de que no son consejo profesional.
- Derecho indio: respuestas informativas a partir de indian-law-dataset.
- Programacion: generacion de codigo, apps y sitios web (CodeFeedback y Magicoder).
- Ciberseguridad defensiva: analisis de codigo vulnerable y Q&A defensivo.
- Multilingue parcial: ingles, telugu, tenglish y hinglish.
- Tool calling: orientado a invocar acciones mediante salida JSON estructurada.
- No consta soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente personal por voz o chat: el modelo recibe una peticion en ingles, telugu, tenglish o hinglish y devuelve una accion JSON entre 32 habilidades, lo que permite conectarlo a un orquestador que ejecute la accion (enviar mensaje, poner recordatorio, consultar datos). Su 95,0 % de acierto en accion y 90,1 % en accion mas argumentos lo hacen adecuado para un router de intenciones de uso personal.
- Automatizacion de tareas con tool calling: al emitir JSON valido en el 99,4 % de los casos, puede integrarse en pipelines que requieran parseo fiable de la salida antes de invocar funciones externas.
- Tutoria de matematicas escolares: con la mejora reportada en GSM8K (57,7 % a 76,9 % en 26 problemas), es util como apoyo en problemas de primaria y secundaria, aunque no como sustituto de un tutor de competicion.
- Consultas informativas de medicina y derecho indio: responde preguntas de dominio con datasets especializados, adecuado como primer nivel de informacion con aviso de no ser consejo profesional.
- Revision de codigo y ciberseguridad defensiva: entrenado con CodeFeedback, Magicoder y datasets de vulnerabilidades, puede usarse para detectar patrones inseguros y explicar correcciones en un flujo de revision.
- Generacion de codigo y prototipos web: soporta peticiones de codigo, apps y sitios web, util en entornos de desarrollo asistido con un modelo base de 14B.
- Soporte multilingue para usuarios de India: cubre telugu, tenglish y hinglish, lo que permite atender a usuarios que mezclan idiomas en una misma frase.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Router: accion correcta | 95,0 % |
| Router: accion y argumentos correctos | 90,1 % |
| Router: JSON valido | 99,4 % |
| Router: seguridad | 100,0 % |
| GSM8K (26 problemas de test) - modelo base | 57,7 % |
| GSM8K (26 problemas de test) - modelo entrenado | 76,9 % |

Los resultados provienen de datos de test no vistos segun el autor. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base Qwen3-14B, la inferencia en BF16 requiere aproximadamente 28-30 GB de VRAM; en cuantizacion de 8 bits, unos 15-16 GB; en 4 bits, unos 9-10 GB. El adaptador LoRA anade una sobrecarga minima (0,3 GB en disco).
- GPU recomendadas: no especificadas por el autor. Para el modelo base en precision completa, A100 40 GB, H100 o dos RTX 4090; en cuantizacion 4-8 bits, una RTX 4090 o RTX 3090 de 24 GB es suficiente.
- Cabe en GPU de consumo: si, en cuantizacion 4 u 8 bits cabe en RTX 3090, RTX 4090 y GPUs con 16-24 GB; en precision completa no cabe en una GPU de consumo.
- Opciones de despliegue: no especificadas. Al ser un adaptador PEFT sobre Qwen3-14B, puede cargarse con la libreria peft de Hugging Face, y el modelo base fusionado puede servirse con vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sanjay 2.0 Brain (14B, LoRA) | 14B base + LoRA | no disponible | Router JSON + asistente de dominio | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B (base) | 14B | no disponible en esta ficha | LLM generalista | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA de dominio sobre Qwen3 | variable | heredado del base | Ajuste fino ligero | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar Qwen/Qwen3-14B como base, por lo que no es autonomo.
- Las respuestas medicas y legales son solo informativas y no constituyen consejo profesional, segun advierte el propio autor.
- El conjunto de evaluacion del router es pequeno y sintetico (32 habilidades), por lo que las metricas de 95,0 % y 90,1 % pueden no generalizar a peticiones reales fuera de distribucion.
- La evaluacion de GSM8K se realizo sobre solo 26 problemas, muestra demasiado pequena para extraer conclusiones robustas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasa de alucinacion; en dominios como medicina y derecho el riesgo es relevante.
- Sesgos conocidos: no disponibles; los datasets de origen pueden introducir sesgos de dominio (por ejemplo, derecho indio o datos sinteticos del router).
- Cobertura idiomatica limitada a ingles, telugu, tenglish e hinglish; no consta soporte de castellano ni de otros idiomas.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-16), lo que indica ausencia de validacion por parte de la comunidad.
- No se especifica la longitud de contexto efectiva ni el numero de tokens de entrenamiento, datos relevantes para planificar produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los datasets de entrenamiento (varias con condiciones propias, como MedQuAD cc-by-4.0 y datasets con "see dataset card").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sanju1234567/sanjay2-brain-14b-lora-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset AI-MO/NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset TIGER-Lab/WebInstructSub: https://huggingface.co/datasets/TIGER-Lab/WebInstructSub
- Dataset keivalya/MedQuad-MedicalQnADataset: https://huggingface.co/datasets/keivalya/MedQuad-MedicalQnADataset
- Dataset FreedomIntelligence/medical-o1-reasoning-SFT: https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT
- Dataset viber1/indian-law-dataset: https://huggingface.co/datasets/viber1/indian-law-dataset
- Dataset m-a-p/CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset CyberNative/Code_Vulnerability_Security_DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.0: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.0
- Dataset indiehackers/telugu_instruction_dataset: https://huggingface.co/datasets/indiehackers/telugu_instruction_dataset
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

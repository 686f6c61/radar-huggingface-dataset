# Sanju1234567/sanjay2-brain-32b-lora-v4

## Resumen

Sanjay 2.0 Brain (32B, LoRA) es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base `unsloth/Qwen3-32B-bnb-4bit`. Lo desarrolla el usuario Sanju1234567 y su proposito es actuar como "cerebro" de un asistente personal: convierte peticiones en ingles, telugu, "tenglish" o "hinglish" en una unica accion JSON seleccionada entre 32 habilidades (router de intenciones) y, en modo experto, responde a preguntas de matematicas, ciencia, ingenieria, medicina, derecho indio, programacion, ciberseguridad defensiva y empleo.

El modelo se distribuye como adaptador PEFT (formato safetensors) de aproximadamente 0,5 GB, no como pesos completos, y requiere cargar el modelo base Qwen3-32B en cuantizacion de 4 bits para funcionar. La relevancia practica es acotada: se trata de un experimento personal con 154 pasos de entrenamiento de 691, orientado a un caso de uso muy concreto (asistente multilingue para usuarios indios) y con metricas de evaluacion publicadas por el autor.

La ficha se basa exclusivamente en la informacion disponible en la model card; cualquier dato no documentado se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-32B (transformer decoder-only); QLoRA en entrenamiento |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-32B tiene 32B (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-32B, no documentada en la ficha) |
| Tipos de cuantizacion | Entrenado sobre base en 4 bits (`bnb-4bit`); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles, telugu, "tenglish" (telugu + ingles) e "hinglish" (hindi + ingles) segun la model card; no hay lista oficial de idiomas en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere modelo base `unsloth/Qwen3-32B-bnb-4bit` |
| Tamano del repositorio | 0,5 GB |
| Libreria | PEFT |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con QLoRA sobre `unsloth/Qwen3-32B-bnb-4bit`, es decir, el transformer Qwen3 de 32.000 millones de parametros cuantizado a 4 bits durante el entrenamiento. El entrenamiento se detuvo en el paso 154 de 691, lo que sugiere un ajuste parcial y no una convergencia completa. No se documentan hiperparametros (rango LoRA, alpha, learning rate, batch size) ni la composicion exacta del dataset de router.

Los datos de entrenamiento combinan un conjunto sintetico propio para el router de 32 habilidades con datasets publicos: `AI-MO/NuminaMath-CoT` (253 filas), `openai/gsm8k` (300), `TIGER-Lab/WebInstructSub` (1200, excluyendo la parte socratica), `keivalya/MedQuad-MedicalQnADataset` (400), `FreedomIntelligence/medical-o1-reasoning-SFT` (300), `viber1/indian-law-dataset` (400), `m-a-p/CodeFeedback-Filtered-Instruction` (600), `ise-uiuc/Magicoder-OSS-Instruct-75K` (300), `CyberNative/Code_Vulnerability_Security_DPO` (300), `AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.0` (300), `indiehackers/telugu_instruction_dataset` (900) y `HuggingFaceH4/ultrachat_200k` (1002 filas para temas de empleo, habilidades, cuantica, espacio y carreras). No se menciona RLHF ni DPO (salvo el dataset DPO usado como datos, no como etapa de alineamiento).

## Capacidades

- Enrutado de intenciones: mapea una peticion del usuario a una de 32 acciones y argumentos en formato JSON.
- Generacion de texto en modo experto: matematicas, ciencia, ingenieria, medicina, derecho indio, programacion y ciberseguridad defensiva.
- Soporte de tool calling mediante la salida JSON estructurada del router.
- Razonamiento matematico de nivel escolar (GSM8K) y de competicion/olimpiada (NuminaMath-CoT como fuente de datos).
- Generacion de codigo y desarrollo de aplicaciones y sitios web (datasets CodeFeedback y Magicoder).
- Ciberseguridad orientada a codigo seguro y analisis defensivo (no ofensivo).
- Multilingue limitado: ingles, telugu, tenglish y hinglish.
- Respuestas en modo experto con contexto de medicina y derecho indio (con aviso de que no son consejo profesional).

## Casos de uso

- Asistente personal por voz o chat para usuarios indios: el modelo recibe una frase en telugu, tenglish o hinglish y devuelve una accion JSON que el orquestador ejecuta (abrir app, crear recordatorio, buscar informacion). Es adecuado porque el router esta entrenado especificamente para esas mezclas linguisticas.
- Automatizacion de tareas del hogar o del movil mediante un agente ligero: la salida JSON validada al 100 % en el test permite integrar el modelo en un pipeline de function calling sin post-procesado complejo.
- Apoyo educativo en matematicas escolares: el autor reporta mejora en GSM8K (61,5 a 76,9 sobre 26 problemas), por lo que puede usarse como tutor de problemas de primaria y secundaria en ingles.
- Consulta informativa de derecho indio: con 400 filas del dataset `indian-law-dataset`, sirve para orientar sobre conceptos legales basicos, siempre con aviso de que no sustituye asesoria profesional.
- Generacion de codigo asistida en proyectos pequenos: los 600 + 300 ejemplos de CodeFeedback y Magicoder permiten resolver tareas de programacion cotidianas, aunque el ajuste es ligero.
- Revision de seguridad defensiva de fragmentos de codigo: entrenado con `Code_Vulnerability_Security_DPO` y Fenrir v2.0, puede senalar vulnerabilidades comunes en codigo propio.
- Respuestas de orientacion laboral y de habilidades: los 1002 ejemplos de UltraChat sobre empleo, carreras y habilidades permiten conversaciones informativas en ese ambito.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre datos de test no vistos:

| Metrica | Resultado |
|---|---|
| Router: accion correcta | 77,0 % |
| Router: accion + argumentos correctos | 52,2 % |
| Router: JSON valido | 100,0 % |
| Router: seguridad (safety) | 7,1 % |
| GSM8K (26 problemas de test): modelo base | 61,5 |
| GSM8K (26 problemas de test): modelo entrenado | 76,9 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. La muestra de GSM8K es muy pequena (26 problemas), por lo que la mejora de 15,4 puntos debe interpretarse con cautela. El dato de "safety 7,1 %" es especialmente bajo y sugiere que el router apenas ha aprendido a rechazar peticiones no seguras.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,5 GB, pero el modelo base Qwen3-32B en 4 bits requiere aproximadamente 18-20 GB de VRAM solo para los pesos, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio en produccion; RTX 4090 (24 GB) puede cargar el base en 4 bits con contexto limitado.
- GPU de consumo: posible en RTX 4090 o RTX 3090 con cuantizacion 4 bits y ventanas de contexto cortas; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sanjay 2.0 Brain (32B, LoRA) | 32B base + adaptador LoRA | No disponible | Router JSON + asistente multilingue indio | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-32B (base) | 32B | No disponible en esta ficha | LLM generalista | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen3-32B-Instruct | 32B | No disponible en esta ficha | LLM generalista con instrucciones | Apache 2.0 (segun Qwen) | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3 | Variable | Heredado del base | Fine-tunes especificos | Variable | Hugging Face |

La comparativa se limita a modelos de la misma familia porque no hay datos de rendimiento de Sanjay 2.0 frente a alternativas fuera de Qwen3. El modelo base Qwen3-32B y su variante Instruct son las referencias naturales; Sanjay 2.0 anade el router JSON y el sesgo hacia idiomas indios a costa de un ajuste muy parcial (154/691 pasos).

## Limitaciones y advertencias

- Entrenamiento incompleto: 154 de 691 pasos, lo que sugiere convergencia parcial y posible inestabilidad en habilidades poco representadas.
- Metricas de seguridad muy bajas (7,1 % en el router): alto riesgo de ejecutar acciones no deseadas o de no rechazar peticiones peligrosas.
- Precision de argumentos del router del 52,2 %: casi la mitad de las acciones se ejecutarian con argumentos incorrectos, lo que exige validacion en el orquestador.
- Evaluacion con muestras muy pequenas (26 problemas de GSM8K), por lo que las cifras de mejora no son estadisticamente robustas.
- Riesgo de alucinacion en medicina y derecho indio: la model card advierte explicitamente de que las respuestas son informativas y no constituyen consejo profesional.
- Cobertura multilingue limitada a ingles, telugu, tenglish y hinglish; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Dependencia del modelo base: el adaptador no es autonomo y requiere `unsloth/Qwen3-32B-bnb-4bit`; la licencia Apache 2.0 del adaptador no exime de cumplir la licencia del base.
- Repositorio sin descargas ni likes y creado en diciembre de 2026, sin senales de mantenimiento ni comunidad.
- No se documentan hiperparametros de entrenamiento ni la composicion exacta del dataset sintetico del router, lo que dificulta reproducir o auditar el ajuste.
- Contexto maximo no documentado en la ficha; debe consultarse la model card de Qwen3-32B para planificar ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Sanju1234567/sanjay2-brain-32b-lora-v4
- Modelo base: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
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

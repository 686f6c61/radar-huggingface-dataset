# xdrafale/Nova-CTI-CTF-8B

## Resumen

Nova-CTI-CTF-8B es un ajuste fino (fine-tune) de dominio del modelo Qwen/Qwen3-8B, desarrollado por el usuario xdrafale y publicado bajo licencia Apache 2.0. Está especializado en inteligencia de amenazas cibernéticas (CTI) y en asistencia para retos CTF y laboratorios de seguridad autorizados. El modelo se entrenó mediante QLoRA de 4 bits con Unsloth sobre un conjunto curado de 3.003 ejemplos, lo que lo convierte en un modelo pequeño (8.230 millones de parámetros, de los cuales 43,6 millones son entrenables) y fácil de desplegar.

Su relevancia radica en que ofrece una alternativa abierta y ligera para tareas de ciberseguridad defensiva, con cuantización GGUF Q4_K_M de 4,68 GB que cabe en GPUs de consumo de 8 GB de VRAM (RTX 3060, 4060, 5060) y se integra con Ollama y llama.cpp. El modelo hereda la arquitectura de Qwen3-8B y soporta inglés como idioma principal y turco como idioma secundario, aunque el corpus de entrenamiento está mayoritariamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-8B) |
| Parametros totales | 8,23 mil millones (8.230 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; el modelo base Qwen3-8B soporta contextos mayores, pero no se especifica la ventana efectiva tras el fine-tune |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); el adaptador LoRA se distribuye en precisión de entrenamiento; el modelo base admite cuantizaciones adicionales según Qwen3-8B |
| Idiomas soportados | Inglés (principal) y turco (soporte de prompts) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en `lora_adapter/`) y GGUF (`Nova-CTI-CTF-8B.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.230 millones de parámetros con licencia Apache 2.0. El ajuste se realizó con QLoRA de 4 bits (NF4) mediante Unsloth, con rango r=16, lora_alpha=32 y adaptadores aplicados a todas las capas lineales. Se entrenó durante 1 época y 181 pasos con tamaño de batch efectivo 16, tasa de aprendizaje 2e-4 con schedule coseno y 5 % de warmup, en una GPU NVIDIA L4 de Google Colab (23 GB de VRAM, bf16). El entrenamiento completo duró aproximadamente 14,5 minutos.

El conjunto de datos consta de 3.003 ejemplos balanceados (2.882 de entrenamiento y 121 de validación): 1.500 ejemplos de Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, 1.500 de AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 y 3 ejemplos semilla curados de CTI y CTF en turco. Las pérdidas registradas fueron: paso 60 con 0,9626 de entrenamiento y 0,9522 de validación; paso 120 con 0,8930 y 0,8889; paso 180 con 0,8886 y 0,8748. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Inteligencia de amenazas cibernéticas (CTI): extracción de indicadores de compromiso (IOC), incluidas direcciones IP, dominios, URL, hashes y claves de registro.
- Mapeo de tácticas y técnicas de MITRE ATT&CK.
- Caza de amenazas (threat hunting), análisis de tráfico C2 y orientación para ingeniería de detección (conceptos de Sigma y YARA).
- Asistencia en retos CTF y laboratorios autorizados: metodología paso a paso para seguridad web, forense (PCAP y Volatility), criptografía, ingeniería inversa y enumeración.
- Orientación para scripting analítico en Python y Bash.
- Soporte bilingüe: inglés como idioma principal y turco para prompts.
- Generación de texto conversacional mediante el pipeline `text-generation`.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de alertas de phishing: el modelo puede recibir el texto de una alerta y extraer IOCs (URL, dominios, hashes) y sugerir lógica de detección en Sigma, aprovechando su entrenamiento específico en CTI.
- Mapeo de incidentes a MITRE ATT&CK: dado un relato de incidente, el modelo propone tácticas y técnicas aplicables, útil para informes de threat intelligence y para priorizar detecciones.
- Asistencia en retos CTF de forense: el modelo guía el análisis de capturas PCAP y volcados de memoria con Volatility, proponiendo comandos y pasos de investigación en un entorno de laboratorio autorizado.
- Generación de scripts de análisis en Python y Bash: el modelo sugiere scripts para parsear logs, extraer IOCs o automatizar tareas de enumeración en laboratorios de seguridad.
- Formación y concienciación en ciberseguridad: el modelo puede explicar conceptos de seguridad web, criptografía o ingeniería inversa en un entorno educativo, con respuestas en inglés o turco.
- Despliegue local en estaciones de trabajo con GPU de 8 GB: gracias a la cuantización Q4_K_M y al Modelfile de Ollama, se puede ejecutar un asistente de ciberseguridad offline en un portátil o equipo de escritorio con RTX 3060/4060/5060, sin depender de servicios en la nube.
- Análisis de tráfico C2 y redacción de reglas YARA: el modelo puede ayudar a redactar reglas YARA o describir patrones de tráfico C2 a partir de descripciones textuales, como apoyo a analistas junior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización GGUF Q4_K_M (4,68 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: NVIDIA RTX 3060, RTX 4060 o RTX 5060 con 8 GB de VRAM para el GGUF Q4_K_M; el adaptador LoRA sobre el modelo base Qwen3-8B en bf16 requiere más VRAM (en torno a 16-23 GB, como la L4 usada en entrenamiento).
- Cabe en GPU de consumo: sí, en GPUs de 8 GB con la cuantización Q4_K_M.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp (`llama-cli` con `-ngl 99`), Transformers con PEFT para cargar el adaptador LoRA sobre Qwen3-8B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova-CTI-CTF-8B | 8,23 mil millones | 2.048 tokens en entrenamiento; base Qwen3-8B con contexto mayor | Sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Qwen/Qwen3-8B (base) | 8,23 mil millones | Contexto nativo de Qwen3-8B (no especificado en la información) | Benchmarks públicos de Qwen3-8B no incluidos en esta ficha | Apache 2.0 | Hugging Face |
| Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset | No es un modelo, es un dataset | No aplica | No aplica | No disponible | Hugging Face |
| AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 | No es un modelo, es un dataset | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría (asistentes de ciberseguridad de 8B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; el corpus de entrenamiento está mayoritariamente en inglés, lo que puede introducir sesgo lingüístico.
- Riesgo de alucinación: el autor advierte explícitamente de que los LLM de 8B ajustados pueden atribuir mal identificadores técnicos; recomienda verificar detalles de CVE y técnicas de MITRE ATT&CK contra fuentes autoritativas (NVD, MITRE ATT&CK Matrix).
- Limitaciones de contexto o idioma: el entrenamiento se realizó con contexto máximo de 2.048 tokens; aunque el modelo base Qwen3-8B soporta ventanas mayores, no se especifica la ventana efectiva tras el fine-tune. Además, los prompts complejos de CTI en turco pueden recibir respuestas en inglés por el desbalance del corpus.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso previsto a ciberseguridad defensiva, inteligencia de amenazas, educación y entornos CTF o de laboratorio autorizados; no se debe usar para actividades ofensivas no autorizadas.
- Caveats para producción: el modelo es un fine-tune de dominio con solo 181 pasos de entrenamiento y 3.003 ejemplos, por lo que su cobertura de casos límite es limitada; conviene validar sus salidas en pipelines de detección antes de automatizar decisiones.
- El recuento de parámetros no está verificado según la información de Hugging Face; no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/xdrafale/Nova-CTI-CTF-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset Trendyol: https://huggingface.co/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Fenrir v2.1: https://huggingface.co/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

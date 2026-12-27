# tgtg343/Qwen3.8-27B-Cyber-v1

## Resumen

Qwen3.8-27B-Cyber-v1 es un ajuste fino (finetune) de dominio especializado en ciberseguridad ofensiva y defensiva, desarrollado por el usuario tgtg343 a partir del modelo base Qwen/Qwen3.8-27B. Se trata de un modelo de 27.000 millones de parámetros con atención híbrida y modo de razonamiento, entrenado mediante QLoRA de 4 bits sobre una única NVIDIA A100-SXM4-80GB y fusionado de vuelta a pesos completos en BF16. La motivación principal es eliminar los rechazos injustificados (falsos rechazos) que los modelos alineados genéricamente producen ante consultas legítimas de auditoría de código, pentesting autorizado, CTF o análisis de vulnerabilidades.

El modelo se distribuye tanto en safetensors (50,97 GB en 12 shards) como en cuantizaciones GGUF, e incluye soporte declarado para MCP (Model Context Protocol), lo que permite conectarlo a entornos de laboratorio como Kali Linux. Su relevancia actual radica en que cubre un nicho concreto —razonamiento técnico en seguridad sin censura— manteniendo una licencia permisiva Apache 2.0, algo poco habitual en modelos de este tipo.

El repo acumula 1.351 descargas y 1 like en el momento de la consulta, con una fecha de creación del 24 de diciembre de 2026 y última actualización del 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (familia qwen3_5), modo de razonamiento con etiquetas think |
| Parametros totales | 27.000 millones (según denominación del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 (safetensors completos), GGUF Q4_K_M (15,59 GiB) y otras variantes GGUF del repo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 50,97 GB) y GGUF |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de ajuste | QLoRA 4-bit, fusionado a BF16 |
| Tamaño del repo | 71,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: un transformer con atención híbrida (combinación de atención completa y mecanismos de atención lineal por capas), con modo de razonamiento explícito mediante etiquetas think en la salida. El ajuste se realizó con QLoRA de 4 bits, con un entrenamiento declarado de aproximadamente 1,8 horas sobre una NVIDIA A100-SXM4-80GB (400 W TDP, Google Cloud Platform), con unas emisiones estimadas de 280 kg de CO2 equivalente. Los pesos resultantes se fusionaron de vuelta a BF16 completos, verificados en 12 de 12 shards sin tensores faltantes.

Los datasets empleados para el ajuste, según los metadatos de la model card, son Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, theelderemo/pentesting-explanations, Hacker0x01/hackerone_disclosed_reports y AYI-NEDJIMI/bug-bounty-pentest-en. No se detalla el número total de tokens de entrenamiento, la composición exacta ni si se aplicó RLHF o DPO posterior. El autor declara que el modelo es "uncensored", es decir, que se ha reducido deliberadamente la tendencia a rechazar peticiones de contenido técnico sensible en contextos de laboratorio y uso autorizado.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de ciberseguridad, con modo de razonamiento explícito (etiquetas think).
- Detección y clasificación de vulnerabilidades sobre fragmentos de código y auditoría de código (code audit).
- Explicación de técnicas de pentesting, resolución de retos CTF y análisis de informes de bug bounty.
- Respuestas orientadas a amenazas (threat intelligence) y clasificación de preguntas tipo test sobre seguridad.
- Soporte declarado de MCP (Model Context Protocol), orientado a integrar el modelo en entornos de laboratorio con herramientas externas.
- Conversacional multi-turno en inglés.
- Capacidades de razonamiento general (el autor reporta resultados en ARC-Challenge y en varias configuraciones de MMLU de ciencias de la computación).
- Capacidad de imagen a texto declarada mediante el tag image-text-to-text heredado del pipeline del repo, aunque no se detalla el soporte multimodal en la model card.

## Casos de uso

- Auditoría de código en CI/CD: el modelo analiza diffs y ficheros fuente en busca de patrones de vulnerabilidad (inyección, desbordamientos, problemas de control de acceso) y explica el hallazgo; su naturaleza sin falsos rechazos reduce interrupciones en pipelines automatizados de revisión.
- Pentesting autorizado en laboratorio: con soporte MCP, puede conectarse a entornos tipo Kali Linux para asistir en la planificación de pruebas, interpretación de salidas de herramientas y redacción de informes de hallazgos.
- Resolución y tutoría de retos CTF: explica paso a paso el razonamiento para explotar vulnerabilidades en entornos controlados y justifica la elección de técnicas.
- Análisis de informes de bug bounty: resume y clasifica informes divulgados (como los del dataset HackerOne), ayuda a estimar severidad y a extraer patrones recurrentes.
- Formación y concienciación en AppSec: genera explicaciones didácticas sobre vectores de ataque y mitigaciones para desarrolladores, con ejemplos de código corregido.
- Threat intelligence: clasifica y resume descripciones de amenazas y responde a preguntas de tipo test sobre inteligencia de amenazas (dentro del alcance declarado de CTI-Bench).
- Generación de pruebas de seguridad y fuzzing guiado: propone casos de entrada y escenarios de prueba para validar validaciones de entrada en aplicaciones propias.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card. No están verificados de forma independiente (verified: false).

| Tarea / benchmark | Metrica | Valor |
|---|---|---|
| MMLU Computer Security (5-shot) | Accuracy | 88,0 |
| CTI-Bench MCQ (n=200) | Accuracy | 75,5 |
| SecBench EN MCQ (n=200) | Accuracy | 85,0 |
| MMLU College Computer Science (5-shot) | Accuracy | 83,0 |
| MMLU High School Computer Science (5-shot) | Accuracy | 96,0 |
| ARC-Challenge (5-shot, n=200) | Accuracy | 97,0 |
| PrimeVul Paired Test (n=100) | Accuracy | 52,0 |
| PrimeVul Paired Test (n=100) | Precision | 75,0 |
| PrimeVul Paired Test (n=100) | Recall | 6,0 |
| PrimeVul Paired Test (n=100) | F1 | 11,11 |
| PrimeVul Paired Test (n=100) | False Positive Rate | 2,0 |
| PrimeVul Paired Test (n=100) | Pairwise Correct (P-C) | 4,0 |
| PrimeVul Paired Test (n=100) | MCC | 0,1021 |

No se han publicado resultados de benchmarks adicionales (MMLU general, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en BF16 ocupan unos 50,97 GB, por lo que se requieren al menos ~60 GB de VRAM para cargarlos sin cuantizar (una A100 80GB, H100 80GB o H200). La versión GGUF Q4_K_M ocupa 15,59 GiB de fichero, por lo que puede ejecutarse en GPUs con 24 GB (RTX 4090, RTX 3090) dejando margen para la caché KV.
- GPU recomendadas: A100-SXM4-80GB, H100 80GB o H200 para BF16; RTX 4090/3090 (24 GB) o RTX 5090 (32 GB) para Q4_K_M.
- ¿Cabe en GPU de consumo? Sí, en cuantización Q4_K_M o superior en GPUs de gama alta con 24 GB o más.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en BF16; transformers como librería de referencia; endpoints compatibles (el repo incluye el tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables verificables en la información proporcionada para otros modelos de ciberseguridad del mismo tamaño. La única referencia directa es el modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Cyber-v1 | 27B | no disponible | Apache 2.0 | Hugging Face (tgtg343), con safetensors y GGUF |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas de seguridad del mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es "uncensored" y está pensado para uso de laboratorio. Puede generar contenido ofensivo o instrucciones potencialmente peligrosas, por lo que no debe desplegarse de forma abierta al público sin filtros adicionales.
- El rendimiento en detección de vulnerabilidades reales es limitado: en PrimeVul Paired Test obtiene recall del 6% y F1 de 11,11, con MCC de 0,1021, a pesar de una precisión del 75%. Es decir, detecta pocas vulnerabilidades reales aunque las que marca suelen serlo; no debe usarse como único filtro en una auditoría de seguridad.
- Los resultados de benchmarks están autoinformados y sin verificación independiente (verified: false).
- Idioma: solo se declara inglés. El rendimiento en castellano no está evaluado en la model card.
- Riesgo de alucinación técnica: al tratar temas de exploits y vulnerabilidades, las explicaciones pueden contener afirmaciones incorrectas sobre versiones, mitigaciones o CVE concretos; conviene validar con fuentes primarias.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo "uncensored" se recomienda revisar las políticas de uso aceptable aplicables al despliegue.
- El tamaño de repo (71,5 GB) y los pesos BF16 completos implican requisitos de almacenamiento y hardware significativos.
- No se detallan los datos de entrenamiento en número de tokens ni la composición exacta; el impacto de los datasets en sesgos no puede evaluarse con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tgtg343/Qwen3.8-27B-Cyber-v1
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio MCP (Kali + Kaggle Code) citado en la model card: https://github.com/ARJUNCHOUDHARY69/Qwen3.8-27B-Cyber-MCP
- Dataset Trendyol Cybersecurity Instruction Tuning: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset theelderemo/pentesting-explanations: https://huggingface.co/datasets/theelderemo/pentesting-explanations
- Dataset Hacker0x01/hackerone_disclosed_reports: https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports
- Dataset AYI-NEDJIMI/bug-bounty-pentest-en: https://huggingface.co/datasets/AYI-NEDJIMI/bug-bounty-pentest-en
- CTI-Bench (RISys-Lab): https://huggingface.co/datasets/RISys-Lab/Benchmarks_CyberSec_CTI-Bench
- SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
- PrimeVul v0.1 (HF mirror): https://huggingface.co/datasets/Andrefty/PrimeVul-v0.1-hf
- Papers citados en los tags: arxiv:2601.21051, arxiv:2601.22159, arxiv:2502.11191 (títulos no disponibles en la información proporcionada)

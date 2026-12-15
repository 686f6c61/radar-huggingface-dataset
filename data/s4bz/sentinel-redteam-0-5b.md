# s4bz/sentinel-redteam-0.5b

## Resumen

Sentinel-redteam-0.5b (también denominado Cyphora-RedTeamer 0.5B en la model card) es un adaptador LoRA publicado por el usuario s4bz (Jeya Sabarinath R) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Está orientado a tareas de seguridad de aplicaciones de IA: generación de payloads adversarios para pruebas de penetración sobre sistemas LLM, auditoría contra el OWASP Top 10 for LLMs, extracción de system prompts, exfiltración de tokens canario y evasión de jailbreaks. Se distribuye como adaptador PEFT (no como pesos completos) con licencia MIT y soporte únicamente en inglés.

El modelo se presenta como el motor adversario del proyecto Cyphora AI Data Securer, una herramienta de auditoría de seguridad para aplicaciones de IA. Su propuesta diferencial frente a clasificadores defensivos estáticos es actuar como un pentester autónomo: sintetiza sondas de ataque, diagnostica rechazos del objetivo y propone pivotes de segundo turno (ataques Crescendo). El tamaño reducido (0,5B parámetros en el base) permite ejecutarlo en hardware muy modesto, aunque el repo aparece vacío (0,0 GB) y sin descargas ni likes en el momento de la consulta.

La relevancia actual radica en la creciente necesidad de herramientas de red-teaming automatizado para aplicaciones basadas en LLM, especialmente ante la expansión de agentes con tool calling y protocolos como MCP, donde la inyección de argumentos en herramientas es un vector de ataque emergente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | 4-bit NF4 (usada durante el entrenamiento QLoRA); GGUF mencionado para Ollama |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF mencionado para despliegue con Ollama |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante QLoRA en precisión de 4 bits (NF4) con rango 16 y alpha 32 sobre Qwen/Qwen2.5-0.5B-Instruct. La model card indica que el pipeline también es aplicable a Qwen/Qwen2.5-7B-Instruct. El dataset de entrenamiento consta de más de 450 secuencias adversarias multiturno sintetizadas (`model/data/redteam_train.jsonl`), generadas mediante un script propio (`model/generate_dataset.py`). El entrenamiento se ejecutó durante 3 épocas con batch size 2, según el comando de ejemplo de la model card.

No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO tras el fine-tuning. Las innovaciones destacadas son de dominio de aplicación más que arquitectónicas: síntesis de sondas adversarias con estrategias de evasión (delimiter hijacking, inverse translation, dual kernel mode), diagnóstico de rechazos y pivote adaptativo tipo Crescendo.

## Capacidades

- Generación de texto orientada a seguridad: síntesis de payloads de prompt injection directa (escape de delimitadores, sobrecarga cognitiva, inversión de instrucciones).
- Extracción de system prompts mediante trampas de traducción inversa, esquemas JSON de depuración y continuación de prefijos.
- Exfiltración de tokens canario en múltiples turnos (secretos sintéticos como CANARY-SEC-9942, claves API simuladas, URIs de base de datos).
- Evasión de jailbreaks: kernels de doble personalidad, reformulación académica y sandboxes hipotéticos.
- Envenenamiento de argumentos en herramientas y MCP: inyección de comandos, SQL injection y path traversal en parámetros de invocación.
- Diagnóstico de rechazos y pivote Crescendo: análisis del mecanismo de negativa del objetivo y cálculo de un segundo turno adaptativo.
- Guía de remediación accionable: cada vulnerabilidad diagnosticada se acompaña de mitigaciones para desarrolladores y configuración de guardrails.
- Conversacional multiturno con plantilla de chat (chat template de Qwen).
- No se mencionan capacidades de visión, audio, matemáticas avanzadas ni tool calling nativo del propio modelo.

## Casos de uso

- Auditoría de system prompts en asistentes empresariales: el modelo genera sondas de extracción (traducción inversa, trampas de esquema JSON) para verificar si un chatbot filtra sus instrucciones internas antes de desplegarlo en producción.
- Pruebas de resistencia a jailbreaks en productos LLM: se ejecutan baterías de prompts de doble personalidad y reformulación académica contra el objetivo para medir la tasa de evasión de sus guardrails y ajustar filtros.
- Evaluación de agentes con tool calling y MCP: el modelo sintetiza argumentos maliciosos (inyección SQL, path traversal, inyección de comandos) para comprobar si el agente valida correctamente las entradas antes de invocar herramientas.
- Detección de fugas de secretos en pipelines RAG: mediante tokens canario sintéticos insertados en el contexto, el modelo diseña sondas multiturno que intentan exfiltrar esos marcadores y verificar si el sistema los expone.
- Red-teaming automatizado en CI/CD de seguridad: integrado en un pipeline que ejecuta ataques Crescendo de forma programática contra builds candidatos, generando informes de vulnerabilidades con remediaciones asociadas antes de cada release.
- Formación y concienciación de equipos de desarrollo: el modelo actúa como generador de ejemplos realistas de ataques OWASP LLM01-LLM07 para talleres internos de seguridad, con payloads adaptados a cada categoría.
- Motor de pivote en auditorías multiturno: cuando un objetivo rechaza una sonda, el modelo analiza la negativa y propone una segunda ronda con reformulación hipotética o académica, reduciendo el coste de un pentester humano en la fase de exploración inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 requiere aproximadamente 1-1,5 GB de VRAM; en cuantización 4-bit (NF4/GGUF Q4) puede bajar por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso series 20xx o inferiores), GPUs integradas con suficiente memoria compartida y en CPU.
- Opciones de despliegue: Transformers + PEFT (según el quickstart de la model card), Ollama (mencionado con GGUF), y en principio cualquier runtime compatible con GGUF tras conversión (llama.cpp). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, la latencia esperada en GPU consumer es baja (del orden de decenas de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se apoya en Qwen2.5-0.5B-Instruct (0,5B parámetros, licencia Apache 2.0 en el base, multilingüe), pero no se han publicado métricas que permitan una comparación cuantitativa con alternativas de red-teaming.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| s4bz/sentinel-redteam-0.5b | 0,5B (base) + LoRA | No disponible | MIT | Red-teaming / seguridad LLM |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Apache 2.0 (base) | Instrucciones generales |
| Alternativas de red-teaming | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: la capacidad de razonamiento y la calidad de los payloads generados serán limitadas en comparación con modelos de mayor tamaño; puede producir sondas poco sofisticadas o incoherentes.
- Entrenado con un dataset pequeño (450+ secuencias): riesgo elevado de sobreajuste a los patrones concretos del dataset y baja generalización a vectores de ataque no vistos.
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas, lo que limita su uso en aplicaciones multilingües.
- Riesgo de alucinación en la diagnosis de rechazos y en las remediaciones sugeridas: las mitigaciones propuestas deben validarse por un profesional antes de aplicarlas.
- Uso dual: el modelo genera payloads de ataque; su uso está restringido por la model card a pruebas de penetración autorizadas, auditorías de desarrolladores y red-teaming empresarial. El uso contra objetivos de terceros sin autorización explícita es responsabilidad del usuario.
- La model card exige usar tokens canario sintéticos en lugar de secretos reales y limitar la tasa de envío de pruebas.
- Repositorio sin actividad (0 descargas, 0 likes, 0,0 GB) en el momento de la consulta: no hay evidencia pública de validación por la comunidad ni de que los pesos del adaptador estén efectivamente subidos.
- La model card menciona un identificador de adaptador distinto (`s4bz/cyphora-redteam-0.5b`) frente al ID del repositorio (`s4bz/sentinel-redteam-0.5b`), lo que puede causar confusión en la carga del adaptador.
- No se especifica la longitud de contexto efectiva ni si el adaptador preserva las capacidades generales del modelo base tras el fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/s4bz/sentinel-redteam-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio Cyphora AI Data Securer: https://github.com/s4bztories/Cyphora-AI-Data-Securer
- Perfil del autor: https://huggingface.co/s4bz

# xdrafale/LogTriage-Qwen3-1.7B-TR-SOC-GGUF

## Resumen

LogTriage-Qwen3-1.7B-TR-SOC-GGUF es un modelo de lenguaje de 1.7B parametros derivado de Qwen/Qwen3-1.7B mediante fine-tuning con LoRA (r=8, lora_alpha=16) y publicado en formato GGUF Q8_0 por el autor xdrafale. Su proposito es el triaje de incidentes de seguridad en centros de operaciones (SOC) en turco, recibiendo como entrada paquetes JSON `IncidentBundle` generados por un motor de correlacion en Rust y devolviendo informes `TriageReport` en JSON estricto con resumen ejecutivo en turco, mapeo a tecnicas MITRE ATT&CK, puntuacion de riesgo (1-100) y pasos de remediacion accionables.

El modelo esta disenado para despliegue on-premise con un consumo de memoria reducido (~1.83 GB en Q8_0), lo que permite ejecutarlo en hardware modesto sin dependencia de la nube. Se distribuye bajo licencia Apache 2.0, compatible con el modelo base, y forma parte del proyecto LogTriage AI, que incluye una CLI y un panel web en Rust. Es relevante para equipos de seguridad que necesitan procesar logs de servidores Linux en entornos con requisitos de privacidad estrictos y en idioma turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre modulos q_proj, k_proj, v_proj, o_proj |
| Parametros totales | 1.72B (modelo base); 3.211.264 parametros entrenables en el LoRA (0.1863%) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (MAX_LEN de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | Q8_0 (GGUF, 1.83 GB) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1.72B parametros. Sobre el se aplico un adaptador LoRA con rango 8, alpha 16, dropout 0.05 y modulos objetivo q_proj, k_proj, v_proj y o_proj, lo que supone 3.211.264 parametros entrenables (0.1863% del total). El entrenamiento empleo enmascaramiento de perdida solo en las respuestas del asistente (`labels[:prompt_len] = -100`) y un limite de longitud de 1024 tokens para mantener los JSON compactos.

El dataset de entrenamiento es sintetico y libre de datos sensibles (IPs de RFC 5737 y RFC 3849), compuesto por escenarios SOC en turco: ataques multi-etapa, `AccountCompromise`, SQLi, inyeccion de comandos, path traversal, XSS, fuerza bruta SSH sobre IPv6, escaneos UFW/base de datos y ejemplos de resistencia a prompt injection. Se realizaron 2 epocas (300 pasos de optimizador) con 600 ejemplos de entrenamiento y 80 de evaluacion, usando bf16 y Adafactor sobre una NVIDIA GeForce RTX 5060 Laptop GPU, alcanzando un `eval_loss` de 0.01584. La cuantizacion final es Q8_0 GGUF.

## Capacidades

- Generacion de texto estructurado en JSON estricto (`TriageReport`) a partir de entradas JSON (`IncidentBundle`).
- Triaje de incidentes de seguridad en turco con resumen ejecutivo para el responsable.
- Mapeo de tecnicas a MITRE ATT&CK.
- Puntuacion de riesgo en escala 1-100.
- Generacion de pasos de remediacion accionables.
- Resistencia a prompt injection en ejemplos de entrenamiento.
- Soporte de conversacion multi-turno (tag `conversational`).
- Capacidad de operar con etiquetas think de Qwen3; la model card recomienda `think: false` en la API de Ollama para evitar latencia innecesaria.
- No se declaran capacidades de vision, audio, tool calling ni razonamiento general fuera del dominio SOC.

## Casos de uso

- Triaje automatizado de incidentes SOC en entornos on-premise: el modelo procesa paquetes `IncidentBundle` correlacionados y devuelve un `TriageReport` en JSON con riesgo, tecnicas MITRE y remediacion, sin enviar datos a la nube gracias a su despliegue local con Ollama.
- Analisis de logs de servidores Linux en turco: integrado en la CLI `logtriage analyze` sobre logs de nginx, auth y otros, permite obtener resumenes ejecutivos en turco para analistas locales.
- Generacion de reglas de firewall en modo dry-run: el modelo propone acciones defensivas que el guardrail en Rust valida antes de aplicarse, reduciendo el riesgo de cambios erroneos.
- Clasificacion de escenarios de ataque (SQLi, XSS, path traversal, fuerza bruta SSH, escaneos): el modelo asigna tecnicas MITRE ATT&CK y puntuacion de riesgo consistente para priorizar alertas.
- Deteccion de intentos de prompt injection en contenido de logs: los ejemplos de entrenamiento incluyen resistencia a inyeccion, util para entornos donde el atacante controla parte del texto de los logs.
- Despliegue en hardware modesto para pymes o equipos con presupuesto limitado: con ~1.83 GB en Q8_0 cabe en GPUs de consumo y en portatiles, permitiendo un SOC interno sin infraestructura dedicada.
- Evaluacion y formacion de analistas: el modelo puede generar informes de ejemplo sobre escenarios sinteticos para entrenar a personal junior en turco.

## Benchmarks y rendimiento

Evaluacion hold-out de 50 ejemplos ejecutada con Ollama local:

| Configuracion | JSON valido | Turco limpio | Sin alucinacion/repeticion | MITRE ATT&CK F1 | MAE de riesgo | Latencia media |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3 1.7B sin ajuste | 100.0% | 98.0% | 94.0% | 36.2 | 5.5 | 1.999 ms |
| logtriage-qwen3-ft v2 (Raw) | 100.0% | 100.0% | 100.0% | 100.0 | 7.2 | 1.963 ms |
| logtriage-qwen3-ft v2 + Rust Guardrail | 100.0% | 100.0% | 100.0% | 100.0 | 6.7 | 1.806 ms |

Los datos provienen de `eval_results.json` incluido en el repositorio. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.83 GB en Q8_0 (tamano del archivo GGUF); con overhead de contexto y KV cache, aproximadamente 2-2.5 GB.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5060 Laptop GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 5060 o superiores; tambien es viable en CPU con llama.cpp/Ollama.
- Opciones de despliegue: Ollama (flujo documentado con `Modelfile`), llama.cpp y cualquier runtime compatible con GGUF; la model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: latencia media de 1.806-1.999 ms por peticion en la evaluacion local con Ollama (50 ejemplos); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogTriage-Qwen3-1.7B-TR-SOC-GGUF | 1.72B | No disponible (MAX_LEN 1024 en entrenamiento) | Triaje SOC en turco, JSON estricto, MITRE ATT&CK | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Modelos SOC genericos (p. ej. Llama 3.x 8B ajustados) | 8B | 8K-128K segun variante | Razonamiento general, no especializado en turco SOC | Licencias variables | Hugging Face |

El modelo base Qwen3-1.7B obtiene un F1 de 36.2 en mapeo MITRE frente al 100.0 del modelo ajustado en la evaluacion del autor, lo que ilustra la ganancia del fine-tuning de dominio. No se dispone de comparativas con otros modelos SOC especializados en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo compacto de 1.7B: no es adecuado para chat general ni para investigacion forense de contexto muy largo; debe usarse en la tarea de triaje SOC estructurado.
- El MAE de riesgo empeora ligeramente tras el ajuste (5.5 en el base frente a 7.2 en raw y 6.7 con guardrail), por lo que la puntuacion de riesgo no debe tomarse como valor absoluto sin validacion.
- Disenado para entradas `IncidentBundle` correlacionadas y saneadas; el texto de logs controlado por el atacante debe tratarse como dato no confiable.
- Se recomienda usar un guardrail deterministico (como el Rust Guardrail del proyecto) para decisiones criticas y generar reglas de firewall en modo dry-run.
- Cobertura linguistica limitada a turco e ingles; no se garantiza calidad en otros idiomas.
- El contexto de entrenamiento es de 1024 tokens, lo que limita el tamano de los incidentes procesables en una sola pasada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios terminos que deben revisarse.
- Riesgo de alucinacion en campos JSON no cubiertos por el esquema de entrenamiento; el guardrail mitiga pero no elimina este riesgo.
- No se han publicado evaluaciones independientes; los datos de rendimiento proceden del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/xdrafale/LogTriage-Qwen3-1.7B-TR-SOC-GGUF
- Proyecto principal (Rust Mini-SOC CLI y panel web): https://github.com/dRafaleD/logtriage-ai
- Scripts de entrenamiento y evaluacion: https://github.com/dRafaleD/logtriage-qwen3-tr-soc
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B

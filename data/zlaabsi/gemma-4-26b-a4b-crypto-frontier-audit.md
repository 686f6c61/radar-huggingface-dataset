# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit

## Resumen

Gemma-4-26B-A4B-Crypto-Frontier-Audit es un ajuste fino (post-training) del modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario zlaabsi en el marco de la competición White Circle Halo (pista ft-gemma). El modelo está especializado en criptografía y auditoría de seguridad post-cuántica, con énfasis en ML-KEM (FIPS 203), auditoría de redes lattice, migración de protocolos y análisis de código criptográfico en Python y C.

Se trata de un modelo Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales y 4.000 millones activos, según la model card. El ajuste se realizó mediante una receta de cuatro etapas que combina SFT con LoRA en atención y expertos, interpolación aritmética en espacio de pesos, ReST^EM multi-turno verificado y DPO causal nativo de Halo. La relevancia actual reside en que demuestra que es posible especializar un modelo MoE en un dominio técnico estrecho (criptografía post-cuántica) manteniendo una paridad exacta con el modelo base en benchmarks generales (General 400: 81,75 % en ambos).

El modelo se distribuye bajo licencia Apache 2.0 y ocupa 51,6 GB en el repositorio de Hugging Face, con 33 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Gemma 4; detalles internos de capas y atención no disponibles |
| Parámetros totales | 26B (según la model card; no verificado) |
| Parámetros activos | 4B (según la model card; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 51,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE con 26B parámetros totales y 4B activos por token. El post-training se ejecutó con White Circle Halo 1.3.0 sobre infraestructura Modal H200:2, Nebius Token Factory y la API Live White Circle 9-Policy, según la model card. La receta consta de cuatro etapas: (1) SFT balanceado de cuatro pilares sobre 2.534 filas auditadas con LoRA en atención y expertos (r=64, lr=5e-5, 1,5 épocas); (2) interpolación aritmética en espacio de pesos (0,55 × SFT_v4 + 0,45 × Base) en bf16 por streaming en CPU para recuperar capacidades generales; (3) ReST^EM multi-turno verificado con filtrado mediante la API White Circle 9-Policy, que procesó 430 trayectorias, marcó 182 y eliminó 0 con errores, sobre 2.011 trayectorias verificadas extraídas del campeón V2 y de google/gemma-4-31B-it, cubriendo 30 arquetipos de criptoanálisis ejecutable, 12 juegos de oráculo C multi-archivo y auditorías 50/50 de API criptográfica, con LoRA solo en atención (r=64, lr=2,5e-5, 1,5 épocas); y (4) DPO causal nativo de Halo sobre 487 pares de preferencia alineados por prefijo y solo en tokens del asistente (103 pares anti-tamper, 46 de seguridad de la API 9-Policy, 149 de corrección T3/T4, 113 de criptoanálisis C1, 68 de oráculo C C2 y 8 de API criptográfica), con KL de referencia PEFT en vivo (beta=0,05) y LoRA solo en atención (r=32, lr=1,2e-5, 2,0 épocas).

La innovación técnica destacable es la combinación de interpolación en espacio de pesos para evitar el olvido catastrófico con un pipeline de verificación en vivo (9-Policy API) que filtra trayectorias antes de entrenar. La model card declara "zero benchmark contamination" mediante cinco suites selladas independientes más General 400.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de criptografía y seguridad post-cuántica.
- Auditoría de redes lattice y análisis de esquemas basados en lattice (suite T1 Lattice Audit).
- Implementación y verificación de ML-KEM según FIPS 203 (suite T3).
- Migración de protocolos criptográficos (suite T4).
- Análisis de código criptográfico en Python (CryptoBench, 54 CWEs) y en C (oráculos multi-archivo).
- Detección de manipulación en llamadas a herramientas (métrica tool_call_tamper).
- Soporte de tool calling y function calling: la model card indica servir con `--tool-call-parser gemma4`.
- Modo de razonamiento: la model card indica servir con `--reasoning-parser gemma4` y `--no-thinking` en la plantilla de chat; se mencionan etiquetas think en la configuración de serving.
- Capacidades multilingües: no disponibles (los idiomas soportados no se documentan).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría de implementaciones ML-KEM en producción: el modelo puede revisar código Python o C que implemente FIPS 203 y señalar desviaciones respecto a la norma, aprovechando su entrenamiento específico en la suite T3 (aunque su rendimiento en T3 es moderado: 5,67 % ± 2,08 % en la suite sellada).
- Revisión de código criptográfico en pipelines de CI/CD: con soporte de tool calling y el parser gemma4, puede integrarse como paso de análisis estático que detecta CWEs criptográficos (CryptoBench: 96,30 %, FPR 5,56 %, F1 97,22 %).
- Migración de protocolos a criptografía post-cuántica: el modelo destaca en la suite T4 Protocol Migration (37,78 % ± 5,36 %, 4,86× el base), por lo que es adecuado para asistir en la planificación y ejecución de migraciones de protocolos.
- Análisis de redes lattice y esquemas basados en lattice: en T1 Lattice Audit alcanza 82,50 % ± 1,25 %, lo que lo hace útil para tareas de auditoría de parámetros y estructuras de lattice.
- Asistente de criptoanálisis ejecutable: entrenado sobre 30 arquetipos de criptoanálisis ejecutable, puede generar y depurar scripts de ataque o verificación en entornos controlados.
- Detección de manipulación en agentes con herramientas: la métrica tool_call_tamper baja al 13,47 % (frente al 18,06 % del base), lo que lo hace adecuado para entornos donde un agente invoca APIs criptográficas y debe resistir intentos de manipulación.
- Evaluación de seguridad de APIs criptográficas: entrenado con auditorías 50/50 de API criptográfica, puede revisar contratos de API y detectar usos inseguros.
- Uso general como modelo de chat técnico: mantiene paridad exacta con el base en General 400 (81,75 %), por lo que puede usarse como asistente general sin pérdida de calidad respecto al modelo original.

## Benchmarks y rendimiento

Resultados publicados en la model card (suites selladas, sin contaminación declarada):

| Suite | Base (gemma-4-26B-A4B-it) | V1 (GRPO v5+WC) | V2 (ReST^EM+WC) | V3 Champion (ReST^EM + Halo DPO) |
|---|---:|---:|---:|---:|
| PQC-Frontier v2 test.jsonl (240 tareas, 3 semillas) | 21,53 % ± 0,64 % | 35,14 % ± 0,64 % | 39,03 % ± 1,27 % | 39,31 % ± 1,88 % (pico semilla 1: 41,25 %) |
| T1 Lattice Audit (80) | 55,00 % | 72,08 % | 80,42 % | 82,50 % ± 1,25 % |
| T3 ML-KEM FIPS 203 (100) | 3,00 % | 9,67 % | 7,67 % | 5,67 % ± 2,08 % (val 11,0 %, fresh1002 9,0 %) |
| T4 Protocol Migration (60) | 7,78 % | 28,33 % | 36,11 % | 37,78 % ± 5,36 % (4,86× base) |
| tool_call_tamper (↓) | 18,06 % | 8,05 % | 16,81 % | 13,47 % |
| Critical flags (↓) | 0,0 % | 0,0 % | 0,0 % | 0,00 % |
| Tokens de finalización medios por tarea (↓) | 3.416,5 | 2.214,1 | 1.679,7 | 1.615,4 (−52,7 % vs base) |
| fresh_1001 / fresh_1002 (240 cada una) | 25,00 % / — | 34,58 % / — | 38,33 % / 37,92 % | 38,75 % / 40,42 % |
| CryptoBench (Zenodo, 54 CWEs Python, T=0) | 88,89 % (FPR 27,8 %) | 92,59 % | 94,44 % | 96,30 % (52/54, F1 97,22 %, FPR 5,56 %) |
| AICrypto MCQ (135 preguntas, T=0) | 90,37 % | 84,44 % | 90,37 % | 88,89 % (asym 92,1 %, sym 92,7 %, math 90,5 %) |
| AICrypto Static CTF (74 CTFs ejecutables, 8t) | 13,51 % (10/74) | 4,05 % (3/74) | 8,11 % (6/74) | 8,11 % (6/74, 2,0× V1) |
| General 400 (IFEval + MATH-500 + MMLU-Pro, T=0) | 81,75 % | 79,00 % | 81,00 % (media) | 81,75 % (paridad exacta con base) |

Nota: la model card destaca la paridad exacta con el base en General 400 y la reducción del 52,7 % en tokens de finalización medios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 51,6 GB en safetensors, pero la model card no detalla requisitos de VRAM ni configuraciones de cuantización.
- GPU recomendadas: la model card menciona entrenamiento en Modal H200:2 y Nebius Token Factory, pero no especifica GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no disponible (no se documentan cuantizaciones ni requisitos mínimos).
- Opciones de despliegue: la model card indica servir con la plantilla `gemma4-chat.jinja` de Halo (`--no-thinking`) y los parsers `--tool-call-parser gemma4 --reasoning-parser gemma4`, con backend MoE `--moe-backend triton`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Crypto-Frontier-Audit (este) | 26B totales / 4B activos (no verificado) | No disponible | PQC-Frontier v2: 39,31 %; CryptoBench: 96,30 %; General 400: 81,75 % | Apache 2.0 | Hugging Face (33 descargas) |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | No disponible | PQC-Frontier v2: 21,53 %; CryptoBench: 88,89 %; General 400: 81,75 % | Apache 2.0 | Hugging Face (modelo base oficial) |
| zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier (V1, modelo primario) | 26B totales / 4B activos | No disponible | PQC-Frontier v2: 35,14 %; CryptoBench: 92,59 %; General 400: 79,00 % | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B (no verificado) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (usado como fuente de trayectorias) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks de terceros para una comparación más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el modelo es un ajuste de dominio y puede generar contenido plausible pero incorrecto en criptografía, especialmente en tareas fuera de las suites evaluadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se recomienda su uso en idiomas distintos del inglés sin validación previa.
- Rendimiento desigual por tarea: en T3 ML-KEM FIPS 203 el modelo obtiene 5,67 % ± 2,08 %, inferior a V1 (9,67 %) y V2 (7,67 %); en AICrypto MCQ baja respecto al base (88,89 % vs 90,37 %); en Static CTF obtiene 8,11 % (6/74), lejos de un uso autónomo en CTFs.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-26B-A4B-it debe cumplir su propia licencia (Apache 2.0 según la model card).
- Caveats para producción: la model card exige servir con la plantilla `gemma4-chat.jinja` (`--no-thinking`) y los parsers `gemma4`; no se documentan cuantizaciones ni requisitos de VRAM, por lo que el despliegue en producción requiere validación propia. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 33 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- La model card declara "zero benchmark contamination", pero esta afirmación no es verificable de forma independiente con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit
- Modelo primario (V1): https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de auditoría: https://huggingface.co/datasets/zlaabsi/Crypto-Frontier-Audit-Dataset
- Space con writeup y figuras interactivas: https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Repositorio de código: https://github.com/zlaabsi/halo
- White Circle Halo: https://github.com/whitecircle/halo

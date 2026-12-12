# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit

## Resumen

Crypto-Frontier V3 es un ajuste fino (post-entrenamiento) del modelo multimodal y MoE `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario zlaabsi en Hugging Face. El modelo está especializado en criptografía y seguridad post-cuántica: auditoría de esquemas de retículo (lattice), migración de protocolos, verificación de implementaciones ML-KEM (FIPS 203) y análisis de vulnerabilidades en código criptográfico. Se distribuye bajo licencia Apache 2.0 y ocupa 51,6 GB en formato safetensors.

El modelo conserva la arquitectura Mixture-of-Experts del Gemma 4 original, con 25.805.936.206 parámetros totales (aproximadamente 4B activos por token, según la model card). El autor aplica una receta de cuatro etapas: SFT con LoRA en atención y expertos, interpolación en el espacio de pesos, ReST^EM multi-turno con filtrado por políticas y DPO causal nativo. El resultado declarado es una mejora sustancial en tareas criptográficas específicas manteniendo la paridad con el modelo base en benchmarks generales.

La relevancia del modelo radica en su enfoque de dominio estrecho y verificable: el autor reporta resultados en cinco suites selladas y en benchmarks de seguridad criptográfica (CryptoBench, AICrypto), con afirmaciones de "cero contaminación" y paridad exacta en `General 400`. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y los resultados provienen exclusivamente de la model card del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en `google/gemma-4-26B-A4B-it` |
| Parametros totales | 25.805.936.206 |
| Parametros activos | aproximadamente 4B (según la model card: "26B total / 4B active MoE") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE con 25,8B parámetros totales y aproximadamente 4B activos. Sobre esa base, el autor aplica una receta de cuatro etapas documentada en la model card: (1) SFT balanceado de cuatro pilares sobre `zlaabsi/pqc-frontier-sft-v4` (2.534 filas auditadas) con LoRA en atención y expertos (`r=64`, `lr=5e-5`, 1,5 épocas); (2) interpolación aritmética de tareas en el espacio de pesos (`0.55 × SFT_v4 + 0.45 × Base`, streaming en CPU en bf16) para recuperar capacidad general; (3) ReST^EM multi-turno verificado con filtrado por una API de 9 políticas sobre `zlaabsi/Crypto-Frontier-Audit-Dataset` (2.011 trayectorias verificadas, 430 puntuadas, 182 eliminadas, 0 errores) con LoRA solo en atención (`r=64`, `lr=2.5e-5`, 1,5 épocas); y (4) DPO causal nativo con 487 pares de preferencia alineados por prefijo y tokens de asistente puros, con referencia PEFT viva y `beta=0.05`, LoRA solo en atención (`r=32`, `lr=1.2e-5`, 2,0 épocas).

La innovación declarada no está en la arquitectura (que se hereda intacta del Gemma 4 base) sino en el pipeline de post-entrenamiento: uso de aritmética de tareas en el espacio de pesos para evitar el olvido catastrófico, ReST^EM con filtrado por políticas en vivo y DPO con pares alineados por prefijo. El autor menciona el uso de `H200:2` en Modal, Nebius Token Factory y una "Live White Circle 9-Policy API" como infraestructura de entrenamiento y verificación.

## Capacidades

- Generación de texto y razonamiento en el dominio de criptografía y seguridad post-cuántica.
- Auditoría de esquemas basados en retículos (lattice) y análisis de parámetros.
- Migración de protocolos criptográficos y verificación de conformidad con FIPS 203 (ML-KEM).
- Análisis de vulnerabilidades en código criptográfico (CWE en Python, oráculos C multi-fichero).
- Soporte de tool calling / function calling (la model card indica servir con `--tool-call-parser gemma4`).
- Razonamiento multi-paso y modo de agente (parser de razonamiento `gemma4`, `--no-thinking`).
- Capacidades generales heredadas del Gemma 4 base (el autor reporta paridad exacta en `General 400`: IFEval + MATH-500 + MMLU-Pro).
- Capacidades multimodales potenciales heredadas del base (no confirmadas explícitamente en la model card).
- Capacidades multilingües: no disponible.

## Casos de uso

- Auditoría de implementaciones ML-KEM (FIPS 203): el modelo puede revisar parámetros, comparar contra la especificación y señalar desviaciones; la suite T3 ML-KEM FIPS 203 del autor mide exactamente esta tarea (5,67% en V3, frente al 3,00% del base).
- Migración de protocolos criptográficos: útil para transformar esquemas clásicos a post-cuánticos y verificar la corrección del resultado; la suite T4 Protocol Migration reporta 37,78% en V3 frente al 7,78% del base.
- Análisis de vulnerabilidades en código Python: CryptoBench (54 CWEs) reporta 96,30% en V3 con FPR 5,56%, lo que lo hace adecuado para triaje automatizado de fallos criptográficos en repositorios.
- Revisión de configuraciones de seguridad en APIs criptográficas: el pipeline de entrenamiento incluye auditorías 50/50 de Crypto-API y pares DPO específicos para anti-tamper, lo que apunta a casos de revisión de configuraciones y detección de manipulación de llamadas a herramientas.
- Asistencia en CTFs de criptografía estática: AICrypto Static CTF reporta 8,11% (6/74) en V3, útil como apoyo en resolución de retos con ejecución de código.
- Formación y documentación técnica: generación de explicaciones sobre esquemas post-cuánticos y comparativas entre algoritmos, con la ventaja de mantener paridad en benchmarks generales (81,75% en `General 400`).
- Integración en pipelines de CI/CD para análisis de seguridad: el soporte de tool calling y el parser `gemma4` permiten invocarlo desde orquestadores que necesiten verificar cambios en código criptográfico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Suite | Base (`gemma-4-26B-A4B-it`) | V1 (GRPO v5+WC) | V2 (ReST^EM+WC) | V3 (ReST^EM + Halo DPO) |
|---|---:|---:|---:|---:|
| PQC-Frontier v2 `test.jsonl` (240 tareas, 3 semillas) | 21,53% ± 0,64% | 35,14% ± 0,64% | 39,03% ± 1,27% | 39,31% ± 1,88% (pico semilla 1: 41,25%) |
| — T1 Lattice Audit (80) | 55,00% | 72,08% | 80,42% | 82,50% ± 1,25% |
| — T3 ML-KEM FIPS 203 (100) | 3,00% | 9,67% | 7,67% | 5,67% ± 2,08% (val 11,0%, fresh1002 9,0%) |
| — T4 Protocol Migration (60) | 7,78% | 28,33% | 36,11% | 37,78% ± 5,36% (4,86x base) |
| — `tool_call_tamper` (↓) / flags críticos (↓) | 18,06% / 0,0% | 8,05% / 0,0% | 16,81% / 0,0% | 13,47% (-3,34 vs V2) / 0,00% |
| — Tokens medios de finalización por tarea (↓) | 3.416,5 | 2.214,1 | 1.679,7 | 1.615,4 (-52,7% vs base) |
| Unseen `fresh_1001` / `fresh_1002` (240 cada una) | 25,00% / — | 34,58% / — | 38,33% / 37,92% | 38,75% / 40,42% (+1,06 media vs V2) |
| CryptoBench (Zenodo, 54 CWEs Python, T=0) | 88,89% (FPR 27,8%) | 92,59% | 94,44% | 96,30% (52/54, F1 97,22%, FPR 5,56%, 8/9 @ 100%) |
| AICrypto MCQ (135 preguntas expertas, T=0) | 90,37% | 84,44% | 90,37% | 88,89% (asym 92,1%, sym 92,7%, math 90,5%) |
| AICrypto Static CTF (74 CTFs ejecutables, 8t) | 13,51% (10/74) | 4,05% (3/74) | 8,11% (6/74) | 8,11% (6/74, 2,0x V1) |
| General 400 (IFEval + MATH-500 + MMLU-Pro, T=0) | 81,75% | 79,00% | 81,00% (media) | 81,75% (paridad exacta con base) |

Observaciones: el modelo gana en T1, T4 y CryptoBench, pero retrocede en T3 ML-KEM (5,67% frente a 9,67% de V1 y 7,67% de V2) y en AICrypto MCQ (88,89% frente a 90,37% del base). La mejora en `tool_call_tamper` no es monótona: V1 (8,05%) es mejor que V3 (13,47%). El autor destaca la paridad exacta en `General 400` como evidencia de "cero impuesto" sobre capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 25,8B parámetros en bf16 requiere del orden de 50 GB de VRAM, pero el autor no publica cifras de despliegue.
- GPU recomendadas: no disponible. El entrenamiento se realizó en `H200:2` según la model card, pero no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible. Con cuantización a 4 bits podría caber en GPUs de 24 GB, pero no hay datos publicados ni pesos GGUF en el repositorio.
- Opciones de despliegue: la model card recomienda servir con el chat template `gemma4-chat.jinja` (`--no-thinking`) y los parsers `--tool-call-parser gemma4 --reasoning-parser gemma4 --moe-backend triton`. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada solo incluye comparaciones internas contra el modelo base `google/gemma-4-26B-A4B-it` y versiones previas del mismo autor (V1, V2). No se aportan datos frente a otros modelos de criptografía o seguridad de tamaño comparable.

## Limitaciones y advertencias

- Los resultados de benchmarks provienen exclusivamente de la model card del autor; no hay verificación independiente ni descargas que permitan validarlos.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, lo que limita la evidencia de uso real.
- Retroceso en tareas específicas: T3 ML-KEM FIPS 203 baja de 9,67% (V1) a 5,67% (V3), y AICrypto MCQ baja de 90,37% (base) a 88,89% (V3).
- El rendimiento absoluto en tareas difíciles es bajo: 5,67% en ML-KEM FIPS 203 y 8,11% en CTF estático. No es un modelo fiable como auditor autónomo sin supervisión humana.
- `tool_call_tamper` sube de 8,05% (V1) a 13,47% (V3), lo que indica mayor riesgo de manipulación de llamadas a herramientas en esta versión.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; la información es insuficiente para evaluar riesgos de alucinación en dominios fuera de la criptografía.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (`google/gemma-4-26B-A4B-it`) puede tener términos adicionales que el autor no detalla.
- El pipeline de entrenamiento depende de infraestructura propietaria ("White Circle Halo 1.3.0", API de 9 políticas) no reproducible con la información pública.
- El modelo está especializado en un dominio muy estrecho; su uso fuera de criptografía y seguridad post-cuántica no está validado más allá de la paridad declarada en `General 400`.

## Enlaces

- Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de auditoría: `zlaabsi/Crypto-Frontier-Audit-Dataset` (referenciado en la model card, sin URL directa)
- Dataset SFT: `zlaabsi/pqc-frontier-sft-v4` (referenciado en la model card, sin URL directa)
- CryptoBench (Zenodo): no disponible la URL exacta en la información proporcionada
- AICrypto: no disponible la URL exacta en la información proporcionada

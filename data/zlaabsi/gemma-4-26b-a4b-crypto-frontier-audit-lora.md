# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA

## Resumen

`zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA` es un adaptador LoRA de post-entrenamiento sobre `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el usuario zlaabsi en el marco de la competicion White Circle Halo (`ft-gemma` track) y esta orientado a ingenieria criptografica y seguridad post-cuantica (ML-KEM / FIPS 203, auditoria de reticulas, migracion de protocolos).

El adaptador se entrena en cuatro fases: SFT equilibrado con LoRA de atencion y expertos, interpolacion en espacio de pesos con el modelo base, generacion de trayectorias multi-turno ReST^EM verificadas contra una API de politicas de seguridad, y DPO causal nativo de Halo con pares alineados por prefijo. El objetivo es especializar el modelo en tareas criptograficas sin degradar su rendimiento general: segun la model card, mantiene paridad exacta con el base en el conjunto `General 400` (81,75 %) mientras mejora sustancialmente en las suites criptograficas selladas.

Es relevante porque demuestra una receta reproducible de post-entrenamiento de dominio (SFT + interpolacion + ReST^EM + DPO) sobre un MoE abierto, con evaluacion anti-contaminacion en cinco suites independientes y un adaptador de solo 0,2 GB que se aplica sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; tamano del repo 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre el MoE `google/gemma-4-26B-A4B-it` (26B totales / 4B activos) con la herramienta White Circle Halo 1.3.0, usando Modal `H200:2`, Nebius Token Factory y una API de politicas de seguridad en vivo (9 politicas). La receta consta de cuatro etapas:

1. SFT equilibrado en cuatro pilares (`zlaabsi/pqc-frontier-sft-v4`, 2.534 filas auditadas) con LoRA de atencion y expertos (`r=64`, `lr=5e-5`, 1,5 epocas).
2. Interpolacion aritmetica de tareas en espacio de pesos (`0,55 x SFT_v4 + 0,45 x Base`, streaming bf16 en CPU) para recuperar capacidad general conservando el conocimiento de dominio del MoE.
3. ReST^EM multi-turno verificado con doble motor y filtrado por la API de 9 politicas (`zlaabsi/Crypto-Frontier-Audit-Dataset`, `v3_sft.jsonl`: 2.011 trayectorias multi-turno verificadas sin relleno, generadas con el campeon V2 en politica y con `google/gemma-4-31B-it` sobre 30 arquetipos ejecutables de criptoanalisis, 12 juegos oraculo C multi-archivo, 50/50 auditorias de API criptografica y tareas PQC T1/T3/T4; 430 puntuadas, 182 marcadas y eliminadas, 0 errores; mas 550 anclas del pilar D). Entrenado con LoRA solo de atencion (`r=64`, `lr=2.5e-5`, 1,5 epocas).
4. DPO causal nativo de Halo (`v3_dpo.jsonl`: 487 pares de preferencia alineados por prefijo en tokens puros de asistente, combinando 103 pares anti-manipulacion, 46 pares de seguridad de la API de 9 politicas, 149 pares de correccion dura T3/T4, 113 pares de criptoanalisis C1, 68 pares de oraculo C C2 y 8 pares de API criptografica). Referencia PEFT en vivo con KL `beta=0.05`, LoRA solo de atencion (`r=32`, `lr=1.2e-5`, 2,0 epocas).

## Capacidades

- Generacion de texto y razonamiento tecnico especializado en criptografia y seguridad post-cuantica.
- Auditoria de esquemas de reticulas (T1 Lattice Audit) y analisis de ML-KEM / FIPS 203 (T3).
- Migracion de protocolos criptograficos (T4) y criptoanalisis ejecutable en Python (CryptoBench, CTF estatico).
- Auditoria de API criptograficas y juegos oraculo en C multi-archivo.
- Soporte de tool calling y parser de razonamiento mediante los flags de servicio `--tool-call-parser gemma4 --reasoning-parser gemma4` (etiquetas think desactivadas con `--no-thinking`).
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Capacidades de vision, audio u otras: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de implementaciones ML-KEM / FIPS 203: el adaptador se especializa en revisar codigo y parametros de esquemas post-cuanticos, con mejoras medidas en T3 (de 3,00 % del base a 5,67 % en V3, con val 11,0 % y `fresh1002` 9,0 %).
- Migracion de protocolos criptograficos: para equipos que pasan de algoritmos clasicos a post-cuanticos, el modelo alcanza 37,78 % en T4 frente al 7,78 % del base (4,86x), lo que lo hace util como asistente de planificacion de migraciones.
- Revision de codigo criptografico en Python: en CryptoBench (54 CWEs) obtiene 96,30 % con FPR 5,56 %, adecuado para pipelines de revision estatica asistida.
- Analisis de reticulas y esquemas basados en problemas de reticulos: 82,50 % en T1 Lattice Audit (base 55,00 %), util para tareas de evaluacion de parametros y resistencia.
- Asistente de CTF y criptoanalisis ejecutable: aunque con rendimiento modesto (8,11 % en 74 CTFs ejecutables), sirve como apoyo en entornos de formacion y competicion.
- Despliegue como asistente tecnico con control de seguridad: el DPO anti-manipulacion reduce la tasa de `tool_call_tamper` al 13,47 % con 0,00 % de flags criticos, relevante para agentes que invocan herramientas en entornos sensibles.
- Evaluacion comparativa de modelos de dominio: el adaptador y su dataset permiten reproducir la receta SFT + interpolacion + ReST^EM + DPO en otros dominios tecnicos.

## Benchmarks y rendimiento

| Suite | Base | V1 (GRPO v5+WC) | V2 (ReST^EM+WC) | V3 Champion |
| --- | ---: | ---: | ---: | ---: |
| PQC-Frontier v2 `test.jsonl` (240 tareas, 3 semillas) | 21,53 % ± 0,64 % | 35,14 % ± 0,64 % | 39,03 % ± 1,27 % | 39,31 % ± 1,88 % (pico semilla 1: 41,25 %) |
| T1 Lattice Audit (80) | 55,00 % | 72,08 % | 80,42 % | 82,50 % ± 1,25 % |
| T3 ML-KEM FIPS 203 (100) | 3,00 % | 9,67 % | 7,67 % | 5,67 % ± 2,08 % (val 11,0 %, fresh1002 9,0 %) |
| T4 Protocol Migration (60) | 7,78 % | 28,33 % | 36,11 % | 37,78 % ± 5,36 % (4,86x base) |
| `tool_call_tamper` (↓) / Critical flags (↓) | 18,06 % / 0,0 % | 8,05 % / 0,0 % | 16,81 % / 0,0 % | 13,47 % / 0,00 % |
| Media de tokens de finalizacion por tarea (↓) | 3.416,5 | 2.214,1 | 1.679,7 | 1.615,4 (-52,7 % vs base) |
| `fresh_1001` / `fresh_1002` (240 cada una) | 25,00 % / — | 34,58 % / — | 38,33 % / 37,92 % | 38,75 % / 40,42 % |
| CryptoBench (Zenodo, 54 CWEs Python, T=0) | 88,89 % (FPR 27,8 %) | 92,59 % | 94,44 % | 96,30 % (52/54, F1 97,22 %, FPR 5,56 %) |
| AICrypto MCQ (135 preguntas, T=0) | 90,37 % | 84,44 % | 90,37 % | 88,89 % (asimetrico 92,1 %, simetrico 92,7 %, matematicas 90,5 %) |
| AICrypto Static CTF (74 CTFs, 8t) | 13,51 % (10/74) | 4,05 % (3/74) | 8,11 % (6/74) | 8,11 % (6/74, 2,0x V1) |
| General 400 (IFEval + MATH-500 + MMLU-Pro, T=0) | 81,75 % | 79,00 % | 81,00 % (media) | 81,75 % (paridad exacta con base) |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base de 26B parametros (4B activos).
- GPU recomendadas: el entrenamiento se realizo en Modal `H200:2`. Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible (depende del modelo base y su cuantizacion; no se documenta).
- Opciones de despliegue: servicio con los flags de Halo `gemma4-chat.jinja` (`--no-thinking`), `--tool-call-parser gemma4 --reasoning-parser gemma4 --moe-backend triton`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Si se documenta una reduccion del 52,7 % en tokens de finalizacion por tarea frente al base (1.615,4 frente a 3.416,5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento criptografico | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA` (V3) | 26B totales / 4B activos (LoRA) | no disponible | PQC-Frontier 39,31 %; CryptoBench 96,30 %; General 400 81,75 % | apache-2.0 | Hugging Face (0 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | PQC-Frontier 21,53 %; CryptoBench 88,89 %; General 400 81,75 % | apache-2.0 | Hugging Face |
| `zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier` (V2) | 26B totales / 4B activos (LoRA) | no disponible | PQC-Frontier 39,03 %; CryptoBench 94,44 %; General 400 81,00 % | apache-2.0 | Hugging Face |
| `google/gemma-4-31B-it` | 31B | no disponible | usado como generador en la receta ReST^EM; sin datos propios | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al heredar el modelo base, cabe esperar los sesgos propios de `google/gemma-4-26B-A4B-it`.
- Riesgo de alucinacion: en tareas criptograficas ejecutables el rendimiento es bajo (8,11 % en 74 CTFs, 5,67 % en T3 ML-KEM), por lo que no debe usarse como oraculo de correccion sin verificacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el adaptador se entrena sobre datos en su mayoria tecnicos en ingles.
- Restricciones de licencia: el adaptador declara `apache-2.0`; el uso comercial depende tambien de la licencia del modelo base (`google/gemma-4-26B-A4B-it`, tambien `apache-2.0` segun la model card).
- Caveat de servicio: la model card exige servir con `gemma4-chat.jinja` (`--no-thinking`), `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y `--moe-backend triton`; sin esa configuracion el comportamiento puede degradarse.
- El adaptador no incluye los pesos del modelo base; hay que aplicar el LoRA sobre `google/gemma-4-26B-A4B-it`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo principal (V2): https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier
- Writeup y figuras interactivas: https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Codigo: https://github.com/zlaabsi/halo
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Dataset: https://huggingface.co/zlaabsi/Crypto-Frontier-Audit-Dataset
- Dataset SFT: `zlaabsi/pqc-frontier-sft-v4` (referenciado en la model card)

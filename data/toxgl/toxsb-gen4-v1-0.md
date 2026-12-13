# ToxGl/ToxSB-Gen4-v1.0

## Resumen

ToxSB Gen4-v1.0 es un modelo multimodal de código y agentes de repositorio (SWE) publicado por el desarrollador independiente ToxGl bajo licencia Apache 2.0. Se construye de forma modular sobre el tronco congelado de Qwen/Qwen3.5-4B, al que se le añaden módulos especializados por dominio (C de sistemas, backend y SQL, frontend y visión UI, y agentes de repositorio). El resultado es un modelo de 9.082.400.576 parámetros totales con arquitectura MoE y entre 5.300 y 6.500 millones de parámetros activos, lo que permite una inferencia más ligera que su recuento total sugiere.

El modelo resuelve el problema de especializar un LLM en tareas de ingeniería de software sin sacrificar las capacidades originales del tronco: el autor afirma que los tensores del tronco y de la generación anterior se preservan bit a bit (SHA-256), con un 0 % de olvido catastrófico. Su propuesta diferencial es un pipeline de cuantización nativa por VRAM (`--quant auto`) que ajusta el nivel de precisión según la GPU disponible, desde INT4 en 6 GB hasta BF16 en 24 GB o más.

Es relevante ahora porque combina tres tendencias: modelos MoE de tamaño medio, especialización modular por dominios y despliegue local con cuantización automática. Su pipeline declarado es image-text-to-text (visión y texto), con soporte para inglés y ruso, y está pensado para integrarse en arneses de agentes compatibles con la API de OpenAI (Hermes, OpenCode, Cline, Roo Code, Continue, Aider).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE modular (tronco Qwen3.5-4B congelado + módulos por dominio) |
| Parametros totales | 9.082.400.576 |
| Parametros activos | ~5.300–6.500 millones (MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas a 4K y 10K tokens) |
| Tipos de cuantizacion | bf16, int8 (W8A16), int4_mixed (tronco INT8 + routed INT4 g64), int4_g32, int4 (g64), nf4 (GPUs legacy sm < 8.0) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida: un tronco transformer congelado procedente de Qwen/Qwen3.5-4B (con componentes de texto y visión) al que se le superponen módulos especializados por dominio, organizados en cuatro generaciones secuenciales. La model card indica que se preservan 426/426 tensores de texto, 297/297 de visión y 1.251/1.251 tensores de generaciones previas con hash SHA-256 idéntico, lo que respalda la afirmación de "cero olvido". La etiqueta `moe` y el recuento de parámetros activos (~5.3–6.5B sobre 9.08B totales) confirman un diseño de mezcla de expertos.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Sí se menciona un pipeline de evaluación en BF16 puro con decodificación greedy (`temp=0.0`, `enable_thinking=True`) y presupuestos de tokens fijos, lo que sugiere soporte de modo de razonamiento (etiquetas think). La innovación técnica más destacada es la cuantización nativa automática por VRAM con kernels Triton (W8A16 INT8, CUDA-Graph safe) y sin compilación C++ en GPUs NVIDIA sm >= 8.0.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable.
- Generación de código en C (ISO C17/C23), Python, TypeScript/Node y SQL/SQLite.
- Desarrollo frontend: HTML, CSS, Tailwind y React TSX.
- Visión multimodal: conversión de capturas de pantalla a interfaces de usuario (Screenshot-to-UI) y VQA general.
- Agentes multi-turno para reparación de repositorios (SWE) y operación de CLI.
- Soporte de tool calling / function calling a través de servidor compatible con la API de OpenAI.
- Integración con arneses de agentes: Hermes, OpenCode, Cline, Roo Code, Continue y Aider.
- Capacidades multilingües limitadas a inglés y ruso.
- Auditoría de accesibilidad WCAG y control de calidad frontend (Anti-Slop).

## Casos de uso

- Reparación automática de repositorios: el modelo puede encadenar hasta 10 turnos de razonamiento sobre un repositorio (Django, SymPy) para localizar y corregir fallos, con un 29,2 % de éxito en SWE-Verified-Real-48, el doble que su tronco base.
- Generación de código C de sistemas: adecuado para entornos que requieren C17/C23 estricto, con un 64,0 % en McEval-C y un 37,5 % en xCodeEval-C, superando al Qwen3.5-9B denso en pruebas algorítmicas.
- Maquetación frontend desde diseño: convierte capturas de pantalla en componentes React TSX y Tailwind con un 95,8 % de acierto en Screenshot-to-UI, útil para prototipado rápido de interfaces.
- Auditoría de accesibilidad web: integrado en pipelines de CI/CD con Playwright para detectar violaciones WCAG (51,0 % en la prueba de auditoría DOM) antes del despliegue.
- Asistente de backend y SQL: generación de funciones Python y TypeScript, además de consultas SQLite, con un 86,6 % en HumanEval+ y un 83,6 % en MultiPL-E TS.
- Agente de línea de comandos: operación autónoma de tareas CLI en Python, TypeScript y C dentro de flujos multi-turno (54,2 % en RepoCLI-48).
- Despliegue local en estaciones de trabajo: gracias a la cuantización automática por VRAM, puede ejecutarse en GPUs de consumo desde 6 GB (INT4, ~86–98 tok/s) hasta 24 GB o más en BF16 sin pérdida.

## Benchmarks y rendimiento

Resultados declarados por el autor en BF16 puro, decodificación greedy y presupuestos de tokens idénticos, comparando con el tronco congelado Qwen3.5-4B y el denso Qwen3.5-9B:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B (BF16) | ToxSB Gen4 v1.0 |
|---|---:|---:|---:|
| SWE-Verified-Real-48 (10 turnos) | 5/48 (10,4 %) | 10/48 (20,8 %) | 14/48 (29,2 %) |
| RepoCLI-48 (10 turnos) | 25/48 (52,1 %) | 29/48 (60,4 %) | 26/48 (54,2 %) |
| Screenshot-to-UI (24) | 14/24 (58,3 %) | 7/24 (29,2 %) | 23/24 (95,8 %) |
| Frontend Anti-Slop (Playwright) | 51,0 % | 37,5 % | 62,5 % |
| WCAG Accessibility (Playwright) | 36,5 % | 36,5 % | 51,0 % |
| General Vision 40 (VQA) | 40/40 (100 %) | 40/40 (100 %) | 40/40 (100 %) |
| McEval-C (50, ISO C17) | 22/50 (44,0 %) | 31/50 (62,0 %) | 32/50 (64,0 %) |
| xCodeEval-C (120) | 35/120 (29,2 %) | 12/120 (10,0 %) | 45/120 (37,5 %) |
| HumanEval+ (164) | 136/164 (82,9 %) | 144/164 (87,8 %) | 142/164 (86,6 %) |
| MultiPL-E TS (159) | 130/159 (81,8 %) | 142/159 (89,3 %) | 133/159 (83,6 %) |
| BigCodeBench-Hard (148) | 25/148 (16,9 %) | 35/148 (23,6 %) | 32/148 (21,6 %) |

Rendimiento medido en RTX 3080 10 GB (Windows nativo, HTTP SSE): 97,8 tok/s en general con INT4, 86,5 tok/s a 4K de contexto y 78,2 tok/s a 10K. Con int4_mixed se miden 70,3–75,2 tok/s, un 25 % más rápido que Qwen3.5-9B Q4_K_M a 4K de contexto.

## Requisitos de hardware

- 6 GB de VRAM: cuantización INT4 (INT4 g64 + INT8 lm_head), huella de ~6,1 GB en pesos y ~6,27 GB en reposo; 86,5–97,8 tok/s.
- 8 GB de VRAM: int4_g32, ~6,6 GB de pesos; ~80–90 tok/s.
- 10–12 GB de VRAM: int4_mixed (tronco INT8 + routed INT4 g64), 7,32 GB de pesos y 7,61 GB en reposo (8,92 GB de pico con escritorio Windows a 16K de contexto); 70,3–75,2 tok/s.
- 16 GB de VRAM: int8 nativo (W8A16 INT8 + lm_head y visión en BF16), ~10,4 GB; ~55–75 tok/s.
- 24 GB o más: BF16 puro sin pérdida, ~18,2 GB de pesos y ~18,5 GB en reposo; throughput nativo con CUDA-Graph.
- GPUs legacy (sm < 8.0, RTX 20xx): instalar `toxsb[legacy-gpu]` para habilitar nf4 (~6,6 GB).
- Despliegue: servidor compatible con la API de OpenAI mediante `toxsb serve gen4`; también soporta transformers con `custom_code`. AMD ROCm y Apple Silicon MPS están marcados como experimentales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-Verified-Real-48 | HumanEval+ | Licencia |
|---|---|---:|---:|---:|---|
| ToxSB Gen4 v1.0 | 9,08B totales / ~5,3–6,5B activos | no disponible | 29,2 % | 86,6 % | Apache 2.0 |
| Qwen3.5-9B (denso) | 9B | no disponible | 20,8 % | 87,8 % | no disponible |
| Qwen3.5-4B (tronco base) | 4B | no disponible | 10,4 % | 82,9 % | no disponible |

Frente al denso Qwen3.5-9B, ToxSB Gen4 gana en tareas de agente de repositorio (1,4×), visión UI (95,8 % frente a 29,2 %), C algorítmico (37,5 % frente a 10,0 %) y auditoría frontend, pero pierde en RepoCLI-48, HumanEval+, MultiPL-E TS y BigCodeBench-Hard. Frente a su tronco de 4B, mejora en prácticamente todas las pruebas salvo en HumanEval+ (86,6 % frente a 82,9 %, donde el tronco queda ligeramente por debajo) y en RepoCLI-48, donde el tronco base obtiene 52,1 % frente a 54,2 % del Gen4.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-4B, puede heredar sesgos del corpus original.
- Riesgo de alucinación: no cuantificado por el autor; los benchmarks de agente muestran tasas de éxito del 29,2 % en SWE, lo que implica que la mayoría de las tareas multi-turno fallan.
- Idiomas limitados a inglés y ruso; no hay soporte declarado de castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones derivadas del modelo base Qwen3.5-4B.
- El rendimiento declarado procede de pruebas del propio autor con arneses propios; no hay replicación independiente publicada.
- AMD ROCm y Apple Silicon MPS están marcados como experimentales, sin verificación física.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- La longitud de contexto no está especificada; las pruebas llegan a 10K tokens, pero no se confirma el máximo soportado.
- El pipeline requiere la librería `toxsb` y el motor propio; la integración con transformers exige `custom_code`.

## Enlaces

- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen4-v1.0
- Familia de modelos: https://huggingface.co/ToxGl
- Repositorio GitHub (motor, benchmarks y scripts de verificación): https://github.com/GL1NoMe5/toxsb
- Logs de benchmarks: https://github.com/GL1NoMe5/toxsb/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

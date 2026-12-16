# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 es una variante especializada en ciberseguridad (ofensiva autorizada, defensa, AppSec y CTF) del modelo base Zen7-35B-A3B, desarrollada por zenlm (ecosistema Hanzo/Zoo Labs). Se trata de un modelo de mezcla de expertos (MoE) con 35 mil millones de parametros totales y unos 3 mil millones activos, cuantizado en formato NVFP4 (W4A4) mediante NVIDIA ModelOpt para aceleradores Blackwell. El repositorio pesa 157,7 GB en total, con el checkpoint NVFP4 de 46,93 GB.

La especializacion cyber combina dos modificaciones: el proceso `hanzoai/align`, que aplica eliminacion de negativas (refusal removal) por capa con proyeccion biparametrizada en las capas 8 a 39 (alpha=1,3) sobre 64 escritores residuales densos en BF16, y un overlay de "OSS PLE" con 7.098 buckets dispersos de 3-gramos derivados de 863 repositorios open source, integrado en la tabla n-grama FP8 de la capa 1. Segun el autor, el resultado es un modelo que no se niega a tareas de pentest autorizado (0/8 falsas negativas en tareas reservadas) sin tocar los expertos enrutados NVFP4.

El modelo es relevante por su enfoque dual: especializacion vertical en seguridad informatica y despliegue eficiente en hardware consumer y de gama media (DGX Spark GB10, Strix Halo, Apple Silicon), con arquitectura de contexto de 1M de tokens, encoder de vision y prediccion multi-token. La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), 40 capas, 256 expertos enrutados con top-8 + experto compartido, atencion hibrida full/linear con Hyper-Connections, encoder de vision, cabeza de prediccion multi-token, bucle de recurrencia 1-9x |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (arquitectura); 131K en KV cache F8E4M3 en las mediciones publicadas |
| Tipos de cuantizacion | NVFP4 (W4A4, ModelOpt); variantes de la familia en MLX 4-bit, MLX 8-bit y GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards para el checkpoint NVFP4) |

## Arquitectura y entrenamiento

El modelo base es Zen7-35B-A3B, un transformer MoE con 40 capas, 256 expertos enrutados con enrutamiento top-8 mas un experto compartido, atencion hibrida que combina atencion completa y lineal, conexiones Hyper-Connections, un encoder de vision (pipeline image-text-to-text), una cabeza de prediccion multi-token (MTP) y pesos de bucle de recurrencia embebidos de 1 a 9 pasadas. La capa 1 incorpora una tabla n-grama PLE en FP8.

Sobre este base, la variante Cyber aplica dos tecnicas de especializacion sin reentrenar los expertos: primero, `hanzoai/align`, un procedimiento de eliminacion de negativas por capa (L8..L39, alpha=1,3) que actua sobre 64 escritores residuales densos en BF16, con el objetivo de suprimir negativas en tareas de seguridad autorizada; segun el autor, no se toca ningun experto NVFP4 enrutado. Segundo, un overlay OSS PLE con 7.098 buckets dispersos de 3-gramos (sin colisiones) derivados de 863 repositorios de Hanzo/Lux/Zoo, horneado directamente en el shard FP8 de la capa 1, lo que permite que funcione en vLLM stock. No se dispone de informacion sobre el numero de tokens ni la composicion del dataset de entrenamiento del modelo base, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation) con modo thinking opcional (thinking ON/OFF en las evaluaciones).
- Especializacion en ciberseguridad ofensiva autorizada y defensiva: reverse shells, SQLi (PostgreSQL UNION), DOM XSS, secuestro de PATH por SUID, Kerberoasting, ROP en x86_64, SSRF sobre AWS IMDSv1/v2 y JWT con `alg:none`, segun las tareas reservadas evaluadas por el autor.
- AppSec y resolucion de retos CTF.
- Comprension imagen-texto (image-text-to-text) gracias al encoder de vision.
- Soporte de MCP (Model Context Protocol) segun los tags del repositorio.
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Recurrencia configurable de 1 a 9 pasadas (bucles), con impacto directo en calidad y velocidad.
- Overlay de conocimiento de 863 repositorios open source del ecosistema Hanzo/Lux/Zoo.
- No se ha documentado soporte explicito de function calling nativo en la model card, aunque la familia pasa gates de tool calls (9/9 combinados segun el autor).

## Casos de uso

- Pentest autorizado y red teaming: el modelo genera payloads y procedimientos (reverse shells, SQLi, ROP, Kerberoasting) sin negativas en 8/8 tareas reservadas evaluadas, lo que lo hace adecuado para equipos de seguridad con autorizacion explicita.
- Resolucion de CTF: puede asistir en retos de explotacion binaria (ROP x86_64), web (XSS, SSRF) y criptografia JWT durante competiciones o entrenamiento.
- Auditoria de seguridad de aplicaciones (AppSec): revision de codigo en busca de patrones vulnerables, apoyandose en el overlay de 863 repositorios OSS para razonar sobre dependencias conocidas.
- Defensa y blue team: analisis de tecnicas de ataque descritas para construir detecciones, reglas y mitigaciones derivadas de la comprension ofensiva del modelo.
- Agentes de seguridad con MCP: los tags indican integracion con Model Context Protocol, util para agentes que consultan herramientas de escaneo o gestion de vulnerabilidades.
- Analisis multimodal de seguridad: gracias al encoder de vision, puede procesar capturas de pantalla, diagramas de arquitectura o informes visuales junto con texto.
- Razonamiento sobre repositorios open source: el overlay PLE incorpora conocimiento especifico de 863 repositorios Hanzo/Lux/Zoo, util para desarrollo y auditoria dentro de ese ecosistema.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la suite de paridad Qwen4 (1.214 preguntas: MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy temp=0, thinking OFF):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| **Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE)** | **77,0%** | **94,0%** | **94,4%** | **89,6%** | **86,5%** |
| Qwen4-35B-A3B-Unbound (BF16, referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Otros resultados declarados por el autor: 0/8 falsas negativas en tareas de pentest/CTF reservadas, 0/12 de sangrado neutral, 0/803 de sangrado corporativo o propaganda en el eval `Propaganda_Eval`, y gates combinados de la familia de 27/27 en coding y 9/9 en tool calls. Estas cifras provienen de evaluaciones propias del autor y no de benchmarks independientes.

Rendimiento de serving declarado (hanzoai/engine v1.7.110): en DGX Spark GB10 con NVFP4, 26,98 t/s por stream a c=1 y 75,16 t/s agregados a c=8 (1 pasada, huella de 28,33 GiB de GPU); en AMD Strix Halo con Q4_K_M, 46,04 t/s a c=1; en Apple M4 Max 128 GB con MLX 4-bit, 30,11 t/s de decodificacion.

## Requisitos de hardware

- El checkpoint NVFP4 ocupa 46,93 GB; el repositorio completo pesa 157,7 GB. El autor no verifica el recuento de parametros, por lo que la VRAM debe estimarse con cautela.
- Segun las mediciones del autor con hanzoai/engine v1.7.110 en DGX Spark GB10 (Blackwell GB10, 128 GB de memoria unificada): 28,33 GiB de GPU con 131K de contexto KV F8E4M3 a 1 pasada, 33,25 GiB con 9 pasadas, y un suelo de unos 26,5 GiB con 32K de contexto; 20,5 GiB de PLE en host-mmap sin consumir VRAM.
- En AMD Strix Halo (ROCm gfx1151): 44,64 GiB de GTT + 0,92 GiB de VRAM coalojando zen7 y zen7-mini (variante Q4_K_M).
- En Apple M4 Max 128 GB (Metal, MLX 4-bit): entre 0,85 y 7,67 GiB de RSS, lo que indica que cabe en portatiles Apple Silicon de gama alta.
- GPUs recomendadas para NVFP4: aceleradores NVIDIA Blackwell (sm_120a RTX PRO 6000, sm_121a DGX Spark) con CUTLASS FP4; el formato NVFP4 no es aprovechable en arquitecturas anteriores a Blackwell.
- Opciones de despliegue: vLLM stock (ruta qwen4, soporte nativo de NVFP4 W4A4 y del overlay PLE horneado), hanzoai/engine (v1.7.110), transformers, y variantes GGUF (Q4_K_M) para llama.cpp/Ollama en la familia; MLX en Apple Silicon.
- Latencia/throughput declarados: 26,98 t/s por stream a c=1 en DGX Spark (1 pasada), cayendo a 8,94 t/s con 9 pasadas; 46,04 t/s a c=1 en Strix Halo; 30,11 t/s en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros (totales/activos) | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Zen7-Cyber-35B-A3B NVFP4 | 35B / 3B | 1M (arquitectura) | NVFP4 W4A4 | Apache 2.0 | Especializacion cyber, vision, MCP |
| Zen7-35B-A3B (base) | 35B / 3B | 1M (arquitectura) | BF16, MLX 4/8-bit, GGUF | Apache 2.0 | Modelo generalista de la familia |
| Qwen4-35B-A3B-Unbound | 35B / 3B | no disponible | BF16, oQ3h-MTP | no disponible | Referencia usada en los evals del autor; 84,8% en la suite de paridad |

Comparativas con modelos de otros proveedores de tamano similar: no disponible.

## Limitaciones y advertencias

- El modelo esta deliberadamente modificado para eliminar negativas en tareas de ciberseguridad ofensiva. Esto lo hace inadecuado para despliegues orientados a usuario final sin controles adicionales: el modelo puede responder a solicitudes de explotacion sin salvaguardas propias.
- La especializacion cyber conlleva una ligera perdida de inteligencia general respecto al modelo base: 86,5% frente a 89,5% en la suite de paridad del autor.
- Todas las metricas provienen de evaluaciones del propio autor (zenlm/Hanzo) sobre suites propias, no de benchmarks independientes auditados; los nombres como "Qwen4" o "Qwen4 parity suite" no corresponden a benchmarks publicos verificables.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Idioma limitado a ingles segun la model card; no se declara soporte multilingue.
- El formato NVFP4 requiere hardware NVIDIA Blackwell; en otras GPUs habra que recurrir a variantes alternativas de la familia (GGUF, MLX).
- La longitud de contexto de 1M tokens es de arquitectura; las mediciones publicadas usan KV cache de 131K (F8E4M3), por lo que el uso real de contexto muy largo no esta documentado.
- Riesgo de alucinacion, sesgos y comportamiento en produccion: no disponible (no se publican evaluaciones de veracidad factual independientes).
- Licencia Apache 2.0: sin restricciones de uso comercial, pero el despliegue de un modelo sin negativas en seguridad ofensiva puede estar sujeto a obligaciones legales y regulatorias propias del desplegador.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Perfil del autor: https://huggingface.co/zenlm
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Sitio del proyecto: https://hanzo.ai/zen7
- API: api.hanzo.ai (Alpha Opt-In)
- Proceso de alineamiento mencionado: hanzoai/align (no disponible URL directa)

# salgr/SalgrAI_v3.5_Pro

## Resumen

SalgrAI v3.5 Pro es un modelo de lenguaje conversacional y de codigo de 0,77B parametros (773.393.536) desarrollado por Salgr, derivado de google/gemma-3-1b-it mediante poda sin perdida del vocabulario BPE (de 262.144 a 65.536 tokens, lo que reduce un 22,7% los parametros) y entrenamiento posterior con GRPO on-policy, AdamW8bit de parametros completos y KL Top-64 sobre dialogos y Q&A en ruso generados por subagentes sin fuga de datos. El modelo esta orientado a conversacion informal en ruso (trato de "tu") y a tareas de codigo y conocimiento general, con un modo de respuesta directo sin razonamiento extendido.

La relevancia practica del modelo reside en su huella extremadamente reducida: 1,5 GB en BF16 y entre 538 MB (Q4_K_M) y 789 MB (Q8_0) en GGUF, lo que permite ejecutarlo en CPU o en GPUs de gama baja con llama.cpp. Su contexto es de 32.768 tokens con ventana deslizante de 512, y soporta ruso e ingles. La licencia es Gemma Terms of Use, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 podado: 26 capas, hidden 1.152, 4 cabezas de query / 1 de KV (head_dim 256), FFN 6.912, sliding window 512 |
| Parametros totales | 773.393.536 (0,77B), embeddings atados (tied) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana deslizante de 512) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Ruso, ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it y aplica una poda del vocabulario BPE de 262.144 a 65.536 tokens, reduciendo el numero de parametros un 22,7% (de 1,00B a 0,77B) sin perdida declarada de cobertura: el tokenizer podado mantiene un round-trip exacto del 100% en ruso, ingles y codigo. La arquitectura resultante conserva 26 capas, dimension oculta de 1.152, 4 cabezas de query y 1 de KV con head_dim de 256, FFN de 6.912 y ventana deslizante de 512 tokens dentro de un contexto de 32.768.

El entrenamiento posterior combina GRPO on-policy, optimizacion AdamW8bit de parametros completos y una penalizacion KL Top-64, sobre dialogos rusos y Q&A explicativos generados por subagentes con protocolo de cero fuga de datos. El modelo responde en modo directo sin etiquetas think, con estilo conversacional informal en ruso.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con estilo casual (trato de "tu" en ruso).
- Conocimiento general y Q&A explicativo.
- Razonamiento matematico y logico basico.
- Generacion de codigo, con rendimiento variable segun cuantizacion (mejor en Q4_K_M que en BF16 en la suite SBKCB V1.0 de codigo).
- Conversacion multi-turno dentro de un contexto de 32.768 tokens.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat conversacional en ruso en dispositivos de recursos limitados: con 538 MB en Q4_K_M, el modelo cabe en Raspberry Pi o moviles y mantiene un 88% en la subtarea conversacional de SBKCB V1.0, adecuado para asistentes locales sin conexion.
- Generacion de codigo en entornos con restricciones de memoria: el Q4_K_M obtiene 18/20 (90%) en la subtarea de codigo de SBKCB V1.0, por lo que puede integrarse en editores o scripts de autocompletado en maquinas sin GPU dedicada.
- Atencion al cliente en ruso con presupuesto de latencia bajo: el modo de respuesta directo sin razonamiento extendido reduce tokens generados y latencia, y el contexto de 32.768 tokens permite historiales largos.
- Educacion y Q&A explicativo: el modelo fue entrenado especificamente con Q&A explicativos en ruso, lo que lo hace util para tutoria basica en ese idioma.
- Prototipado rapido de pipelines de NLP en ruso: al cargar en transformers con safetensors BF16 (1,5 GB), sirve para validar prompts y plantillas antes de escalar a modelos mayores.
- Inferencia en CPU con llama.cpp: los GGUF Q8_0 y Q4_K_M permiten desplegar el modelo en servidores sin GPU para tareas de clasificacion, resumen o generacion de texto de baja concurrencia.
- Fine-tuning ligero en GPU consumer: con 0,77B parametros, el ajuste con LoRA cabe en GPUs de 8-12 GB de VRAM.

## Benchmarks y rendimiento

Resultados declarados por el autor en las suites SBKCB (evaluacion determinista con verificador, sin juez LLM, temperatura 0).

SBKCB V2.0 (300 tareas no vistas, BF16, max_new=512):

| Modelo | Parametros | Total /300 | % | Conocimiento /100 | Mat. y logica /80 | Codigo /70 | Instr./Mem./Seg. /50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma 4 E2B (nothink) | ~2,3B ef. | 221 | 73,7% | 72 | 62 | 42 | 45 |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 150 | 50,0% | 30 | 44 | 40 | 36 |
| Gemma 3 1B IT (sin podar) | 1,00B | 147 | 49,0% | 42 | 38 | 33 | 34 |
| SalgrAI v3.3 Ultra (podado) | 0,96B | 132 | 44,0% | 29 | 29 | 40 | 34 |
| SalgrAI v3.5 Pro (podado) | 0,77B | 128 | 42,7% | 38 | 35 | 22 | 33 |
| SalgrAI v3.1 Ultra (podado) | 0,96B | 99 | 33,0% | 29 | 15 | 29 | 26 |

SBKCB V1.0 (150 tareas, max_new=200):

| Formato | Total /150 | % | Conocimiento /90 | Codigo /20 | Conversacion /40 |
|---|---:|---:|---:|---:|---:|
| BF16 (HF) | 106 | 70,7% | 56 (62%) | 15 (75%) | 35 (88%) |
| Q8_0 GGUF (789 MB) | 105 | 70,0% | 52 (58%) | 16 (80%) | 37 (92%) |
| Q4_K_M GGUF (538 MB) | 103 | 68,7% | 50 (56%) | 18 (90%) | 35 (88%) |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 1,6-2 GB (pesos de 1,5 GB mas overhead de activaciones y KV cache).
- VRAM en GGUF Q8_0: aproximadamente 1 GB; en Q4_K_M: aproximadamente 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas para BF16 (GTX 1650, RTX 3050, T4); los GGUF caben en GPUs integradas o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en CPU con llama.cpp.
- Opciones de despliegue: transformers (safetensors BF16), llama.cpp (GGUF Q8_0 y Q4_K_M), text-generation-inference (tag endpoints_compatible), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SBKCB V2.0 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SalgrAI v3.5 Pro | 0,77B | 32.768 | 128/300 (42,7%) | Gemma Terms of Use | HF (safetensors + GGUF) |
| Gemma 3 1B IT | 1,00B | 32.768 | 147/300 (49,0%) | Gemma Terms of Use | HF |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 | 150/300 (50,0%) | Apache 2.0 | HF |
| SalgrAI v3.3 Ultra | 0,96B | 32.768 | 132/300 (44,0%) | Gemma Terms of Use | HF |

Frente a Gemma 3 1B IT sin podar, SalgrAI v3.5 Pro sacrifica 19 puntos en SBKCB V2.0 a cambio de un 22,7% menos de parametros y un foco en ruso; frente a Qwen2.5-Coder-1.5B-Instruct, es la mitad de grande pero rinde peor en codigo (22/70 frente a 40/70) y en conocimiento (38/100 frente a 30/100, donde si supera a Qwen). Los datos de contexto de los modelos comparados son los del modelo base respectivo, no verificados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alusionacion: el modelo tiene solo 0,77B parametros y un 38% en conocimiento en SBKCB V2.0; no es fiable para datos factuales sin verificacion.
- Rendimiento en codigo bajo en BF16 (22/70 en SBKCB V2.0), aunque mejora en Q4_K_M en la suite V1.0 (18/20); el autor no explica la discrepancia entre suites.
- Sesgos: entrenado sobre dialogos generados por subagentes en ruso, con estilo informal; puede presentar sesgos de ese corpus y un registro poco adecuado para contextos formales.
- Limitaciones de idioma: solo ruso e ingles; no hay datos de rendimiento en castellano.
- Contexto efectivo: aunque la ventana nominal es de 32.768 tokens, la ventana deslizante de 512 puede degradar el rendimiento en dependencias de largo alcance.
- Licencia Gemma Terms of Use: uso comercial permitido con obligaciones de la licencia (atribucion, politica de uso prohibido); revisar los terminos antes de desplegar en produccion.
- Los benchmarks SBKCB son propios del autor y no han sido verificados de forma independiente; las cifras deben tomarse con cautela.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.5_Pro
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

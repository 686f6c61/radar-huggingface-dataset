# qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4

## Resumen

Qwen4-35B-A3B-DFlash2-QWP_4 es un paquete de pesos de un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario qwegnai como parte del ecosistema del motor de inferencia Qwegn, un runtime escrito en Swift 6.2 y Metal 4 (con soporte Metal 3.2 en M1-M4) para Apple Silicon. El modelo deriva del drafter incoai/Qwen4-35B-A3B-DFlash2 mediante cuantizacion al formato propietario SHVQ4_G32 dentro del contenedor QWP1.

El modelo tiene 395,2 millones de parametros distribuidos en 5 capas con arquitectura DFlash-2 de difusion por bloques, y ocupa 401,73 MiB en disco. Su funcion es acelerar la decodificacion de los modelos objetivo Qwen4-35B-A3B (variantes QAT-QWP_4, QAT-QWP-Mixed y QWP_4) mediante verificacion exacta de la distribucion del modelo objetivo, de modo que la aceleracion es sin perdida (lossless) por construccion.

Es relevante porque demuestra una via de aceleracion de inferencia en hardware de consumo Apple con ganancias medidas de hasta +144,7% en decodificacion greedy sobre el modelo objetivo QAT-QWP_4, alcanzando 301,9 tok/s en un M5 Max. No es un checkpoint safetensors, GGUF ni MLX: solo carga en el motor Qwegn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 block-diffusion drafter, 5 capas, hidden 2048, intermediate 6144 SiLU, 16 cabezas Q / 2 KV GQA, head_dim 128, sliding window 2048, rope_theta 10.000.000, block_size 8, mask_token_id 248077, target_layer_ids [19, 23, 27, 31, 35], conv_kernel_size 2, conv_group_size 16, selector_rank 256, selector_top_k 16, embeddings y lm_head compartidos con el modelo objetivo |
| Parametros totales | 395.158.784 (395,2 M) |
| Parametros activos | no disponible (no es MoE; el nombre A3B corresponde al modelo objetivo, no al drafter) |
| Longitud de contexto | no disponible de forma explicita; ventana deslizante de 2048 en la arquitectura del drafter |
| Tipos de cuantizacion | SHVQ4_G32 (36 tensores, 65,01% de parametros) + BF16 (45 tensores, 34,99%); 8,53 bits por parametro en promedio |
| Idiomas soportados | en, zh (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | QWP1 (contenedor propietario model.qwp); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El drafter emplea una arquitectura DFlash-2 de difusion por bloques con 5 capas, pensada para proponer bloques de tokens que el modelo objetivo verifica con distribucion exacta. Usa atencion GQA con 16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 128, ventana deslizante de 2048 tokens y RoPE con theta de 10 millones. Incorpora un mecanismo de seleccion de caracteristicas del objetivo (selector_rank 256, selector_top_k 16) que toma activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo, ademas de convoluciones con kernel 2 y grupo 16. Comparte embeddings y lm_head con el modelo objetivo.

Los pesos se obtienen por cuantizacion del drafter incoai/Qwen4-35B-A3B-DFlash2 (revision c5a9152602aa9af9165e518f1df3aa09688217fe) al esquema SHVQ4_G32, que combina 36 tensores cuantizados a 4 bits con grupo de 32 y 45 tensores en BF16. El autor indica que una mayor fidelidad BF16 en sus paquetes QAT v2 eleva la tasa de aceptacion del drafter de tau = 2,68 a tau = 2,93-3,02 tokens emitidos por ronda. No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa sin perdida: propone bloques de tokens que el modelo objetivo Qwen4-35B-A3B verifica con distribucion exacta, garantizando la misma salida que la decodificacion serial.
- Aceleracion de generacion de codigo: 301,9 tok/s greedy en M5 Max sobre QAT-QWP_4 (tau = 5,80).
- Aceleracion de generacion matematica: 258,2 tok/s greedy (tau = 5,00) sobre QAT-QWP_4.
- Muestreo estocastico en GPU: 254,1 tok/s con T=1,0 (tau = 4,64) y 113,3 tok/s con temperatura pura T=0,7 sobre QAT-QWP_4.
- Contexto largo: 362,4 tok/s en modo predecible plano de 65,4K tokens y 212,8 tok/s en modo estocastico a 65,4K.
- Servicio HTTP: 250,4 tok/s en q4 y 234,7-246,0 tok/s en f16.
- Compatibilidad multiobjetivo: funciona con QAT-QWP_4, QAT-QWP-Mixed y QWP_4.
- Soporte de hardware Apple: M1-M5+ con Metal 4 (y Metal 3.2 en M1-M4); 190,6 tok/s en Apple9 con perfil .gpr96Pro.
- No soporta tool calling, vision, audio ni modo thinking de forma nativa: es un componente interno del pipeline de decodificacion, no un modelo de proposito general.

## Casos de uso

- Aceleracion de asistentes de codigo en Mac: integrar el drafter en el motor Qwegn para servir autocompletado y generacion de codigo con 301,9 tok/s greedy sobre QAT-QWP_4, reduciendo la latencia percibida frente a los 123,4 tok/s seriales.
- Servicio HTTP de inferencia en Apple Silicon: desplegar Qwen4-35B-A3B con el drafter como capa de aceleracion para endpoints de chat o generacion, alcanzando 250,4 tok/s en q4 con verificacion exacta de la distribucion.
- Razonamiento matematico interactivo: usar el drafter con el objetivo QAT-QWP_4 para obtener 258,2 tok/s en tareas de matemáticas, adecuado para herramientas de resolucion paso a paso con retroalimentacion inmediata.
- Procesamiento de documentos largos: aprovechar los 362,4 tok/s en regimen predecible con contexto de 65,4K tokens para resumir o extraer informacion de documentos extensos en local.
- Investigacion en decodificacion especulativa: emplear el paquete como referencia reproducible para medir tasas de aceptacion (tau) y ganancias de throughput en distintos objetivos y configuraciones de KV cache.
- Despliegue en estaciones de trabajo Apple de gama alta: usar el perfil .gpr96Pro en chips M3/M4/M5 Pro para servir cargas de generacion de texto con 190,6 tok/s en Apple9 sin necesidad de GPU dedicada.
- Evaluacion comparativa de esquemas de cuantizacion: comparar SHVQ4_G32 frente a HQ4_G32_M5 en tamano y aceptacion (168,6 frente a 160,0 tok/s sobre QAT-QWP_4) para seleccionar el compromiso optimo en produccion.

## Benchmarks y rendimiento

Resultados medidos en un Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, macOS 27.3, --kv-mode q4 --temperature 0 --no-thinking, prompts CLI greedy de 384 tokens):

| Objetivo | Serial (d=0) | MTP-3 nativo | DFlash-2 greedy (d=7) | DFlash-2 estocastico T=1,0 | Ganancia sin perdida |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 | 123,4 tok/s | 184,6 tok/s (tau=1,97) | 301,9 tok/s CLI (tau=5,80); 250,4 HTTP q4; 362,4 a 65K | 254,1 tok/s (tau=4,64); 212,8 a 65K; 113,3 T=0,7 puro (+380%) | +144,7% greedy; 190,6 Apple9 |
| Qwen4-35B-A3B-QAT-QWP-Mixed | 105,0 tok/s | 159,5 tok/s (tau=1,94) | 199,0 tok/s codigo (tau=3,54); 208,5 matematicas; 175,2 a 4K | 229,4 tok/s (tau=4,71) | +89,5% greedy; +118,5% T=1,0 |
| Qwen4-35B-A3B-QWP_4 (Stock PTQ) | 136,4 tok/s | 199,6 tok/s (tau=1,96) | 193,0 tok/s medio (tau=2,68; matematicas 223,4) | no disponible | +41,5% (228,9 tok/s Apple9 w=6) |

Comparativa interna de esquemas de cuantizacion: SHVQ4_G32 (401,73 MiB) supera a HQ4_G32_M5 (417 MiB) en tamano y aceptacion sobre los tres objetivos (168,6 frente a 160,0 tok/s en QAT-QWP_4; 183,3 frente a 169,1 tok/s en el segundo objetivo). Pico especulativo medido: 424,3-433,0 tok/s. El autor reporta superacion de MTPLX v3.0.1 en 10/10 casos de decodificacion HTTP y 9/9 en cargas con KV en q4. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el drafter ocupa 401,73 MiB en disco; en memoria unificada debe sumarse al modelo objetivo Qwen4-35B-A3B (35B parametros), que domina el consumo.
- GPU compatibles: Apple Silicon M1-M5+ con Metal 4; M1-M4 requieren Metal 3.2. Perfil optimizado .gpr96Pro para M3/M4/M5 Pro.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente para el modelo objetivo; no es compatible con GPU NVIDIA ni AMD.
- Despliegue: exclusivamente mediante el motor Qwegn (v0.48.0 o superior; v0.52.1 verificado). No funciona con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 301,9 tok/s greedy de codigo, 254,1 tok/s estocastico T=1,0 y 424,3-433,0 tok/s de pico especulativo en M5 Max; 190,6 tok/s en Apple9 con .gpr96Pro.
- Asignaciones en estado estacionario: cero, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-QWP_4 (este) | 395,2 M (drafter) | ventana 2048 | 301,9 tok/s greedy en M5 Max sobre QAT-QWP_4 | apache-2.0 | solo motor Qwegn |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| HQ4_G32_M5 (variante del autor) | no disponible | no disponible | 160,0 tok/s sobre QAT-QWP_4 | apache-2.0 (presumible) | solo motor Qwegn |
| MTP-3 nativo (Variational) | integrado en el objetivo | no disponible | 184,6 tok/s (tau=1,97) sobre QAT-QWP_4 | no disponible | motor Qwegn |

No se dispone de datos de otros drafters comparables (EAGLE, Medusa, Lookahead) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo funciona como drafter dentro del motor Qwegn y requiere uno de los tres modelos objetivo Qwen4-35B-A3B compatibles.
- Formato propietario QWP1: no se puede cargar en safetensors, GGUF, MLX, vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- Exclusivo de Apple Silicon: sin soporte para GPU NVIDIA, AMD ni CPU x86.
- Idiomas limitados a en y zh; el rendimiento en castellano no esta documentado.
- Las cifras de rendimiento provienen de un unico equipo (M5 Max) y prompts concretos; pueden no reproducirse en otros chips o cargas.
- Riesgo de alucinacion: aunque la verificacion es exacta respecto al objetivo, el drafter hereda los sesgos y errores del modelo base Qwen4-35B-A3B.
- Trazabilidad limitada: 195 descargas y 0 likes en el momento de la consulta; el autor no documenta el dataset de entrenamiento ni el proceso de cuantizacion mas alla de los esquemas.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base incoai/Qwen4-35B-A3B-DFlash2 antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
- Objetivo QAT-QWP_4: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Objetivo QAT-QWP-Mixed: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Objetivo QWP_4: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4

# qwegnai/Qwen3.8-27B-QWP-Mixed

## Resumen

Qwen3.8-27B-QWP-Mixed es un pack de pesos cuantizados de Qwen3.8-27B distribuido por el usuario qwegnai, empaquetado especificamente para el motor de inferencia Qwegn, un runtime en Swift y Metal 4 orientado a Apple Silicon. Combina cuantizacion mixta rotada de tipo Tile16 con dos precisiones distintas (HQ4A8 y HQ8A8) sobre el modelo base de Qwen, lo que permite ejecutar un modelo de 27.780 millones de parametros en memoria unificada de Macs de gama alta sin depender de safetensors, GGUF o MLX.

El modelo mantiene el pipeline de image-text-to-text del modelo original, con torre de vision de 27 capas, arquitectura hibrida densa de Gated-DeltaNet y atencion completa, y una ventana nativa de 262K tokens extendida y verificada hasta 1,11 millones de tokens. Su relevancia radica en que demuestra reducciones medibles de perdida frente a la cuantizacion 4-bit estandar del mismo autor (hasta un 15,9% menos de KL en forward) a cambio de un 4% adicional de tamano en disco, algo especialmente relevante para usuarios de Apple Silicon que necesitan contexto largo y fidelidad cercana a BF16.

El repo ocupa 19,6 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto muy reciente (actualizado el 28 de diciembre de 2026) y de nicho. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 48 capas de atencion lineal (Gated-DeltaNet) + 16 capas de atencion completa; 27 capas ViT para vision; 1 capa MTP; hidden=5120, intermediate=17408 |
| Parametros totales | 27.780 millones (1.199 tensores: 64 capas de texto + 1 capa MTP + 27 capas ViT) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K nativos; verificado hasta 1.106.626 tokens con model.qlsa incluido |
| Tipos de cuantizacion | Mixta rotada Tile16 FWHT32: HQ4A8_G64 (434 tensores, 4,50 bpw) + HQ8A8_G64 (71 tensores, 8,50 bpw) + BF16 (694 tensores, 16 bpw) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor nativo de Qwegn, fichero model.qwp de 18,226 GiB); no es safetensors, GGUF ni MLX |

Datos adicionales: vocabulario de 248.320 tokens, requisito minimo de motor Qwegn v0.57.1 o superior, SHA-256 del fichero model.qwp: 5f8d630b11ecbe4cd1eb55cc56c5031fbe9863adfec2311d75c641676d65950d.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida densa que alterna atencion lineal con Gated-DeltaNet en 48 capas y atencion completa en 16 capas, con una capa adicional de prediccion multi-token (MTP) y una torre de vision ViT de 27 capas. Los pesos se han cuantizado en una sola pasada directamente desde los shards BF16 originales del repositorio Qwen, sin de-cuantizacion ni recuantizacion intermedias, evitando perdidas acumuladas.

La cuantizacion usa la base rotada FWHT32 de Qwegn con disposicion swizzled Tile16 (16 filas por bloque G64). Las capas mas sensibles se asignan a HQ8A8_G64 (8,50 bpw): lm_head, los grupos atomicos seleccionados por tasa-distorsion (el 6,52% de los parametros del tronco, que incluye o_proj de atencion completa tardia, qkv de atencion completa temprana, proyecciones GDN tardias y self_attn de MTP). El resto de capas lineales MLP, GDN y atencion van en HQ4A8_G64 (4,50 bpw) con busqueda de clip MSE. Embeddings, normalizaciones, conv1d, A_log, dt_bias y toda la torre de vision permanecen en BF16.

No hay datos sobre la composicion del dataset de entrenamiento original en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con razonamiento (modo thinking y modo directo)
- Razonamiento multimodal de imagen y texto (image-text-to-text) mediante torre de vision de 27 capas
- Contexto largo: ventana nativa de 262K tokens y recall verbal verificado hasta 1,11 millones de tokens
- Razonamiento matematico comprobado (mejora de +3,8% en throughput de decode de math con DFlash-2)
- Generacion de codigo con soporte de decodificacion especulativa MTP (DFlash-2, hasta 7 borradores)
- Capacidad agentica: el pack reporta 78/88 (88,6%) en pruebas de agentic, con tool calling y razonamiento multipaso
- Idiomas: ingles y chino

## Casos de uso

- Analisis de documentos extensos: procesar libros completos, contratos o logs de sistemas largos aprovechando la ventana verificada de mas de un millon de tokens sin truncamiento. Adecuado porque el recall passkey es 3/3 exacto hasta 1.106.626 tokens.
- Asistentes de codigo en Mac de sobremesa: integracion en flujos locales con decodificacion especulativa DFlash-2 (125 tok/s en Apple M5 Max con d=7), util para revision de codigo en IDE sin depender de la nube.
- Atencion al cliente automatizada: conversaciones multi-turno en ingles o chino con contexto de historial prolongado y fidelidad cercana a BF16 (KL forward de 0,01056 frente a 0,01256 del pack base), reduciendo deriva en respuestas.
- Razonamiento sobre imagenes y documentos: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o tablas escaneadas y combinar la con contexto textual de paginas extensas.
- Agentes con tool calling: el 88,6% de exito en benchmark agentico lo hace util para orquestacion de herramientas en pipelines internos, aunque con cautela por la tasa de fallo restante.
- Evaluacion de pipelines de cuantizacion: como material de referencia tecnica para desarrolladores que comparan estrategias de precision mixta (HQ4A8 + HQ8A8) frente a cuantizacion uniforme 4-bit.
- Despliegue local privado en Mac Studio o MacBook Pro con 128 GB UMA: procesar datos sensibles (chino e ingles) sin salir del entorno local gracias a Metal 4.

## Benchmarks y rendimiento

Fidelidad logit y hidden-state frente a BF16 (32 secuencias: 16 thinking + 16 direct, 24.063 tokens):

| Metrica | Stock QWP_4 | QWP-Mixed | Delta |
|---|---|---|---|
| Forward KL total | 0,01256 | 0,01056 | -15,9% |
| Forward KL thinking / direct | 0,00858 / 0,03083 | 0,00736 / 0,02524 | -14,2% / -18,1% |
| Reverse KL total | 0,01327 | 0,01048 | -21,0% |
| PPL vs BF16 (1,4905) | 1,4982 (+0,0077) | 1,4932 (+0,0026) | 2,9x mas cerca |
| Top-1 Agreement total | 97,12% | 97,36% | +0,23 pp |
| Top-5 Agreement total | 99,97% | 99,99% | +0,02 pp |
| Hidden Cosine medio / p05 | 0,96640 / 0,87143 | 0,97326 / 0,89917 | +0,00686 / +0,02774 |

Fidelidad en espacio de pesos FP64 (505 tensores cuantizados frente a BF16):

| Grupo | SQNR / cos Stock | SQNR / cos Mixed | Delta |
|---|---|---|---|
| Global | 21,02 dB / 0,996078 | 22,06 dB / 0,996887 | +1,04 dB |
| lm_head | 44,16 dB / 0,99998 | 44,54 dB / 0,99998 | +0,38 dB |
| linear_attn.in_proj_{a,b} (96) | 19,98 dB / 0,99502 | 22,51 dB / 0,99719 | +2,53 dB |
| Full Attention (16L) | 20,67 dB / 0,99574 | 22,76 dB / 0,99735 | +2,09 dB |
| GDN Projections (48L) | 20,77 dB / 0,99584 | 22,36 dB / 0,99709 | +1,59 dB |
| MLP (64L) | 20,84 dB / 0,99590 | 21,32 dB / 0,99630 | +0,48 dB |
| MTP Head (1L) | 20,22 dB / 0,99528 | 23,58 dB / 0,99781 | +3,37 dB |

Throughput en Apple M5 Max (128 GB UMA, --kv-mode q4, --temperature 0, dos rondas alternas, con Qwen3.8-27B-DFlash2-QWP_4 y --mtp-drafts 7):

| Workload | Stock QWP_4 | QWP-Mixed | Delta |
|---|---|---|---|
| Serial Code (--mtp-drafts 0) | 30,58 tok/s | 29,25 tok/s | -4,3% |
| DFlash-2 Code (d=7) | 125,83 tok/s | 125,07 tok/s | -0,6% |
| DFlash-2 Math (d=7) | 119,16 tok/s | 123,70 tok/s | +3,8% |
| Prefill (~3,5K tokens) | 1.135,9 tok/s | 1.078,4 tok/s | -5,1% |

El pack reporta ademas 291/291 (100%) en conformance, 39/39 (100%) en capability, 36/36 (100%) en fidelity y 78/88 (88,6%) en agentic.

No hay resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) comparando con modelos de otras familias en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: 36,29 GiB en pruebas de contexto extremo (recall passkey a 1,1M tokens) sobre Apple Silicon con memoria unificada; el fichero model.qwp ocupa 18,226 GiB en disco
- Dispositivo objetivo: exclusivamente Apple Silicon con Metal 4 (el runtime Qwegn es Swift + Metal; las pruebas se hicieron en Apple M5 Max con 128 GB UMA)
- GPU recomendadas: Apple M5 Max, M4 Max y chips Apple Silicon de gama alta con 64 GB o mas de memoria unificada; no hay soporte documentado para NVIDIA, AMD o CUDA
- Consumer GPU: no cabe en GPU consumer discretas (AMD, NVIDIA) porque el runtime no las soporta; en Macs con 32 GB UMA puede intentarse pero con margen ajustado para contexto largo
- Opciones de despliegue: exclusivamente Qwegn v0.57.1 o superior mediante el comando qwg run; no es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX
- Latencia y throughput estimados: 125 tok/s en codigo y 123,7 tok/s en matematicas con DFlash-2 en M5 Max; 1.078 tok/s de prefill para ~3,5K tokens; 29,25 tok/s en modo serial sin decodificacion especulativa

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-QWP-Mixed (este) | 27,78 B | 262K nativos, verificado a 1,11M | Apache 2.0 | QWP1 (solo Qwegn) | Mejor fidelidad frente a QWP_4 en el mismo motor |
| Qwen3.8-27B-QWP_4 (stock del mismo autor) | 27,78 B | 262K nativos | Apache 2.0 | QWP1 | 17,47 GiB, 15,9% peor KL forward, 4,3% mas rapido en serial code |
| Qwen/Qwen3.8-27B (BF16 upstream) | 27,78 B | 262K nativos | Apache 2.0 | safetensors | Referencia de fidelidad; requiere mucha mas memoria |
| Qwen3.8-27B-DFlash2-QWP_4 (complemento MTP) | 27,78 B | 262K nativos | Apache 2.0 | QWP1 | Requerido para decodificacion especulativa DFlash-2 d=7 |

## Limitaciones y advertencias

- Dependencia critica del motor Qwegn v0.57.1+: el pack no se puede cargar en ninguna otra herramienta (no hay conversion a GGUF, safetensors ni MLX publicada).
- Plataforma unica: solo funciona en Apple Silicon con Metal 4; no hay ruta de despliegue en servidores Linux o GPU discretas.
- Solo ingles y chino: no se ha evaluado la calidad en castellano ni en otros idiomas.
- Sin datos de benchmarks publicos estandar: no hay MMLU, HumanEval ni GSM8K que permitan comparar con otros modelos de la misma talla fuera del ecosistema Qwegn.
- Tasa de exito agentica del 88,6% (78/88): no apta para flujos autonomos sin supervision humana o verificacion posterior.
- Copia ligera del modelo base en precision mixta: hereda los sesgos, la tendencia a la alucinacion y las limitaciones de contexto del Qwen3.8-27B original.
- Sin actividad en comunidad (0 descargas, 0 likes, actualizado hace un dia): el soporte y la mantenibilidad futura no estan garantizados.
- Licencia Apache 2.0 heredada: uso comercial permitido con atribucion y aviso de licencia, pero conviene verificar que el pack de cuantizacion no introduce terminos adicionales en su repositorio de engine.
- El recall de contexto de 1,1M tokens se midio en tarea passkey, no sobre razonamiento real a esa extension; el rendimiento con contexto tan largo puede degradarse en tareas abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Qwegn: https://github.com/qwegnai/qwegn

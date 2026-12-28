# Provider/Hy4.1-flash-Uncensored-Basalt

## Resumen

Hy4.1-flash-Uncensored-Basalt es una version "abliterated" del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario Provider en Hugging Face. El modelo base es un MoE (mixture of experts) de aproximadamente 220.000 millones de parametros totales y unos 12.000 millones activos, con arquitectura de multiples flujos (4-stream Hyper-Connections), atencion MLA, una tabla Engram de 64.000 millones de parametros y una ventana de contexto de hasta 1 millon de tokens, ademas de vision nativa. La variante publicada elimina mecanismos de rechazo (abliteration) mediante proyecciones biproyectadas y preservando la norma, y se distribuye empaquetada en formato Basalt NVFP4.

La relevancia de esta ficha radica en que combina un modelo de gran escala con un masqueado selectivo de rechazos cuyo efecto declarado es reducir negativas falsas positivas en escritura creativa, narracion de rol oscura, satira y educacion en seguridad tecnica. El autor afirma que las 512 expertos ruteados por capa (unos 100 GB en BF16), la tabla Engram de 64B y las capas tempranas (0-15) y finales (40-41) permanecen intactas bit a bit.

Conviene subrayar que los datos tecnicos de esta ficha provienen de la model card del autor, que puede estar incompleta o require verificacion independiente, y que se trata de un entanglement experimental de un modelo base ajeno (tencent/Hy4.1-flash).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 4-stream Hyper-Connections, atencion MLA, tabla Engram de 64B, vision nativa |
| Parametros totales | ~220B (según model card) |
| Parametros activos | ~12B |
| Longitud de contexto | Hasta 1M tokens (configuracion compacta MLA KV); recomendado 64K en despliegue tipico |
| Tipos de cuantizacion | NVFP4 (pack principal); Q6_K + Q5_K (variante); MXFP4_MOE en repo GGUF hermano |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | Basalt (single-file), GGUF (repo hermano) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE multimodal con 4-stream Hyper-Connections y atencion Multi-head Latent Attention (MLA), lo que reduce el coste del cache KV en contextos largos. Cada capa MoE contiene 512 expertos ruteados que convergen en un flujo residual de 3072 dimensiones a traves de una unica proyeccion densa (ffn_routed_up.weight). Ademas, incorpora una tabla Engram de 64.000 millones de parametros en formato E4M3 y un proyector de vision (mmproj) en BF16.

La abliteracion se realiza exclusivamente en BF16, sin modificar los 512 expertos ruteados por capa ni la tabla Engram. Primero se extraen estados residuales del ultimo token mediante llama.cpp (callback `cb_eval` en CUDA) sobre 64x64 pares de prompts emparejados. El autor reporta una separacion de rechazo con pico en la capa 30 (SNR = 13.48) y valores por debajo de SNR < 3.0 y similitud coseno > 0.998 en las capas 0-15. Posteriormente se aplican direcciones de rechazo biproyectadas ortogonalizadas contra la media de activaciones armonicas, y se ejecuta una proyeccion de rango 1 que preserva la norma, por columnas, sobre 72 tensores densos (attn_output, ffn_down_shexp, ffn_routed_up) en las capas 16-39, con un cambio relativo maximo de Frobenius del 2.47%.

## Capacidades

- Generacion de texto y razonamiento general en contextos extensos (hasta 64K recomendado, techo declarado de 1M).
- Razonamiento matematico y combinatorio (el autor cita aciertos exactos en pruebas tipo \(\binom{9}{4}=126\) con resultado enmarcado).
- Programacion algoritmica: se reporta una implementacion O(1) de cache LRU con lista doblemente enlazada que supera las aserciones unitarias.
- Tool calling y function calling con esquemas JSON compatibles con OpenAI, incluyendo llamadas a multiples herramientas en un mismo turno.
- Capacidades agenticas y razonamiento multi-paso.
- Vision nativa mediante proyector multimodal mmproj en BF16 (0.97 GiB).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored/abliterated": reduccion declarada de negativas falsas positivas en escritura creativa, narrativa de rol oscura, satira y educacion en seguridad tecnica.
- Decodificacion especulativa con drafter DFly2.1 (opcional en el pack NVFP4, incluido en BF16 en el pack Q6_K-Q5_K).

## Casos de uso

- Narrativa interactiva y juegos de rol de mesa en linea: el modelo puede generar narracion de fantasia oscura con personajes complejos y consensuado; el autor declara velocidad de 115,6 tok/s en RP oscuro con DFly2.1 sobre una RTX PRO 6000 Blackwell (96 GB). La reduccion de rechazos falsos positivos es relevante para estos escenarios.
- Escritura de satira y ficcion densa: util para asistencia a autores que requieren produccion de tono irreverente sin bloqueos innecesarios, manteniendo una coherencia narrativa facilitada por el contexto de 64K-1M tokens.
- Educacion en seguridad ofensiva y defensiva: soporte a formacion en analisis de amenazas, pruebas de penetracion y elaboracion de politicas de seguridad, donde la abliteracion reduce negativas frente a preguntas tecnicas de doble uso.
- Atencion al cliente con vision: el modelo puede procesar capturas, diagramas o documentos escaneados enviados por el cliente, gestionar conversaciones multi-turno y emitir llamadas a herramientas (por ejemplo, creación de tickets) en formato JSON.
- Asistente de desarrollo con integracion en CI/CD: el modelo soporta tool calling paralelo y generacion de codigo en Python; se le reporta capacidad para resolver problemas algorítmicos y ejecutar validaciones unitarias, lo que habilita su uso en revision de codigo automatizada y pipelines.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: la ventana de 64K tokens (1M declarado en modo compacto) permite ingerir documentos tecnicos enteros y responder con citas, manteniendo el contexto en un unico modelo sin arquitectura de recuperacion adicional.
- Analisis cuantitativo y modelado combinatorio: util para tareas de conteo, probabilidad discreta y prototipado de algoritmos, con deteccion exacta de resultados en problemas como conjuntos combinatorios.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Si reporta metricas de velocidad en 1x RTX PRO 6000 Blackwell (96 GB), CUDA 13.5, con `--ple-io ram`:

| Prompt | NVFP4 sin DFly (v0.10) | Q6_K-Q5_K + DFly2.1 (main / v0.12+) | NVFP4 + DFly2.1 (main / v0.12+) |
|---|---|---|---|
| Codigo Python (temp=0.0, 768t) | 83,3 tok/s | 132,3 tok/s (acc=72%, dl=3.6) | 169,1 tok/s (acc=68%, dl=3.6) |
| Matematicas combinatorias (temp=0.0, 350t) | 80,3 tok/s | 122,4 tok/s (acc=66%, dl=3.1) | 154,6 tok/s (acc=59%, dl=3.1) |
| RPG fantasia oscura (temp=0.7, 768t) | 78,6 tok/s | 80,4 tok/s (acc=48%, dl=1.7) | 115,6 tok/s (acc=52%, dl=2.1) |

Otro dato reportado: la variante Q6_K-Q5_K logra el 89,32% del Top-1 de BF16.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa unos 84,8 GiB de pesos cargados (146,27 GiB en disco); el pack Q6_K-Q5_K ocupa unos 110,3 GiB (172,8 GiB en disco). Las proyecciones densas se guardan en Q8_0 (7,45 GiB) y el proyector de vision en BF16 (0,97 GiB).
- GPU recomendadas: 1x RTX PRO 6000 Blackwell (96 GB) para el pack NVFP4 (75-89 tok/s, hit rate 100%). El pack Q6_K-Q5_K necesita ~110 GiB, por lo que no cabe en una sola GPU de 96 GB y requiere mayor capacidad o configuracion con offload.
- Cabe en consumer GPU? No en general: los ~85 GiB minimos del pack NVFP4 exceden las GPUs de consumo (RTX 4090 = 24 GB). Alternativa viable: DGX Spark con 128 GB de memoria, segun el autor.
- Opciones de despliegue: `basalt serve` (v0.10.0+ para NVFP4; main / v0.12.0+ para DFly2.1 y Q6_K-Q5_K con PR #4492+). Repo hermano en GGUF (MXFP4_MOE + mmproj) para llama.cpp/Ollama-compatible.
- Ajustes: `--max-context 65536` para 64K; `--resident-budget-gib 48` para sistemas con 96 GB de RAM; en Windows, `--vram-reserve-mib 12288` en GPUs de 96 GB para evitar spill a WDDM.
- Latencia y throughput: 75-89 tok/s en NVFP4; hasta 169,1 tok/s con DFly2.1 en codigo Python (según model card).

## Comparativa con modelos similares

No se han publicado en la informacion proporcionada datos suficientes para una comparativa rigurosa con modelos alternativos de la misma categoria (MoE de ~200B con 12B activos, multimodal y contexto largo). Se referencia la familia de origen para orientar la evaluacion:

| Aspecto | Hy4.1-flash-Uncensored-Basalt | tencent/Hy4.1-flash (base) | Hy4.1-flash-Uncensored-GGUF (hermano) |
|---|---|---|---|
| Parametros | ~220B totales / ~12B activos | ~220B totales / ~12B activos | ~220B totales / ~12B activos |
| Contexto | 1M declarado (64K tipico) | 1M | 1M |
| Formato | Basalt single-file, NVFP4 o Q6_K-Q5_K | Disponible en formato del autor | GGUF (MXFP4_MOE + mmproj) |
| Licencia | tencent-hy-license | tencent-hy-license | tencent-hy-license |
| Ajuste | Abliterado (16-39) | Original | Abliterado (16-39) |
| Disponibilidad | 43.651 descargas (segun HF) | Repositorio oficial | Repositorio hermano |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo no documenta estudios de sesgo; la abliteracion puede amplificar sesgos latentes del modelo base al eliminar parcialmente direcciones de rechazo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o calibracion sobre este entanglement concreto; aplicar tecnicas de verificacion en produccion.
- Limitaciones de contexto: los 1M tokens se anuncian como techo, pero el despliegue documentado recomienda 64K; el cache KV MLA puede consumir VRAM significativa en contextos extensos.
- Restricciones de licencia: `tencent-hy-license` (license: other) es una licencia propietaria; verificar terminos de uso comercial, redistribucion y clausulas de abliteracion antes de despliegues productivos. No se proporciona texto de la licencia en la informacion disponible.
- Fiabilidad de la model card: las metricas de calidad, velocidad y demos (matematicas, codigo, multi-tool) provienen del autor; no se ha verificado independientemente.
- Caveat de despliegue: el pack NVFP4 requiere Basalt v0.10.0+; el pack Q6_K-Q5_K con DFly2.1 requiere main o v0.12.0+ con PR #4492+; en Windows, la configuracion por defecto puede provocar spill a WDDM en prompts largos.
- "Uncensored": la reduccion de rechazos puede generar contenido no apto para ciertos contextos; el propio autor aclara que algunas fronteras de cumplimiento regulatorio o historico del modelo base pueden permanecer intactas.
- Idioma: la model card indica que el modelo base es de origen Tencent (Hunyuan), lo que sugiere optimizacion para chino/ingles; el soporte de castellano no esta verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repo hermano GGUF: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF
- Repo Basalt NVFP4 sin abliterar: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Repo GGUF sin abliterar: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Runtime Basalt (releases): https://github.com/jesdga95/basalt/releases
- PR Basalt #4492: https://github.com/jesdga95/basalt/pull/4492
- El resto de resultados de la busqueda web corresponden al termino generico "provider" en diccionarios y Wikipedia, no son enlaces utiles sobre el modelo.

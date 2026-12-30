# qwegnai/OCC-4B-QWP_8

## Resumen

OCC-4B-QWP_8 es un paquete cuantizado en formato plano `QWP1` del checkpoint `occ-ai/OCC-4B`, un ajuste fino orientado a agentes de `Qwen/Qwen3.5-4B` bajo licencia Apache-2.0. Lo publica el usuario `qwegnai` y está pensado exclusivamente para el runtime propietario Qwegn (v0.57.1+, Swift 6.2 nativo con Metal 4) sobre Apple Silicon, no para los ecosistemas habituales de Python.

El modelo conserva la arquitectura híbrida de 32 capas del Qwen3.5-4B (24 capas Gated DeltaNet de atención lineal y 8 de atención completa), con una torre de visión de 24 capas y un borrador MTP nativo de una capa para decodificación especulativa. El paquete ocupa 5,67 GiB (6.092.525.797 bytes) y combinа `HQ8_G32` (8 bits con rotación FWHT-32 y grupos de tamaño 32) para las proyecciones lineales con planos exactos en BF16 para embeddings, visión, normalizaciones y controles de recurrencia.

Su relevancia es práctica más que investigadora: es el único empaquetado público de 8 bits de alta fidelidad del OCC-4B y publica mediciones comparativas frente al profesor BF16 (RMSE relativo de pesos del 0,4802 % y coseno medio de 0,997777), además de cifras de rendimiento concretas en un Apple M5 Max (hasta 133,7 tok/s con MTP `d=2` en CLI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso 3:1: 32 capas (24 Gated DeltaNet de atencion lineal + 8 de atencion completa), más torre de vision de 24 capas y borrador MTP de 1 capa |
| Parametros totales | 4,65B (trunk de texto); no disponible el total exacto incluyendo vision |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; se han publicado pruebas a 17.053 tokens de prompt y ejecuciones de servidor a 24K de contexto |
| Tipos de cuantizacion | `HQ8_G32` (8 bits con rotacion FWHT-32, grupos de 32, 9,0 bpw, activaciones FP16) en 256 tensores; BF16 exacto en 482 tensores (embeddings, vision, norm, conv1d, A_log, dt_bias) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `QWP1` plano (`model.qwp`, 738 tensores, 5,67 GiB) + `manifest.json`, `model.qwp.sha256`, `config.json`, `generation_config.json`, tokenizer y plantilla de chat |
| Relacion con el modelo base | Cuantizacion de `occ-ai/OCC-4B` (revision `4dcad63aff62cb87d86f5c7c7899cd438f95db53`) |
| Runtime requerido | Qwegn v0.57.1+ (Swift 6.2 y Metal 4) |

## Arquitectura y entrenamiento

El backbone de texto es la familia `qwen3_5` / `qwen3_5_text` en configuracion hibrida 3:1: de las 32 capas, 24 usan Gated DeltaNet (atención lineal recurrente) y 8 usan atención completa. Las dimensiones declaradas son `H=2560`, `I=9216`, 16 cabezas de consulta y 4 de clave-valor, `head_dim=256`, `attn_output_gate=true` y `partial_rotary_factor=0.25`. La torre de visión es la original de Qwen3.5-4B (24 capas, hidden 1024, intermedio 4096, salida 2560, 0,67 GB) y las embeddings están atadas al `lm_head` con forma `[248320, 2560]` (1,27 GB servidas como cabecera F16 en GPU).

No se aportan datos de entrenamiento (tokens, composición del corpus ni si hubo RLHF/DPO) en la model card. El proceso de cuantizacion sí está documentado: se compararon tres candidatos (`hq8_g32`, `hq8a8_g64`, `w8a8_g64`) frente al checkpoint BF16 con 4 prompts, 401 posiciones y 256 tokens de rollout codicioso, eligiendo `hq8_g32` por su menor error de pesos (0,4802 %, peor caso 0,4844 %), mayor similitud coseno (0,997777) y paridad del 100 % en el rollout en vivo `thinking_math`, con un sobrecoste de solo 0,23 GB frente a `hq8a8_g64`. La cuantizacion usa rotacion FWHT-32 antes de la cuantizacion afín de grupo 32, con activaciones en FP16 tanto en prefill como en decode.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat canonica (`chat_template.jinja` sincronizada con `tokenizer_config.json`).
- Modo de razonamiento tipo "thinking" y respuesta instructiva por defecto; ambos verificados en la model card.
- Comprension de imagenes (pipeline `image-text-to-text`) con la torre de vision de 24 capas, activable o desactivable (`--load-vision` / `--no-load-vision`, 0 B cuando esta desactivada).
- Function calling nativo: la card verifica una llamada exacta a `get_weather` y el turno de seguimiento.
- Flujos agenticos multi-paso mediante plantilla de chat y tool calling.
- Decodificacion especulativa nativa con borrador MTP de una capa (`d=0`, `d=1`, `d=2`), con tasas de aceptacion declaradas del 100 % (`35/35`) en `d=1` y 97,9 % (`47/48`) en `d=2`.
- Contexto largo verificado en recuperacion de aguja en pajar a 17.053 tokens (`COBALT-7391-ZETA`).
- Generacion de codigo: 18/20 tareas en una evaluacion propia (HumanEval 10/10, MBPP 8/10).

## Casos de uso

- Asistente de programacion local en Mac: el modelo resuelve tareas de codigo en Python (HumanEval 10/10 y MBPP 8/10 en la evaluacion del autor) y se ejecuta íntegramente en Apple Silicon con Metal 4, sin enviar codigo a la nube. Adecuado por la combinacion de 4,65B de parámetros, cuantizacion de 5,67 GiB y 99-133 tok/s de decode.
- Agente con acceso a herramientas en local: el soporte nativo de function calling verificado (`get_weather` con seguimiento correcto) permite orquestar flujos de varios pasos desde un runtime Swift, con estado en disco y sin dependencias de Python.
- Procesamiento de documentos con imagenes en el escritorio: el pipeline `image-text-to-text` con torre de vision de 24 capas y un coste de codificacion de 14,6 ms por imagen permite indexar capturas, diagramas o facturas en una aplicacion de escritorio con latencia baja.
- Analisis de repositorios o expedientes largos: con una recuperacion exacta de aguja a 17.053 tokens y un prefill de 5.200 tok/s, el modelo es util para preguntas y respuestas sobre ficheros o informes extensos donde el TTFT calido de 8 ms hace viable la conversacion iterativa.
- Servidor local multiusuario para un equipo pequeno: con concurrencia `B=4` rinde 215,6 tok/s agregados y 6,6 GiB de RSS a 24K de contexto, por lo que puede atender a unos pocos usuarios simultaneos en una unica maquina Apple de memoria unificada.
- Generacion de codigo asistida en un IDE que hable Swift/Objective-C: al ser un runtime nativo de Apple Silicon, puede incrustarse como libreria o proceso auxiliar en herramientas de desarrollo para macOS, evitando el empaquetado y los arranques lentos de servidores Python.
- Prototipado e investigacion de atencion lineal: la mezcla 3:1 de Gated DeltaNet y atencion completa con cuantizacion afín rotada es un caso de estudio reproducible para medir el impacto de la cuantizacion en modelos hibridos frente al profesor BF16.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones del autor en un Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM), no a benchmarks academicos estandarizados.

| Metrica | Resultado | Notas |
|---|---|---|
| Error relativo RMSE de pesos | 0,4802 % | Peor caso 0,4844 %; coseno medio 0,997777 |
| KL media en prompt | 0,019127 | Frente al checkpoint BF16; 4 prompts, 401 posiciones |
| Decode servidor (`f16` KV, `d=1` MTP) | 104,9-115,9 tok/s | Aceptacion MTP de 1,85-1,95 tok/paso |
| Decode CLI (`q4` KV, greedy) | 79,3 (`d=0`) / 123,2 (`d=1`) / 133,7 tok/s (`d=2`) | Paridad exacta con `d=0` |
| Prefill (`f16` KV) | 5.200,4 tok/s | Prompt de 10.406 tokens; 4.948,5 tok/s en texto no visto |
| TTFT | 34 ms en frio / 8 ms en calido | Cache de prefijo con 250x de acierto |
| Escalado por contexto (`f16` KV, `d=1`) | 111,2 / 105,7 / 102,0 / 99,2 tok/s | A ~513 / ~4,3k / ~8,2k / ~16,3k tokens |
| Concurrencia `B=4` | 215,6 tok/s agregados | 231,4 tok/s de decode total |
| Huella de memoria | 5,78-5,97 GiB CLI / 6,6 GiB RSS servidor | Servidor a 24K de contexto, `B=4`, con vision |
| Evaluacion de codigo | 18/20 (90 %) | HumanEval 10/10, MBPP 8/10 (20 tareas) |
| Needle-in-a-Haystack a 17.053 tokens | Exacto | Recupero `COBALT-7391-ZETA` |
| Torre de vision | 14,6 ms de codificacion | 0 B cuando esta desactivada; parches 16x16 |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM unificada: el paquete pesa 5,67 GiB en disco y la ejecucion medida consume 5,78-5,97 GiB en CLI y 6,6 GiB de RSS en servidor (a 24K de contexto y `B=4` con vision).
- GPU compatibles: el formato requiere el runtime Qwegn v0.57.1+ con Metal 4, es decir, exclusivamente Apple Silicon; no se mencionan GPU NVIDIA, AMD o Intel compatibles.
- Hardware de referencia medido: Apple M5 Max con 128 GB de memoria unificada. No se publican cifras en chips de gama inferior; la memoria necesaria (en torno a 6-7 GiB) cabe en cualquier Mac con 16 GB o mas de memoria unificada, aunque no hay mediciones que lo confirmen.
- Opciones de despliegue: solo Qwegn (servidor y CLI). No hay checkpoint GGUF, safetensors ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento: TTFT de 34 ms en frio y 8 ms con cache de prefijo calida; 5.200 tok/s de prefill; 99-133 tok/s de decode segun configuracion y nivel de especulacion; carga del modelo en CLI de 0,55-0,63 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y runtime | Rendimiento |
|---|---|---|---|---|---|
| **OCC-4B-QWP_8** | 4,65B (trunk de texto) | No disponible (probado a 17k) | Apache-2.0 | QWP1 plano, solo Qwegn / Apple Silicon | 105-134 tok/s en M5 Max; 18/20 en codigo; KL 0,019 frente al BF16 |
| `occ-ai/OCC-4B` (profesor BF16) | No disponible en la informacion | No disponible | Apache-2.0 | Checkpoint BF16 | Es la referencia de fidelidad; el paquete cuantizado mantiene coseno 0,997777 |
| `Qwen/Qwen3.5-4B` | ~4B | No disponible | Apache-2.0 | Ecosistema Python (transformers) | No disponible en la informacion |
| `hq8a8_g64` (candidato descartado del mismo autor) | 4,65B | No disponible | Apache-2.0 | QWP1 de 5,862 GB | RMSE 0,5472 %; solo 4,7 % en live Metal `thinking_math`; 79,8 / 105,0 tok/s |

## Limitaciones y advertencias

- Bloqueo de ecosistema: el formato `QWP1` solo lo lee Qwegn v0.57.1 o superior sobre Apple Silicon con Metal 4. Es inutilizable con transformers, vLLM, llama.cpp, Ollama o TGI, por lo que no se puede desplegar en servidores Linux con GPU NVIDIA.
- No se declaran los idiomas soportados ni la longitud maxima de contexto; los 17.053 tokens de la prueba de aguja no garantizan ese limite como contexto oficial.
- La cuantizacion introduce un error de pesos del 0,4802 % y una KL media de 0,019127 frente al profesor BF16; en tareas muy sensibles a la precision numerica puede haber divergencias no medidas por el autor.
- Los datos de codigo (18/20) y las metricas de rendimiento provienen de la evaluacion propia del autor con conjuntos reducidos (20 tareas, 4 prompts de fidelidad), no de suites publicas estandarizadas. No hay MMLU, GSM8K ni otros benchmarks generales.
- El campo `chat_template` de `tokenizer_config.json` fue modificado respecto al repositorio original para sincronizarlo con `chat_template.jinja`; conviene revisar el comportamiento de la plantilla si se compara con el modelo base.
- El modelo hereda los sesgos y el riesgo de alucinacion de `Qwen3.5-4B` y del ajuste agente `occ-ai/OCC-4B`; no hay evaluaciones de seguridad publicadas.
- Documentacion incompleta: no se describen datos de entrenamiento, alineacion (RLHF/DPO), limites de uso ni evaluacion en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero cualquier redistribucion debe conservar los avisos de copyright de los modelos originales (Qwen y occ-ai).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwegnai/OCC-4B-QWP_8
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime Qwegn: https://github.com/qwegnai/qwegn
- Revision del modelo base: `4dcad63aff62cb87d86f5c7c7899cd438f95db53`
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.

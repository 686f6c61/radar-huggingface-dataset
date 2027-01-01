# XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3

## Resumen
NemoChonk Nano 95B-A7B Native INT3 es un empaquetado cuantizado del modelo multimodal NemoChonk Nano (Mistral 5 Nano 95B-A7B) creado por XeWay, un motor de inferencia local orientado a GPU Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic. El modelo es un transformer MoE de arquitectura Mixtral-esque con 40 bloques troncales, 512 expertos enrutados con 10 activos por token y un bloque MTP adicional para decodificación especulativa, con visión nativa Pixtral.

Esta variante concreta aplica una cuantización mixta: mantiene en MXFP4 sin pérdida el bloque MTP 40 y cuatro capas MoE de frontera (`blk.3, 4, 36, 37`), cuantiza las 24 capas MoE intermedias con AutoRound3 de 3,25 bpw (MSE-clipped + least-squares affine, con -31% a -39% de MSE frente a RTN min-max), conserva todas las proyecciones gated-delta en AutoRoundG64Rot128 y pre-empaqueta 190 matrices densas, embedding y head en Q8_0. El resultado es un paquete autocontenido de 47,7 GB (44,5 GiB) que cabe en dos tarjetas Intel Arc Pro B70 de 32 GB cada una, con 131.072 tokens de contexto soportados y decodificación a ~82-84 tokens/s.

Su relevancia radica en demostrar inferencia multimodal MoE de 95B parámetros (7B activos) en hardware de consumo profesional, empleando un formato nativo propietario (XeWay Native) con API compatible con estándares de facto para facilitar su integración en stacks existentes. La licencia Mistral 5 Ecosystem Open Weight impone las restricciones habituales de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas híbridas gated-delta y bloque MTP; vision nativa Pixtral |
| Parametros totales | 95B (denominacion del modelo base) |
| Parametros activos | ~7B (10 expertos activos de 512, 40 bloques troncales) |
| Longitud de contexto | 131.072 tokens (`--max-context 131072`) |
| Tipos de cuantizacion | Mixta: MXFP4 sin perdida (MTP + 4 capas frontera), AutoRound3 3,25 bpw (24 capas MoE centrales), AutoRoundG64Rot128 4,25 bpw (gated-delta), Q8_0 (densas/embedding/head), BF16/F32 exactos (norms, routers, biases, conv1d, hyper-connection) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | XeWay Native pack (`xeway_model.json`, `tensors.bin`, `vision.bin`); tokenizer convertido desde `tekken.json` (tekken-num3, 262.144 vocabulario, 532.391 merges) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixtral-style sparse MoE con 40 bloques troncales en los que cada token activa 10 de 512 expertos enrutados, complementada con un bloque MTP (multi-token prediction) que facilita la decodificacion especulativa (acceptance medida de 49,8%-50,3% sobre bloque 40 en MXFP4 sin perdida). Ademas de las capas MoE, el modelo incorpora 224 proyecciones lineales gated-delta (lineae attention hibrida) y vision nativa Pixtral servida como store separado (`vision.bin`, 277 tensores, 3.339.243.520 B).

El entrenamiento original corresponde a Mistral 5 Nano 95B-A7B, sobre el que este repositorio aplica solo post-procesado de cuantizacion. La cadena de derivacion es: `mistralai/NemoChonk-Nano-95B-A7B-Preview` → `urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound` (rev `0014ce4321ab80f8347e16149e6bddeae0a8c6de`) → este pack INT3. No se dispone de informacion sobre dataset de entrenamiento, tokens vistos, ni si hubo RLHF/DPO en la model card proporcionada; estos datos figuran como no disponibles.

Los detalles tecnicos de cuantizacion si estan documentados: AutoRound3 usa clipping optimo en MSE mas affine least-squares en grupos de 128, con 52 B por 128 valores (3,25 bpw); AutoRoundG64Rot128 aplica cuantizacion simetrica grupo-64 con rotacion H128 a 4,25 bpw; Q8_0 pre-empaquetado permite `nc_embed_q8_0` residente en GPU, reduciendo el tiempo de carga de 180 s a 82 s.

## Capacidades
- Generacion de texto autoregresiva con decodificacion especulativa habilitada mediante el bloque MTP.
- Razonamiento de multiples pasos con modo thinking (`reasoning_effort` controlable, con caveat documentado sobre tool calling con `reasoning_effort=none`→`low`).
- Vision image-text-to-text nativa Pixtral: descripcion de imagenes, multiples imagenes concurrentes, peticiones simultaneas texto+imagen (0,79 s wall en prueba concurrente).
- Tool calling / function calling en formato `[TOOL_CALLS]`: medido 23/40 en tier INT3, con 17/40 que emitieron texto breve de razonamiento tras `[TOOL_CALLS]` bajo `reasoning_effort=none`→`low` (para tool calling estricto se recomienda el tier MXFP4 con 40/40).
- Contexto largo hasta 131.072 tokens con needles verificados a 8K/32K/120K.
- Salida estricta JSON schema y streaming SSE.
- API compatible con OpenAI (`/v1/...`) y Anthropic (`/v1/messages`).
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: con 131.072 tokens de contexto y multimodalidad nativa Pixtral, el modelo puede gestionar conversaciones multi-turno largas donde el cliente adjunte capturas o documentos escaneados, manteniendo el hilo completo sin truncamiento.
- Agentes autonomos y pipelines multi-paso: soporta tool calling y modo thinking; util para orquestacion de tareas con planificacion explicita, aunque en este tier INT3 el tool calling estricto debe validarse (23/40 medidos) y el tier MXFP4 es la opcion recomendada para fiabilidad.
- Procesamiento documental multimodal: OCR asistido, extraccion estructurada con salida JSON schema estricta, verificacion visual de formularios o tickets, apropiado porque combina vision Pixtral con salida JSON y contexto largo.
- Asistencia de codigo en IDE local: los 7B activos permiten latencias razonables en dos Arc Pro B70 (84 tok/s por chat c=1), con contexto de 120K needles exactos para repositorios medianos y tool calling para invocar acciones del editor.
- Despliegue on-premise en entornos con privacidad estricta: las GPUs Intel Arc Alchemist/Battlemage son hardware disponible en estaciones de trabajo y servidores; el modelo se ejecuta localmente via XeWay con API compatible OpenAI/Anthropic, evitando dependencias cloud.
- Analisis de imagenes en flujo concurrente (bachillerato de tickets/inspecciones): la prueba concurrente texto+imagen en 0,79 s wall sugiere idoneidad para pipelines de clasificacion visual con carga simultanea.
- Evaluacion de motores de inferencia alternativos: el pack sirve como referencia reproducible (SHA-256 publicados) para benchmarking de XeWay frente a llama.cpp/vLLM sobre mismo modelo y precision, dado el detalle tecnico de mediciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los datos medidos disponibles son de caracter operativo:

| Prueba | Resultado |
|---|---|
| Carga y arranque del servidor (2× Arc Pro B70 32 GB, `--layer-split 21`, `--max-context 131072`, `parallel 2`, `--spec 3`, vision `gpu: false`) | 82,04 s; VRAM 24,6 + 24,1 GiB = 48,7 GiB (-8,9 GiB vs MXFP4) |
| Suite basica + ladder de contexto + frontera | 9/9 PASS: short math `391` (2× identico), SSE stream, JSON schema estricto, Anthropic `/v1/messages`, needles 8K/32K/120K exactos (117.671 tok en 52,3 s), over-limit 139K → HTTP 400 |
| Vision nativa Pixtral | 3/3 PASS: single red, multi red+blue, concurrent text+image (0,79 s wall) |
| Calidad greedy determinista (`q0..q8`) | 9/9 PASS (paridad 100% con MXFP4 sin perdida) |
| Decode (4 prompts escritura × 512 tok, thinking off, temp 0, 2 repeticiones) | c=1: 81,6 tok/s agregado / 84,1 tok/s por chat (rep 1: 82,3 / 84,9); c=2: 82,2 tok/s agregado / 42,6 tok/s por chat |
| MTP acceptance | 49,8%-50,3% |
| Tool calling (`qual.py tools`, 40 llamadas) | 23/40 (17 emitieron texto thinking tras `[TOOL_CALLS]` bajo `reasoning_effort=none`→`low`) |
| Pares 4/6/8 tarjetas, Alchemist, hardware de menos VRAM y probe de calidad completo de 24 preguntas | no medidos |

## Requisitos de hardware
- VRAM estimada: ~48,7 GiB en configuracion medida (24,6 + 24,1 GiB en 2× Arc Pro B70 32 GB) con vision dynamic staging (`gpu: false`). Requiere al menos 2 tarjetas de 32 GB para el despliegue probado; 48,7 GiB totales con `--layer-split 21`.
- GPU recomendadas: 2× Intel Arc Pro B70 32 GB (Battlemage) — configuracion medida y verificada. Compatibilidad documentada con Intel Arc Alchemist y Battlemage en general, pero sin medidas publicadas en estos casos.
- GPU consumer: no disponible confirmacion — un solo Arc A770 (16 GB) o similar no tiene capacidad para 44,5 GiB de pesos; configuraciones de 4/6/8 tarjetas no fueron medidas.
- RAM del sistema: 91,7 GiB de RAM reportada como disponible en el entorno de medida; no hay minimo especificado.
- Almacenamiento: NVMe local con sistema de ficheros ext2/ext3 (conviene por tamano de pack: 92,9 GB de repo, ~47,7 GB de pack descargado).
- Opciones de despliegue: exclusivamente XeWay (`release/xeway-2.0.0`, `-DXEWAY_INTEL_ONLY=ON`), con CLI `xeway get nemochonk-autoround-native INT3` y `xeway start xeway-nemochonk-autoround-native-int3`, o seleccion desde TUI. Este formato nativo no es directamente consumible por llama.cpp, Ollama, vLLM ni TGI; no disponible conversion documentada.
- Latencia/throughput: 84,1 tok/s por chat a concurrencia 1 y 42,6 tok/s por chat a concurrencia 2 (agregado 81,6-82,2 tok/s); cache de contexto con needles de 117.671 tokens en 52,3 s.

## Comparativa con modelos similares
Los tiers hermanos del mismo proyecto son la comparativa mas directa y disponible:

| Modelo | Parametros | Contexto | Cuantizacion expertos | Tamano pack | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|---|
| XeWay INT3 (este) | 95B totales / ~7B activos | 131.072 | Mixta: MXFP4 (MTP + 4 capas frontera), AutoRound3 3,25 bpw (24 capas) | 47,7 GB (44,5 GiB) | Mistral 5 Ecosystem Open Weight | c=1 84,1 tok/s por chat; tool calling 23/40 |
| XeWay MXFP4 (primario) | 95B / ~7B | 131.072 | MXFP4 sin perdida (29 capas incluido MTP) | 57,4 GB (53,5 GiB) | Mistral 5 Ecosystem Open Weight | ~8,9 GiB mas VRAM; tool calling 40/40 (recomendado para tool calling estricto) |
| XeWay INT2 | 95B / ~7B | 131.072 | Mixta: MXFP4 (MTP), AutoRound3 (4 frontera + 6 down `*E`), AutoRound2 2,25 bpw | 37,7 GB (35,1 GiB) | Mistral 5 Ecosystem Open Weight | no medido en model card |

Otras alternativas de la misma categoria (MoE ~95B con vision y contexto largo, cuantizables para consumo) no aparecen evaluadas en la informacion proporcionada; no disponible.

## Limitaciones y advertencias
- Tool calling degradado respecto al tier MXFP4: 23/40 frente a 40/40 en `qual.py tools`; 17/40 emitieron texto de razonamiento tras `[TOOL_CALLS]` bajo `reasoning_effort=none`→`low`. Para uso en produccion con tool calling estricto se recomienda el pack MXFP4.
- La cuantizacion AutoRound3 a 3,25 bpw introduce perdida controlada (-31% a -39% MSE frente a RTN naive); no es "sin perdida" en el sentido de MXFP4. La paridad 9/9 en la prueba greedy determinista no garantiza paridad global; el probe completo de 24 preguntas no fue medido.
- Dependencia de hardware Intel: el pack solo es ejecutable con XeWay sobre GPU Intel Arc. Sin driver/engine compatible no es utilizable; no hay rutas oficiales a llama.cpp, vLLM, Ollama o TGI.
- Compatibilidad con Alchemist, pares de 4/6/8 tarjetas y hardware de menor VRAM no verificada; comportamiento en entornos con menos de 48 GiB de VRAM no documentado.
- Limitaciones de idioma: no disponible informacion sobre cobertura multilingue (el modelo base seria multilingue, pero no hay datos verificables aqui).
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia open source estandar; restricciones de uso comercial y condiciones de redistribucion deben consultarse en el enlace `LICENSE.md` del repo base antes de usar en produccion.
- Sesgos y alucinaciones heredados del modelo base: no cuantificados en la model card; sin datos de evaluacion de sesgo ni de tasas de alucinacion.
- Dependencia de dynamic vision staging (`gpu: false` en medida de referencia): la vision no esta residente en GPU en esa configuracion, lo que introduce un paso de staging hacia VRAM antes de la primera peticion de vision.
- Tiempo de carga alto: 82 s con Q8_0 pre-empaquetado (frente a 180 s sin esa optimizacion); relevante para escenarios de arranque frecuente.
- Repo sin descargas ni feedback comunitario (0 descargas, 1 like al consultar); el modelo se ha publicado en 2026-12-28, por lo que la validacion por terceros es escasa.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3
- Tier primario MXFP4: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-MXFP4
- Tier INT2: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base cuantizado intermedio: https://huggingface.co/urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound
- Repositorio del motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md

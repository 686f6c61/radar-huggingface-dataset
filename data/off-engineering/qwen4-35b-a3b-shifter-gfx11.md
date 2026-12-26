# off-engineering/Qwen4-35B-A3B-shifter-gfx11

## Resumen

Qwen4-35B-A3B-shifter-gfx11 es una compilacion de checkpoints cuantizados en EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario off-engineering y optimizada para el runtime pure-Vulkan shifter-gfx11 (fork de busterwood/shifter-780m). El objetivo no es otro que ejecutar un modelo MoE de 35.000 millones de parametros en APUs AMD RDNA3/3.5 con 24-32 GB de memoria unificada, donde la limitacion real es el ancho de banda de memoria compartida, no la velocidad de computo de la GPU.

El checkpoint principal es Q2-PRO, con un presupuesto medio de 2,0-3,0 bits por peso (2,50 bpw de media en expertos, 12,72 GiB residentes en el motor), que permite 4 slots de 192K tokens en 32 GB o 4 slots de 128K con un tope simulado de 17,5 GiB. El autor documenta cifras verificadas en un Ryzen AI 9 HX 370 con Radeon 890M a 35 W: 62,9 tok/s en decodificacion de un slot, 1.067 tok/s de prefill en frio, y 77,33 % en MMLU-300 junto a 97,0 % en GSM8K-100.

La relevancia immediata reside en el hardware asequible: estos checkpoints no cargan en llama.cpp estandar (no son GGUF) ni ExLlamaV3 aprovecha la ruta LUT3/router/KV-Q4 del fork, por lo que el modelo solo es util en ese runtime especifico. El resto de tags (agentic, tool calling, vision via mmproj) indican el foco en agentes de codigo locales sobre GPU integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), formato EXL3 con overlay |
| Parametros totales | 35B (segun nombre del repositorio y base Qwen4-35B-A3B; no verificado) |
| Parametros activos | 3B (segun sufijo A3B del nombre; no verificado) |
| Longitud de contexto | Hasta 256K por slot (verificado en 32 GB; 260K en pruebas de aguja); 4 x 192K en 32 GB; 4 x 128K en 24 GB simulado |
| Tipos de cuantizacion | EXL3: Q2-PRO (top-12 capas 3,0 bpw, mid-16 2,5 bpw, bottom-12 2,0 bpw; expertos 2,50 bpw media, dense/attention/shared 7 bpw, head 4, MTP 3, vision 6, embedding 6). Legacy: hybrid 3,0/2,5 bpw (28x3,0 + 12x2,5) |
| Idiomas soportados | Ingles (en), espanol (es) segun la model card |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (.safetensors) + binarios overlay (lut3g64-v2.bin, e5_routers_top6_z8.bin) + mmproj GGUF (mmproj-Qwen4-35B-A3B-BF16.gguf) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano total del repo | 30,8 GB |
| Checkpoint principal (q2pro-2bpw) | 12,88 GiB safetensors (12,54 GiB shards + 0,34 GiB MTP); 12,72 GiB residentes |
| Checkpoint legacy (raiz) | 14,03 GiB residentes |
| Shards principales | model-00001-of-00002.safetensors (8.519.397.251 B), model-00002-of-00002.safetensors (4.944.104.007 B), mtp3.safetensors (365.765.744 B) |
| Overlay LUT3 | lut3g64-v2.bin (557 MiB) |
| Overlay routers | e5_routers_top6_z8.bin (40 MiB) |
| Descargas / likes | 1.458 descargas, 0 likes |
| Fecha de creacion | 22 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) de 35B parametros totales con 3B activos por token (inferido del identificador; no hay model card detallada de Qwen4-35B-A3B en la informacion proporcionada). La cuantizacion aplica EXL3 sobre el maestro BF16 con tasas sensibles por capa: las 12 capas superiores de mayor sensibilidad se mantienen a 3,0 bpw, las 16 intermedias a 2,5 bpw y las 12 inferiores a 2,0 bpw, mientras que atencion, expertos compartidos y capas densas permanecen a 7 bpw.

Sobre esa base se anaden dos overlays: lut3g64-v2.bin (copias densas en LUT3-G64 para decodificacion) y e5_routers_top6_z8.bin (routers destilados top-6 que preservan la masa original top-8). El checkpoint MTP (mtp3-q2pro-ft) es una re-destilacion en warm-start de 17 tensores F16/BF16 contra los hidden states generados por el motor real de HX 370, manteniendo verificacion exacta en decodificacion especulativa.

El runtime shifter-gfx11 aporta rutas especificas: KV/QSA paginado disperso en Q4 (7.040 B por token, 256K ~ 1,72 GiB), tope de pool QSA top-128, ruta ascendente HC en INT4, vision INT8 bajo demanda, reutilizacion de prefijos y sesiones por bloque, guardia en vivo de heap/host y batching continuo multi-slot con maximo 4 slots activos. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO sobre el modelo base.

## Capacidades

- Generacion de texto en ingles y espanol (unico par de idiomas declarado en la model card).
- Razonamiento y matematicas: 97,0 % en GSM8K-100 y 77,33 % en MMLU-300 en la configuracion Q2-PRO.
- Soporte de tool calling y function calling: 45/45 casos de formato y malformidad a 16K, y 22/22 en suite agentica; probado con tool XML sin procesar, con una derivacion de etiqueta documentada a 260K.
- Agentes multi-paso: suite agentica de 22 casos superada al 100 %; foco declarado en agentes locales de codigo y tool-calling.
- Decodificacion especulativa con MTP3 (mtp3-q2pro-ft) con verificacion exacta; verificacion multi-slot medida a 100 % de aceptacion condicional.
- Ventana de contexto larga: 7/7 needles con multi-hop a 32K, 64K, 98K, 130K y 260K.
- Capacidad de vision: el repositorio incluye mmproj-Qwen4-35B-A3B-BF16.gguf (vision a 6 bpw en el cuantizado, INT8 bajo demanda en runtime).
- Multi-sesion y reutilizacion de cache: aislamiento de cache 2/2 y aislamiento concurrente 2/2; perfiles simultaneos de 4 x 192K en 32 GB.
- No consta thinking mode explicito ni capacidades de audio en la informacion proporcionada.

## Casos de uso

- Agente de codigo local en portatil con APU AMD: el checkpoint Q2-PRO ocupa 12,72 GiB residentes y cabe en 32 GB de memoria unificada, permitiendo un bucle de tool-calling con 192K de contexto por slot, adecuado para edicion asistida en un Ryzen AI 9 HX 370 a 35 W sin GPU dedicada.
- Tool calling en pipelines de automatizacion: la suite de 45/45 en formatos y 22/22 agentica valida el modelo para orquestar llamadas a funciones (leer archivos, ejecutar comandos, llamar APIs) desde un runtime Vulkan local.
- Razonamiento matematico y QA supervisado: 82,25 % combinado en MMLU-300 + GSM8K-100 (329/400) en un modelo de 12,72 GiB, suficiente para asistentes tecnicos que necesitan resolver problemas aritmeticos de varios pasos con trazabilidad de formato.
- Servir varios usuarios concurrentes en una APU: el batching continuo multi-slot (hasta 4 slots) con 4 x 192K en 32 GB o 4 x 128K con cap de 17,5 GiB eleva la decodificacion agregada a 88,7 tok/s, idoneo para un equipo pequeno compartiendo un mismo host.
- Analisis de documentos largos (hasta 260K tokens verificados en needles): util para revision de contratos, resumen de repositorios o extraccion de informacion de manuales tecnicos con contexto multi-hop.
- Evaluacion de cuantizaciones extremas en investigacion: Q2-PRO demuestra un esquema de tasas sensibles por capa (3,0/2,5/2,0 bpw) que mantiene paridad de calidad con el legacy 3,0/2,5 bpw a menor huella (12,72 vs 14,03 GiB), util como referencia metodologica.
- Despliegue en 24 GB simulando 17,5 GiB: los perfiles 1 x 256K y 4 x 128K permiten planificar servidores modestos de memoria antes de disponer de hardware real, ya que el autor no ha validado 16 GB mas alla de una simulacion experimental de 12 GiB con un unico slot de 8K.

## Benchmarks y rendimiento

Mediciones del autor en Ryzen AI 9 HX 370 / Radeon 890M (gfx1150), 32 GB, 35 W, con Q2-PRO + mtp3-q2pro-ft:

| Metrica | Resultado |
|---|---|
| Decodificacion 1 slot (codigo / prosa / copia) | 62,9 / 54,8 / 104,8 tok/s |
| Prefill en frio (4K / 16K / 32K) | 986 / 1.067 / 1.065 tok/s |
| Decodificacion agregada multislot (B=2/3/4) | 63,8 / 78,6 / 88,7 tok/s |
| Verificacion especulativa multislot (100 % aceptacion) | 104,0 / 109,6 / 112,4 tok/s (B2K2 / B2K3 / B4K1; condicional) |
| MMLU-300 | 77,33 % (232/300) |
| GSM8K-100 | 97,0 % (97/100) |
| Combinado MMLU+GSM8K | 82,25 % (329/400) |
| Suite agentica | 22/22 |
| Agujas de contexto largo | 7/7 needles + multi-hop a 32K, 64K, 98K, 130K, 260K |
| Formatos / malformidad a 16K | 45/45 (9 casos x 5 profundidades) |
| Sesion profunda / cache / concurrencia | 5/5 checkpoints, aislamiento de cache 2/2, aislamiento concurrente 2/2 |

Checkpoint legacy qwen4-e1-smooth12 (raiz, 14,03 GiB residentes):

| Metrica | Resultado |
|---|---|
| Decodificacion 1 slot (codigo / prosa / copia) | 63,8 / 56,3 / 107,8 tok/s |
| Prefill en frio (4K / 16K / 32K) | 960 / 1.060 / 1.059 tok/s |
| MMLU-300 | 78,0 % (234/300) |
| GSM8K-100 | 96,0 % (96/100) |

Caveat del autor: la evidencia de calidad es una muestra pequena (300 preguntas MMLU, 100 de GSM8K, masa agentica de 22 casos); los intervalos de confianza al 95 % se solapan con shifter-780m original y con llama.cpp. No se han publicado resultados de benchmarks de Qwen4-35B-A3B original en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM unificada: 12,72 GiB residentes para Q2-PRO; 14,03 GiB para el legacy; 1,72 GiB adicionales de KV+QSA a 256K; heap device-local de 20,67 GiB en los tests de 32 GB.
- GPU objetivo: APUs AMD RDNA3/RDNA3.5 con memoria unificada de 24-32 GB. Verificado en Radeon 890M (gfx1150).
- Pendiente de validar por el autor: Radeon 780M (gfx1103), Strix Halo / 8060S (gfx1151), hardware real de 24 GB y 16 GB.
- 16 GB: solo simulacion experimental con tope de 12 GiB, chunk=512 y un unico slot de 8K; el autor indica que 24 GB es el suelo practico.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles en la informacion proporcionada; el checkpoint no es compatible con llama.cpp estandar ni aprovechable por ExLlamaV3, por lo que el unico runtime documentado es shifter-gfx11.
- Opciones de despliegue: shifter-gfx11 (fork pure-Vulkan de busterwood/shifter-780m) es el unico runtime compatible documentado. No se indica soporte en vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 62,9 tok/s de decodificacion para un slot en codigo (HX 370 a 35 W); 986-1.067 tok/s de prefill en frio entre 4K y 32K; 63,8-88,7 tok/s agregados con 2-4 slots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-shifter-gfx11 (Q2-PRO) | 35B totales / 3B activos (no verificado) | Hasta 256K por slot; 4 x 192K en 32 GB | MMLU-300 77,33 %; GSM8K-100 97,0 %; 62,9 tok/s single-slot en 890M | Apache 2.0 | Hugging Face, EXL3, requiere shifter-gfx11 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face, pesos BF16 |
| busterwood/shifter-780m (runtime/base) | No aplica (es el runtime base) | No disponible | Paridad de calidad dentro del ruido con Q2-PRO | No disponible | GitHub |
| llama.cpp (runtime generico) | No aplica | No disponible | No soporta este checkpoint (no es GGUF) | No disponible | GitHub |

No hay modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime: shifter-gfx11 es un fork pure-Vulkan; llama.cpp estandar no puede cargar el checkpoint (no es GGUF) y ExLlamaV3 no usa las rutas LUT3, router ni KV-Q4 del fork. No hay fallback documentado.
- Tamano real no verificado: el recuento de parametros de Hugging Face esta sin verificar y no debe inferirse el tamano de pesos ni la VRAM a partir de el; las cifras de 35B/3B provienen del identificador y del nombre del modelo base.
- Evidencia de calidad limitada: 300 preguntas MMLU, 100 de GSM8K, 22 casos agenticos y suites de contexto/formato/sesion; los IC al 95 % solapan con el baseline legacy y con llama.cpp segun el propio autor.
- Cobertura de hardware incompleta: solo validado en Radeon 890M (gfx1150). Radeon 780M (gfx1103), Strix Halo (gfx1151), 24 GB reales y 16 GB no estan validados; 16 GB es solo simulacion con 12 GiB, chunk=512 y un slot de 8K.
- Deriva de formato: el autor documenta una derivacion de etiqueta en tool XML sin procesar a 260K en el slot completo; en 16K el pasa 45/45.
- Riesgo de alucinacion y sesgos: no hay informacion sobre sesgos, filtros de seguridad ni evaluacion de alucinaciones en la model card.
- Idiomas: solo ingles y espanol declarados; no se documenta rendimiento en catalan, gallego, euskera u otros idiomas.
- Licencia Apache 2.0 heredada del modelo base; no se anaden restricciones adicionales en la model card, pero el uso comercial depende tambien de las condiciones del modelo Qwen4-35B-A3B original.
- Validez temporal: el repositorio se creo el 22 de diciembre de 2026 y se actualizo el 24; el modelo base Qwen4-35B-A3B es reciente y su documentacion completa no aparece en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime shifter-gfx11: https://github.com/noguerol/shifter-gfx11
- Runtime base shifter-780m: https://github.com/busterwood/shifter-780m
- Benchmarks del runtime: https://github.com/noguerol/shifter-gfx11/blob/main/docs/BENCHMARKS.md
- Evaluaciones: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11/blob/main/evals/README.md
- Banner del repositorio: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11/resolve/main/off-shifter-gfx11-banner-1200.png

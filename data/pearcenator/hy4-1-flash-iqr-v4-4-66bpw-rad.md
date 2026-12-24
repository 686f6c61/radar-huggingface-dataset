# Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD

## Resumen

Hy4.1-flash-IQR-V4-4.66bpw-RAD es una cuantizacion de precisión mixta (4,66 bits por peso) del modelo base tencent/Hy4.1-flash, publicada por el usuario Pearcenator en un contenedor del runtime Radiance. No es un modelo entrenado desde cero, sino un empaquetado calibrado con GPTQ y la tecnica IQR-V4 del autor, pensado para servir el modelo en un nodo concreto: 4 GPU AMD Radeon AI PRO R9700 (128 GiB totales, arquitectura gfx1201, ROCm 7.2) con paralelismo tensorial TP4 y decodificacion especulativa DFly2.1.

El paquete pesa unos 155 GiB (repo de 165,4 GB) y su interes practico es demostrar que el trunk BF16 de Hy4.1-flash puede comprimirse a 4,66 bpw con una degradacion de KL limitada (0,07444 de KL media frente a referencia BF16) manteniendo ventanas de 524.288 tokens y caches KV en i8. Incluye calibracion sobre 797.923 tokens y 440 documentos, con tablas Engram en fp8_e4m3 y atencion MLA con attn_kv_a en BF16.

La relevancia es acotada: es un artefacto de investigacion de un solo autor, con cero descargas y cero likes en el momento de la fecha de publicacion, y su uso exige el runtime Radiance y hardware AMD especifico. Sirve como referencia de cuantizacion reproducible y de configuracion de servicio, no como distribucion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion MLA (attn_kv_a) y tablas Engram; cuantizacion IQR-V4 sobre runtime Radiance (no se detalla el esquema completo en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (max-model-len de la configuracion de referencia) |
| Tipos de cuantizacion | Contenedor de precisión mixta de 4,66 bpw: u4 (capas 1-5), u4/u5 (capas 6-24 y 40), u5 (capas 25-26 y 41), u5/u6 (capas 27-39), tcq=16 con tcq_code=mad; columna vertebral i8 g128 fwht128; BF16 para blk.0, attn_kv_a, routers, norms, IHC, proyecciones de vision y Engram; tablas Engram en fp8_e4m3 |
| Idiomas soportados | no disponible (el conjunto de calibracion incluye CJK, code, reasoning, prosa, HTML/SVG y tool/JSON) |
| Licencia | other |
| Formato de pesos | Contenedor Radiance (.rad) de unos 155 GiB; repo de 165,4 GB |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4.1-flash, revisión 0db369642c550cab91645d0c4a6bc1739da2ac0c, del que esta ficha no dispone de ficha tecnica detallada. Por las referencias de la model card, la arquitectura emplea atencion MLA (con tensor attn_kv_a), tablas Engram en cuatro capas (1, 11, 21 y 31, con 12 claves I64 cada una) y una torre de vision. Los autores de la cuantizacion mencionan routers, norms, IHC y proyecciones de vision y Engram como componentes que se conservan en BF16 para no degradar la calidad.

El proceso de cuantizacion es una pasada unica (oneshot) guiada por GPTQ y la receta IQR-V4 del autor, con una asignacion heterogenea de bits por capa: u4 en las primeras capas, u4/u5 en el cuerpo intermedio, u5 en capas concretas y u5/u6 en las capas 27-39. La calibracion cubre 797.923 tokens de 440 documentos (codigo, razonamiento, prosa, HTML/SVG, CJK, tool/JSON), con las comprobaciones NO_CALIB_COUNT=0 y radiance.rtn-without-calib=0, es decir, sin modulos cuantizados por round-to-nearest sin calibracion.

La evaluacion de calidad se midio como divergencia KL frente a una referencia hy41-flash-bf16-e4m3-ref.rad sobre 69.444 posiciones retenidas de 61 documentos. Con 4,66 bpw y cache KV en i8 la KL media global es 0,07444 (mediana 0,00173) y la KL media sobre posiciones estables (BF16-SELF < 0,01, el 78,5% de las posiciones) es 0,01034; para comparar, la BF16-SELF entre seqs=1 y seqs=4 da una KL media de 0,05297, lo que contextualiza la magnitud de la perdida.

## Capacidades

- Generacion de texto y prosa: el conjunto de calibracion y los perfiles de BetterBench incluyen prosa y chat.
- Razonamiento y matematicas: medidos en el benchmark del autor en categorias separadas de reasoning y math.
- Generacion y edicion de codigo: perfiles de decode para code y file_edit en BetterBench.
- Salida estructurada: el conjunto de calibracion incluye tool/JSON y el benchmark mide json de forma independiente.
- Capacidades de vision: la configuracion conserva una torre de vision (vision-tower-placement: ram) en BF16.
- Tablas Engram: mecanismo de memoria/recuperacion de tokens con tablas fp8_e4m3 en las capas 1, 11, 21 y 31.
- Soporte de contextos muy largos: 524.288 tokens con cache KV i8 y cache de prefijos de 65.536 MiB.
- Decodificacion especulativa: DFly2.1 con 4 tokens especulativos, draft-window fixed y draft-coupling activado.
- Soporte de concurrencia: hasta 16 secuencias simultaneas con expert_tiered.

No se confirma en la informacion disponible si el modelo soporta tool calling a nivel de plantilla, modo de razonamiento explicito ni audio.

## Casos de uso

- Servicio de chat y asistencia multi-turno en AMD: con 524.288 tokens de contexto, caches KV en i8 y cache de prefijos de 64 GiB en host, permite conversaciones largas sin reenviar historial completo; el perfil chat mide 158,5 tok/s de decode en el nodo de referencia.
- Generacion de codigo en entornos con estandarizacion AMD/ROCm: el perfil code alcanza 173,3 tok/s y el modelo soporta salida JSON, lo que facilita integrarlo en pipelines de edicion de ficheros y herramientas internas.
- Edicion automatizada de ficheros: la categoria file_edit (187,2 tok/s) y la salida JSON lo hacen util en agentes que aplican parches o transformaciones de codigo.
- Razonamiento y matematicas en batch: 196,3 tok/s en math y concurrencia de 8 secuencias a 446,7 tok/s agregados permiten procesar lotes de problemas con buena amortizacion.
- Resumen de documentos largos (hasta 512K tokens): el contexto de 524.288 tokens y el prefill en frio de 4.766 tok/s a 64K permiten resumir informes o libros completos en una sola pasada.
- Analisis de imagenes con texto largo: la torre de vision cargada en RAM y el contexto extendido permiten tareas de document understanding con descripciones extensas.
- Investigacion en cuantizacion: la receta, el script de tablas Engram y las metricas KLD sirven como caso reproducible para estudiar precision mixta en modelos MLA con tablas Engram.
- Evaluacion de infraestructura de inferencia: el paquete incluye configuracion completa de serving (TP4, expert_tiered, prefijo, especulacion), util para medir rendimiento real en Radeon R9700.

## Benchmarks y rendimiento

Datos publicados por el autor en BetterBench 26.12.2.2 (20 pasadas, 4x R9700 a 210 W y -70 mV), con max-model-len 524.288, max-num-seqs 16, placement expert_tiered, KV en i8, 4 tokens especulativos y host-pool de 24.576 MiB:

| Metrica | Valor |
|---|---|
| Decode ponderado | 168,8 tok/s |
| Decode por categoria | code 173,3; reasoning 149,3; math 196,3; json 187,4; file_edit 187,2; summarization 191,9; prose 139,2; chat 158,5 |
| Latencia de actualizacion | p50 16,6 ms; p99 17,2 ms |
| TTFT p50 | 49 ms |
| Prefill en frio (64K headline) | 4.766 tok/s (32K 4.918; 16K 5.095; 8K 5.322; 2K 6.721) |
| Concurrencia (48/48 ok) | c=1 160,6; c=2 240,3; c=4 333,3; c=8 446,7 tok/s; TTFT p50 106,6 ms a c=8 |

| Candidato (calidad KLD, 69.444 posiciones) | KL media global | KL mediana global | KL media estable (<0,01) | Top-1% estable | Top-1% tight (<0,001) |
|---|---:|---:|---:|---:|---:|
| BF16-SELF (seqs=1 vs 4) | 0,05297 | 0,00075 | 0,00152 | 98,97% | no disponible |
| 4,66 bpw (KV i8, indice exacto) | 0,07444 | 0,00173 | 0,01034 | 97,91% | 99,24% (media 0,00561) |
| 4,66 bpw (KV bf16, indice exacto) | 0,07468 | 0,00175 | 0,01044 | 97,93% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el contenedor pesa unos 155 GiB, por lo que no cabe en una sola GPU de consumo; la configuracion de referencia usa 4 GPU Radeon AI PRO R9700 con 128 GiB totales y gpu-memory-mib de 31.232 MiB por GPU.
- Memoria host: 225.280 MiB de memoria del sistema, con host-pool-mib de 24.576 MiB para el pool de expertos y 65.536 MiB para la cache de prefijos.
- GPU recomendadas: la unica configuracion probada publicada es 4x AMD Radeon AI PRO R9700 (gfx1201) con ROCm 7.2, TP4 y tp-wire exact. No hay datos sobre NVIDIA (A100, H100, RTX 4090).
- GPU de consumo: no cabe en una consumer GPU (ni 24 GB ni 48 GB) por tamano del contenedor.
- Despliegue: runtime Radiance (librerias libr4d, spechub, libavx, libgeneric y libref), con variables de entorno RADIANCE_HY4_ENGRAM_EPS=f32 y RADIANCE_HY4_INDEXER=exact. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 168,8 tok/s de decode ponderado con prefill de 4.766 tok/s a 64K, TTFT p50 de 49 ms y 446,7 tok/s agregados con 8 secuencias concurrentes.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-IQR-V4-4.66bpw-RAD | 4,66 bpw, repo 165,4 GB | 524.288 tok | KL media 0,07444; 168,8 tok/s en 4x R9700 | other | Hugging Face, 0 descargas |
| hy41-flash-bf16-e4m3-ref.rad (referencia) | no disponible | no disponible | Referencia BF16 (BF16-SELF KL 0,05297) | no disponible | Uso interno del autor |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Nosotros | — | — | — | — | — |

No hay datos de rendimiento de las alternativas en la informacion disponible; la unica comparacion publicada es la KLD frente a la referencia BF16 del propio autor.

## Limitaciones y advertencias

- Es un artefacto de investigacion de un solo autor, con 0 descargas y 0 likes en la fecha de publicacion; no hay garantias de mantenimiento ni soporte de la comunidad.
- Licencia "other": no se detallan los terminos, por lo que no puede asumirse uso comercial sin revisar los requisitos de la licencia del modelo base tencent/Hy4.1-flash.
- Requiere el runtime Radiance y hardware AMD con ROCm; no se documenta portabilidad a CUDA ni a otros motores de inferencia.
- El rendimiento publicado corresponde a un nodo muy concreto (4x R9700, 210 W, -70 mV, ROCm 7.2); no debe extrapolarse a otras configuraciones.
- La cuantizacion a 4,66 bpw introduce una divergencia medible: la KL media sube de 0,05297 (BF16-SELF) a 0,07444, y la KL media sobre posiciones estables pasa de 0,00152 a 0,01034.
- La calidad depende del indice exacto: el indice fp8 no admite heads=16 en v2.13.0, por lo que conviene mantener RADIANCE_HY4_INDEXER=exact.
- El repo de 165,4 GB no cabe en discos o nodos pequenos y exige memoria host de 225.280 MiB para la configuracion recomendada.
- No hay informacion sobre sesgos, idiomas soportados oficialmente ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion desconocido: no se publican evaluaciones de fidelidad ni de hallucination.
- La model card no documenta el esquema arquitectonico completo de Hy4.1-flash; cualquier afirmacion sobre su estructura mas alla de MLA y Engram no esta respaldada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (revisión 0db369642c550cab91645d0c4a6bc1739da2ac0c)
- Ficheros de la receta y del helper Engram mencionados en la model card (hy41-flash-iqr-v4-oneshot-final.recipe, hy4flash_engram_tables.py): disponibles en el repositorio del modelo en Hugging Face
- Referencias citadas por el autor sin enlace directo: BetterBench 26.12.2.2, DFly2.1, runtime Radiance y docs/QWEN4-35B.md

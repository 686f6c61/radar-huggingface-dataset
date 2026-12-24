# Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb

## Resumen

Este repositorio de Hugging Face, publicado por el usuario Zakaz888, no contiene pesos de un modelo sino un paquete de distribucion para Windows: el binario `basalt.exe` y un parche de codigo fuente (`pr3679-working-tree.patch`) construidos a partir de la pull request #3679 del repositorio `jesdga95/basalt` (commit `2f2928bee`). El objetivo declarado es habilitar la inferencia en texto de Muse-Glimmer-1.5, un modelo denso de 30.000 millones de parametros cuantizado en NVFP4, en una unica GPU GeForce RTX 5080 de 16 GB de VRAM bajo Windows WDDM.

El interes tecnico del paquete reside en dos optimizaciones de memoria: un flag `--no-vision` que evita asignar VRAM para el codificador visual ViT-G/14 de aproximadamente 1.800 millones de parametros (un ahorro de unos 1,6 GiB) y la reubicacion de `output.weight` (la cabeza de salida, 721,65 MiB) en memoria anfitriona fijada mediante `cudaHostAllocMapped`. Con ello el autor reporta una ventana de contexto verificada de 111.000 tokens (el OOM aparece a partir de 111.501 tokens) sobre una tarjeta de 16 GB, una cifra notable para un modelo denso de 30B.

El repositorio no incluye el paquete de pesos `.basalt` (16 GiB), que el usuario debe aportar por su cuenta, y el tamano del repo figura como 0,0 GB. Es relevante ahora porque documenta un caso limite de ingenieria de inferencia local: como exprimir una GPU de consumo de gama alta para sostener contextos de mas de 100.000 tokens, con cifras medidas de throughput y de huella de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo; el paquete es un binario de inferencia (Basalt) con codificador visual ViT-G/14 de ~1,8B parametros y decodificador de texto denso |
| Parametros totales | 30B (modelo Muse-Glimmer-1.5, denso) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 111.000 tokens verificados; OOM a partir de 111.501 tokens |
| Tipos de cuantizacion | NVFP4 (pesos), KV cache en NVFP4 (`--kv nvfp4`) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (segun metadatos del repo; la model card remite a la licencia del repositorio Basalt) |
| Formato de pesos | `.basalt` (paquete externo de 16 GiB, no incluido); el repo contiene `basalt.exe` y `pr3679-working-tree.patch` |

## Arquitectura y entrenamiento

El paquete se apoya en Basalt, un runtime de inferencia cuyo codigo vive en `jesdga95/basalt`, y en el modelo Muse-Glimmer-1.5, descrito por el autor como un modelo denso de 30.000 millones de parametros. La release incluye un codificador visual ViT-G/14 de aproximadamente 1.800 millones de parametros que puede desactivarse por completo con `--no-vision`, evitando tanto la asignacion de VRAM en dispositivo como las copias host-to-device asociadas.

El parche de la PR #3679 aplica dos tecnicas de gestion de memoria: el empaquetado de pesos por capas y el mapeo de `token_embd.weight` (mapeado junto con la tabla de embeddings) y `output.weight` (la cabeza lm_head) a memoria anfitriona fijada mediante `cudaHostAllocMapped` cuando la VRAM es escasa. En una RTX 5080 de 16 GB, incluso con `--no-vision`, los pesos de capas ocupan 13,18 GiB y no queda margen para mantener `output.weight` residente en GPU en ningun tamano de contexto probado (entre 2.048 y 111.000 tokens), por lo que esta se descarga siempre a RAM fijada. El propio autor senala que la logica del parche es correcta y mantendra `output.weight` en VRAM en tarjetas con mas margen.

No se dispone de informacion sobre los datos de entrenamiento del modelo base Muse-Glimmer-1.5, su composicion, numero de tokens o si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el mecanismo de decodificacion: el paquete es `nodraft` (sin modelo borrador), de modo que no hay decodificacion especulativa activa (`--spec 0`).

## Capacidades

- Generacion de texto en modo solo texto; el flujo con vision queda deshabilitado por diseno en esta configuracion (`--no-vision`).
- Procesamiento de contextos muy largos, hasta 111.000 tokens verificados en una unica GPU de 16 GB.
- Razonamiento interno: el autor documenta una fase de razonamiento de 29 tokens generada antes del primer token visible, incluso con `reasoning_effort: "none"`, que introduce un suelo fijo de aproximadamente 3,5 segundos en el time-to-first-token.
- Servidor HTTP local mediante el subcomando `basalt.exe serve`, con configuracion por fichero JSON (`--config`), limite de contexto (`--max-context`), reserva de VRAM (`--vram-reserve-mib`) y control de decodificacion especulativa (`--spec`).
- Capacidades de vision: no disponibles en esta build, ya que el flag `--no-vision` elimina el codificador ViT-G/14.
- Tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con 111.000 tokens de ventana se pueden cargar manuales tecnicos, contratos o expedientes completos en una sola pasada sobre una RTX 5080, sin trocear el contexto ni recurrir a servicios en la nube.
- Asistencia de programacion sobre repositorios medianos: el modelo puede ingerir varios ficheros completos y un historial de conversacion largo, aprovechando una tasa de prefill marginal de aproximadamente 8.300 a 8.600 tokens por segundo.
- Procesamiento por lotes de corpus de texto en estacion de trabajo: con un throughput de decodificacion de aproximadamente 12,4 a 14 tokens por segundo y prefill rapido, es viable generar resumenes o extracciones sobre lotes de documentos en una unica maquina Windows.
- Prototipado de aplicaciones de razonamiento local con contexto largo: el servidor `basalt.exe serve` expone el modelo por HTTP y permite integrarlo en scripts o clientes internos sin depender de API externas.
- Recuperacion aumentada (RAG) con contexto masivo: al verificar 111.000 tokens de contexto, se pueden inyectar decenas de fragmentos recuperados en lugar de limitarse a un puñado, reduciendo la perdida de informacion en la fase de seleccion.
- Evaluacion de cuantizacion NVFP4 en entornos de investigacion: el paquete permite comparar la calidad y el comportamiento de un modelo de 30B en 4 bits a nivel de peso con KV cache tambien en NVFP4 sobre hardware Blackwell de gama de consumo.
- Escenarios de cumplimiento y soberania de datos: al ejecutarse en local sobre Windows, el procesamiento de texto sensible no sale de la estacion de trabajo, lo que encaja en entornos con restricciones de salida de datos.

## Benchmarks y rendimiento

Todas las cifras proceden del autor del repositorio, medidas en Windows 10/11 con WDDM, una RTX 5080 de 16 GB, motor Basalt con `--kv nvfp4`, `--no-vision`, `--vram-reserve-mib 256` y `--spec 0`.

| Contexto | VRAM usada | VRAM libre | Prompt tok/s (primera tabla) | Gen tok/s (primera tabla) |
|---|---|---|---|---|
| 65.536 | ~14,2 GiB | ~1,7 GiB | ~10.640 | ~14 |
| 111.000 | ~14,2 GiB | ~1,7 GiB | ~11.640 | ~14 |

| Contexto | VRAM usada | VRAM libre | Prompt tok/s (segunda tabla) | Gen tok/s (segunda tabla) |
|---|---|---|---|---|
| 65.536 | ~14,2 GiB | ~1,7 GiB | ~560 | ~11,5 |
| 111.000 | ~14,2 GiB | ~1,7 GiB | ~560 | ~11,5 |

La model card incluye dos tablas de rendimiento con valores de prompt tok/s dispares (en torno a 10.640-11.640 frente a 560) sin explicar la discrepancia.

Otras mediciones reportadas:

| Metrica | Valor |
|---|---|
| Decodificacion en regimen estable (solo texto, KV en NVFP4) | ~12,4 tok/s (GPU al 100 %, limitado por ancho de banda) |
| Prefill marginal, 805 a 9.967 tokens | ~8.640 tok/s |
| Prefill marginal, 2.641 a 9.967 tokens | ~8.270 tok/s |
| TTFT bruto, 805 tokens | 3,55 s (227 tok/s aparentes) |
| TTFT bruto, 2.641 tokens | 3,72 s (710 tok/s aparentes) |
| TTFT bruto, 9.967 tokens | 4,61 s (2.163 tok/s aparentes) |
| Suelo fijo de razonamiento | ~3,5 s (29 tokens de razonamiento antes del primer token visible) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos de capas ocupan 13,18 GiB en NVFP4; con el codificador visual activo serian aproximadamente 1,6 GiB adicionales. En las pruebas el consumo total se situo en ~14,2 GiB con ~1,7 GiB libres, reservando 256 MiB.
- GPU recomendada por el autor: GeForce RTX 5080 de 16 GB. El parche esta pensado para cargas de una sola tarjeta con poco margen.
- Cabe en GPU de consumo: si, la RTX 5080 de 16 GB es el objetivo declarado. `output.weight` (721,65 MiB) se descarga a RAM fijada en todos los contextos probados, por lo que se necesita RAM del sistema suficiente y un enlace PCIe razonable; no se especifica la cantidad de RAM anfitriona requerida.
- Sistema operativo y runtime: Windows 10/11 con WDDM y runtime CUDA 13.5.
- Opciones de despliegue: unicamente el runtime Basalt (`basalt.exe serve` con fichero de configuracion JSON). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos `.basalt` no es compatible con ellos segun la informacion disponible.
- Pack de pesos necesario: `Muse-Glimmer-1.5-30B-NVFP4-nodraft.basalt` de 16 GiB, no incluido en el repositorio.
- Latencia y throughput estimados: prefill marginal de 8,3-8,6k tok/s, decodificacion de ~12,4 tok/s en regimen estable y un suelo de ~3,5 s por prompt debido a los 29 tokens de razonamiento iniciales.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. A continuacion se comparan unicamente los atributos tecnicos declarados para este paquete frente a otras opciones de despliegue local de un modelo denso de 30B en 4 bits.

| Aspecto | Este paquete (Basalt + Muse-Glimmer-1.5 30B NVFP4) | Modelo comparable 1 | Modelo comparable 2 |
|---|---|---|---|
| Parametros | 30B densos | No disponible | No disponible |
| Contexto maximo documentado | 111.000 tokens (16 GB VRAM) | No disponible | No disponible |
| Cuantizacion | NVFP4 (pesos y KV cache) | No disponible | No disponible |
| Licencia | apache-2.0 (segun metadatos) | No disponible | No disponible |
| Plataforma | Windows 10/11 + CUDA 13.5 | No disponible | No disponible |
| Rendimiento de calidad | No disponible | No disponible | No disponible |

No se han identificado en la informacion suministrada alternativas concretas con datos verificables para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: es solo un binario y un parche. Sin el paquete `Muse-Glimmer-1.5-30B-NVFP4-nodraft.basalt` de 16 GiB el artefacto no es funcional, y el tamano del repo figura como 0,0 GB.
- El binario `basalt.exe` no esta firmado y procede de una build comunitaria; el autor advierte de que Windows Defender u otros antivirus pueden marcarlo. Debe inspeccionarse o recompilarse desde `pr3679-working-tree.patch` contra el commit `2f2928bee`.
- Las dos tablas de rendimiento de la model card presentan cifras de prompt tok/s incompatibles entre si (~10.640-11.640 frente a ~560) sin aclaracion, lo que reduce la fiabilidad de las mediciones reportadas.
- La decodificacion es lenta, de aproximadamente 12,4 tok/s en regimen estable y limitada por ancho de banda, lo que la hace inadecuada para cargas interactivas de baja latencia.
- Hay un coste fijo de aproximadamente 3,5 segundos por peticion derivado de los 29 tokens de razonamiento iniciales, que se genera incluso con `reasoning_effort: "none"`; afecta a cualquier aplicacion que mida el time-to-first-token.
- El limite de contexto de 111.000 tokens es un valor empirico en esta configuracion concreta: a partir de 111.501 tokens se produce OOM. No debe asumirse como garantia en otros equipos.
- La build elimina la vision, por lo que cualquier caso de uso multimodal no es posible con este paquete.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base.
- La licencia de los metadatos es apache-2.0, pero la model card remite a la licencia del repositorio Basalt para el binario; conviene verificar los terminos exactos del runtime antes de un uso comercial o redistribucion.
- La model card menciona configuraciones sincronizadas para Basalt v0.8.0, v0.9.0 y v0.10.0, pero no especifica que version compila el binario distribuido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pull request #3679: https://github.com/jesdga95/basalt/pull/3679

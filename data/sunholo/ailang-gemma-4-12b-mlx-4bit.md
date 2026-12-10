# Sunholo/ailang-gemma-4-12b-mlx-4bit

## Resumen

AILANG 12B es un ajuste fino de `google/gemma-4-12b-it` especializado en AILANG, un lenguaje funcional puro con tipos de efecto row-polymorphic (Hindley-Milner) y verificacion de contratos mediante Z3 SMT. Lo desarrolla Sunholo y su proposito es actuar como sustrato de ejecucion determinista para agentes de IA que generan codigo funcional verificado. La distribucion publicada en este repositorio es una cuantizacion 4-bit en formato MLX para Apple Silicon, fusionada a partir del adaptador de rango 32 de la ronda 7.2 (`g2c`).

El modelo resuelve un problema concreto: los modelos de 12B sin entrenamiento especifico solo escriben AILANG correctamente si se les inyecta un prompt docente de 27.000 tokens en cada peticion, lo que consume unos 78 GB de memoria de KV-cache en 131k de contexto, genera entre 5.000 y 8.800 tokens de razonamiento por turno y degrada el batching paralelo en GPU a 1,26x. AILANG 12B comprime ese prompt 13x hasta 2.000 tokens (`ft-compact-v1`) manteniendo fluidez verificada por compilador y por `ailang run`.

La relevancia actual radica en su enfoque de "autodescubrimiento en tiempo de ejecucion": en lugar de alucinar funciones de libreria, el modelo invoca `ailang docs <module>`, lee diagnosticos de compilador codificados y verifica la salida con `ailang check`, `ailang test` y `ailang run`. La arquitectura subyacente es la de Gemma 4 12B (transformer denso multimodal), con 11.907.350.272 parametros reales segun safetensors y un repositorio de 6,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base `gemma4_unified`, derivado de `google/gemma-4-12b-it`) |
| Parametros totales | 11.907.350.272 (11,9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens por defecto en la imagen Ollama (`num_ctx 16384`); el modelo base soporta hasta 131k segun la model card |
| Tipos de cuantizacion | 4-bit MLX (este repositorio); `mxfp8` en la variante Ollama |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, `mlx-lm`); imagen Ollama adicional |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 6,8 GB |
| Version | v1.0.0 (alineada con AILANG v1.0.0) |
| Adaptador de origen | Ronda 7.2 (`g2c`), rango 32, fusionado |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B, un transformer denso multimodal con capacidad de entrada imagen-texto, y se ajusta mediante un adaptador LoRA de rango 32 (ronda 7.2, `g2c`) que posteriormente se fusiona en los pesos base y se cuantiza a 4-bit para MLX. El entrenamiento se centra en tres frentes: fluidez verificada en AILANG (modulos de repositorio validados por compilador y por `ailang run`, directorio `examples/`, tarjetas de libreria estandar y episodios con contratos Z3 `requires`/`ensures` e `tests [...]` inline); habitos de autodescubrimiento en tiempo de ejecucion (consulta de documentacion via `ailang docs <module>`, lectura de diagnosticos y verificacion con `ailang check`/`test`/`run`); y consistencia de modo con etiquetas think y resistencia a bucles de herramientas, mediante destilacion de contexto de la misma familia Gemma 4 y recuperacion on-policy de escritura de fichero completo (la model card reporta 0 espirales de muerte en `edit` y 0,00% de respuestas descartadas de 500 tokens o mas).

La innovacion tecnica destacable es la compresion del prompt de sistema: el prompt docente completo de 27.000 tokens se reduce a unos 2.000 tokens con `ft-compact-v1`, lo que libera memoria de KV-cache y permite decodificacion en contextos cortos de 16k con escalado de 2,77x en agregado al ejecutar 4 workers en paralelo sobre Apple Silicon (unos 45 GB de memoria unificada). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset mas alla de las categorias citadas.

## Capacidades

- Generacion de codigo AILANG: funciones puras, tipos algebraicos, polimorfismo de filas y efectos (`! {IO, FS, Net}`).
- Verificacion formal de contratos: produce clausulas `requires`/`ensures` compatibles con `ailang ai-check` y Z3 SMT.
- Tablas de tests inline (`tests [...]`) dentro de los modulos generados.
- Tool calling y uso de CLI: invoca `ailang docs`, `ailang check`, `ailang test` y `ailang run` como parte del bucle de agente.
- Razonamiento multi-paso con etiquetas think y consistencia de canal (`<|channel>thought`).
- Recuperacion on-policy de fichero completo (`write`) sin espirales de `edit`.
- Entrada multimodal imagen-texto heredada del modelo base Gemma 4.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Integracion con arneses de agente propios (`pi`, `motoko`) y API compatible con `/v1/chat/completions`.

## Casos de uso

- Generacion de modulos AILANG verificados: el modelo escribe funciones como `mergeSort(xs: [int]) -> [int]` y las valida con `ailang check` y `ailang run`, lo que permite usarlo como generador de codigo con garantia de compilacion en pipelines de CI.
- Agentes de verificacion formal: dado un contrato `requires`/`ensures` existente, el modelo propone implementaciones que deben pasar `ailang ai-check` con Z3, adecuado para entornos donde la correccion es critica.
- Enjambres de agentes en Apple Silicon: con `OLLAMA_NUM_PARALLEL=4` y contexto de 16k, la model card reporta 2,77x de throughput agregado en unos 45 GB de memoria unificada, lo que permite ejecutar 4 workers concurrentes en un Mac Studio o similar.
- Automatizacion de reparacion de codigo: el modelo lee diagnosticos codificados del compilador y aplica recuperacion de fichero completo, util para tareas de refactorizacion o correccion en repositorios AILANG.
- Sustrato de ejecucion para agentes deterministas: al ser un lenguaje funcional puro con efectos explicitos, encaja en orquestadores que necesitan reproducibilidad y aislamiento de efectos secundarios (IO, FS, Net).
- Evaluacion comparativa de modelos en tareas de codigo funcional: sus benchmarks verificados por stdout exacto permiten medir modelos rivales bajo el mismo protocolo (`pi --tool-policy lean`).
- Despliegue local en estaciones de trabajo macOS: la cuantizacion 4-bit MLX y la imagen Ollama permiten inferencia sin GPU dedicada, con `temperature 1`, `top_k 64` y `top_p 0.95` preconfigurados.

## Benchmarks y rendimiento

Resultados de la suite de agentes con 24 pruebas estrictamente reservadas (2 x 12 ejecuciones, `pi --tool-policy lean`):

| Modelo y prompt | Tamano de prompt | Tasa de exito core | Mediana de tiempo total | Mediana de tiempo en exitos | Tokens medios por ejecucion | ELO web |
|---|---|---|---|---|---|---|
| Gemma 4 12B sin entrenar + compacto (control) | 2k tok | 58,3% (1 ensayo) | no disponible | no disponible | no disponible | 1.607 |
| AILANG 12B v1.0.0 (`g2c`) + compacto | 2k tok | 62,5% (15/24); 83,3% (10/12) por brazos | 55,8 s (3,26x mas rapido) | 36,7 s (4,33x mas rapido) | ~18k-25k (~10x menor) | 1.686 |
| Gemma 4 12B sin entrenar + prompt docente completo | 27k tok | 75,0% (18/24) | 181,8 s (1,00x) | 159,0 s (1,00x) | ~180k+ | 1.861 |

Resultados en modo estandar con 150 ensayos (50 x 3, autorreparacion activada):

| Modelo | Prompt | Coste | Tasa de exito 50 | ELO conjunto fase 0 | ELO solo 23 reservadas |
|---|---|---|---|---|---|
| Qwen3.8 27B (denso abierto) | 27k completo | local | 94% | 2.252 (2.370 solo) | 2.236 |
| GLM-5.3 Flash (nube) | 27k completo | medido | 79% | 1.857 | no disponible |
| Qwen4 35B-A3B (MoE abierto) | 27k completo | local/OR | 81% | 1.851 | 1.801 |
| Gemini 3.5 Flash-Lite (nube) | 27k completo | medido | 64% | 1.594 | no disponible |
| Gemma 4 31B (denso abierto) | 27k completo | local/OR | 58% | 1.604 (1.618 solo) | 1.541 |
| AILANG 12B v1.0.0 (`g2c`) | 2k compacto | 0 USD local | 48,7% (53,3% excluyendo timeouts) | 1.529 (1.498 solo) | 1.391 |
| Gemma 4 12B sin entrenar (base) | 27k completo | 0 USD local | 48,0% (54,0% excluyendo timeouts) | 1.517 (1.535 solo) | 1.564 |
| Gemma 4 26B-A4B (MoE abierto) | 27k completo | local/OR | 46% | 1.503 (1.518 solo) | 1.478 |
| DeepSeek V4 Flash (nube) | 27k completo | medido | 45% | 1.439 | no disponible |
| Ministral 3 14B | 27k completo | local/OR | 33% | 1.363 (1.375 solo) | 1.299 |
| Gemma 4 12B sin entrenar (base) | 2k compacto | 0 USD local | 13,9% (10/72) | ~1.217 | 1.217 |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 6,8 GB en 4-bit MLX; la model card cita unos 45 GB de memoria unificada para 4 workers paralelos con contexto de 16k en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) para la variante MLX; la imagen Ollama funciona en macOS, Linux y Windows con GPU compatible o CPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-10 GB de VRAM para la cuantizacion 4-bit (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque la ruta validada por el autor es Apple Silicon.
- Opciones de despliegue: `mlx-lm` (nativo), Ollama (`ollama run marked/ailang-gemma-4-12b`, `-q mxfp8`, 16k de contexto por defecto), API compatible con `/v1/chat/completions`. No se mencionan vLLM ni TGI para esta variante MLX.
- Latencia y throughput: mediana de 55,8 s por ejecucion en la suite de agentes (36,7 s en exitos); 2,77x de throughput agregado con 4 workers paralelos en Apple Silicon. Para 4 workers se recomienda `OLLAMA_NUM_PARALLEL=4`, `OLLAMA_CONTEXT_LENGTH=16384` y `OLLAMA_FLASH_ATTENTION=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito (50 ensayos) | ELO fase 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AILANG 12B v1.0.0 | 11,9B denso | 16k (hasta 131k base) | 48,7% | 1.529 | Apache 2.0 | Hugging Face + Ollama |
| Gemma 4 12B sin entrenar | 12B denso | 131k (base) | 48,0% (con prompt 27k) | 1.517 | licencia Gemma | Hugging Face |
| Gemma 4 31B | 31B denso | no disponible | 58% | 1.604 | licencia Gemma | Hugging Face |
| Qwen4 35B-A3B | 35B MoE (3B activos) | no disponible | 81% | 1.851 | no disponible | Hugging Face / OpenRouter |
| Ministral 3 14B | 14B denso | no disponible | 33% | 1.363 | no disponible | Hugging Face / OpenRouter |

La comparativa es especifica de la tarea AILANG y del arnes `pi`; no debe extrapolarse a benchmarks generales como MMLU o HumanEval, para los que no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a AILANG y su ecosistema; su rendimiento en tareas generales de codigo o texto no esta documentado.
- Idioma: solo ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto por defecto de 16k en Ollama: aunque el base soporta 131k, la configuracion recomendada limita a 16k, lo que puede truncar repositorios grandes.
- Dependencia de herramientas externas: el modelo asume la disponibilidad de la CLI `ailang` (`docs`, `check`, `test`, `run`) y del prompt `ft-compact-v1`; sin ellos su calidad cae drasticamente (13,9% de exito con prompt compacto en el base sin entrenar).
- Riesgo de alucinacion en APIs de libreria: mitigado por el habito de consultar `ailang docs`, pero no eliminado; conviene verificar siempre con `ailang check`.
- Modo de razonamiento: requiere respetar las etiquetas think y el canal `<|channel>thought`; configuraciones de sampling distintas de las recomendadas (temperature 1, top_k 64, top_p 0,95) pueden degradar la consistencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 esta sujeto ademas a la licencia de Google; conviene revisar los terminos de Gemma para despliegues en produccion.
- Sin descargas ni likes en el momento de la ficha (0/0), lo que indica adopcion temprana y escasa validacion externa independiente.
- Los benchmarks son autoinformados por el autor y verificados con su propio arnes; no hay replicacion por terceros en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sunholo/ailang-gemma-4-12b-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Ollama Hub: https://ollama.com/marked/ailang-gemma-4-12b
- Web de AILANG: https://ailang.sunholo.com
- Repositorio AILANG: https://github.com/sunholo-data/ailang

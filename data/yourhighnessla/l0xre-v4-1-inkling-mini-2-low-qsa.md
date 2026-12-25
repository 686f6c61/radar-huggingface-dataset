# YourHighnessLA/L0xRE-v4.1-Inkling-Mini-2-Low-QSA

## Resumen

L0xRE-v4.1-Inkling-Mini-2-Low-QSA es una cuantizacion GGUF promovida por el usuario YourHighnessLA a partir del modelo base thinkingmachines/Inkling-2-Mini. No es un entrenamiento desde cero, sino una build empaquetada con el runtime propietario L0xRE (v0.1.8 en su generacion, con L0xRE-NEXT v0.2.1 como runtime recomendado) que incorpora indexadores QSA globales entrenados, proyecciones Escha densas y expertos enrutados, un borrador de decodificacion especulativa DFlash2 en Q6_K y un proyector de vision Q8_0 (mmproj).

El objetivo declarado es servir contexto de 1.048.576 tokens (1M) y 524.288 tokens (512K) en GPUs de 12 GB o mas, lo que resulta relevante porque la combinacion de decodificacion especulativa, cuantizacion agresiva y proyecciones optimizadas permite mantener ventanas de contexto extremas en hardware de consumo (hasta una RTX 3060 de 12 GB). El repositorio ocupa 11,0 GB e incluye tres artefactos separados: modelo principal (10.236.899.776 bytes), borrador DFlash2 (417.955.648 bytes) y proyector de vision (345.910.944 bytes).

La ficha se centra en el paquete cuantizado, no en el modelo base original: el autor no publica numero de parametros totales, arquitectura exacta del backbone ni datos de entrenamiento de Inkling-2-Mini, por lo que esos apartados quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; el paquete GGUF anade indexadores QSA globales, proyecciones Escha densas (blk.0-4 y blk.18-22) y expertos enrutados Escha K=4/K=3 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | No disponible (se mencionan expertos enrutados, pero sin cifra de parametros activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) y 524.288 tokens (512K) en GPUs de 12 GB o mas |
| Tipos de cuantizacion | GGUF; modelo principal en formato "Low-QSA" (no se detalla el tipo exacto Q), borrador DFlash2 en Q6_K, proyector de vision mmproj en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, borrador especulativo y mmproj), mas SHA256SUMS y build_receipt_v4_1.json |

## Arquitectura y entrenamiento

El autor describe el paquete como un GGUF "promovido" de Inkling-2-Mini (V4.1 s2) con capas globales QSA integradas mediante entrenamiento, proyecciones Escha densas en los bloques 0-4 y 18-22, y expertos enrutados Escha con cardinalidades K=4 y K=3. Esto indica un diseno de mezcla de expertos con enrutamiento parcial, aunque no se especifica el numero de expertos totales, la dimension del modelo ni el ratio de activacion. Se incluye un borrador DFlash2 Q6_K especificamente para decodificacion especulativa, y un proyector de vision Q8_0 que se carga bajo demanda.

No hay datos publicados sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni el proceso de entrenamiento de los indexadores QSA. Tampoco se documenta si la cuantizacion se realizo con tecnicas tipo imatrix o calibracion con QSA, mas alla de que los indexadores estan "trained-in". El paquete requiere el runtime L0xRE v0.1.8 o superior; se recomienda L0xRE-NEXT v0.2.1, lo que sugiere que la inferencia con decodificacion especulativa y contexto 1M depende de ese runtime y no del ecosistema estandar de llama.cpp sin adaptaciones.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Decodificacion especulativa mediante el borrador DFlash2 Q6_K incluido, con incrementos medidos de hasta +49% en tiempo por ronda frente a la version anterior del runtime.
- Contexto extremo de 1M y 512K tokens, con resultados de recuperacion de agujas (needle retrieval) en contexto largo.
- Capacidades de vision a traves del proyector mmproj Q8_0, cargado bajo demanda.
- Soporte de expertos enrutados (Escha K=4/K=3), lo que implica un patron MoE parcial.
- Generacion de codigo, segun los benchmarks del autor (prompts de codigo y test de "Matched Club N/150").
- Compatible con endpoints (etiqueta `endpoints_compatible`), orientado a despliegue como servicio.
- Capacidades de tool calling, agentes o modo "thinking": no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo procesa ventanas de hasta 1M tokens, lo que permite cargar contratos, informes o libros completos sin trocear; la evaluacion de recuperacion de agujas (5/5 a 505K tokens) respalda este uso.
- Asistencia de codigo con contexto de repositorio: con 1M de tokens se pueden incluir varios ficheros y el historial de commits; los test del autor reportan 117/150 (78,0%) pass@1 en el conjunto "Matched Club N/150".
- Despliegue en GPU de consumo: al caber en 12 GB (11.229 MiB pico medido en RTX 3060 12 GB), es adecuado para equipos de desarrollo, estaciones de trabajo y prototipos locales sin infraestructura de centro de datos.
- Procesamiento multimodal bajo demanda: el proyector de vision Q8_0 se carga solo cuando se necesita, lo que permite alternar entre tareas de texto y de imagen en el mismo servidor.
- Generacion de narrativa y resumenes largos: los benchmarks del autor miden 55,06 tok/s en prompts narrativos y 90,68 tok/s en codigo sobre RTX 3060 12 GB, con 705,75 tok/s de prefill a 90K tokens.
- Evaluacion de agentes con memoria larga: la ventana de 1M y el rendimiento de recuperacion multillave (2/2 MultiKey-2, 3/3 MultiKey-3 entre 32K y 128K) permiten mantener historial de conversacion y estado de tarea sin resumir.
- Servicio compatible con endpoints: la etiqueta `endpoints_compatible` y el runtime L0xRE facilitan exponer el modelo como API conversacional en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor con el runtime L0xRE-NEXT v0.2.1:

| GPU | Perfil | Decode essay / code (t/s) | Mejora vs v0.2.0 (prompt corto) | Mejora vs v0.2.0 (tras 20K tokens) | Prefill 10K (t/s) | Pico MiB |
|---|---|---:|---:|---:|---:|---:|
| RTX 5090 | `inkling-1m` | 207 / 309 | +38% / +49% | +38% / +44% | 4.497 | 11.278 |
| RTX 4090 | `inkling-1m` | 160 / 243 | +26% / +29% | +21% / +24% | 4.006 | 11.138 |
| RTX 3060 | `inkling-1m` | 78 / 131 | +31% / +30% | +26% / +24% | 953 | 10.757 |

Otras metricas publicadas:

| Metrica | Valor |
|---|---|
| Perplejidad (`held3_11.txt`, 6x4K) | 9,7952 +/- 0,22846 (mejora de -0,183 frente a V3 `dec6` 9,978) |
| Long Retrieval (RTX 5090) | 5/5 T3 needles hasta 505K; 2/2 MultiKey-2 y 3/3 MultiKey-3 (32K-128K) |
| RTX 3060 12 GB, 1M, `bench.sh` | 55,06 tok/s narrativa; 90,68 tok/s codigo; 904,10 tok/s prefill 10K; 705,75 tok/s prefill 90K; 11.229 MiB pico |
| RTX 3060 12 GB, 512K, `bench.sh` | 55,25 tok/s narrativa; 93,17 tok/s codigo; 768,50 tok/s prefill 90K; 11.081 MiB pico |
| Matched Club N/150 | 117/150 (78,0%) pass@1; 119/150 pass@2 |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar comparables con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM medida en el pico: 11.229 MiB con contexto 1M y 11.081 MiB con 512K en RTX 3060 12 GB, es decir, muy cerca del limite de una GPU de 12 GB.
- Repositorio completo de 11,0 GB: 10,236 GB de modelo principal, 0,418 GB de borrador DFlash2 y 0,346 GB de mmproj de vision (cargado bajo demanda).
- GPU verificadas por el autor: RTX 5090, RTX 4090 y RTX 3060 12 GB. La RTX 3060 fue la plataforma de referencia para los benchmarks de 1M y 512K.
- GPUs de consumo: cabe en RTX 3060 12 GB, RTX 4090 y RTX 5090; no hay datos sobre GPUs de 8 GB o menos.
- Opciones de despliegue: requiere el runtime L0xRE v0.1.8 o superior, con L0xRE-NEXT v0.2.1 como version recomendada. No se documenta compatibilidad con vLLM, llama.cpp generico, Ollama ni TGI.
- Rendimiento: en RTX 3060 12 GB se miden 55-93 tok/s en decodificacion y 705-904 tok/s de prefill; en RTX 5090 se alcanzan 207-309 tok/s en decodificacion y 4.497 tok/s de prefill a 10K.
- Los benchmarks indican consumos de 212 W en RTX 3060 y 300 W en RTX 4090.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros del modelo base, ni resultados de benchmarks de terceros). La unica comparacion documentada es interna:

| Version | Perplejidad (`held3_11.txt`) | Notas |
|---|---:|---|
| L0xRE-v4.1 (esta ficha) | 9,7952 +/- 0,22846 | QSA global, Escha K=4/K=3, DFlash2 Q6_K |
| V3 `dec6` | 9,978 | Mejora de -0,183 a favor de esta version |

Respecto al rendimiento frente a la version anterior del runtime (v0.2.0), el autor reporta incrementos de +38%/+49% en GPU de gama alta (RTX 5090) y +26%/+31% en GPU de gama media (RTX 4090/3060).

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos, composicion del dataset ni comportamiento en idiomas distintos del no documentado.
- El recuento de parametros no esta verificado: no se debe inferir el tamano del modelo ni la VRAM necesaria a partir de el.
- Riesgo de alucinacion: no evaluado publicamente; los test de agujas y de codigo no miden factualidad.
- El contexto de 1M y 512K exige ~11 GB de VRAM; en GPU de 12 GB el margen es minimo (11.229 MiB pico), por lo que otras cargas puede provocar fallos de memoria.
- La inferencia depende del runtime propietario L0xRE (v0.1.8+), lo que introduce acoplamiento con un proyecto de un solo autor y dificulta la portabilidad a vLLM, llama.cpp o TGI.
- Los datos de rendimiento provienen del autor y de configuraciones concretas (`--spec-draft-n-max 7`, batch 2048/1024); el rendimiento puede variar fuera de esos parametros.
- Licencia Apache 2.0: permite uso comercial, pero no cubre las posibles restricciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia y condiciones no se detallan en la informacion proporcionada.
- No se documentan capacidades de tool calling, agentes ni modo razonamiento; no asumir su disponibilidad en produccion sin validacion.
- Verificar los hashes contra `SHA256SUMS` antes de usar los pesos; el repositorio incluye un `build_receipt_v4_1.json` para trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-v4.1-Inkling-Mini-2-Low-QSA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release notes y limites del runtime (v0.2.1): https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.1

# PotatoLordsLaboratory/SpudQuant-v3.1-Zero-Cool-Mini-2.96bpw-FQ1

## Resumen

SpudQuant-v3.1-Zero-Cool-Mini-2.96bpw-FQ1 es una cuantizacion mixta de post-entrenamiento en precision mixta (formato FQ1-v3.1) del modelo Blackfrost-Research/Zero-Cool-Mini, a su vez derivado de thinkingmachines/Inkling-2-Mini. La publica PotatoLordsLaboratory y esta disenada para ejecutarse por completo en una unica GPU NVIDIA Tesla V100 de 16 GB, con un peso residente en GPU de 10,25 GB (9,54 GiB) y una media de 2,96 bits por peso (bpw).

El modelo esta orientado a generacion de texto, razonamiento matematico, generacion de codigo y contexto largo, con soporte para decodificacion especulativa sin perdida (LoopCD + MTP, multi-token prediction) y cache KV comprimida residente en GPU. La model card reporta una media de 89,39% en cinco benchmarks (MATH-500, GSM8K, HumanEval+, MBPP+ y MMLU-Pro), superior a la referencia publicada de Qwen4-35B-A3B (88,24%) con un 11x menos de huella de memoria.

Es relevante ahora porque demuestra que un modelo cuantizado a menos de 3 bits por peso puede mantener capacidades de razonamiento de nivel frontier en hardware legacy (V100, sin tensor cores de cuarta generacion ni FP8 nativo), ampliando el acceso a inferencia de contexto largo (hasta 256K tokens en GPU) en infraestructura ya amortizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun tags de la model card; arquitectura base de Inkling-2-Mini / Zero-Cool-Mini con atencion BF16 y expertos en precision mixta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) en configuracion Smart-10GB; 491.520 tokens (480K) con el pack companion UltraCtx-8GB |
| Tipos de cuantizacion | FQ1-v3.1, cuantizacion mixta post-entrenamiento a 2,96 bpw (pack principal Smart-10GB, 10,25 GB) y pack companion UltraCtx-8GB a 2,29 bpw (8,22 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-upstream-terms (campo `license: other` con `license_name: apache-2.0-with-upstream-terms`) |
| Formato de pesos | Repositorio de 12,0 GB; formato de fichero especifico no disponible (runtime asociado: `ink2_serve-spudquant-v3`) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Blackfrost-Research/Zero-Cool-Mini (revision `@0cf85ede3361`), derivado de thinkingmachines/Inkling-2-Mini, y etiquetado como MoE. Sobre esa base, PotatoLordsLaboratory aplica una cuantizacion post-entrenamiento de precision mixta denominada FQ1-v3.1, que reduce el modelo a 2,96 bpw manteniendo los pesos residentes en GPU (10,25 GB) dentro del limite de 15.000 MiB de una V100-PCIE-16GB. El checkpoint de referencia sobre el que se compara emplea expertos nativos NVFP4/MXFP8 y atencion en BF16.

Como innovaciones tecnicas destacables, la model card menciona LoopCD activo, decodificacion especulativa mediante multi-token prediction (MTP) descrita como bit-exact lossless (0 de 1.024 tokens de deriva en greedy), cache KV comprimida residente en GPU sin intercambio a CPU, y un runtime propio (`ink2_serve-spudquant-v3`). Los packs companion `UltraCtx-8GB` a 2,29 bpw permiten extender el contexto residente hasta 480K tokens en la misma GPU de 16 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline text-generation, tag conversational).
- Razonamiento matematico de nivel competitivo: MATH-500 al 98,00% en modo greedy con contexto de 16K, y GSM8K al 96,74%.
- Generacion y resolucion de codigo: HumanEval+ al 93,90% y MBPP+ al 80,69%.
- Razonamiento general de opcion multiple: MMLU-Pro al 77,60% con contexto de 16K.
- Manejo de contexto muy largo con recuperacion de informacion: Passkey al 100% de 4K a 256K tokens en Smart-10GB, y de 4K a 480K con el pack UltraCtx-8GB.
- Decodificacion especulativa sin perdida: MTP intercambiable con equivalencia greedy bit-exact.
- Prefill acelerado de contexto largo: 131.072 tokens en 89,42 s (1.465,83 tok/s) frente a 348,50 s del baseline LAMQ D1.
- Modo de razonamiento interno mediante etiquetas think (segun el campo base_model y el ecosistema Inkling).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia matematica de alta precision en produccion educativa: el modelo resuelve enunciados de competicion con 490 de 500 aciertos en MATH-500, por lo que puede usarse como tutor automatizado o corrector de problemas con resolucion paso a paso mediante etiquetas think.
- Generacion de codigo en pipelines de CI/CD: HumanEval+ del 93,90% y MBPP+ del 80,69% lo hacen adecuado para sintetizar funciones auxiliares, escribir tests unitarios o autocompletar modulos en un runner con una unica V100.
- Procesamiento de documentos extensos en GPU: la ventana de 256K tokens permite resumir o extraer informacion de contratos, informes tecnicos o conjuntos de articulos en una sola pasada sin particionado ni swap de KV cache a CPU.
- Despliegue en infraestructura legacy: instituciones con servidores V100 de 16 GB pueden servir un modelo de razonamiento frontier a 62,68 tok/s con B=1 y 165,84 tok/s con B=8 sin migrar de hardware.
- Evaluacion y analisis de codigo sobre repositorios completos: el prefill de 128K a 1.465,83 tok/s permite indexar y responder preguntas sobre bases de codigo grandes con baja latencia inicial.
- Chatbot de atencion tecnica con contexto persistente: el paradigma multiturno combinado con un contexto de 256K permite mantener el historial completo de una sesion larga sin recortar y sin necesidad de un GPU de clase A100 u H100.
- Aplicaciones edge/de laboratorio: la variante UltraCtx-8GB (8,22 GB) con 480K tokens de contexto permite experimentos academicos de razonamiento de largo alcance en un portatil con GPU de 12-16 GB.
- Servicio por lotes gestionado con vLLM o runtimes compatibles: el throughput de 178,32 tok/s a B=8 (LoopCD OFF) lo hace viable para procesado por lotes de evaluaciones o clasificacion de texto.

## Benchmarks y rendimiento

### Comparativa frente a Qwen4-35B-A3B (referencia publicada, 113,6 GB)

| Benchmark | SpudQuant v3.1 (10,25 GB, 1x V100) | Qwen4-35B-A3B | Delta |
|---|---:|---:|---:|
| MATH-500 (@16K, greedy) | 98,00% (490/500) | 97,6% | +0,40 pts |
| GSM8K | 96,74% (1.276/1.319) | 96,5% | +0,24 pts |
| HumanEval+ | 93,90% (154/164) | 90,9% | +3,00 pts |
| MBPP+ | 80,69% (305/378) | 70,6% | +10,09 pts |
| MMLU-Pro (@16K, greedy) | 77,60% (388/500) | 85,6% | -8,00 pts |
| Media de 5 benchmarks | 89,39% | 88,24% | +1,15 pts |

Nota de la model card: los resultados de SpudQuant v3.1 se midieron con el harness `zc-grade/3-r13` y `grade_hard/20261128-r2` a temperatura greedy; los de Qwen4-35B-A3B son cifras publicadas (cross-harness).

### Comparativa interna y agregados

| Metrica | Valor |
|---|---:|
| Macro-7 (2.388 items evaluados, 0 errores de infraestructura) | 89,70% |
| Baseline LAMQ D1 (12,8 GB, 4 bits) | 87,57% (delta +1,09 pts, McNemar p = 0,00734, 57W/31L, IC95% [+0,32, +1,86]) |
| Referencia publicada B300 / SGLang TP=4 sobre los mismos 7 suites | 88,98% |
| MATH-500 @16K, desglose por nivel | L1 100%, L2 100%, L3 99,05%, L4 99,22%, L5 94,03% |
| Tier A (160) en MATH-500 | 159/160 = 99,38% |
| Slice40 | 34/40 (% sobre Tier A: +5,0 pts vs LAMQ D1 con 32/40) |
| Tier A (600) | 523/600 = 87,17% |

### Rendimiento de inferencia en 1x V100-PCIE-16GB

| Configuracion | Throughput | Pico de VRAM |
|---|---:|---:|
| LoopCD ON, B=1 | 62,68 tok/s | 11.324 MiB |
| LoopCD ON, B=8 | 165,84 tok/s | 11.324 MiB |
| LoopCD OFF, B=1 | 65,50 tok/s | no disponible |
| LoopCD OFF, B=8 | 178,32 tok/s | no disponible |
| LoopCD + MTP (media) | 78,54 tok/s (87,08 decode / 87,42 wall @4K) | 10.962 MiB, 56 grados C |
| Prefill 128K en frio | 89,42 s (1.465,83 tok/s) | 13.628 MiB (13.668 MiB par ABBA) |
| Passkey Smart-10GB (4K-256K) | 9/9 = 100% | 13.760 MiB |
| Passkey UltraCtx-8GB (4K-480K) | 11/11 = 100% | 14.578 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 10,25 GB (9,54 GiB) residente en GPU en el pack Smart-10GB; 8,22 GB (8,0 GiB) en el pack companion UltraCtx-8GB (2,29 bpw).
- El pico medido en contexto largo es de 13.760 MiB (Smart-10GB, 256K tokens) y 14.578 MiB (UltraCtx-8GB, 480K tokens), ambos dentro del limite de 15.000 MiB de una V100-16GB.
- GPU recomendadas: Tesla V100-PCIE-16GB (verificada con el runtime `ink2_serve-spudquant-v3`); no se han publicado mediciones en A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: el pack Smart-10GB requiere ~10-11 GB de VRAM, por lo que en teoria cabe en RTX 3080 12 GB, RTX 4080/4090 16-24 GB o GPUs equivalentes; no hay datos verificados de ejecucion en estas tarjetas.
- Opciones de despliegue: el repositorio incluye el runtime propio `ink2_serve-spudquant-v3`; no se menciona compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 128K en 89,42 s en frio, lo que corresponde a ~1.466 tok/s de prefill.
- Temperatura reportada en operacion: 56-65 grados C.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpudQuant v3.1 Zero-Cool-Mini (este) | 10,25 GB (2,96 bpw) | 256K (480K con UltraCtx-8GB) | Media 89,39% en 5 benchmarks; Macro-7 89,70% | apache-2.0-with-upstream-terms | Hugging Face (66 descargas al consultar) |
| Blackfrost-Research/Zero-Cool-Mini | no disponible | no disponible | Referencia B300/SGLang TP=4 con 88,98% en 7 suites | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (referencia publicada) | 113,6 GB | no disponible | Media 88,24% en 5 benchmarks; superior en MMLU-Pro | no disponible | no disponible |
| LAMQ D1 (baseline 4 bits del mismo modelo, 12,8 GB) | 12,8 GB | no disponible | Macro-7 87,57% | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultado de MATH-500 y MMLU-Pro con contexto de 16K se evaluaron repartiendo la carga entre 2x V100-16GB para acelerar el harness; los numeros de contexto largo estan verificados en 1x V100.
- Las cifras de SpudQuant v3.1 se midieron con un harness propio distinto al de las referencias publicadas (Qwen4-35B-A3B, Blackfrost oficial), por lo que la comparativa es cross-harness y no estrictamente equivalente.
- SpudQuant v3.1 pierde 8,00 puntos en MMLU-Pro frente a Qwen4-35B-A3B, por lo que no es la mejor opcion para razonamiento general de opcion multiple.
- La licencia es `other` con nombre `apache-2.0-with-upstream-terms`; las condiciones heredadas del modelo base (Zero-Cool-Mini / Inkling-2-Mini) no estan detalladas en la informacion disponible y pueden restringir el uso comercial, por lo que conviene revisar el fichero LICENSE antes de desplegar.
- El repositorio depende de un runtime propietario o especifico (`ink2_serve-spudquant-v3`); el uso con stacks habituales (vLLM, llama.cpp, Ollama, TGI) no esta documentado.
- Los pesos cuantizados a 2,96 bpw introducen una perdida de precision residuo respecto al checkpoint original; aunque el autor reporta equivalencia bit-exact en greed con LoopCD+MTP, los modos de muestreo no greedy no han sido validados con la misma exhaustividad.
- Los idiomas soportados no estan documentados; es probable que la capacidad multilingue dependa del modelo base y no se han publicado evaluaciones multilingues.
- Los resultados de Passkey son una prueba sintetica de recuperacion puntual y no garantizan la calidad de razonamiento en contextos largos con informacion densa y contradictoria.
- Riesgo de alucinacion en tareas fuera de dominio: no hay evidencia publicada de calibrar el modelo en dominios distintos de matematica y codigo.
- Sesgos: no se ha publicado auditoria de sesgos de este checkpoint quantizado ni del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoLordsLaboratory/SpudQuant-v3.1-Zero-Cool-Mini-2.96bpw-FQ1
- Modelo base Blackfrost-Research/Zero-Cool-Mini: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo origen thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Imagen comparativa referenciada en la model card: ./spudquant_v31_comparison_card.png (dentro del repositorio)
- Fichero de licencia: ./LICENSE (dentro del repositorio)
- Papers, blogs, demos y repositorio del runtime: no disponibles en la informacion proporcionada

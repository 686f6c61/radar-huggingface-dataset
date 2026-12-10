# RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4

## Resumen

Qwen4-35B-A3B-EuroGEC-v2-NVFP4 es una especializacion del modelo MoE Qwen4-35B-A3B de Alibaba, publicada por RheinIndustries, orientada a la correccion gramatical y ortografica en 12 lenguas europeas (checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano). Sobre el modelo base se ha aplicado un ajuste fino con tecnicas rsLoRA y una fusion de pesos ("rewarded soup") que combina un checkpoint SFT con variantes optimizadas mediante CPO para maximizar precision y reducir sobreedicion.

El resultado se ha cuantizado en formato NVFP4 (FP4 con escalas FP8) mediante NVIDIA ModelOpt, con una fusion quirurgica que preserva byte a byte los expertos MoE enrutados y la tabla PLE en FP8, de modo que el error de cuantizacion en esos tensores es del 0 %. El modelo incorpora ademas los pesos oficiales de Multi-Token Prediction (MTP) de Alibaba, lo que acelera la decodificacion especulativa entre un 15 y un 20 %.

Con 56.823 millones de parametros totales (35B en el nombre comercial, ~3B activos por token segun el sufijo A3B), el modelo esta pensado para servirse en una unica GPU de consumo NVIDIA RTX 5090 (32 GB GDDR7, sm_120a) usando SGLang, lo que lo convierte en una opcion practica para despliegues de correccion linguistica en produccion sobre hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe / qwen4_exp) con capas Mamba SSM y tabla PLE (N-gram) en capa 1; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3B (sufijo A3B del modelo base; no se detalla el reparto exacto en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas FP8) en expertos MoE enrutados; FP8 en tabla PLE; BF16 en matrices rsLoRA fusionadas y modulos Mamba/KV; pesos base en safetensors |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con SGLang |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con componentes hibridos: capas Mamba SSM en BF16 y una tabla PLE (N-gram) de 20.5B parametros en la capa 1, mantenida en FP8. Sobre el checkpoint base se aplico un ajuste fino con rsLoRA asimetrico (AsymPeak_rsLoRA, 1.500 pasos de SFT) y posteriormente una seleccion por "rewarded soup": una combinacion lineal de pesos (0.65 * SFT + 0.35 * PGuard-CPO) que maximiza el F0.5 de edicion y reduce la tasa de sobreedicion en textos limpios. Se generaron tambien variantes con CPO orientadas a recall y a proteccion de precision.

La cuantizacion se realizo con NVIDIA ModelOpt a NVFP4 para los expertos MoE enrutados y FP8 para la tabla PLE, con una fusion quirurgica verificada por SHA-256: 6 de 11 shards cuantizados se preservaron byte a byte (0 % de error de cuantizacion), mientras que 134 matrices rsLoRA y 62 modulos BF16 se fusionaron en tensores BF16 puros (mean_rel_delta_norm = 0.046468). Los pesos MTP (31 tensores mtp.*) se injertaron desde RadixArk/Qwen4-35B-A3B-NVFP4, lo que aporta decodificacion especulativa con una mejora del 15-20 % en velocidad. La receta de produccion verificada combina MTP3 NEXTN con KV en BF16 y Mamba SSM en BF16.

## Capacidades

- Correccion gramatical, ortografica y de estilo en 12 lenguas europeas, con salida en texto plano o en JSON explicado (99.2 % de JSON valido en el benchmark del autor).
- Traduccion multilingue directa entre pares de lenguas europeas (66 pares, 132 direcciones), incluyendo pares sin el ingles como pivote.
- Generacion de texto general y retencion de capacidades del modelo base: codigo, hechos, logica y matematicas (97.5 % de acierto en el conjunto de retencion de 40 preguntas).
- Capacidades multimodales de entrada image-text-to-text heredadas del modelo base (pipeline declarado image-text-to-text).
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con los pesos oficiales de Alibaba.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Modo "thinking" con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el modelo puede procesar textos en cualquiera de las 12 lenguas y devolver correcciones con F0.5 de 0.7779 y una tasa de sobreedicion del 2.22 % en textos limpios, lo que lo hace apto para revision automatica de articulos, informes o documentacion tecnica sin introducir cambios innecesarios.
- Correccion con justificacion explicada: la variante de salida JSON (F0.5 de 0.7606, 99.2 % de JSON valido) permite integrar el modelo en herramientas de escritura que muestran al usuario que se ha corregido y por que, util en entornos educativos o de asistencia a la redaccion.
- Traduccion interna entre lenguas europeas: con un chrF++ de 60.67 en 66 pares y 59.56 en pares directos sin ingles, el modelo sirve para localizar documentacion corporativa entre, por ejemplo, aleman y polaco o frances e italiano sin depender de un pivote en ingles.
- Atencion al cliente multilingue: el modelo puede normalizar y corregir mensajes de usuarios en 12 idiomas antes de pasarlos a un sistema de tickets o a un clasificador, reduciendo ruido ortografico en el pipeline.
- Preprocesado de datasets multilingues: dado su rendimiento en correccion y traduccion, puede usarse para limpiar y normalizar corpus europeos (por ejemplo, para entrenar otros modelos) con un coste de inferencia bajo gracias a la cuantizacion NVFP4 y a los ~3B parametros activos por token.
- Despliegue en estacion de trabajo con una RTX 5090: la receta verificada (SGLang, MTP3 NEXTN, KV en BF16, PLE offload a memoria fijada) alcanza 297.4 tok/s en GEC con concurrencia 1 y 189.3 tok/s agregados con concurrencia 16, lo que permite servir correccion y traduccion en local sin GPU de datacenter.
- Votacion por mayoria en edicion (n=4, T=0.35): sin reentrenamiento, esta tecnica reduce la tasa de sobreedicion del 3.89 % al 2.78 % manteniendo el F0.5, util en pipelines donde la precision sobre textos ya correctos es critica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (480 filas, 12 idiomas) | Edit F0.5 | 0.7779 |
| EuroGEC-Real-12L | Precision | 0.8554 |
| EuroGEC-Real-12L | Recall | 0.5710 |
| EuroGEC-Real-12L (180 filas limpias) | Clean Over-Edit Rate | 0.0222 |
| Explained JSON GEC (120 filas) | F0.5 | 0.7606 |
| EuroMT-Clean-12L (396 filas) | chrF++ 66 pares | 60.67 |
| EuroMT-Clean-12L | chrF++ directo X<->Y | 59.56 |
| EuroMT-Clean-12L | chrF++ EN<->X | 66.43 |
| General Retention (40 preguntas) | Accuracy | 0.9750 |

Comparativa interna de candidatos del autor (NVFP4, 1.036 filas verificadas):

| Candidato | F0.5 | Precision | Recall | Clean OE | JSON F0.5 | Retencion |
|---|---|---|---|---|---|---|
| EuroGEC_v2_SFT | 0.7445 | 77.9 % | 63.3 % | 9.44 % | 0.7260 | 95.0 % |
| EuroGEC_v2_Soup35 (elegido) | 0.7779 | 85.5 % | 57.1 % | 2.22 % | 0.7606 | 97.5 % |
| EuroGEC_v2_RewardSoup | 0.7727 | 85.8 % | 55.2 % | 2.22 % | 0.7465 | 92.5 % |

Rendimiento de inferencia verificado en 1x RTX 5090 (32 GB GDDR7, sm_120a, ~29.69 GiB de VRAM, PLE de 20.5B en memoria fijada): 297.4 tok/s en GEC con concurrencia 1 (p50 305.2), 261.7 tok/s en traduccion automatica y 189.3 tok/s agregados con concurrencia 16, usando MTP3 NEXTN con KV en BF16 y Mamba SSM en BF16.

## Requisitos de hardware

- VRAM estimada: ~29.69 GiB en la configuracion verificada con una RTX 5090, incluyendo el offload de la tabla PLE de 20.5B a memoria fijada del host.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB GDDR7, sm_120a) es el objetivo verificado; no se documentan otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 (Blackwell, sm_120a). No se confirma compatibilidad con GPU de generaciones anteriores.
- Opciones de despliegue: SGLang (main) con flashinfer >= 0.7.5.post1 y transformers >= 5.26.0. No se mencionan llama.cpp, Ollama ni TGI.
- Nota de compilacion: en hosts multinucleo con <= 128 GB de RAM, exportar MAX_JOBS=4 y FLASHINFER_JIT_MAX_JOBS=4 antes de lanzar SGLang para evitar que la compilacion paralela de fused_moe_120 y el PLE fijado de 40 GB disparen el OOM killer de Linux.
- Configuracion SGLang: reflejar en config.json architectures: ["Qwen4ExpForConditionalGeneration"] y model_type: "qwen4_exp" (text_config.model_type: "qwen4_exp_text").
- Latencia y throughput: 297.4 tok/s (C=1, GEC), 261.7 tok/s (traduccion), 189.3 tok/s agregados (C=16).
- Advertencia: no activar FP8 KV (penaliza -1.09 de F0.5) ni PLE+NGRAM sin desenrollar (paridad greedy del 58.3 % por desincronizacion del historial de anillo PLE con tokens rechazados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroGEC-v2-NVFP4 | 56.8B totales, ~3B activos | no disponible | Correccion GEC 12 lenguas europeas, NVFP4 | Apache 2.0 | Hugging Face, SGLang |
| Qwen4-35B-A3B (base) | 35B (segun nombre comercial) | no disponible | Modelo generalista MoE multimodal | Apache 2.0 (heredada) | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2 | no disponible | no disponible | Mismo ajuste fino, sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; deben tratarse como orientativos hasta su reproduccion independiente.
- El recall de edicion es moderado (57.1 %): el modelo prioriza precision y bajo sobreedicion, por lo que puede dejar pasar errores que otros sistemas mas agresivos corregirian.
- La especializacion en correccion y traduccion puede degradar capacidades generales del modelo base; la retencion medida es del 97.5 % en un conjunto reducido de 40 preguntas, insuficiente para descartar olvido catastrofico en otras tareas.
- El modelo esta disenado y verificado para una unica RTX 5090 con SGLang; no se documenta su funcionamiento en otras GPU, backends o configuraciones multi-GPU.
- Riesgo de alucinacion inherente a los modelos de lenguaje: en tareas de correccion puede introducir cambios no solicitados o justificaciones incorrectas en la salida JSON, aunque la tasa de sobreedicion medida en textos limpios es baja (2.22 %).
- No se detalla la longitud de contexto soportada, lo que impide garantizar el procesamiento de documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B y de los pesos MTP injertados.
- La configuracion de produccion requiere versiones minimas concretas (transformers >= 5.26.0, SGLang main, flashinfer >= 0.7.5.post1) y ajustes especificos de compilacion; configuraciones incorrectas (FP8 KV, PLE+NGRAM desenrollado) degradan la calidad de forma significativa.
- Sesgos conocidos: no se documentan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia con pesos MTP: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset de evaluacion GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset de evaluacion de traduccion: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L

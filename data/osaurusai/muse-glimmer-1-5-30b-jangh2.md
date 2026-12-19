# OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2

## Resumen

OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2 es una cuantizacion JANG (GPTQ con Hessian completa) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, empaquetada en formato MLX para Apple Silicon. El autor, OsaurusAI, mantiene el runtime Osaurus (v1.0.24 o superior, `model_version: 2`) y distribuye el modelo junto con un drafter especulativo DFlash-2 pre-cuantizado en `q4/g64`.

El modelo base es un vision-language de 30B (29,78B parametros en BF16) con arquitectura de 52 capas que combina 39 capas de atencion de ventana deslizante (2048 tokens, RoPE 500000) y 13 capas globales NoPE, con una longitud maxima de contexto de 1.048.576 tokens. Soporta texto, imagen y video, razonamiento configurable (`reasoning_effort`: low, medium, high, xhigh) y tool calling nativo con gramatica ATEM.

La relevancia de esta variante concreta es su tamano: 14,32 GB en 4 shards (3,85 bits/peso efectivos sobre los 29,78B parametros del fuente), mas 1,71 GB del drafter, para un total de descarga de 16,03 GB. Es el bundle mas agresivo de la familia JANG, pensado para ejecutar un modelo multimodal de 30B en hardware Apple Silicon con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (39 sliding-window 2048 con RoPE 500000 + 13 globales NoPE: 3, 7, ..., 51) con torre de vision |
| Parametros totales | 29,78B (fuente BF16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | JANGH2: 8-bit affine g64 en atencion, embeddings y lm_head; 2-bit Hadamard-32 odd-cubic (`jangtq2`) con GPTQ full-Hessian en las 52x3 proyecciones MLP; 6-bit affine g64 en 303 lineales de la torre de vision/adapter/projection; patch embedding, position table, norms y biases en BF16 sin perdida |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (4 shards de 4 KiB alineados) + drafter en `dflash2/` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de atencion: 39 capas con ventana deslizante de 2048 tokens y RoPE con base 500000, combinadas con 13 capas globales sin codificacion posicional (NoPE) situadas en las capas 3, 7, ..., 51. Esta mezcla permite alcanzar un contexto maximo de 1.048.576 tokens sin el coste cuadratico de una atencion completamente global. El componente de vision procesa imagenes y video (`use_ij_pos_encoding: true`, `video_compression_ratio: 4`) mediante 303 capas lineales de torre, adapter y proyeccion.

La cuantizacion JANGH2 se calibro con un forward nativo en BF16 (`allow_tf32=False`) y Hessianas completas `X^T X` acumuladas en FP64 sobre aproximadamente 1,08M tokens. El conjunto de calibracion cubre los cuatro niveles de `reasoning_effort`, 32 lenguajes de programacion, tool calling agente con ATEM, flujos de terminal, diseno de UI/frontend, capturas reales de interfaz web, graficos/tablas/codigo-OCR, clips de video de 8 fotogramas y secuencias de contexto largo (>2048 tokens) que ejercitan todas las capas NoPE globales. Cada matriz cuantizada usa seleccion estricta entre GPTQ y RTN con Hessiana completa.

El bundle incluye un drafter especulativo DFlash-2 pre-cuantizado en `q4/g64` (1,71 GB) con `block_size: 16` y tap layers en `[1, 13, 25, 37, 49]`, lo que habilita decodificacion especulativa en el runtime Osaurus. Las normas RMSNorm con pesos centrados en cero se conservan sin desplazar en BF16; el runtime aplica `+1` una sola vez al cargar.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Entrada multimodal: texto, imagenes y video (ratio de compresion 4).
- Tool calling nativo mediante gramatica ATEM.
- Razonamiento agente multi-paso y flujos de terminal.
- Generacion de codigo en 32 lenguajes de programacion (segun los datos de calibracion).
- Capacidades multilingues, con rendimiento notablemente inferior al ingles segun los datos de fidelidad.
- Decodificacion especulativa integrada mediante el drafter DFlash-2.
- Muestreo recomendado: `do_sample: true`, `temperature: 1.0`, `top_p: 0.95`, `top_k: 64`.
- Separacion de streams de razonamiento (`to=self`) y respuesta visible (`to=user`).

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: el modelo esta calibrado especificamente en flujos de terminal y tool calling ATEM, con 2151 tokens de evaluacion en el dominio `terminal` (KL 0,2198, Top-1 87,08%). Se usaria como agente que ejecuta comandos, interpreta salida y encadena pasos multi-paso.
- Asistentes de codigo en local sobre Apple Silicon: con 7454 tokens evaluados en `coding` (KL 0,1629, Top-1 86,46%) y soporte de 32 lenguajes, es adecuado para autocompletado, refactorizacion y generacion de tests en un portatil o Mac Studio sin GPU dedicada.
- Analisis de interfaces y OCR de diseno: los dominios `vl_design_ocr` (KL 0,0928, Top-1 91,84%) y `vl_gui_design` (KL 0,1153, Top-1 88,32%) muestran la mejor fidelidad del bundle tras razonamiento y agentes, lo que lo hace apto para inspeccion de capturas web, extraccion de texto de imagenes y revision de layouts.
- Procesamiento de video corto: soporta entrada de video con ratio de compresion 4 y se calibro con clips de 8 fotogramas, util para resumen de clips, descripcion de escenas o extraccion de informacion de grabaciones breves.
- Razonamiento con presupuesto de computo ajustable: el parametro `reasoning_effort` permite degradar a `low` o `medium` en tareas simples (KL 0,1298 y 0,0959 respectivamente) y subir a `high` o `xhigh` en problemas complejos, controlando latencia y consumo.
- Contexto largo en local: con 1.048.576 tokens de ventana y 474 tokens evaluados en `longctx_gt2048` (KL 0,0528, Top-1 90,30%), sirve para analisis de repositorios, documentos extensos o historiales de conversacion largos sin salir del equipo.
- Despliegue en aplicaciones macOS nativas: al estar empaquetado para MLX y el runtime Osaurus, se integra en apps de escritorio con inferencia local y sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos proporcionados son metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia, evaluadas sobre 28.408 tokens held-out de texto y vision-lenguaje.

Fidelidad global frente a BF16:

| Metrica | Valor |
|---|---|
| KL media | 0,1626 |
| KL mediana | 0,0076 |
| KL p95 | 0,8061 |
| Acuerdo Top-1 | 88,13% |
| Delta NLL medio | +0,1613 |
| Cosine minima en tap layers DFlash-2 | 0,9347 |

Desglose por dominio:

| Dominio | Tokens | KL media | Top-1 | Delta NLL |
|---|---:|---:|---:|---:|
| `agentic_atem` | 1381 | 0,0274 | 95,80% | +0,0243 |
| `coding` | 7454 | 0,1629 | 86,46% | +0,1682 |
| `design_ui` | 1792 | 0,4132 | 76,00% | +0,4078 |
| `longctx_gt2048` | 474 | 0,0528 | 90,30% | -0,0443 |
| `multilingual` | 1792 | 0,5255 | 73,72% | +0,5520 |
| `reasoning` | 8064 | 0,0777 | 93,29% | +0,0718 |
| `terminal` | 2151 | 0,2198 | 87,08% | +0,2224 |
| `vl_design_ocr` | 2304 | 0,0928 | 91,84% | +0,0858 |
| `vl_gui_design` | 2996 | 0,1153 | 88,32% | +0,1132 |

Desglose por `reasoning_effort`:

| Nivel | Tokens | KL media | Top-1 | Delta NLL |
|---|---:|---:|---:|---:|
| `low` | 4175 | 0,1298 | 88,69% | +0,1312 |
| `medium` | 4813 | 0,0959 | 91,34% | +0,0923 |
| `high` | 8040 | 0,1647 | 88,32% | +0,1686 |
| `xhigh` | 11380 | 0,2013 | 86,44% | +0,1963 |

Fidelidad de estados ocultos en tap layers DFlash-2:

| Tap layer | Cosine media | Rel-L2 media |
|---|---:|---:|
| L01 | 0,995130 | 0,10837 |
| L13 | 0,985119 | 0,18327 |
| L25 | 0,976270 | 0,21659 |
| L37 | 0,952713 | 0,28012 |
| L49 | 0,934666 | 0,34224 |

Comparativa interna de la familia JANG:

| Bundle | Shards | Drafter | bpw | KL media | Top-1 | Delta NLL | Cosine min DFlash-2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| JANG_6M | 25,98 GB | 1,71 GB | 6,98 | 0,0021 | 98,83% | +0,0011 | 0,9982 |
| JANG_4M | 20,80 GB | 1,71 GB | 5,59 | 0,0107 | 96,87% | +0,0088 | 0,9918 |
| JANGH2 | 14,32 GB | 1,71 GB | 3,85 | 0,1626 | 88,13% | +0,1613 | 0,9347 |

## Requisitos de hardware

- Memoria para pesos: 14,32 GB (13,34 GiB) de shards mas 1,71 GB de drafter; descarga total de 16,03 GB. La VRAM o memoria unificada estimada para inferencia es de aproximadamente 16 a 18 GB solo para pesos, a lo que hay que sumar cache KV y overhead del runtime; el dato exacto de memoria total no esta disponible.
- Plataforma: exclusivamente Apple Silicon (MLX / `vmlx-swift` / Osaurus). No hay soporte documentado para CUDA, ROCm ni CPU x86.
- GPU recomendadas: no disponible. El modelo esta pensado para memoria unificada de Apple Silicon; no se especifican modelos concretos de Mac.
- Encaje en GPU de consumo: no aplica en el sentido habitual; en Apple Silicon requiere equipos con al menos 32 GB de memoria unificada para operar con margen, aunque el minimo exacto no esta publicado.
- Opciones de despliegue: runtime Osaurus 1.0.24 o superior (`model_version: 2`) con MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter DFlash-2 (`block_size: 16`) esta integrada y deberia reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras variantes JANG del mismo modelo base. No hay datos de modelos de terceros de tamano o categoria equivalentes.

| Modelo | Parametros | Contexto | Fidelidad (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JANGH2 | 29,78B (3,85 bpw) | 1.048.576 | 0,1626 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-JANG_4M | 29,78B (5,59 bpw) | 1.048.576 | 0,0107 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-JANG_6M | 29,78B (6,98 bpw) | 1.048.576 | 0,0021 | Apache 2.0 | Hugging Face, MLX |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29,78B | 1.048.576 | referencia | Apache 2.0 (segun el bundle) | Hugging Face |

Alternativas de otros autores: no disponible.

## Limitaciones y advertencias

- La cuantizacion a 3,85 bits/peso degrada de forma apreciable la fidelidad: KL media de 0,1626 y acuerdo Top-1 del 88,13% frente a 0,0021 y 98,83% del bundle JANG_6M. Para tareas sensibles a precision conviene usar JANG_4M o JANG_6M.
- El dominio `multilingual` es el mas afectado (KL 0,5255, Top-1 73,72%); el modelo rinde claramente peor fuera del ingles.
- El dominio `design_ui` tambien muestra degradacion notable (KL 0,4132, Top-1 76,00%).
- El nivel `xhigh` de razonamiento, que es el valor por defecto, presenta la peor fidelidad entre los niveles (KL 0,2013, Top-1 86,44%); bajar a `medium` mejora la fidelidad a costa de profundidad de razonamiento.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni CPU x86 con las herramientas documentadas.
- Requiere el runtime Osaurus 1.0.24 o superior con `model_version: 2`; versiones anteriores no cargaran el formato.
- Las normas RMSNorm se almacenan sin desplazar en BF16 y el runtime aplica `+1` al cargar; un runtime que no implemente esta convencion producira salidas incorrectas.
- Riesgo de alucinacion: no se documenta. Al ser una cuantizacion agresiva, la tasa de alucinacion puede ser superior a la del modelo BF16, pero no hay datos publicados.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de desplegar en produccion.
- El recuento de descargas y likes es cero en el momento de la consulta; el modelo es reciente (creado el 19 de diciembre de 2026) y no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Bundle JANG_6M: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M
- Bundle JANG_4M: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M
- Runtime Osaurus: https://osaurus.ai

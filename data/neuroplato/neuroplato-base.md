# NeuroPlato/neuroplato-base

## Resumen

NeuroPlato es un modelo fundacional de actividad cerebral visual desarrollado por investigadores de la Universidad de Tsinghua (Dongyang Li, Fan Ye, Liyuan Wang y Xiaoxuan Jia). Su objetivo es poner imagenes y registros cerebrales en un unico espacio latente compartido, de modo que un mismo conjunto de pesos pueda procesar senales de distintos tipos, modalidades y especies: EEG, MEG y fMRI humanos, actividad multiunitaria y LFP de macaco, y spikes y calcium imaging de raton.

El modelo resuelve tres tareas con los mismos pesos: decoding (cerebro a imagen), encoding (imagen a cerebro) y conversion entre senales cerebrales (incluso entre especies, como MEG humano a macaco). Se entrena desde cero sobre 6,5 millones de ensayos procedentes de 16 datasets de neurociencia, con tokenizadores sensibles a los sensores para que nuevos sujetos y especies puedan integrarse sin reentrenamiento completo.

Es relevante porque unifica en una sola arquitectura multimodal un problema historicamente fragmentado en un modelo por dataset, y lo publica con cuatro tamanos (S, M, L y XL, de 49,4 M a 587,1 M de parametros) bajo licencia MITNC-1.0, con libreria propia y una demo en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con tokenizadores sensibles a sensores (width x blocks segun tamano: 128x6 S, 256x8 M, 384x12 L, 512x16 XL); encoder de imagen congelado |
| Parametros totales | 49,4 M (S), 113,9 M (M), 278,8 M (L, por defecto), 587,1 M (XL); excluyen el encoder de imagen congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, no de lenguaje) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE License) |
| Formato de pesos | safetensors |

El repositorio ocupa 5,7 GB e incluye los pesos de los cuatro tamanos en subcarpetas (raiz para L, `M/`, `S/`, `XL/`). La carga se realiza mediante `from_pretrained()` o `from_pretrained(size="XL")`.

## Arquitectura y entrenamiento

NeuroPlato utiliza un transformer multimodal que procesa registros cerebrales mediante tokenizadores especificos por tipo de sensor, lo que le permite aceptar senales heterogeneas (EEG, MEG, fMRI, multi-unit activity, LFP, spikes y calcium imaging) con una sola arquitectura. El encoder de imagen esta congelado y la salida se proyecta a un espacio compartido donde imagenes y registros cerebrales son comparables, habilitando decoding, encoding y conversion entre senales.

El entrenamiento se realizo desde cero sobre 6,5 millones de ensayos extraidos de 16 datasets, incluyendo THINGS-EEG1/2, THINGS-MEG, THINGS-fMRI, NSD, LAION-fMRI, BOLD5000, Alljoined-1.6M, NOD, AVS, TVSD, MTSD, CNeuroMod-THINGS y datos de raton (Du et al. 2025), entre otros. No consta informacion sobre RLHF o DPO, ni sobre el numero total de tokens de entrenamiento.

## Capacidades

- Decoding cerebro a imagen: identifica que imagen se ha visto entre 200 candidatos con un 97,4% de top-1 usando EEG humano; 100% en macaco (multi-unit activity y LFP).
- Encoding imagen a cerebro: predice la respuesta cerebral ante una imagen nueva.
- Conversion cerebro a cerebro: transforma registros entre modalidades y especies (por ejemplo, MEG humano a respuesta de macaco).
- Manejo de siete senales cerebrales distintas: EEG, MEG, fMRI, multi-unit activity, LFP, spikes y calcium imaging.
- Generalizacion a nuevos sujetos: 26,2% de top-1 en participantes de EEG no vistos en entrenamiento (azar 0,5%).
- Generalizacion a multiples especies: humanos, macacos y ratones.
- Tarea de feature-extraction (pipeline declarado); el modelo produce representaciones latentes de imagenes y registros cerebrales.
- Sin capacidad de generacion de texto, tool calling, agentes ni vision general; no es un VLM ni un LLM.

## Casos de uso

- Investigacion en neurociencia visual: usar el modelo para cuantificar que imagenes prefiere un sujeto ante estimulos nuevos, midiendo top-1 retrieval en registros de EEG o fMRI ya recogidos.
- Brain-computer interfaces (BCI) no invasivas: integrar NeuroPlato en un sistema EEG para inferir la imagen observada en tiempo real, con base en el 97,4% de top-1 de THINGS-EEG2.
- Estudios comparados entre especies: convertir registros de macaco a formato humano o viceversa para comparar respuestas visuales sin grabar nuevas sesiones.
- Validacion de datasets de neuroimagen: usar encoding (imagen a cerebro) para predecir respuestas y detectar ensayos anómalos o mal etiquetados en un dataset antes de publicar.
- Investigacion en raton: decodificar la actividad de la corteza visual (Neuropixels y calcium imaging) para estudiar representacion de imagenes en modelos animales.
- Desarrollo de nuevos modelos predictivos: emplear las representaciones latentes como feature extractor para clasificar estados cognitivos o entrenar clasificadores ligeros encima.
- Docencia y demostraciones: la demo en vivo de Hugging Face y los nueve registros de ejemplo permiten mostrar decoding en multiples modalidades sin montar un pipeline propio.

## Benchmarks y rendimiento

Resultados de image retrieval en imagenes no vistas, para individuos incluidos en entrenamiento (tamano L, media de dos ejecuciones, repeticiones promediadas; NOD muestra cada imagen una vez):

| Benchmark | Senal | Individuos | Candidatos | Azar | Top-1 |
|---|---|---|---|---|---|
| THINGS-EEG2 | EEG humano | 10 | 200 | 0,5% | 97,4% |
| THINGS-EEG1 | EEG humano | 40 | 200 | 0,5% | 28,1% |
| Alljoined-1.6M | EEG humano | 16 | 200 | 0,5% | 25,5% |
| NOD | EEG humano | 19 | 206-412 | <=0,49% | 5,1% |
| THINGS-MEG | MEG humano | 4 | 200 | 0,5% | 81,8% |
| NOD | MEG humano | 30 | 103-412 | <=0,97% | 5,4% |
| AVS | MEG humano | 4 | 964-990 | <=0,10% | 2,7% |
| THINGS-fMRI | fMRI humano | 3 | 100 | 1,0% | 94,0% |
| NSD | fMRI humano | 4 | 300 | 0,33% | 97,4% |
| LAION-fMRI | fMRI humano | 4 | 881 | 0,11% | 93,1% |
| BOLD5000 | fMRI humano | 3 | 103 | 0,97% | 43,4% |
| TVSD | MUA / LFP de macaco | no disponible | 100 | 1,0% | 100% |
| MTSD | Spikes de raton | no disponible | 100 | 1,0% | 43,3% |
| Du et al. 2025 | Calcium imaging de raton | no disponible | 500 | 0,2% | 38,5% |

Top-1 por tamano (THINGS-EEG2, 200 candidatos, repeticiones promediadas, pesos publicados, una ejecucion de entrenamiento):

| Tamano | Parametros | Width x blocks | Peso | EEG top-1 |
|---|---:|---:|---:|---:|
| XL | 587,1 M | 512 x 16 | 2,35 GB | 98,2% |
| L | 278,8 M | 384 x 12 | 1,12 GB | 97,0% |
| M | 113,9 M | 256 x 8 | 0,46 GB | 96,6% |
| S | 49,4 M | 128 x 6 | 0,20 GB | 93,2% |

En participantes de EEG no vistos en entrenamiento (held-out), el modelo alcanza un 26,2% de top-1 (azar 0,5%).

## Requisitos de hardware

- Los pesos ocupan entre 0,20 GB (S) y 2,35 GB (XL); sin dato de VRAM concreta, el modelo mas pequeno deberia ejecutarse en cualquier GPU consumer moderna o incluso en CPU para prototyping.
- El tamano L (1,12 GB de pesos) cabe holgadamente en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080 o RTX 4090, asumiendo overhead ligero de activaciones.
- El tamano XL (2,35 GB de pesos) es viable en RTX 4080, RTX 4090 y GPUs profesionales (A100, H100, L40S).
- No se dispone de cifras oficiales de latencia ni throughput.
- Libreria propia `neuroplato`; no consta soporte en vLLM, llama.cpp, Ollama o TGI, ni versiones GGUF.
- Requiere tambien cargar el encoder de imagen congelado, cuyos requisitos no estan documentados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroPlato (L) | 278,8 M | Retrieval y encoding multimodal de senales cerebrales | 97,4% EEG (THINGS-EEG2), 94,0% fMRI | MITNC-1.0 | Hugging Face |
| Brain-diffuser / MindEye (referencias clasicas de decoding fMRI) | no disponible | Decoding de fMRI | no disponible | no disponible | literatura |
| Modelos especificos por dataset (EEG/fMRI) | no disponible | Una sola modalidad | no disponible | no disponible | literatura |
| Modelos de decoding de raton (Du et al., MTSD) | no disponible | Spikes / calcium imaging | no disponible | no disponible | literatura |

No se dispone de tablas comparativas oficiales con otros modelos publicados; la comparacion anterior es indicativa de categorias existentes en la literatura citada en la model card, no de resultados cotejados en condiciones equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; los resultados dependen fuertemente de la calidad y tamano de cada dataset (notese el contraste entre 97,4% en THINGS-EEG2 y 5,1-28,1% en datasets mas dificiles como NOD o THINGS-EEG1).
- Rendimiento muy variable segun benchmark: en NOD y AVS el top-1 es bajo en terminos absolutos, aunque superior al azar; hay que validar antes de usarlo en produccion.
- Generalizacion a nuevos sujetos limitada: 26,2% de top-1 en participantes de EEG held-out, muy lejos de los resultados con sujetos en entrenamiento.
- El tamano XL decodifica spikes de raton pero no los predice; L, M y S realizan ambas tareas.
- Los parametros publicados excluyen el encoder de imagen congelado, asi que el coste real de ejecucion es mayor que la cifra indicada.
- Licencia MITNC-1.0: prohibicion explicita de uso con Claude (NO CLAUDE License); revisar el archivo LICENSE antes de cualquier uso comercial.
- No se indica longitud de contexto ni tamanos maximos de registro o numero de canales soportados.
- Es un modelo de investigacion; no consta certificacion ni soporte para aplicaciones clinicas.
- Los benchmarks se reportan en configuracion controlada (repeticiones promediadas o NOD con presentacion unica); en escenarios reales con ruido y sin promediar los resultados seran inferiores.
- No hay informacion sobre cuantizacion, por lo que el despliegue se limita al formato safetensors y la libreria `neuroplato`.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-base
- Paper en arXiv: https://arxiv.org/abs/2612.24909
- Pagina del proyecto: https://neuroplato.github.io
- Codigo en GitHub: https://github.com/NeuroPlato/NeuroPlato
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/NeuroPlato/NeuroPlato
- Licencia: https://huggingface.co/NeuroPlato/neuroplato-base/blob/main/LICENSE
- Revision inicial `v1`: https://huggingface.co/NeuroPlato/neuroplato-base/tree/v1
- Referencias citadas en la model card (arXiv): 2206.08666, 2405.18765, 2412.07236, 2310.16046, 2403.11207, 2310.19812, 2305.05665, 2405.07987, 2103.00020, 2304.07193, 2508.10104, 2506.09985, 2511.21631, 2307.01952, 2308.06721

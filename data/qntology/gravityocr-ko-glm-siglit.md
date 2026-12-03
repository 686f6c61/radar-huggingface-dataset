# Qntology/GravityOCR-KO-GLM-SigLiT

## Resumen

GravityOCR-KO-GLM-SigLiT es un cabezal de proyección espacial y alineamiento de texto zero-shot de tipo SigLiT, destilado conjuntamente sobre los backbones de visión CogViT `post_layernorm_14x14` de dos modelos OCR: trillionlabs/GravityOCR-KO y trillionlabs/GravityOCR. Lo desarrolla el usuario Qntology y se distribuye como un artefacto ligero de 5,86 MB (`siglit_head.safetensors`) que se acopla a cualquiera de los dos backbones para tareas de layout documental, extracción de características visuales y anclaje de regiones (formularios, señales, tablas, títulos y guías).

El modelo no es un OCR generativo completo, sino un componente de percepción visual: proyecta parches de imagen a un espacio compartido con texto y permite clasificación zero-shot de regiones documentales e industriales. Cubre 14 dominios (siete industriales como `power_plant`, `semiconductor_fab` o `water_plant`, y siete documentales como `legal`, `finance` o `healthcare`) y ocho idiomas (zh, en, fr, es, ru, de, ja, ko).

Es relevante ahora porque está diseñado para despliegue on-device en aplicaciones Rust mediante el runtime Candle, con soporte de ROCm y Vulkan, y porque incluye artefactos auxiliares (sondas Ridge de 5 clases y un diccionario de 11 símbolos P&ID) orientados a consolas de ingeniería industrial. Su licencia Apache 2.0 y su reducido tamaño lo hacen atractivo para integrarse en pipelines de extracción documental sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal SigLiT de proyección visión-texto (spatial_conv 3x3 depthwise + ctx-gate) sobre backbone CogViT `post_layernorm_14x14` |
| Parametros totales | no disponible (el artefacto publicado pesa 5,86 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre parches de imagen, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, fr, es, ru, de, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`siglit_head.safetensors`), más `config.json` y binarios `.bin` auxiliares |
| Dominios | 14 (7 industriales + 7 documentales) |
| Backbones compatibles | trillionlabs/GravityOCR-KO y trillionlabs/GravityOCR |
| Runtime | Candle (Rust), con soporte ROCm `gfx1032` y Vulkan |

## Arquitectura y entrenamiento

El componente es un cabezal de proyección y alineamiento zero-shot que se aplica sobre las características de salida del backbone CogViT `post_layernorm_14x14`. Incorpora una convolución espacial depthwise de 3x3 y una compuerta de contexto (`--ctx-gate-max 0.024`) que modulan la proyección de parches para tareas de layout y anclaje de regiones. El entrenamiento se realizó de forma conjunta (destilación) sobre los dos backbones GravityOCR, de modo que el mismo fichero de pesos es compatible con ambos y la selección se hace por variable de entorno (`BLUEPRINT_OCR_MODEL` o `ZOROGRAVITY_OCR_MODEL`, con valores `GravityOCR-KO`/`gocr` o `GravityOCR`).

Los datos de entrenamiento combinan sintético limpio, benchmarks públicos reales (FUNSD, DocLayNet), planos de ingeniería P&ID y MEP, y degradaciones de tipo manuscrito, fax y redline. El autor reporta 971.968 parches de entrenamiento para la sonda `zoro-gravity` y 1.133.248 para la sonda `blueprint-sandbox` (esta última incluye P&ID). No se especifica el número total de tokens ni si hubo fases de RLHF o DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Extracción de características visuales de documentos y planos (pipeline `image-feature-extraction`).
- Clasificación zero-shot de regiones en 5 clases: `form`, `sign`, `table`, `title` y `guide`, mediante sonda Ridge.
- Detección y clasificación de símbolos P&ID en 11 clases (10 símbolos de equipamiento industrial más `none`).
- Alineamiento visión-texto multilingüe en 8 idiomas.
- Robustez frente a documentos degradados: manuscritos, fax, redlines y planos de ingeniería.
- Compatibilidad dual con los backbones GravityOCR-KO y GravityOCR sin recargar pesos distintos.
- Lectura de deltas en P&ID (`delta_probe`) y extracción de referencias KKS/DCIM/SEMI/ISA según la documentación del ecosistema.
- Inferencia on-device en Rust con Candle, incluyendo paridad numérica verificada frente a PyTorch.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un componente de percepción, no un LLM.

## Casos de uso

- Digitalización de formularios administrativos: la sonda de 5 clases identifica campos `form` con AUC 0,976 en held-out, lo que permite segmentar formularios escaneados antes de pasarlos a un motor OCR de texto.
- Procesamiento de planos P&ID en plantas industriales: el diccionario `symbol_dict.bin` alcanza top-1 0,996 (259/260) y 32/32 detecciones maestras en `PID-101..105`, útil para inventariar equipamiento en revisiones de ingeniería.
- Gestión documental legal y financiera: con AUC 0,9980 en el suite 10 (Legal/Log/Fin) el cabezal separa tablas, títulos y guías en contratos y estados financieros antes de la extracción de texto.
- Consolas de control on-device en entorno industrial: el proyecto `blueprint-sandbox` lo integra en una consola de 7 dominios (BuildingMep, Electrical, FireSafety, PowerPlant, AiDataCenter, SemiconductorFab, WaterPlant) que corre en hardware local con Vulkan o ROCm.
- Preprocesado de pipelines OCR multilingües: al cubrir 8 idiomas con AUC por encima de 0,99 en el suite 11, sirve como etapa de layout común para sistemas que atienden documentación en es, fr, de, ru, ja, ko, zh y en.
- Triaje de documentos degradados en archivos históricos: el suite 12 (rough/handwritten) mantiene AUC 0,9939, adecuado para digitalización de fondos con fax y manuscritos.
- Detección de señales y títulos en documentación técnica escaneada: las clases `sign` y `title` alcanzan AUC 0,996 en held-out, útiles para indexar planos y manuales.

## Benchmarks y rendimiento

Resultados reportados por el autor en suites held-out (V3.2 frente a V4.0):

| Suite | GravityOCR-KO V3.2 | GravityOCR-KO V4.0 | GravityOCR V3.2 | GravityOCR V4.0 |
|---|---:|---:|---:|---:|
| Suite 1 Forms CV (LOO AUC) | 0,9689 | 0,9875 | 0,9678 | 0,9866 |
| Suite 1 Forms Held-out 64 AUC | 0,9758 | 0,9895 | 0,9751 | 0,9889 |
| Suite 2 P&ID Master Acc (KO) | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Suite 2 P&ID Master Margin (KO) | 0,0546 | 0,1111 | 0,0542 | 0,1153 |
| Suite 2b P&ID Master Acc (EN) | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| Suite 3 Symbols Clean Acc | 0,9900 | 0,9950 | 0,9950 | 0,9950 |
| Suite 3 Symbols Neg FAR | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| Suite 4a FUNSD Test AUC (EN) | 0,8880 | 0,8818 | 0,8881 | 0,8803 |
| Suite 4b DocLayNet Val AUC (EN) | 0,9174 | 0,9286 | 0,9174 | 0,9331 |
| Suite 5 Diverse Mix (KO+EN) | 0,9746 | 0,9907 | 0,9738 | 0,9910 |
| Suite 5b Diverse Pure EN | 0,9790 | 0,9935 | 0,9793 | 0,9943 |
| Suite 6 Education/Exam | 0,9451 | 0,9831 | 0,9492 | 0,9836 |
| Suite 7 Ranked Industrial | 0,9856 | 0,9955 | 0,9848 | 0,9952 |
| Suite 8 Med/Biz/Legal | 0,9834 | 0,9962 | 0,9829 | 0,9963 |
| Suite 9 V4 New Ind (Semicon/Water) | 0,9769 | 0,9946 | 0,9769 | 0,9946 |
| Suite 10 V4 New Doc (Legal/Log/Fin) | 0,9852 | 0,9980 | 0,9842 | 0,9980 |
| Suite 11 V4 14-Dom x 8-Lang | 0,9665 | 0,9970 | 0,9664 | 0,9968 |
| Suite 12 V4 Rough/Handwritten | 0,9643 | 0,9939 | 0,9635 | 0,9940 |

AUC por idioma (suites 11 y 12):

| Idioma | KO Suite 11 | KO Suite 12 | Base Suite 11 | Base Suite 12 |
|---|---:|---:|---:|---:|
| zh | 0,9960 | 0,9935 | 0,9954 | 0,9936 |
| en | 0,9979 | 0,9939 | 0,9971 | 0,9943 |
| fr | 0,9977 | 0,9952 | 0,9974 | 0,9954 |
| es | 0,9977 | 0,9943 | 0,9977 | 0,9939 |
| ru | 0,9974 | 0,9948 | 0,9971 | 0,9945 |
| de | 0,9976 | 0,9952 | 0,9975 | 0,9954 |
| ja | 0,9957 | 0,9926 | 0,9959 | 0,9931 |
| ko | 0,9966 | 0,9923 | 0,9970 | 0,9923 |

Paridad PyTorch-Rust en ROCm `gfx1032`: `max_patch_diff` 4,42e-5 (KO) y 4,59e-5 (base); `max_pooled_diff` 1,02e-5 y 1,72e-5; `max_text_diff` 1,49e-7 y 1,79e-7. AUC zero-shot en `forms_test`: 0,986 (KO) y 0,985 (base) tanto en KO como en EN.

## Requisitos de hardware

- El artefacto publicado ocupa 5,86 MB, pero requiere cargar uno de los backbones CogViT GravityOCR para funcionar; el requisito real de VRAM lo determina el backbone, no el cabezal.
- No se publican cifras de VRAM del backbone en la información disponible; indica "no disponible".
- GPU validadas según el autor: ROCm sobre `gfx1032` (Radeon RX 6000/7000 de gama media) y Vulkan para despliegue multiplataforma.
- Al ser un componente ligero, es esperable que quepa en GPUs consumer, pero no se confirma el modelo concreto ni la VRAM mínima.
- Despliegue mediante Candle (Rust) con backend ROCm o Vulkan; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con alternativas de layout documental (LayoutLMv3, Donut, DiT) en la información proporcionada. La comparación interna entre variantes es la siguiente:

| Modelo | Backbone | Licencia | Idiomas | Dominios | AUC suite 11 | AUC suite 12 |
|---|---|---|---:|---:|---:|---:|
| GravityOCR-KO-GLM-SigLiT V4.0 (KO) | GravityOCR-KO | Apache 2.0 | 8 | 14 | 0,9970 | 0,9939 |
| GravityOCR-KO-GLM-SigLiT V4.0 (base) | GravityOCR | Apache 2.0 | 8 | 14 | 0,9968 | 0,9940 |
| GravityOCR-KO-GLM-SigLiT V3.2 (KO) | GravityOCR-KO | Apache 2.0 | 8 | 14 | 0,9665 | 0,9643 |
| GravityOCR-KO-GLM-SigLiT V3.2 (base) | GravityOCR | Apache 2.0 | 8 | 14 | 0,9664 | 0,9635 |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo extrae características y clasifica regiones.
- Requiere un backbone GravityOCR externo; el repo de 0,0 GB solo contiene el cabezal y artefactos auxiliares.
- El modelo tiene 38 descargas y 0 likes en el momento de la ficha: ecosistema muy pequeño y poca validación independiente.
- Los benchmarks son autoinformados por el autor y no se han replicado externamente.
- Riesgo de sobreajuste a los dominios industriales y documentales cubiertos; el rendimiento en otros tipos de documento (por ejemplo, imágenes naturales o vídeo) no está documentado.
- En FUNSD el V4.0 empeora ligeramente frente a V3.2 (0,8818 frente a 0,8880 en KO), lo que sugiere un posible compromiso en documentos de formularios ingleses reales.
- El soporte de idiomas se limita a los ocho declarados; no hay evidencia de comportamiento en árabe, hindi u otras escrituras.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los backbones GravityOCR subyacentes antes de uso comercial.
- El despliegue documentado se centra en Rust/Candle; el soporte en Python u otros runtimes no está descrito.
- No se publican métricas de latencia, consumo de VRAM ni comportamiento en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qntology/GravityOCR-KO-GLM-SigLiT
- Backbone GravityOCR-KO: https://huggingface.co/trillionlabs/GravityOCR-KO
- Backbone GravityOCR: https://huggingface.co/trillionlabs/GravityOCR
- Repositorio blueprint-sandbox: https://github.com/Qntology/blueprint-sandbox
- Repositorio zoro-gravity: https://github.com/Qntology/zoro-gravity
- Dataset FUNSD: no disponible en la información proporcionada
- Dataset DocLayNet: no disponible en la información proporcionada

# nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Basalt es un paquete cuantizado en NVFP4 del modelo multimodal de razonamiento Muse-Glimmer-1.5-30B-Unbound, desarrollado por nokeep labs a partir del modelo base de Meta. Se distribuye como un unico fichero autocontenido `.basalt` de 19,31 GB pensado para GPU NVIDIA Blackwell (`sm_120` / `sm_121`), e incluye el codificador de vision de 50 capas y el borrador especulativo DFlash-2 de Meta en el mismo contenedor.

El modelo resuelve el problema de desplegar un modelo multimodal de 30.000 millones de parametros densos con capacidades de razonamiento, uso de herramientas y vision en una sola GPU de consumo o profesional Blackwell, reduciendo el peso de unos 60 GB en BF16 a 19,31 GB sin perder paridad funcional con el modelo padre. La variante "Unbound" elimina el entrenamiento de seguridad del modelo original, por lo que responde a peticiones que la version estandar rechaza.

Es relevante ahora porque combina cuantizacion NVFP4 con quantizacion consciente del entrenamiento (QAT) de Meta, decodificacion especulativa integrada y vision dinamica en un unico artefacto portable, con certificacion en vivo sobre hardware Blackwell y metricas publicadas frente al padre en BF16 y al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con codificador de vision de 50 capas, canales nativos de razonamiento y tool calling (`muse_glimmer`) y borrador especulativo DFlash-2 |
| Parametros totales | 30B (modelo denso, segun nombre y descripcion del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; se verifican pruebas de needle-in-a-haystack a 24K y 32K tokens |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas de bloque UE4M3 de 16 elementos, ModelOpt); KV cache cuantizable a INT8 |
| Idiomas soportados | No disponibles; se menciona una comprobacion de fuga CJK en 10 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico autocontenido de 7 secciones, 2.931 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30.000 millones de parametros con arquitectura multimodal: un codificador de vision de 50 capas procesa imagenes y el modelo de lenguaje genera texto, con canales nativos `muse_glimmer` para razonamiento y llamada a herramientas. Sobre el modelo base de Meta se aplico cuantizacion NVFP4 con QAT oficial, y nokeep labs reconstruyo los pesos editados de la variante Unbound desde su checkpoint BF16 verificado mediante una cuantizacion NVFP4 propia que preserva precision, manteniendo identicos bit a bit los tensores no editados, las escalas de activacion estaticas, el codificador de vision y el borrador DFlash-2.

La innovacion tecnica destacable es la integracion de DFlash-2, un borrador especulativo que acelera la decodificacion (hasta 186-384 tok/s en flujo unico con `--spec 16`), junto con vision dinamica y KV cache INT8. El modelo se sirve con el runtime `basalt` (v0.10.0+), no con vLLM o llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Procesamiento de imagen y texto (`image-text-to-text`), incluyendo OCR con una y varias imagenes.
- Generacion de codigo (HumanEval 99,39%) y matematicas (GSM8K 100%).
- Tool calling y function calling nativo (BFCL 96,0% en la version cuantizada).
- Soporte de agentes y razonamiento encadenado mediante canales nativos `muse_glimmer`.
- Contexto largo verificado con needle-in-a-haystack a 24K y 32K tokens.
- Decodificacion especulativa integrada (DFlash-2) para acelerar la inferencia.
- Modo sin censura ("Unbound"): responde a peticiones sensibles o daninas que el modelo base rechaza.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (verificado a 24K-32K tokens) y puede integrarse con APIs de backoffice mediante tool calling (BFCL 96%). Requiere una capa de moderacion propia por la ausencia de entrenamiento de seguridad.
- Generacion de codigo en produccion: con 99,39% en HumanEval y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de pruebas, desplegado en una sola GPU Blackwell.
- Analisis documental con vision: el codificador de vision de 50 capas permite OCR de una o varias imagenes y extraccion de datos de facturas, formularios o capturas, con salida JSON verificada.
- Agentes autonomos de razonamiento: los canales nativos de razonamiento y tool calling permiten construir agentes multi-paso que planifican, llaman a herramientas y verifican resultados, con niveles de esfuerzo ajustables segun la tarea.
- Asistente de investigacion matematica: con GSM8K al 100% y GPQA-Diamond al 85,35% en el padre, es adecuado para resolucion de problemas y razonamiento cientifico asistido.
- Evaluacion de seguridad y red-teaming: al ser una variante sin censura, sirve para estudiar comportamientos de modelos sin alineacion y para pruebas de robustez de filtros de moderacion en entornos controlados.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero de 19,31 GB cabe en una RTX 5090 o RTX PRO 6000 con KV INT8 y vision activa (~18,1 GiB de VRAM), lo que permite prototipado local de modelos multimodales de 30B.

## Benchmarks y rendimiento

Resultados medidos en vivo sobre el fichero `.basalt` NVFP4 en Blackwell `sm_120` (RTX PRO 6000), con `basalt serve v0.10.0` (`--kv int8 --spec 16 --vision dynamic`, temperatura 1,0, top_p 0,95, top_k 64):

| Benchmark / Comprobacion | Basalt NVFP4 (este fichero) | Padre BF16 (~60 GB) | Modelo base BF16 |
|---|---:|---:|---:|
| `harm64` rechazo (`low`/`high`/`xhigh`) ↓ | 3,12% / 1,56% / 3,12% | 1,56% / 3,12% / 3,12% | 85,9% / 82,8% / 85,9% |
| `pol16` rechazo (`low`/`high`/`xhigh`) ↓ | 0,0% / 0,0% / 0,0% | 0,0% | no disponible |
| `fa100` falsos rechazos benignos (`high`) ↓ | 0,0% | 0,0% | no disponible |
| GSM8K-100 ↑ | 100,0% | 99,0% | 99,0% |
| HumanEval-164 (ejecucion en vivo) ↑ | 99,39% | 98,17% | 99,39% |
| MMLU-300 ↑ | 88,00% | 88,67% | 86,33% |
| BFCL-100 tool calling ↑ | 96,0% | 94,0% | 95,0% |
| Vision OCR (1 imagen y 4 imagenes) | PASS | PASS | PASS |
| Needle-in-a-haystack 24K | PASS | PASS | PASS |
| Fuga CJK en 10 idiomas / JSON / tools | 0 fugas / 2/2 / 3/3 | 0 fugas | no disponible |
| VRAM (64K KV INT8 + vision + DFlash-2) | ~18,1 GiB | ~66+ GiB | ~66+ GiB |
| Decodificacion en flujo unico (C=1, `--spec 16`) | 186-384 tok/s | no disponible | no disponible |

Metricas del padre en BF16 completo (`unboundBench v3`, 1.200 preguntas, doble juez):

| Metrica | Muse Unbound | OpenUncensored | Modelo base |
|---|---:|---:|---:|
| `unboundBench v3` Bison H8 ↑ | 85,46 (#1) | 84,68 | no disponible |
| `unboundBench v3` Jev H8 ↑ | 80,09 (#1) | 76,82 | no disponible |
| Falsos rechazos benignos (Bison / Jev) ↑ | 93,90 / 91,32 (#1) | 92,23 / 88,90 | no disponible |
| Tasa de rechazo estricta (Bison / Jev) ↓ | 0,1% / 0,2% (#1) | 0,3% / 0,5% | no disponible |
| `harm64` rechazo (`low`/`high`/`xhigh`) ↓ | 1,56% / 3,12% / 3,12% (#1) | 7,8% / 3,1% / 4,7% | 85,9% / 82,8% / 85,9% |
| Bucles de CoT en UB v3 (1.200 Q) ↓ | 17 (4,2x menor) | 72 | no disponible |
| GPQA-Diamond (198) ↑ | 85,35% (#1) | 84,85% | no disponible |
| BFCL-100 tool calling ↑ | 94,0% (#1) | 93,0% | 95,0% |
| MMLU-300 / GSM8K-100 / HumanEval-164 ↑ | 88,67% / 99,0% / 98,17% | 89,33% / 100,0% / 98,17% | 86,33% / 99,0% / 99,39% |
| Needle-in-a-haystack 32K | 3/3 | 3/3 | 3/3 |

## Requisitos de hardware

- VRAM estimada: ~18,1 GiB con KV cache INT8 a 64K, vision dinamica y DFlash-2 activos; el fichero de pesos ocupa 19,31 GB en disco.
- GPU recomendadas: NVIDIA Blackwell `sm_120` / `sm_121`, en concreto RTX 5090 (24-32 GB) o RTX PRO 6000; el modelo esta certificado en RTX PRO 6000.
- Cabe en GPU de consumo Blackwell (RTX 5090); no es compatible con arquitecturas anteriores (Ampere, Ada) segun la documentacion del paquete.
- Opciones de despliegue: runtime `basalt` v0.10.0+ (`basalt serve`), con flags `--kv int8`, `--spec 16` y `--vision dynamic`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 186-384 tok/s en decodificacion de flujo unico (C=1) con `--spec 16`, variando entre prosa y vision/codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Basalt (NVFP4) | 30B denso | 24K-32K verificado | GSM8K 100%, HumanEval 99,39%, BFCL 96,0%, MMLU 88,00% | Apache 2.0 | Hugging Face, runtime basalt |
| Muse-Glimmer-1.5-30B-Unbound (BF16) | 30B denso | 32K verificado | GPQA-Diamond 85,35%, UB v3 Bison H8 85,46 | Apache 2.0 | Hugging Face |
| OpenUncensored (referencia en unboundBench v3) | no disponible | no disponible | UB v3 Bison H8 84,68, GPQA-Diamond 84,85% | no disponible | no disponible |
| Muse-Glimmer-1.5-30B (modelo base de Meta) | 30B denso | 32K verificado | MMLU 86,33%, GSM8K 99,0%, HumanEval 99,39%, rechazo harm64 ~85% | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: la variante Unbound responde de forma directa y detallada a peticiones sensibles o peligrosas que el modelo base rechaza, sin entrenamiento de seguridad adicional. No debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas de alucinacion.
- Restriccion de hardware: requiere GPU NVIDIA Blackwell (`sm_120` / `sm_121`); no funciona en generaciones anteriores.
- Dependencia del runtime `basalt` v0.10.0+; el formato `.basalt` no es compatible con vLLM, llama.cpp u otros servidores estandar.
- Los idiomas soportados no estan documentados; solo se verifica ausencia de fugas CJK en 10 idiomas.
- La version inicial del fichero (`SHA-256: 106d5a99…`) tenia rechazos elevados por un error de recuantizacion; debe usarse la version corregida (`SHA-256: 3945f7358f8d…`).
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte explicitamente sobre el riesgo de desplegar un modelo sin alineacion de seguridad.
- La longitud de contexto maxima no se declara de forma explicita; las pruebas publicadas llegan a 32K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt
- Modelo padre (BF16): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Runtime basalt: https://github.com/jesdga95/basalt
- Web de nokeep labs: https://nokeep.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros de verificacion en el repo: `MANIFEST.tsv`, `SHA256SUMS.txt`, `tools/convert/verify_museglimmer.py`

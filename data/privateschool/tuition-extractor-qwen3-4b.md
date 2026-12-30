# PrivateSchool/tuition-extractor-qwen3-4b

## Resumen
`tuition-extractor-qwen3-4b` es un modelo especializado de extraccion estructurada desarrollado por PrivateSchool.org mediante fine-tuning QLoRA sobre `Qwen/Qwen3-4B-Instruct-2507` (Apache 2.0). Su tarea es extraer horarios de matricula (tuition) academicos publicados a partir de paginas web y PDFs ruidosos de colegios privados estadounidenses, y abstenerse explicitamente (`hold`) cuando la informacion es ambigua, desactualizada, restringida a feligreses o simplemente inexistente.

El modelo se distribuye en dos formatos: un GGUF `Q4_K_M` de 2,50 GB (ejecutable con Ollama en un solo comando) y un adaptador PEFT LoRA en `lora_adapter/`. El repositorio completo ocupa 2,6 GB. Se entrenó en una unica GPU de portatil de 8 GB (RTX 2080 Super Max-Q) con cuantizacion NF4, alcanzando un pico de VRAM de 5,89 GB en 119 minutos.

Su relevancia radica en que ejemplifica un patron de despliegue de bajo coste: un modelo de 4B parametros afinado para una tarea de extraccion con abstención explicita y verificado mediante evaluacion ciega con particiones disjuntas por colegio. Segun el autor, alimenta en produccion los perfiles de matricula de PrivateSchool.org con coste recurrente cero de inferencia en la nube, combinado con verificacion determinista de citas textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), fine-tuning QLoRA sobre `Qwen/Qwen3-4B-Instruct-2507` |
| Parametros totales | 4B (heredados del modelo base; el valor no esta verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (2,50 GB); entrenamiento en 4-bit NF4 QLoRA |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA en `lora_adapter/`) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4B parametros, y se adapta mediante LoRA con rango `r=16` y cuantizacion 4-bit NF4 (QLoRA). El entrenamiento utilizo una funcion de perdida de entropia cruzada asistente-only con ensamblaje por tramos (*sliced assistant-only CE loss*), es decir, se calcula la perdida unicamente sobre los tokens de la respuesta JSON generada, no sobre el prompt de entrada.

Los datos provienen del dataset companion `PrivateSchool/us-private-school-tuition`, que segun los badges de la model card cubre 7.572 colegios, y el split de validacion empleado tiene 993 filas correspondientes a 141 colegios no vistos. El `val_loss` paso de 0,5821 inicial a 0,1271 en el mejor punto. No se indica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO; no hay informacion disponible sobre estas cuestiones.

Un detalle tecnico relevante es el diseno de la tarea como extraccion con abstención: el modelo debe devolver `"decision": "promote"` solo cuando hay tarifas anuales y curso academico completos para el grado mas alto del colegio, con citas textuales exactas; en caso contrario devuelve `"decision": "hold"` acompanado de uno de nueve codigos canonicos de `hold_reason` (`undated`, `parishioner_only`, `monthly_only`, `partial_grades`, `voucher_or_discount_only`, `stale_or_conflict`, `needs_pdf_or_image_review`, `no_rates_published`, `other`).

## Capacidades
- Extraccion de campos estructurados en JSON con un esquema fijo (`tuition_year`, `tuition_model`, `tuition_day`, `tuition_boarding`, `tuition_five_day`, `tuition_by_grade`, `tuition_source_url`, `public_note`, `quotes`).
- Abstención explicita mediante decision `hold` y 9 codigos de motivo canonicos.
- Extraccion de citas textuales verbatim por campo, con URL de origen asocida a cada cita, para verificacion determinista externa.
- Procesamiento de dos modalidades de entrada en texto: HTML limpiado de paginas web y PDFs de texto.
- Modelos de tarifa por grado (`by_grade`) y tarifas globales de dia, internado y regimen de cinco dias.
- Generacion conversacional en formato de chat (pipeline `text-generation`, tag `conversational`, `endpoints_compatible`).
- Solo ingles; el prompt de sistema debe suministrarse en ese idioma.
- No dispone de tool calling, soporte de agentes multi-paso, vision ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso
- Auditoria masiva de catalogos de matriculas: el modelo procesa el HTML limpiado de miles de paginas de admisiones y devuelve JSON normalizado con citas por campo, lo que permite actualizar una base de datos de colegios sin revision manual pagina a pagina.
- Control de calidad en pipeline con abstención: las salidas `hold` con `hold_reason` canalizan automaticamente los casos dudosos a revision humana, reduciendo los falsos positivos que entrarian en produccion si se forzara la extraccion.
- Procesamiento de PDFs de tarifas: la evaluacion del autor reporta precision del 100% en PDFs de texto, por lo que el modelo es adecuado para la rama de ingestion de boletines de matricula en formato PDF textual.
- Extraccion local sin coste de nube: con el GGUF `Q4_K_M` de 2,50 GB se ejecuta via Ollama en una GPU de consumo, lo que elimina el coste recurrente de inferencia en la nube del autor.
- Primer filtro en pipelines de ingestion web: al detectar paginas sin tarifas (`no_rates_published`), solo conmensuales (`monthly_only`) o parciales (`partial_grades`), evita llamadas adicionales a modelos mayores o a revision manual.
- Verificacion de fechas y conflicto de datos: los codigos `undated` y `stale_or_conflict` permiten separar tarifas sin curso academico o con valores contradictorios dentro de una misma pagina, un caso frecuente en sitios desactualizados.
- Validacion de esquemas en CI: al estar disponible `endpoints_compatible`, puede integrarse en pruebas de regresion que compareen la salida JSON contra un esquema y detecten cambios de comportamiento tras actualizar prompts o versiones.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el *PrivateSchool.org Held-Out School-Disjoint Tuition Benchmark* (split `test`, participacion ciego con colegios no vistos en entrenamiento). Ninguna de las metricas figura como verificada (`verified: false`).

| Benchmark | Metrica | Resultado |
|---|---|---:|
| HTML de matriculas retenido (`n = 240`) | Precision de extraccion (`auto_promote`) | 91,1% |
| HTML ambiguo / paginas trampa retenidas | Seguridad `HOLD` ajustada | 98,9% |
| PDFs de texto de tarifas retenidos | Precision de extraccion | 100,0% |
| `val_loss` (141 colegios no vistos, 993 filas, `r=16`) | Inicial -> mejor | 0,5821 -> 0,1271 |

Nota del autor: un candidato `v3` entrenado con negativos duros ponderados x2 mejoraba levemente `val_loss` pero empeoraba el rendimiento ciego en PDFs de texto (53,3% -> 40,0%), OCR (54,8% -> 43,3%) y precision HTML (91,1% -> 90,1%), por lo que se descarto y `v2` se mantuvo en produccion.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con el GGUF `Q4_K_M` de 2,50 GB, mas la cache KV segun la longitud de contexto y el batch (no disponible el dato exacto de contexto).
- Entrenamiento del adaptador: reportado en una unica GPU de 8 GB (NVIDIA RTX 2080 Super Max-Q) con QLoRA 4-bit NF4, pico de 5,89 GB de VRAM y 119 minutos.
- GPU recomendadas: el modelo cabe en cualquier GPU de consumo con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 2080 Super, GTX 1660 Ti con cuantizacion). Para lotes grandes o contexto extendido son preferibles A100, H100, L40S o RTX 4090.
- Despliegue: Ollama (`ollama run hf.co/PrivateSchool/tuition-extractor-qwen3-4b:Q4_K_M`), llama.cpp con GGUF, vLLM o TGI cargando el adaptador PEFT sobre el modelo base, y Hugging Face Inference Endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PrivateSchool/tuition-extractor-qwen3-4b` | 4B | no disponible | Extraccion de matricula con abstención, solo EN | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | 4B | no disponible | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| `PrivateSchool/web-fact-verifier-qwen3-4b` | 4B | no disponible | Verificacion de hechos web (modelo companion) | no disponible | Hugging Face |

Frente a los modelos generalistas de la misma familia, el especializado gana en fiabilidad estructural (salida JSON con citas por campo y codigos de abstención), a cambio de restringirse al dominio de matriculas escolares estadounidenses y al ingles. Para tareas abiertas de razonamiento o generacion de codigo, el modelo base es la opcion adecuada. No se dispone de datos de benchmarks comparativos entre ambos.

## Limitaciones y advertencias
- Dominio muy restringido: el modelo esta afinado exclusivamente para extraer tarifas de colegios privados de EE. UU. Fuera de esa tarea el comportamiento no esta caracterizado.
- Solo ingles: el prompt de sistema y los textos de entrada deben estar en ingles; no hay soporte testificado para otros idiomas.
- Riesgo de alucinacion de citas: aunque la tarea exige citas verbatim, las salidas deben verificarse externamente contra el documento fuente mediante comparacion determinista; el autor confirma que ese paso forma parte de su pipeline de produccion.
- Precision no perfecta en HTML: 91,1% sobre 240 paginas retenidas implica que aproximadamente 1 de cada 11 extracciones `auto_promote` puede ser incorrecta si no hay verificacion posterior.
- Sesgos de origen: Trainer sobre datos de colegios estadounidenses y paginas web reales, por lo que puede heredar sesgos de ese corpus (terminologia, estructura de sitios, regimenes de tarifas).
- Restricciones de licencia: el modelo y el base son Apache 2.0, por lo que el uso comercial esta permitido sin restricciones adicionales conocidas; el dataset companion no especifica licencia en la informacion disponible.
- Advertencia de version: el autor reporta que un candidato `v3` con negativos duros ponderados degradaba el rendimiento ciego, lo que indica sensibilidad del modelo a cambios en la distribucion de datos de entrenamiento.
- Longitud de contexto no documentada: no se indican los requisitos de ventana para procesar paginas HTML largas, lo que exige truncar o resumir la entrada en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PrivateSchool/tuition-extractor-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset companion: https://huggingface.co/datasets/PrivateSchool/us-private-school-tuition
- Modelo companion (verificador web): https://huggingface.co/PrivateSchool/web-fact-verifier-qwen3-4b
- Directorio en produccion: https://privateschool.org
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

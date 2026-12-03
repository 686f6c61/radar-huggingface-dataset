# UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-v8

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-v8 es una compresion del modelo Qwen2.5-7B-Instruct de Alibaba publicada por el usuario independiente UniversalMetricMismatch (identificado en la model card como E. S. Markov). El artefacto no es un modelo nuevo entrenado desde cero, sino un unico fichero `.vcore` de 5,60 GB que empaqueta los pesos originales de Qwen2.5-7B-Instruct comprimidos con el motor propietario "V-CORE (ℓ₁)-Certified v8.0", que combina cuantizacion de 1,58 bits e int4 con una reticular E8 y una supuesta certificacion formal en Lean 4 de 27 modulos.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.600 millones de parametros con 128.000 tokens de contexto, entrenado por Alibaba Qwen y publicado bajo licencia Apache 2.0. La intervencion de V-CORE reduce el tamano del artefacto en un factor de 2,60x respecto a los 14.525,6 MB en FP16, con un error relativo ℓ₁ declarado del 10,66% y una deriva maxima por bloque de 0,0785.

La relevancia de esta ficha es doble: por un lado documenta una tecnica agresiva de compresion sub-2-bit aplicada a un modelo ampliamente conocido; por otro, advierte de que el resultado depende de una libreria de inferencia no estandar (`vcore-l1`), de una licencia AGPL-3.0 (mas restrictiva que la Apache 2.0 del original) y de metricas de benchmark calculadas sobre subconjuntos muy pequenos (5, 10 o 100 muestras), por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-7B-Instruct) con empaquetado V-CORE ℓ₁ v8.0 |
| Parametros totales | 7.600 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en el bundle) |
| Tipos de cuantizacion | 1,58-bit e int4 con reticular E8; cache KV int4 con group_size 32 |
| Idiomas soportados | ingles (declarado en la model card; el base soporta multilingue) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.vcore` (bundle unico de 5.599,95 MB, alineado a 64 bytes) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Ratio de compresion | 2,60x respecto a FP16 (14.525,6 MB a 5.599,95 MB) |
| Error relativo ℓ₁ | 10,66% (8.867.118,2 / 83.190.238,1) |
| Deriva maxima certificada | 0,0785 |
| SHA-256 de pesos | d3cf9f7bc2a01af86d309434174ad806ae604d18dca1bafd19bee30f9513e902 |
| Libreria de inferencia | `vcore-l1` (Python) y CLI C++ `vcore_run` con mmap zero-copy |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 28 capas, 3.584 dimensiones ocultas y 28 cabezas de atencion, con atencion causal estandar y RoPE, entrenado por Alibaba Qwen sobre un corpus de aproximadamente 18 billones de tokens con fases de preentrenamiento, ajuste supervisado y optimizacion por preferencias. No se ha realizado ningun reentrenamiento adicional por parte del autor del bundle: la intervencion consiste exclusivamente en compresion de pesos.

La innovacion declarada es el motor V-CORE ℓ₁ v8.0, que proyecta los pesos sobre una reticular E8 y aplica cuantizacion mixta de 1,58 bits e int4, acompanada de un "pasaporte" de verificacion formal con 27 modulos Lean 4 sin `sorry` que acotan la deriva por bloque. Se incluye ademas un `VCoreDynamicCache` que mantiene la cache KV en int4 con group_size 32 para reducir el consumo de memoria en contextos largos. Toda la maquinaria de inferencia (carga del bundle, decodificacion y cache) es propia de la libreria `vcore-l1` y no es compatible con `transformers`, `vLLM` ni `llama.cpp` sin conversion previa. La model card no documenta el proceso de calibracion, el dataset usado para estimar los parametros de cuantizacion ni el numero de tokens de calibracion.

## Capacidades

- Generacion de texto instructivo en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento multi-paso y resolucion de problemas matematicos simbolicos (la model card reporta derivaciones con separador `####` en GSM8K).
- Sintesis de codigo funcional (HumanEval con pruebas unitarias).
- Recuperacion en contexto largo (Needle-in-a-Haystack sobre ventanas de aproximadamente 2.000 tokens en la evaluacion reportada).
- Soporte de plantilla de chat Qwen (`apply_chat_template`) con roles system, user y assistant.
- Cache KV dinamica en int4 con agrupacion de 32 para reducir memoria en generacion larga.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en este bundle; el modelo base Qwen2.5-7B-Instruct si soporta function calling, pero la cuantizacion agresiva puede degradar esa capacidad y la model card no lo verifica.

## Casos de uso

- Despliegue en GPU de gama baja con memoria limitada: el bundle de 5,60 GB permite cargar un modelo de 7B en tarjetas con 8-12 GB de VRAM (por ejemplo, Tesla T4), donde un FP16 de 14,5 GB no cabria. La model card reporta evaluacion precisamente sobre Tesla T4.
- Prototipado de investigacion sobre cuantizacion sub-2-bit: util para reproducir y auditar las metricas de perplejidad y deriva declaradas por el autor, comparandolas con el modelo base en FP16.
- Generacion de codigo en entornos con restricciones de memoria: el modelo conserva capacidad de sintesis de funciones (5/5 en HumanEval test[:5]) y puede integrarse en pipelines de generacion asistida donde el espacio en disco y VRAM sea critico.
- Razonamiento matematico de几步 corto: para problemas de aritmetica y algebra de nivel escolar (GSM8K), el modelo mantiene derivaciones multi-paso, adecuado para asistentes educativos con presupuesto de hardware reducido.
- Recuperacion en contexto largo sobre documentos: con la cache int4 y la ventana heredada de 128K tokens, puede emplearse en tareas de question answering sobre corpus extensos, aunque la evaluacion solo cubre aproximadamente 2K tokens.
- Experimentacion con verificacion formal: el "pasaporte" Lean 4 y los 27 modulos permiten estudiar tecnicas de certificacion de errores de cuantizacion en transformers, un area de investigacion emergente.
- Evaluacion comparativa de motores de cuantizacion: sirve como referencia para contrastar V-CORE frente a GPTQ, AWQ o BitNet en terminos de perplejidad y deriva, siempre que se disponga de la libreria `vcore-l1`.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el bundle `.vcore` en Tesla T4. Los tamanos de muestra son muy reducidos en varios casos, por lo que la incertidumbre estadistica es alta.

| Benchmark | Split / configuracion | Metrica | V-CORE v8.0 (7B) | Referencia declarada |
|---|---|---|---|---|
| WikiText-2 (`raw-v1`) | test, ventana 1024, stride 512 | Perplejidad (menor es mejor) | 6,9676 | FP16 ~6,85 |
| MMLU (`cais/mmlu`) | subconjunto de 100 muestras, 0-shot | Accuracy | 63,0% (63/100) | no disponible |
| GSM8K (`openai/gsm8k`) | test[:10], cap de 160 tokens de CoT | Exact Match | 70,0% (7/10) | no disponible |
| Needle-in-a-Haystack | contexto ~2K, `VCoreDynamicCache` | Retrieval | 100% (aguja `84927-ALPHA`) | no disponible |
| HumanEval (`openai_humaneval`) | test[:5], pruebas unitarias funcionales | Pass@1 | 100% (5/5) | no disponible |

No se han publicado en la informacion disponible resultados sobre MMLU completo, GSM8K completo ni HumanEval completo, ni comparaciones directas con el modelo base sin cuantizar en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB para los pesos mas la cache KV en int4 (group_size 32); con contexto corto cabe en 8 GB, y con contexto de 128K la cache crece de forma significativa.
- GPU recomendadas: Tesla T4 (validada por el autor), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100. Cualquier GPU con al menos 8 GB de VRAM y soporte CUDA es candidata.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en tarjetas de 8 GB el margen es ajustado si se usan contextos largos.
- Opciones de despliegue: unicamente la libreria `vcore-l1` (Python) y el CLI C++ `vcore_run` con mmap zero-copy. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI; seria necesario convertir el bundle a safetensors o GGUF, conversion no documentada.
- Latencia y throughput: no disponibles. La model card no reporta tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-v8 | 7,6B | 128K (heredado) | 1,58-bit / int4 E8 | AGPL-3.0 | `.vcore` + `vcore-l1` |
| Qwen/Qwen2.5-7B-Instruct (original) | 7,6B | 128K | FP16 / BF16 | Apache 2.0 | safetensors + transformers/vLLM |
| Qwen2.5-7B-Instruct-GPTQ-Int4 (comunidad) | 7,6B | 128K | int4 GPTQ | Apache 2.0 | safetensors + GPTQ/vLLM |
| BitNet b1.58 (referencia sub-2-bit) | variable | variable | 1,58-bit ternario | MIT (segun variante) | runtime propio |

La ventaja principal del bundle V-CORE es el tamano (5,60 GB) y la existencia de una certificacion formal declarada; sus desventajas frente a las alternativas son la licencia AGPL-3.0, la dependencia de un runtime no estandar y la ausencia de validacion independiente de los benchmarks.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el servicio en red; mas restrictiva que la Apache 2.0 del modelo base. Revisar compatibilidad antes de uso comercial.
- Runtime propietario: la inferencia requiere `vcore-l1`, una libreria fuera de los ecosistemas estandar (transformers, vLLM, llama.cpp). Esto limita el despliegue en produccion y la portabilidad.
- Benchmarks con muestras minimas: MMLU con 100 muestras, GSM8K con 10 y HumanEval con 5. Los intervalos de confianza son amplios y los resultados no son extrapolables al rendimiento global.
- Error ℓ₁ del 10,66%: la compresion introduce una desviacion de pesos considerable; la perplejidad en WikiText-2 (6,9676) es ligeramente superior a la referencia FP16 (~6,85), pero la degradacion en tareas de razonamiento largo o generacion creativa no esta medida.
- Idiomas: la model card declara solo ingles; el modelo base es multilingue, pero no hay evaluacion del bundle en otros idiomas.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion agresiva; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados por el autor; heredados del corpus de entrenamiento de Qwen2.5.
- Tool calling y function calling: no verificados en el bundle; pueden degradarse respecto al modelo base.
- Verificacion formal: la certificacion Lean 4 la aporta el propio autor; no hay auditoria independiente de los 27 modulos ni del "pasaporte" publicado.
- Fecha de creacion futura (2026-11-29) y autor con un solo modelo publicado: indicios que aconsejan tratar el artefacto con escepticismo y verificar el SHA-256 antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del motor: https://github.com/fomamarkov-creator/vcore-l1-certified
- Nucleo formal Lean 4: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
- ORCID del autor: https://orcid.org/0009-0005-2235-5464
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- BitNet b1.58 (referencia sub-2-bit): https://arxiv.org/abs/2402.17764

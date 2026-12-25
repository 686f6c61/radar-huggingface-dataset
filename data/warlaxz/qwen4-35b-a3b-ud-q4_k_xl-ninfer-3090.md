# WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta ficha documenta la conversion que ha hecho el usuario WarlaxZ del GGUF Dynamic `UD-Q4_K_XL` de Unsloth al contenedor propietario `.ninfer`, especificamente optimizado para el fork de motor de inferencia `ashalliants/ninfer-3090` sobre una GPU RTX 3090 de 24 GB.

La relevancia de esta publicacion es practica: demuestra que un modelo MoE de 35B con 40 capas y 256 expertos enrutados (8 activos por token) puede ejecutarse integramente en una GPU de consumo de 24 GB con la mayor parte de los expertos residentes, alcanzando velocidades de generacion de entre 206 y 269 tokens por segundo segun el modo de decodificacion especulativa empleado. La conversion preserva los bloques GGML originales byte a byte salvo dos excepciones documentadas (embedding y redondeo a BF16), y anade el drafter MTP propio del modelo para decodificacion especulativa.

No se trata de un checkpoint de Transformers ni de un GGUF estandar: requiere los ejecutables del fork `ninfer-3090` y no es compatible con vLLM, llama.cpp ni Ollama en su forma actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, 8 activos por token) con drafter MTP NextN |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura A3B) |
| Parametros activos | aproximadamente 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL dinamico (media de 5,3 bits por peso enrutado): expertos gate/up en Q4_K o Q5_K, down en Q5_K o Q6_K; proyecciones densas y expertos compartidos en Q8_0; output head en Q6_K; embedding en Q8_0 (convertido desde IQ4_NL); tabla n-gram en IQ4_NL (160.003.584 filas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario NInfer, 25,3 GB) mas volumen n-gram `.ninfer.ngram` (11,7 GB); repo total 62,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas, 256 expertos enrutados y 8 activos por token, lo que da una relacion de esparsidad elevada y explica por que un modelo de 35B parametros puede caber en 24 GB de VRAM: el peso efectivo por token es de unos 3B parametros. La cuantizacion UD-Q4_K_XL de Unsloth es dinamica y asigna precision distinta por capa: 16 capas usan Q4_K+Q5_K, 16 usan Q5_K+Q6_K y 8 usan Q4_K+Q6_K para los bloques gate/up y down de los expertos.

La conversion a `.ninfer` agrupa los 256 expertos de cada capa en un banco unico `ggml_expert_record_v1`, de forma que cada experto se mueve entre RAM del host y GPU como un unico rango de bytes. El motor lee Q4_K y Q5_K con aritmetica entera exacta tanto en GPU como en CPU, garantizando que un experto servido desde CPU coincide bit a bit con uno servido desde GPU (verificado por el test `ninfer_offloaded_moe_qwen4_test`). Se anade el drafter MTP (bloque NextN, capa 40) actualizado a la revision `400b9113d44de8dfb8541a690aebbeaf8f597d3b` de Unsloth, y un volumen n-gram de 11,7 GB con 160.003.584 filas IQ4_NL para la tabla de engramas por capa. No se incluye torre de vision: el artefacto es solo texto. No hay informacion sobre datos de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Razonamiento y generacion de codigo (los benchmarks mencionados por el autor incluyen una comparacion con FreeToken en codigo).
- Decodificacion especulativa acelerada mediante drafter MTP propio, con opcion de combinarlo con DFlash2.
- Ejecucion hibrida CPU/GPU: los expertos pueden residir en RAM del host y servirse desde CPU con resultado identico bit a bit al servido en GPU.
- Uso de tabla n-gram de engramas por capa cargada en cada prompt.
- Sin capacidades de vision (no se incluyo `mmproj` en la conversion).
- Soporte de tool calling, agentes, idiomas concretos y modo think: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en una estacion de trabajo con RTX 3090**: el modelo corre con 25,3 GB de modelo mas 11,7 GB de volumen n-gram sobre 32 GB de RAM, permitiendo un chatbot privado sin dependencia de API externa y sin fugas de datos.
- **Generacion de codigo en IDE local**: con velocidades de 223 a 269 tokens/s en la RTX 3090, la latencia percibida es compatible con autocompletado interactivo y explicacion de fragmentos de codigo.
- **Experimentacion con decodificacion especulativa**: el drafter MTP y la comparacion con DFlash2 hacen de este artefacto un banco de pruebas para medir el impacto de distintos esquemas de drafting (206,2 tok/s solo con MTP frente a 223,6 con DFlash2 en Q4_K_XL).
- **Evaluacion de arquitecturas MoE eficientes**: investigadores que comparan rendimiento de MoE 35B/3B activos frente a modelos densos equivalentes pueden reproducir las cifras del log de mediciones del fork.
- **Despliegue en entornos con presupuesto de VRAM limitado**: el fork permite descargar expertos a RAM del host sin perdida numerica, util en servidores donde la GPU no alcanza para mantener todos los expertos residentes.
- **Prototipado de pipelines de razonamiento multi-paso**: la combinacion de contexto conversacional y decodificacion rapida permite iterar rapidamente sobre agentes locales en escenarios de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de throughput en una RTX 3090 contra otros motores, que se resumen a continuacion:

| Motor / configuracion | Tokens/s (RTX 3090) | Notas |
|---|---:|---|
| ninfer-3090, Q4_K_XL + DFlash2 y MTP | 223,6 | Media del build |
| ninfer-3090, Q4_K_XL solo MTP | 206,2 | Media del build |
| ninfer-3090, UD-IQ4_XS + DFlash2 y MTP | 269,3 | Cuantizacion mas pequena, publicada aparte |
| ninfer-3090, UD-IQ4_XS + MTP2 | 248,6 | |
| ninfer-3090, UD-IQ4_XS sin drafts | 171,4 | |
| llama.cpp (cifras reportadas por terceros) | 147,6-158,6 | Otra maquina y prompts |
| inference.rs (cifras reportadas) | 141 (sin drafts) | Otra maquina y prompts |
| FreeToken (cifras reportadas, en codigo) | 198 | Otra maquina y prompts |
| Strata DFlash2 (cifras reportadas) | 259-276,6 | Otra maquina y prompts |

Las cifras de terceros no se han re-ejecutado en la misma maquina ni con los mismos prompts; el autor remite al log de mediciones para condiciones exactas.

## Requisitos de hardware

- **VRAM**: el modelo `.ninfer` ocupa 25,3 GB, ligeramente por encima de los 24 GB de una RTX 3090; con la mayor parte de expertos residentes y el resto en RAM del host, funciona en una tarjeta de 24 GB.
- **RAM del sistema**: 32 GB segun el autor, para alojar el volumen n-gram (11,7 GB) y los expertos no residentes.
- **Almacenamiento**: el repo completo pesa 62,3 GB; los dos ficheros necesarios suman unos 37 GB.
- **GPU recomendadas**: RTX 3090 (objetivo declarado del fork). No se documentan pruebas en A100, H100, RTX 4090 ni otras GPU.
- **Compatibilidad con GPU de consumo**: si, la RTX 3090 (24 GB) es el hardware de referencia.
- **Opciones de despliegue**: exclusivamente el fork `ashalliants/ninfer-3090` (ejecutables propios). No compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- **Latencia y throughput**: 206,2 tok/s con solo MTP y 223,6 tok/s con DFlash2+MTP en Q4_K_XL; hasta 269,3 tok/s con UD-IQ4_XS + DFlash2 + MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, NInfer Q4_K_XL) | 35B totales / 3B activos | no disponible | Apache-2.0 | HF, requiere fork ninfer-3090 | Optimizado para RTX 3090, 223,6 tok/s |
| Qwen4-35B-A3B-UD-IQ4_XS (NInfer-3090) | 35B / 3B | no disponible | Apache-2.0 | HF (WarlaxZ) | Misma receta, cuantizacion mas pequena, 269,3 tok/s con DFlash2 |
| Qwen4-35B-A3B GGUF de Unsloth | 35B / 3B | no disponible | Apache-2.0 | HF (unsloth) | Formato GGUF estandar, ejecutable en llama.cpp |
| Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | Apache-2.0 | HF (Qwen) | Checkpoint original de referencia |

## Limitaciones y advertencias

- **Falta de portabilidad**: no es un checkpoint de Transformers, ni safetensors, ni GGUF; solo funciona con los ejecutables del fork `ashalliants/ninfer-3090`. El artefacto esta vinculado al id del volumen n-gram y el servidor rechaza cualquier otro.
- **Sin vision**: la conversion no incluyo `mmproj`; el modelo solo procesa texto.
- **Sin benchmarks academicos**: no hay datos de MMLU, HumanEval ni similares en la informacion disponible; las unicas cifras son de throughput.
- **Idiomas**: no se especifican los idiomas soportados por el modelo base ni por esta conversion.
- **Riesgo de alucinacion**: no cuantificado; las mediciones publicadas son de velocidad, no de calidad.
- **Licencia**: Apache-2.0 en el modelo base y el artefacto, sin restricciones adicionales documentadas para uso comercial.
- **Dependencia de revision**: el drafter MTP se actualizo el 2026-12-07 a la revision de Qwen; descargas anteriores a esa fecha deben refrescarse (25,3 GB).
- **Uso de RAM**: requiere 32 GB de RAM del sistema ademas de la VRAM; en maquinas con menos memoria el offload de expertos puede verse comprometido.
- **Comparativas no reproducidas**: las cifras de llama.cpp, inference.rs, FreeToken y Strata son reportadas por sus autores en otras maquinas y prompts, no re-ejecutadas por el autor del fork.

## Enlaces

- [Hugging Face: WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090](https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090)
- [Fork del motor: ashalliants/ninfer-3090](https://github.com/ashalliants/ninfer-3090)
- [Cuantizacion IQ4_XS relacionada: WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090](https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090)
- [GGUF de Unsloth: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Log de mediciones y comparativas de rendimiento](https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance/measurement-log.md#qwen4-35b-a3b-against-other-engines-reported-rtx-3090-figures-2026-12-06)

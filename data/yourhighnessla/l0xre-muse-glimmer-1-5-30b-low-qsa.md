# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Low-QSA es una cuantizacion GGUF de 12 GB publicada por el usuario YourHighnessLA sobre el modelo base Muse Glimmer 1.5 30B. Se trata de una variante orientada a despliegue en GPUs de gama de consumo con 12 GB de VRAM, combinando un cuerpo cuantizado de aproximadamente 8,83 GiB en GPU, una matriz de embeddings `token_embd.weight` de 1,03 GiB en CPU, un borrador especulativo DFlash2 en INT4-Q4_K y un proyector de vision INT4 que se carga bajo demanda.

El paquete emplea el formato de cuantizacion QSA de L0xRE y requiere el runtime L0xRE-NEXT v0.2.0 RC1 o superior. Segun las mediciones del autor, mantiene una fidelidad frente a Q8_0 de KLD 0,0911 (Wiki) y 0,0840 (Held), con Top-1 del 89,05 % y 86,71 % respectivamente, y alcanza 52,0 / 62,8 t/s de generacion y 803 / 920 t/s de prefill en una RTX 3060 de 12 GB.

Su relevancia radica en demostrar que un modelo etiquetado como 30B puede ejecutarse en hardware consumer con decodificacion especulativa y soporte de vision, aunque la informacion publicada sobre el modelo base (arquitectura, datos de entrenamiento, licencia detallada) es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse Glimmer 1.5 30B; el paquete GGUF usa QSA + borrador especulativo DFlash2) |
| Parametros totales | 7.041.373.709 (metadatos del Hub); el autor etiqueta el modelo como 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 512k (segun el tag `512k-context`) |
| Tipos de cuantizacion | QSA (cuerpo), INT4-Q4_K (borrador DFlash2), INT4 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de condiciones en la informacion disponible) |
| Formato de pesos | GGUF |

Artefactos incluidos en el repositorio (tamano total 14,1 GB):

| Archivo | Tamano |
|---|---|
| `L0xRE-Muse-Glimmer-1.5-30B-Low-QSA.gguf` | 10.581.017.056 bytes |
| `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` | 1.883.980.192 bytes |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` | 1.664.293.760 bytes |
| `build_receipt_low_qsa.json` y `SHA256SUMS` | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Muse Glimmer 1.5 30B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). La model card solo describe el empaquetado de inferencia: una cuantizacion QSA de nivel 12 GB con el cuerpo y la cabeza en GPU (aproximadamente 8,83 GiB) y la matriz de embeddings en CPU (1,03 GiB).

La innovacion tecnica destacable del paquete es la decodificacion especulativa DFlash2 con un borrador INT4-Q4_K configurado con `n_max=7` y un arbol de dos hojas, junto con un proyector de vision INT4 cargado bajo demanda. El runtime necesario es L0xRE-NEXT v0.2.0 RC1 o superior, y el autor recomienda verificar los digests contra `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y tareas de codigo, segun la suite de evaluacion de 3x75 tareas reportada por el autor (217/225, 96,4 %).
- Capacidades de vision mediante el proyector `mmproj` INT4 cargado bajo demanda.
- Contexto extendido de hasta 512k tokens (segun el tag del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Decodificacion especulativa acelerada mediante el borrador DFlash2 incluido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: el paquete cabe en una RTX 3060 con 11.397 MiB de VRAM pico, lo que permite desplegar un asistente conversacional en hardware de consumo sin depender de la nube.
- Procesamiento de documentos largos: el contexto de 512k tokens habilita el analisis de contratos, informes o bases de codigo extensas en una sola pasada, con prefill medido de 803 t/s a 10K y 920 t/s a 90K.
- Generacion de codigo asistida: la suite de tareas reportada (217/225) y la velocidad de 52-62,8 t/s en ensayos y codigo lo hacen adecuado para autocompletado y generacion de codigo en entornos de desarrollo locales.
- Analisis de imagenes con vision bajo demanda: el proyector `mmproj` INT4 permite tareas de descripcion o extraccion de informacion de imagenes sin cargar el modulo hasta que se necesita, ahorrando VRAM en el resto de flujos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp o runtimes compatibles con GGUF, el modelo es apto para procesar datos sensibles sin salida a servicios externos.
- Evaluacion y prototipado de tecnicas de decodificacion especulativa: el borrador DFlash2 con arbol de dos hojas y `n_max=7` sirve como banco de pruebas para medir ganancias de throughput en hardware consumer.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` facilita su integracion en servidores de inferencia que expongan una API compatible con OpenAI.

## Benchmarks y rendimiento

Datos medidos por el autor frente a Q8_0:

| Metrica | Valor |
|---|---|
| Wiki KLD | 0,0911 |
| Wiki Top-1 | 89,05 % |
| Held KLD | 0,0840 |
| Held Top-1 | 86,71 % |
| Suite de tareas 3x75 | 217/225 (96,4 %) |

Rendimiento medido en RTX 3060 12 GB (212 W):

| Metrica | Valor |
|---|---|
| Generacion (16 semillas, ensayo/codigo) | 52,0 / 62,8 t/s |
| Prefill (10K / 90K) | 803 / 920 t/s |
| VRAM pico | 11.397 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,83 GiB para cuerpo y cabeza en GPU, mas 1,03 GiB de embeddings en CPU; el pico medido es de 11.397 MiB con el borrador DFlash2 y el proyector de vision.
- GPU recomendadas: RTX 3060 12 GB (medida por el autor); cualquier GPU con 12 GB o mas de VRAM deberia poder ejecutar el paquete, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU consumer: si, en tarjetas de 12 GB como la RTX 3060; en tarjetas de 8 GB no hay datos que confirmen que quepa.
- Opciones de despliegue: requiere L0xRE-NEXT v0.2.0 RC1 o superior; el formato GGUF es compatible con el ecosistema llama.cpp, aunque la cuantizacion QSA y el borrador DFlash2 son especificos del runtime L0xRE.
- Latencia y throughput: 52,0 / 62,8 t/s de generacion y 803 / 920 t/s de prefill a 10K/90K en RTX 3060 12 GB a 212 W.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base Muse Glimmer 1.5 30B ni sobre alternativas comparables para elaborar una comparativa rigurosa. Los datos publicados se limitan a las mediciones internas del paquete frente a su propia version Q8_0.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L0xRE-Muse-Glimmer-1.5-30B-Low-QSA | 7.041.373.709 (metadatos); etiquetado 30B | 512k | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es `other` sin condiciones detalladas en la informacion disponible; es imprescindible revisar los terminos completos antes de cualquier uso comercial.
- El modelo base Muse Glimmer 1.5 30B no documenta arquitectura, datos de entrenamiento ni idiomas soportados en la informacion proporcionada, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- La cuantizacion QSA introduce perdida de fidelidad frente a Q8_0 (KLD 0,0911 en Wiki, 0,0840 en Held); en tareas sensibles a precision puede ser necesario usar una cuantizacion superior.
- Requiere un runtime especifico (L0xRE-NEXT v0.2.0 RC1+) y no hay evidencia de compatibilidad con llama.cpp estandar, vLLM, Ollama o TGI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no existe validacion independiente de las metricas reportadas por el autor.
- El pico de VRAM medido (11.397 MiB) deja un margen muy ajustado en GPUs de 12 GB, por lo que otras cargas del sistema pueden provocar errores de memoria.
- No hay datos sobre soporte multilingue, tool calling ni comportamiento en contextos cercanos a los 512k tokens.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

# staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF

## Resumen

staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF es un repositorio de cuantizaciones GGUF derivado de DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF, un modelo de la familia Qwen 3.5 de 9.000 millones de parametros aproximadamente, publicado por el usuario staccs. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de las direcciones de rechazo en los pesos) por parte de DavidAU, lo que da lugar a una variante sin censura orientada a generar contenido que los modelos alineados convencionalmente rechazan. La ficha del modelo indica que el pipeline es image-text-to-text, que el idioma soportado es el ingles y que la licencia declarada es Apache 2.0.

Es relevante ahora por tres motivos. Primero, proporciona pesos cuantizados listos para ejecutar con llama.cpp en hardware de consumo, con cuatro variantes (IQ4_NL, Q4_K_M, Q6_K y Q8_0) que caben en GPU de 24 GB. Segundo, la model card documenta de forma explicita un estado de "open bake" con una lista de comprobaciones (gate) en la que varias filas figuran como fallidas o pendientes, incluyendo la ausencia de una clase `Qwen35ForCausalLM` en transformers y la falta de manifiestos de conformidad SHA-256, Leanify/1 y QWork/1. Tercero, el autor indica que la version Q4_K_M es el modelo de 9B por defecto de HoloIO Userland en AMD Strix Halo, con verificacion en un ASUS ROG Flow Z13 GZ302EA (Ryzen AI MAX+ 395, Radeon 8060S).

El repositorio ocupa 37,2 GB y acumula 3.163 descargas en el momento de la consulta. Conviene subrayar que el modelo no es una publicacion oficial de Qwen: es una derivacion de terceros sobre una base tambien de terceros, con afirmaciones retiradas por el propio autor en la revision actual de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (`model_type: qwen35`, clase `Qwen35ForCausalLM`), con "MTP" (multi-token prediction) segun el nombre del modelo base |
| Parametros totales | 9B nominativos (segun el nombre del modelo); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, ejecutable con llama.cpp) |
| Tamano de pesos | IQ4_NL 6,29 GiB; Q4_K_M 6,50 GiB; Q6_K 8,16 GiB; Q8_0 10,00 GiB |
| Tamano total con overhead | IQ4_NL 6,54 GiB; Q4_K_M 6,75 GiB; Q6_K 8,41 GiB; Q8_0 10,25 GiB |
| Modo de circuitos | `pending bake`; sin manifiesto `qwencoin-circuits.json` |
| Plantilla de chat | ninguna detectada aguas arriba |
| Backends soportados | llama.cpp con compilaciones HIP, Vulkan y Metal |
| Backends en desarrollo | TensorFold (ROCm, MLX, MPS), con PR abiertos y sin tokens generados aun |
| Tamano del repositorio | 37,2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen 3.5, identificada en la model card como `Qwen35ForCausalLM` con `model_type: qwen35`. El nombre del modelo base incluye el sufijo MTP, que sugiere soporte de multi-token prediction, aunque la model card no detalla la implementacion ni las dimensiones de capas, cabezas de atencion o interfaz de vision. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de imagen y texto, si bien no se documenta el codificador visual ni su configuracion. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, la ventana de contexto original ni si se aplicaron etapas de RLHF o DPO.

La derivacion principal es un proceso de abliteration heredado del modelo base de DavidAU ("Heretic uncensored base"), que elimina las direcciones de rechazo del espacio de activaciones para reducir las negativas sistematicas del modelo. Sobre esa base, el autor de este repositorio anuncia una "open bake" destinada a incrustar un circuito de las operaciones `sha256(hex)` y `leanify(fragment)` dentro del propio GGUF, mediante un archivo paralelo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. La model card declara explicitamente que la construction es "none: no conversion of this family has passed the gate" y que no se han modificado los pesos en la revision actual ("card revision (no weights changed)").

El gate de verificacion figura asi: `stock-loader` falla porque `Qwen35ForCausalLM` no existe en transformers; `base-identity` queda pendiente porque el checkpoint aguas arriba es solo metadatos remotos sin bytes locales; `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos; `sha256-trace`, `leanify-trace` y `node-invariant` quedan pendientes por ausencia de los ficheros JSON de conformidad; solo la fila `card` pasa. La model card retira de forma expresa las afirmaciones anteriores sobre circuitos generados y sobre la presencia de circuitos SHA-256, QWork/1 o Leanify/1 en los pesos. Los commits registrados son `44338b9e1de418f4b7452a8289159d6ae48774cb` (upstream) y `b2ae0f6923aac882e99e292c946db5c566f6771e60f4e6d7c39a454af1809219` (bake).

## Capacidades

- Generacion de texto conversacional en ingles con ventana de chat, segun los tags `conversational` y `language: en`.
- Procesamiento de imagen y texto (`pipeline: image-text-to-text`), con la salvedad de que no se documenta la arquitectura de vision ni se ofrecen ejemplos en la informacion disponible.
- Generacion sin censura y respuesta a peticiones que los modelos alineados suelen rechazar, como consecuencia del proceso de abliteration.
- Ejecucion en llama.cpp con compilaciones HIP, Vulkan y Metal.
- Encaje documentado en GPU de 24 GB, 36 GB y en un Strix Halo de 128 GB para las cuatro cuantizaciones.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no documentado en la informacion disponible; de hecho, la model card indica que no hay plantilla de chat ni "tool slot" nativo detectados aguas arriba.
- Circuitos SHA-256 y Leanify/1: anunciados en la lista de trabajo, pero no operativos segun el gate (`forward-reads-circuit` falla).
- Multilingue: limitado a ingles.
- Capacidades de audio y vision detallada: no disponible.

## Casos de uso

- Generacion de texto en local en GPU de consumo: con 6,50 GiB (Q4_K_M) o 10,00 GiB (Q8_0), cabe en una RTX 4090 o en un Ryzen AI MAX+ 395, permitiendo inferencia privada sin dependencia de API externa. Adecuado por el formato GGUF y el soporte de llama.cpp con Vulkan y Metal.
- Investigacion sobre alineacion y abliteration: util para estudiar como varia la tasa de rechazo tras eliminar direcciones de rechazo, comparando respuestas del modelo base y de esta variante en un banco fijo de peticiones. La ausencia de plantilla de chat obliga a construir el prompt manualmente.
- Red teaming y evaluacion de seguridad: permite generar respuestas maliciosas en un entorno controlado para calibrar clasificadores de contenido o probar politicas de moderacion. Requiere documentar las limitaciones del modelo base y del proceso de abliteration.
- Escritura creativa sin filtros: por ejemplo, novelas con violencia explicita, dialogos con lenguaje sobrante o narrativas de terror, donde los modelos alineados aplican negativas sistematicas. El contexto a usar debe decidirse Universidad a Universidad dado que no se documenta la ventana.
- Prototipaje multimodal en local: el tag image-text-to-text sugiere posibilidad de describir imagenes o responder preguntas sobre capturas, aunque el contexto minimo hace recomendable tratarlo solo como experimento.
- Pruebas de despliegue y empaquetado: el repositorio sirve como banco de pruebas para arneses de llama.cpp, compilaciones HIP/Metal/Vulkan y verificaciones de integridad de pesos. La documentacion del gate y de los commits es util para auditorias de cadena de custodia.
- Evaluacion de rendimiento de llama.cpp en hardware AMD: el autor cita a HoloIO Userland en un ASUS ROG Flow Z13 GZ302EA con el Q4_K_M (sha256 `d7eb4fac9389d53fa576f64a6ff53e914a00bc7705dc354d1065887565147320`, 6.979.975.392 bytes), verificando arranque en GRUB, banner 9B, asociacion Wi-Fi y turnos RPC en vivo.
- Demostracion de circuitos SHA-256 incrustados: caucionado, ya que la model card afirma pendiente el bake y fallida la fila `forward-reads-circuit`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad o tasa de rechazo. La model card indica que el benchmark de throughput en Vulkan sobre hardware real esta pendiente, aunque recoge que el modelo Q4_K_M ha arrancado y respondido turnos RPC en un Strix Halo.

## Requisitos de hardware

- VRAM estimada (todos los datos de la model card):
  - IQ4_NL: 6,29 GiB de pesos, 6,54 GiB totales.
  - Q4_K_M: 6,50 GiB de pesos, 6,75 GiB totales.
  - Q6_K: 8,16 GiB de pesos, 8,41 GiB totales.
  - Q8_0: 10,00 GiB de pesos, 10,25 GiB totales.
- GPU con 24 GB: caben las cuatro cuantizaciones, segun la tabla de la model card.
- GPU con 36 GB: caben las cuatro cuantizaciones.
- Strix Halo con 128 GB (Ryzen AI MAX+ 395, Radeon 8060S): caben las cuatro; el Q4_K_M esta verificado con arranque y turnos RPC en un ASUS ROG Flow Z13 GZ302EA.
- GPU de gama de consumo: una RTX 4090 de 24 GB cabe; las cuantizaciones IQ4_NL y Q4_K_M son las mas holgadas por margen. No se recomienda ejecutar Q8_0 en tarjetas de 12 GB o menos.
- Despliegue: llama.cpp en compilaciones HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) figura en desarrollo, con PR abiertos (#4, #5, #6), pero la model card aclara que no se ha generado ningun token desde ningun checkpoint. No se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: la model card declara pendiente el benchmark de throughput real en Vulkan. No hay numeros de tokens por segundo publicados.
- Otros: el repositorio pesa 37,2 GB, por lo que la descarga completa requiere espacio equivalente; se puede descargar solo la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizaciones | Licencia | Backends | Estado de documentacion |
|---|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF | 9B nominales | no disponible | GGUF: IQ4_NL, Q4_K_M, Q6_K, Q8_0 | apache-2.0 | llama.cpp (HIP, Vulkan, Metal) | gate parcial: stock-loader y forward-reads-circuit fallan |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF | 9B nominales | no disponible | GGUF, segun sufijo del nombre | heredada del repo base | llama.cpp | modelo base de esta derivacion |
| Qwen3.5-9B oficial (familia Qwen) | 9B nominales | no disponible en esta informacion | safetensors y derivaciones GGUF | apache-2.0 (Qwen) | transformers, llama.cpp, motores de terceros | publicacion oficial |
| Modelos Qwen3 de 8B (generacion anterior) | 8B | no disponible en esta informacion | safetensors, GGUF | apache-2.0 en la mayoria de variantes | transformers, llama.cpp, llama.cpp, TGI | documentacion oficial completa |

Comparacion cualitativa: frente al Qwen3.5-9B oficial, este repositorio anade abliteration (menor tasa de rechazo), cuantizaciones GGUF listas para consumo y un intento de circuitos SHA-256; en contra, carece de plantilla de chat, no tiene la clase `Qwen35ForCausalLM` en transformers para el loader estandar y sus funciones de circuitos no estan operativas. Frente a Qwen3-8B, carece de datos de benchmarks comparativos en esta informacion. Los modelos comparables no estan evaluados con los mismos bancos, por lo que no se pueden hacer comparaciones numericas.

## Limitaciones y advertencias

- Sesgo y contenido: al haberse ablacionado las direcciones de rechazo, se reduce la tasa de negativas y aumentan las respuestas explicitas o inapropiadas. No hay evaluacion de seguridad publicada.
- Alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad. Un modelo abliterated puede degradar la adherencia a hechos al perder capacidades de rechazo.
- Funcionalidad de circuitos no probada: la model card retira las afirmaciones sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos; el archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto y no es leido por llama.cpp. No se deben usar como funciones operativas.
- Compatibilidad con transformers: `Qwen35ForCausalLM` no existe en transformers segun la fila `stock-loader` del gate; la integracion con pipelines estandar no esta verificada.
- Plantilla de chat ausente: la model card indica "no chat template" aguas arriba, por lo que hay que construir el prompt a mano y no cabe esperar tool calling nativo.
- Cobertura de idiomas: limitada a ingles. No se garantiza razonamiento o generacion en castellano.
- Licencia: apache-2.0, pero al ser una derivacion de un modelo base de terceros a su vez derivado de una familia Qwen, conviene revisar los terminos del repositorio base; la etiqueta de licencia del repositorio no se acompanan de una evaluacion de compatibilidad de licencias.
- Identidad del modelo: el autor del repositorio es staccs, no Qwen; no es una publicacion oficial. La model card indica que el nombre "Qwencoin" no se aplica en esta revision por no estar probado el circuito.
- Perfil de hardware no verificado: el throughput en Vulkan sobre hardware real esta pendiente, y TensorFold (ROCm, MLX, MPS) no ha generado tokens desde ningun checkpoint.
- Puertos de descarga: el repo ocupa 37,2 GB; las cuantizaciones son especificas de LLM y no de vision-texto; el pipeline image-text-to-text no se demuestra con ejemplos en la model card.
- Uso comercial: la licencia declarada es apache-2.0, pero la ausencia de documentacion de la procedencia de los pesos de abliteration y de su entrenamiento impide garantizar el cumplimiento de derechos de terceros en produccion.
- El acceso a una ventana de contexto amplia: no se ha documentado la longitud de contexto, por lo que aplicaciones de contexto largo no se pueden disenar con garantias.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Evidencia de arranque en Strix Halo: archivo `evidence/holoio-userland-9b-boot.json` referenciado en la model card
- Sitio del autor de la model card: https://fullstacc.fun
- Commit upstream: `44338b9e1de418f4b7452a8289159d6ae48774cb`
- Commit de bake: `b2ae0f6923aac882e99e292c946db5c566f6771e60f4e6d7c39a454af1809219`
- Ficheros de conformidad ausentes: `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`, `qwencoin-circuits.json`

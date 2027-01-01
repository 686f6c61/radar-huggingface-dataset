# ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw

## Resumen

Muse-Glimmer-1.5-30B-nf4-onw es una conversion cuantizada y empaquetada del modelo Muse-Glimmer-1.5-30B de Meta, preparada por ryugyosoft para su ejecucion en NPU de Intel mediante la aplicacion onw (openvino). No es un modelo entrenado desde cero: es un derivado del checkpoint original en bf16, adaptado y cuantizado para el ecosistema NPU de Intel, y no guarda relacion oficial con Meta.

El modelo es un transformer denso de 30.000 millones de parametros, no MoE, con 52 capas, por lo que la lectura de pesos es completa en cada paso. Para compensar la limitacion de ancho de banda en NPU, el pack incluye un modelo borrador oficial (DFlash 2) y usa decodificacion especulativa en bloques de 16 tokens. Segun el autor, el uso de memoria ronda los 18 GB y requiere equipos con NPU Lunar Lake o posterior y al menos 32 GB de memoria del sistema.

Es relevante porque muestra un patron de despliegue local de un modelo de 30B en hardware de consumo con NPU dedicada, con resultados de throughput medidos y una metrica de fidelidad frente al original (KL mediana ~0,01 y coincidencia de token top-1 del ~94%). El servidor expone una API compatible con OpenAI para integrar el modelo en aplicaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (no MoE) |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Atencion hibrida: 1 de cada 4 capas ve todo el contexto; el resto, los ultimos 2.048 tokens. Longitud maxima no especificada |
| Tipos de cuantizacion | NF4 por canal en atencion y MLP con correccion GPTQ; LM head en INT8; embeddings en INT4 (carga por filas bajo demanda) |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propio de onw (OpenVINO/NPU); tamano de repo 16,3 GB (~16,4 GB de descarga) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B y 52 capas. La adaptacion de ryugyosoft no reentrena el modelo: cuantiza atencion y MLP a NF4 por canal, corrigiendo el error de redondeo con GPTQ, y mantiene el LM head en INT8 y los embeddings en INT4 con carga selectiva de filas desde disco. La arquitectura de atencion heredada del modelo base es hibrida: solo una de cada cuatro capas atiende al contexto completo, mientras que las demas se limitan a una ventana de 2.048 tokens, lo que limita el crecimiento de memoria en contextos largos.

Para acelerar la inferencia se incorpora DFlash 2, el modelo borrador oficial de Meta para Muse-Glimmer 1.5, que predice los 15 tokens siguientes en aproximadamente 35 ms. Como en NPU el coste de una pasada del cuerpo (unos 245 ms) es casi independiente de si se verifican 1 o 16 tokens, el sistema verifica siempre bloques de 16 tokens en modo especulativo; la verificacion garantiza que la calidad de salida no se degrade. El autor reporta, en 192 puntos de medida en Panther Lake, una KL mediana de ~0,01 (media ~0,05) y una coincidencia del token mas probable del ~94% frente al original en bf16. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y japones.
- Razonamiento con modo de pensamiento: el modelo siempre piensa antes de responder; con el modo de pensamiento desactivado realiza un razonamiento breve y oculto. Las etiquetas think son internas y no se muestran al usuario.
- Soporte de tool calling / function calling.
- No dispone de vision ni de entrada de imagenes.
- Capacidad de codigo y de problemas de calculo (el propio autor reporta mayores velocidades de generacion en codigo y calculo que en texto).
- Servido como API compatible con OpenAI desde la aplicacion onw, lo que permite integrarlo en clientes y frameworks convencionales.
- Decodificacion especulativa integrada con DFlash 2 para aumentar el throughput sin cambiar la distribucion de salida verificada.

## Casos de uso

- Asistente conversacional local en portatil con NPU: el modelo cabe en 18 GB de memoria y sostiene conversaciones multi-turno en ingles y japones, sin depender de la nube, con throughput de 7 a 10 tok/s en Panther Lake para texto.
- Generacion de codigo asistida en entorno de desarrollo: con 13 a 16 tok/s en codigo y soporte de tool calling, es viable como copiloto local en un portatil de alto rendimiento para autocompletar, refactorizar o generar tests en flujos donde no se permiten servicios externos.
- Razonamiento sobre calculos y problemas matematicos: el bloque de verificacion de 16 tokens aprovecha especialmente el dominio de cuantizacion, alcanzando 20 a 28 tok/s, adecuado para scripts que resuelven problemas de forma iterativa.
- Servidor local de inferencia para herramientas internas: onw expone una API compatible con OpenAI, de modo que frameworks como LangChain o clientes HTTP existentes pueden apuntar a localhost sin cambios de codigo de aplicacion.
- Procesamiento de prompts largos: la atencion de 1 de cada 4 capas sobre todo el contexto facilita flujos de resumen y analisis de documentos extensos con una Prefill de ~395 a 410 tok/s para prompts de 4K y 1K tokens, respectivamente (onw 3.25.0 o posterior).
- Escenarios con privacidad estricta: al ejecutarse en el NPU del propio dispositivo con pesos locales, los datos no salen del equipo; encaja en tareas de redaccion o apoyo a la decision con material confidencial en ingles o japones.
- Despliegue de demo o prototipo para evaluar un 30B sin GPU: permite probar comportamiento, tool calling y calidad en un portatil con NPU antes de invertir en infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

El autor si publica metricas de fidelidad frente al modelo original en bf16, que no son benchmarks de tarea sino de cuantizacion:

| Metrica | Valor (Panther Lake, 192 mediciones) |
|---|---|
| KL divergencia, mediana | ~0,01 |
| KL divergencia, media | ~0,05 |
| Coincidencia del token mas probable | ~94% |

Rendimiento medido por el autor en Panther Lake (NPU 5010, 64 GB de memoria), ajustando temperatura 0 y temperatura 1,0 estandar del modelo:

| Escenario | Throughput |
|---|---|
| Texto en ingles o japones | ~7-10 tok/s |
| Codigo | ~13-16 tok/s |
| Problemas de calculo | ~20-28 tok/s |
| Prefill, prompt de 1K / 4K tokens (onw >= 3.25.0) | ~410 / ~395 tok/s |
| Memoria utilizada | ~18 GB |

## Requisitos de hardware

- NPU: exclusivamente Lunar Lake o posterior (NPU 3720 de Meteor Lake y Arrow Lake no son compatibles).
- Memoria del sistema: minimo 32 GB; el pack ocupa ~18 GB en ejecucion y la descarga es de ~16,4 GB.
- VRAM dedicada: no aplica; la ejecucion es sobre NPU e Intel OpenVINO.
- Rendimiento observado en Panther Lake (NPU 5010, 64 GB): 7-10 tok/s en texto, 13-16 tok/s en codigo, 20-28 tok/s en calculo. Lunar Lake no ha sido medido por el autor.
- Sin el modelo borrador DFlash 2 el rendimiento cae a unos 4 tok/s, segun la model card.
- Coste de carga: la primera compilacion para NPU tarda unos 4 minutos; las cargas posteriores unos 25 segundos.
- Software: aplicacion onw 3.22.0 o posterior; conviene onw 3.25.0 o posterior para las cifras de Prefill reportadas. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, al ser un formato propio de onw/OpenVINO.
- Latencia de decodificacion especulativa: DFlash 2 predice 15 tokens en unos 35 ms y la verificacion en cuerpo tarda unos 245 ms por bloque de 16 tokens.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo base en benchmarks de tarea en la informacion disponible, por lo que la comparativa se limita a caracteristicas de despliegue. No se aportan modelos comparables concretos de la misma categoria porque no se especifican en las fuentes.

| Aspecto | Muse-Glimmer-1.5-30B (bf16) | Muse-Glimmer-1.5-30B-nf4-onw | Empaquetados GGUF/INT4 genericos |
|---|---|---|---|
| Parametros | 30B densos | 30B densos | Depende del modelo base |
| Hardware objetivo | GPU/CPU convencional | NPU Intel Lunar Lake o posterior | CPU/GPU |
| Tamano en disco | No disponible | ~16,4 GB | Variable |
| Decodificacion especulativa | No indicado | Si, con DFlash 2 oficial | Depende de backend |
| Licencia | Apache 2.0 | Apache 2.0 | Depende |

## Limitaciones y advertencias

- Restriccion de hardware estricta: no funciona en NPU 3720 (Meteor Lake ni Arrow Lake) ni en GPUs; el formato es propietario de onw/OpenVINO.
- Requiere minimo 32 GB de memoria del sistema; por debajo no es viable.
- Solo soporta ingles y japones; no se garantiza calidad en castellano u otros idiomas.
- Sin vision: no procesa imagenes.
- El modelo siempre aplica razonamiento interno; incluso con el modo de pensamiento desactivado introduce latencia hasta el primer token visible. No es adecuado para aplicaciones con requisitos estrictos de primer token muy bajo.
- Riesgo de alucinacion inherente a modelos de lenguaje de 30B, sin datos publicados de evaluacion especifica; en produccion se recomienda verificacion o grounding.
- La cuantizacion NF4 con correccion GPTQ introduce desviaciones respecto al bf16 (KL media ~0,05 y ~6% de tokens top-1 diferentes en las mediciones del autor); validar en la tarea concreta antes de usarlo en produccion.
- La velocidad depende del contenido y de la temperatura de muestreo; las cifras publicadas son del autor y no han sido replicadas.
- Licencia Apache 2.0 con uso comercial permitido; el pack incluye ademas `USAGE_POLICY.md` de Meta, que conviene revisar por si impone condiciones adicionales sobre el modelo base.
- El autor indica que la conversion es no oficial y sin afinidad con Meta; no debe presentarse como version oficial del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash 2 (asistente): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Aplicacion onw: https://huggingface.co/ryugyosoft/onw
- README en ingles: README_en.md (en el repositorio del modelo)
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio; `USAGE_POLICY.md` de Meta incluido

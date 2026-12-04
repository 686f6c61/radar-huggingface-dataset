# pranil00/ONIX-Qwen2.5-Coder-14B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Coder-14B-Instruct-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo Qwen2.5-Coder-14B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La publica el usuario pranil00 bajo la etiqueta "ONIX Community", que presenta el artefacto como una conversion verificada de los tensores originales mediante llama.cpp, realizada en hardware Apple Silicon con Metal.

El modelo base es un transformer decoder-only de 14.770.033.664 parametros (aproximadamente 14,8 mil millones), especializado en generacion y comprension de codigo, y ajustado con instrucciones para uso conversacional. Esta version GGUF reduce el peso de los pesos a 8,37 GB, lo que permite ejecutar el modelo en GPU de consumo y en Mac con memoria unificada, algo inviable con los pesos originales en bf16 (unos 29,5 GB).

La relevancia de esta ficha es practica: ofrece un punto de entrada para desplegar localmente un modelo de codigo de tamano medio con licencia Apache 2.0, sin depender de APIs externas. No obstante, el repositorio tiene muy poca traccion (403 descargas, 0 likes) y no aporta documentacion tecnica propia mas alla de la cuantizacion, por lo que los datos de arquitectura y entrenamiento deben atribuirse al modelo base Qwen2.5-Coder-14B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Qwen2.5-Coder-14B-Instruct; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al modelo base; no confirmado en este repo) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano de pesos Q4_K_M: 8,37 GB; tamano del repo: 9,0 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion Q4_K_M de los pesos de Qwen2.5-Coder-14B-Instruct. La model card indica que la conversion se realizo con llama.cpp y que se verifico la autenticidad de la conversion de tensores; no se documentan cambios en la arquitectura ni en el entrenamiento respecto al modelo base. Q4_K_M es un esquema de cuantizacion por bloques con escalas de 4 bits y un conjunto reducido de tensores criticos en mayor precision, lo que normalmente preserva mejor la calidad que una cuantizacion Q4 uniforme.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas del modelo base. Cualquier afirmacion sobre estos puntos requeriria consultar la model card oficial de Qwen/Qwen2.5-Coder-14B-Instruct, que no forma parte de los datos aportados.

## Capacidades

- Generacion de texto y codigo en modo conversacional (pipeline text-generation, tag conversational).
- Generacion y completado de codigo en multiples lenguajes de programacion (capacidad heredada del modelo base Qwen2.5-Coder; no verificada en este repo).
- Razonamiento sobre codigo: explicacion, refactorizacion y depuracion (heredado del modelo base).
- Formato de chat con plantilla de instrucciones del modelo base (no se documenta la plantilla en este repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo mediante infraestructura de inferencia estandar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este artefacto.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo base es exclusivamente de texto.

## Casos de uso

- Asistente de codigo en local para desarrolladores individuales: con 8,37 GB de pesos Q4_K_M, el modelo cabe en una GPU de consumo de 12-16 GB o en un Mac con memoria unificada, lo que permite autocompletado y explicacion de codigo sin enviar codigo propietario a servicios externos.
- Revision de pull requests en CI/CD: integrado mediante llama.cpp o un servidor compatible con OpenAI, el modelo puede generar resumenes de diffs y comentarios de revision en pipelines automatizados, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba; la cuantizacion Q4_K_M mantiene la coherencia sintactica suficiente para tareas de generacion acotada.
- Chatbot de soporte tecnico para APIs y SDKs: el modelo puede responder preguntas sobre uso de librerias y ejemplos de integracion, desplegado en un servidor con una unica GPU de 16 GB.
- Traduccion y conversion de codigo entre lenguajes: tareas de portado de fragmentos (por ejemplo, Python a Java) en herramientas internas de migracion, ejecutadas por lotes con llama-cli o un servidor de inferencia.
- Educacion y prototipado: entorno de bajo coste para experimentar con modelos de codigo en aulas o laboratorios, ya que el GGUF se ejecuta en CPU y GPU sin necesidad de infraestructura de datacenter.
- Procesamiento por lotes offline: generacion de documentacion tecnica o docstrings sobre un repositorio completo, ejecutada en local sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones del modelo cuantizado ni comparaciones con la version original en bf16, por lo que no es posible cuantificar la perdida de calidad introducida por Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4-9 GB solo para los pesos Q4_K_M; con cache KV y overhead del runtime, el consumo real se situa tipicamente en 10-12 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 y H100 para despliegues concurrentes.
- GPU de consumo: si cabe en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) con contextos cortos; en 8 GB no cabe en GPU y requeriria offloading parcial a CPU.
- Apple Silicon: viable en Mac con 16 GB o mas de memoria unificada mediante llama.cpp con Metal, que es precisamente el entorno donde se realizo la cuantizacion.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp (llama-cli documentado), y servidores compatibles con el formato GGUF; vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-14B-Instruct-GGUF (esta ficha) | 14,77 B | No disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 403 descargas |
| Qwen/Qwen2.5-Coder-14B-Instruct (base) | 14,77 B | No disponible en la informacion aportada | safetensors (bf16) | Apache 2.0 | Hugging Face, oficial |
| Qwen2.5-Coder-7B-Instruct | 7 B (aprox.) | No disponible en la informacion aportada | safetensors, GGUF de terceros | Apache 2.0 | Hugging Face |
| Modelos de codigo de ~13-15 B de otros laboratorios | ~13-15 B | No disponible | safetensors, GGUF | Variable | Hugging Face |

La comparativa se limita a lo verificable: el artefacto de esta ficha no aporta mejoras sobre el modelo base, solo una cuantizacion. Frente a la version de 7 B, el modelo de 14 B ofrece mayor capacidad pero exige el doble de memoria; frente a los pesos originales, la version GGUF pierde precision a cambio de ejecutarse en hardware de consumo.

## Limitaciones y advertencias

- Artefacto de terceros: no lo publica el equipo oficial de Qwen; la verificacion de integridad se limita a la afirmacion de la model card ("verified authentic tensor conversion"), sin hashes ni pruebas reproducibles en el repositorio.
- Perdida de calidad por cuantizacion: Q4_K_M introduce degradacion en tareas de razonamiento complejo y generacion de codigo largo; no hay benchmarks en el repo que la cuantifiquen.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base y su dataset de entrenamiento.
- Riesgo de alucinacion: presente, como en cualquier LLM; especialmente en APIs inexistentes o firmas de funciones inventadas.
- Idiomas: el repositorio no declara idiomas soportados; el comportamiento multilingue no esta verificado para este artefacto.
- Contexto: la longitud de contexto no se confirma en la informacion proporcionada; no asumir la del modelo base sin verificarla en la configuracion del GGUF.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales antes de un despliegue en produccion.
- Madurez: 403 descargas y 0 likes indican poca validacion por la comunidad; para produccion es preferible una cuantizacion de un publicador consolidado o generar la propia desde los pesos oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- llama.cpp (herramienta de conversion e inferencia citada): no se proporciona enlace en la informacion disponible
- Ollama (runtime citado en la model card): no se proporciona enlace en la informacion disponible
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada

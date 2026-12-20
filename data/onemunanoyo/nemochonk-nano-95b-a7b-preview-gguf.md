# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo image-text-to-text desarrollado por Mistral AI, publicado en formato nativo safetensors y distribuido aqui como conversion comunitaria a GGUF por el usuario onemunanoyo. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 98.492.739.727 parametros totales y aproximadamente 7B parametros activos por token, segun indica el sufijo A7B del identificador. La variante GGUF incluida en este repositorio pesa 63,3 GB en total y no aplica cuantizacion adicional: los expertos enrutados ya emplean MXFP4 en el checkpoint original y el resto de pesos de texto permanecen en BF16 o F32.

El modelo incorpora una capa MTP (multi-token prediction) y un proyector de vision separado (mmproj) que habilita la entrada de imagenes. La conversion a GGUF esta pensada para ejecucion con llama.cpp, incluyendo soporte de chat template en formato Tekken v15 de Mistral, herramientas, salida JSON y esquemas JSON. La relevancia de esta ficha radica en que permite ejecutar localmente un modelo MoE multimodal de casi 100B parametros totales con solo ~7B activos, algo viable en hardware de consumo o estaciones de trabajo con suficiente memoria, siempre que se acepte la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con capa MTP y proyector de vision |
| Parametros totales | 98.492.739.727 |
| Parametros activos | Aproximadamente 7B (segun sufijo A7B; no se detalla el reparto exacto) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 4096) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (nativo del checkpoint); BF16 y F32 en el resto de pesos de texto; sin cuantizacion adicional en esta conversion |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (dos shards principales BF16_MXFP4 + mmproj BF16) |
| Tamano del repo | 63,3 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf / llama.cpp |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con enrutamiento disperso: de los 98.492.739.727 parametros totales, solo unos 7B se activan por token, lo que reduce drasticamente el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Los expertos enrutados se almacenan en formato MXFP4 (microscaling FP4) en el checkpoint original de Mistral, mientras que el resto de pesos de texto se mantienen en BF16 o F32. La arquitectura incluye una capa MTP (multi-token prediction), que puede habilitar decodificacion especulativa, aunque la model card indica que esta no fue medida en la conversion GGUF. El componente multimodal se materializa en un proyector de vision separado (mmproj) que se carga junto al modelo principal para aceptar entradas de imagen.

La conversion GGUF se realizo con llama.cpp en el commit 80d05b1, en formato Mistral. Segun la model card, los cuatro shards de entrada se verificaron contra sus hashes SHA256 publicados y, tras descomprimir los tensores de expertos GGUF al layout original, los 58 grupos de codigos y escalas MXFP4 (incluida la capa MTP) coincidieron byte a byte con la fuente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento y modo de esfuerzo de razonamiento configurable (la model card menciona tres ajustes de reasoning effort en el chat template).
- Entrada de imagenes mediante el proyector de vision (mmproj), con pipeline image-text-to-text.
- Soporte de tool calling / function calling, segun el chat template Tekken v15 y las pruebas de Jinja mencionadas.
- Salida estructurada en JSON y soporte de JSON schema.
- Capacidades multilingues: el chat template fue probado con prompts multilingues, aunque no se enumeran los idiomas soportados.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp desde el build b13502.

## Casos de uso

- Asistente conversacional local con imagen: desplegando los dos shards y el mmproj en llama-server, el modelo puede mantener conversaciones multi-turno con contexto de imagenes, util para prototipos de asistencia visual sin depender de la nube.
- Generacion de codigo asistida: el soporte de tool calling y salida JSON permite integrar el modelo en pipelines de CI/CD o agentes de desarrollo que invocan herramientas externas y devuelven resultados estructurados.
- Extraccion estructurada de informacion: gracias al soporte de JSON schema, puede usarse para convertir texto o imagenes (por ejemplo, capturas o documentos escaneados) en registros JSON validados.
- Agentes multi-paso: la combinacion de tool calling, modo de razonamiento configurable y MTP lo hace adecuado para flujos de agente con varios pasos, siempre que se valide el comportamiento en produccion.
- Analisis de imagenes en local: con el proyector de vision, puede describir o responder preguntas sobre imagenes en entornos con requisitos de privacidad, sin enviar datos a servicios externos.
- Evaluacion e investigacion de MoE multimodal: al ser una conversion fiel del checkpoint original (verificada byte a byte en los expertos MXFP4), sirve para reproducir experimentos de Mistral en llama.cpp con hardware modesto gracias a los ~7B parametros activos.
- Chat multilingue con salida estructurada: el chat template probado con prompts multilingues y opciones de JSON permite construir interfaces de chat que devuelvan respuestas en formato controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la inferencia de imagen y la decodificacion especulativa no fueron evaluadas; solo se verifico una completion de texto corta en CPU con llama.cpp b13502 y `--no-repack`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo GGUF ocupa 63,3 GB (44,51 GB + 15,39 GB de shards principales y 3,38 GB de mmproj). Con pesos BF16/MXFP4 sin cuantizacion adicional, se necesita memoria suficiente para cargar los ~60 GB de pesos principales, mas overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de pesos, un despliegue completo requiere GPUs de clase servidor (A100 80GB, H100 80GB) o configuraciones multi-GPU; no es viable en una unica GPU de consumo de 24 GB sin cuantizacion adicional.
- Cabe en consumer GPU: no con los pesos incluidos en este repo; seria necesario aplicar cuantizacion adicional (no incluida aqui) o usar offload a RAM/CPU.
- Opciones de despliegue: llama.cpp (llama-server, build reciente con soporte NemoChonk, probado en b13502 con `--no-repack` y `--jinja`). No se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se confirma que una completion de texto corta funciono en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF) | 98,49B | ~7B | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 98,49B | ~7B | No disponible | Mistral 5 Ecosystem Open-Weight License | Safetensors |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran tamano, debe validarse en aplicaciones sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el ejemplo de llama-server usa `-c 4096`, lo que sugiere que el contexto practico puede requerir ajuste manual. Los idiomas soportados no se enumeran.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia "other" con condiciones especificas; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Conversion comunitaria: el repositorio pertenece a un usuario comunitario (onemunanoyo), no a Mistral; aunque la model card afirma verificacion byte a byte de los expertos MXFP4, no es una publicacion oficial.
- La inferencia de imagen y la decodificacion especulativa no fueron evaluadas; el soporte multimodal esta presente pero no verificado en benchmarks.
- El soporte de opciones del chat template via `chat_template_kwargs` varia segun el cliente.
- Requiere un build reciente de llama.cpp con soporte NemoChonk y el flag `--no-repack` para cargar modelo y proyector juntos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del checkpoint original citada: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Conversion GGUF alternativa de Unsloth (template): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/230bd63684ec5070de38c6feecec8ce2767de429
- Commit de llama.cpp usado en la conversion: https://github.com/ggml-org/llama.cpp/tree/80d05b1e6341d6b2c40833417e9b9ce9ea82d3b7
- Licencia: archivo LICENSE en el repositorio del modelo

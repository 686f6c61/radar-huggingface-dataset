# Pan-Wang-123456/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Este repositorio es un espejo de servicio (backup) del modelo publicado originalmente por el usuario DavidAU bajo el identificador `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF`. El autor del espejo, Pan-Wang-123456, lo replica para conservar la disponibilidad de los pesos en caso de que el repositorio original se retire o cambie de licencia. No se trata, por tanto, de un desarrollo propio, sino de una copia de una cuantizacion GGUF de un modelo comunitario derivado de la familia Qwen.

El nombre comercial sugiere un modelo de la serie Qwen3 de 27B con ajustes comunitarios (fusiones, version "uncensored", variante orientada a codigo y soporte de decodificacion especulativa MTP), pero la model card no aporta documentacion tecnica sobre arquitectura, datos de entrenamiento ni metodologia de ajuste. El dato verificable es que el checkpoint en safetensors asociado contiene 460.730.096 parametros, una cifra muy alejada de los 27B que anuncia el nombre, lo que indica que la etiqueta comercial no se corresponde con el tamano real del modelo o que el conteo corresponde a un subcomponente.

El repositorio solo distribuye dos ficheros: una cuantizacion Q4_K_M de 17 GB y un proyector multimodal `mmproj-BF16.gguf` de 0,93 GB, lo que apunta a un modelo con capacidad de vision. La licencia declarada es Apache 2.0, aunque la model card remite a la licencia del repositorio de origen. No hay descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer de la familia Qwen3; sin confirmar) |
| Parametros totales | 460.730.096 (segun safetensors); el nombre comercial indica 27B, discrepancia sin resolver |
| Parametros activos | no disponible (el sufijo MTP sugiere soporte de prediccion multi-token, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero de pesos publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun metadatos; la model card remite a la licencia del repo original) |
| Formato de pesos | GGUF (pesos principales y proyector multimodal) |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas (RLHF, DPO u otras). El nombre del repositorio incluye terminos como "Cold-Fusion", "Fable" y "Heretic", habituales en fusiones comunitarias de modelos, pero no se documenta que metodologia concreta se aplico ni que modelos se combinaron.

Los unicos indicios tecnicos son el sufijo "MTP" (multi-token prediction, una tecnica de decodificacion especulativa que permite predecir varios tokens por paso) y la presencia de un fichero `mmproj-BF16.gguf`, que en el ecosistema llama.cpp corresponde a un proyector de vision para modelos multimodales. Ninguno de estos extremos esta confirmado por el autor del espejo.

## Capacidades

- Generacion de texto: capacidad basica esperada en cualquier modelo de la familia Qwen, sin verificacion documentada.
- Generacion de codigo: el sufijo "NEO-CODER" sugiere un ajuste orientado a programacion, sin datos que lo respalden.
- Vision: la presencia del fichero `mmproj-BF16.gguf` indica soporte de entrada de imagenes en el ecosistema llama.cpp, aunque no se documenta que tareas concretas cubre.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito: no disponible (no se documenta el uso de etiquetas think).
- Decodificacion especulativa: el sufijo MTP sugiere soporte, sin confirmar.

## Casos de uso

- Despliegue local de un modelo conversacional en estaciones de trabajo con GPU de consumo: el fichero Q4_K_M de 17 GB cabe en tarjetas con 24 GB de VRAM, lo que permite ejecutar inferencia offline sin depender de APIs externas.
- Prototipado de asistentes con entrada de imagenes: el proyector multimodal permite experimentar con flujos de vision-lenguaje usando llama.cpp o herramientas compatibles.
- Evaluacion comparativa de fusiones comunitarias: util para investigadores que quieran medir el comportamiento de modelos derivados sin documentacion frente a sus bases originales.
- Archivado y preservacion de pesos: el proposito declarado del repositorio es servir de respaldo si el original desaparece, lo que resulta util para reproducibilidad de experimentos.
- Generacion de codigo en entornos aislados: si el ajuste "CODER" es real, podria emplearse en tareas de autocompletado o generacion de scripts en maquinas sin conexion.
- Pruebas de robustez y seguridad: al tratarse de una variante etiquetada como "uncensored", puede servir para estudiar el comportamiento de modelos con filtros reducidos y documentar sus riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 17-19 GB para el fichero Q4_K_M, mas el proyector multimodal (aproximadamente 1 GB adicional si se usa vision).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para margen holgado y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090, RTX 5090). En tarjetas de 16 GB requeriria offloading parcial a RAM.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python). No se documenta soporte en vLLM ni TGI para este fichero GGUF concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (espejo) | 460,7 M segun safetensors; 27B segun nombre | no disponible | Apache 2.0 | GGUF Q4_K_M | Espejo comunitario, 0 descargas |
| Qwen2.5-Coder-32B-Instruct (referencia de la familia) | 32B | 128K | Apache 2.0 | safetensors, GGUF | Repositorio oficial con documentacion completa |
| Qwen2.5-VL-32B-Instruct (referencia multimodal) | 32B | 128K | Apache 2.0 | safetensors, GGUF | Repositorio oficial con documentacion completa |

La comparacion es orientativa: el modelo de este repositorio no publica especificaciones verificables, por lo que no puede contrastarse su rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre comercial (27B) y el conteo real de parametros en safetensors (460,7 M): no se puede asumir que el modelo tenga el tamano anunciado.
- Ausencia total de documentacion tecnica: no hay informacion sobre datos de entrenamiento, alineacion, contexto ni idiomas.
- La etiqueta "uncensored" implica filtros de seguridad reducidos o eliminados, con riesgo elevado de generar contenido inapropiado, sesgado o danino en produccion.
- Riesgo de alucinacion no cuantificado por falta de evaluaciones publicadas.
- La licencia Apache 2.0 aparece en los metadatos, pero la model card remite a la licencia del repositorio original; conviene verificar la procedencia antes de uso comercial.
- El repositorio tiene cero descargas y cero interacciones, sin senales de validacion por parte de la comunidad.
- Al ser un espejo, no recibira actualizaciones ni correcciones del autor original.
- Solo se distribuye una cuantizacion Q4_K_M; no hay versiones de mayor o menor precision en este repositorio.

## Enlaces

- Repositorio espejo: https://huggingface.co/Pan-Wang-123456/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Repositorio original: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Commit de origen: `656cb7ad4d195117c79944ff077a534cd4714819`

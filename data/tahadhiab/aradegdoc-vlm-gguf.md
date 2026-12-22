# tahadhiab/aradegdoc-vlm-gguf

## Resumen

AraDegDoc-VLM-2B v2.1.1 (GGUF) es la distribucion cuantizada en formato GGUF de un modelo de vision-lenguaje especializado en OCR y extraccion de campos de documentos en arabe. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab` en Hugging Face) y deriva de `tahadhiab/aradegdoc-vlm`, un ajuste LoRA sobre el modelo base `Qwen/Qwen3.5-2B`.

El modelo resuelve un problema concreto: convertir imagenes de documentos arabes en datos estructurados (JSON) mediante un pipeline de imagen a texto (`image-text-to-text`). Su relevancia practica esta en que ofrece una via de despliegue local en hardware modesto: los pesos en Q4_K_M ocupan 1.197 GiB y el proyector de vision en F16 ocupa 0.622 GiB, lo que permite ejecutar OCR estructurado en equipos de consumo sin depender de APIs en la nube.

La ficha se centra en la variante GGUF publicada el 16 de diciembre de 2026 y actualizada el 20 de diciembre de 2026, con 3.522 descargas y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer multimodal; el modelo de lenguaje es `Qwen/Qwen3.5-2B` con un ajuste LoRA y un proyector de vision (`mmproj`) |
| Parametros totales | No disponible (el nombre del modelo indica 2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; proyector de vision en F16; LoRA en F16 |
| Idiomas soportados | No disponibles en metadatos; las etiquetas y el caso de uso apuntan a arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` separado para la torre de vision |

Ficheros publicados y tamanos:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| `aradegdoc-vlm-2b-Q4_K_M.gguf` | 1225.67 MB (1.197 GiB) | `8ff02f88297a98277fcdd1e24de189a2dc4374ab64f7a30d8d6e8e8523de0839` |
| `aradegdoc-vlm-2b-Q8_0.gguf` | 1918.81 MB (1.874 GiB) | `f9a2c78718c2ddff6e3718b4db5590aad0edfffaf78aa6b10feead49da883c22` |
| `mmproj-aradegdoc-vlm-2b-f16.gguf` | 637.27 MB (0.622 GiB) | `b556f18de1239d806dd91fea86df385d17951a682e6455e5b1e75554c7eb1bf2` |
| `aradegdoc-vlm-2b-lora-f16.gguf` | 20.83 MB (0.02 GiB) | `61f3a0abcfd73453395ae7f91afa4645cdab778f361d21833ebd74c166f32426` |

Tamano total del repositorio: 7.3 GB.

## Arquitectura y entrenamiento

El modelo es un VLM (vision-language model) construido sobre `Qwen/Qwen3.5-2B` mediante un ajuste LoRA, segun declara la model card. La arquitectura combina una torre de vision, exportada de forma independiente como proyector multimodal (`mmproj-aradegdoc-vlm-2b-f16.gguf`), con el modelo de lenguaje cuantizado en GGUF. La inferencia se realiza con el runtime multimodal de llama.cpp (`llama-mtmd-cli` o `llama-server`), que carga el modelo de lenguaje y el proyector de vision como dos artefactos separados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La especializacion declarada por las etiquetas es OCR y extraccion de documentos en arabe.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- OCR sobre documentos en arabe, orientado a la extraccion de campos.
- Salida estructurada en JSON: la model card propone como prompt de referencia "Extract the document fields from the image into a single JSON object".
- Extraccion de documentos (`document-extraction`) como tarea principal.
- Soporte multimodal a traves de `llama-mtmd-cli`, `llama-server` (API compatible con OpenAI) y LM Studio.
- Compatibilidad con Ollama mediante `Modelfile`, con la salvedad de que el soporte de vision/mmproj depende de la version de Ollama.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion de formularios arabes: el modelo recibe la imagen de un formulario y devuelve un objeto JSON con los campos extraidos, lo que permite alimentar directamente una base de datos o un ERP sin intervencion manual.
- Extraccion de datos de facturas y recibos: con `llama-server` expuesto como API compatible con OpenAI, se puede integrar en un pipeline de contabilidad que envia la imagen y recibe los importes, fechas y conceptos en JSON.
- Procesamiento por lotes en local: al ocupar 1.197 GiB en Q4_K_M, el modelo cabe en una GPU de consumo y permite procesar volumenes de documentos sin coste por token ni envio de datos sensibles a terceros.
- Indexacion de archivo documental: extraer campos clave de escaneos arabes para construir un indice de busqueda sobre documentos historicos o administrativos.
- Verificacion de documentos en entornos con requisitos de privacidad: el despliegue con llama.cpp o LM Studio mantiene los documentos dentro de la infraestructura propia, algo relevante para documentos de identidad o contratos.
- Prototipado rapido de pipelines de OCR: con `llama-mtmd-cli` y una imagen de ejemplo se puede validar la calidad de extraccion antes de construir el servicio completo.
- Integracion en aplicaciones de escritorio: LM Studio permite cargar el GGUF y el `mmproj` como proyector de vision, habilitando asistentes locales de lectura de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.8 GiB con Q4_K_M (1.197 GiB de pesos + 0.622 GiB de proyector de vision), mas el overhead de contexto y buffers de llama.cpp; aproximadamente 2.5 GiB con Q8_0 (1.874 GiB + 0.622 GiB).
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, el modelo es apto para GPU de consumo con 4 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3050, RTX 4060, RTX 4090 o superiores; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: `llama-mtmd-cli` (CLI multimodal), `llama-server` (API compatible con OpenAI), LM Studio y Ollama (con caveat de compatibilidad de vision segun version).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B v2.1.1 (GGUF) | 2B (segun nombre) | No disponible | Apache-2.0 | GGUF + mmproj | Especializado en OCR de documentos arabes |
| Modelo base `Qwen/Qwen3.5-2B` | No disponible | No disponible | No disponible | No disponible | Base sobre la que se aplica el LoRA |
| `tahadhiab/aradegdoc-vlm` | No disponible | No disponible | No disponible | No disponible | Modelo fuente sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar especializado en arabe y documentos, su comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en extraccion de campos; en tareas de OCR estructurado conviene validar las salidas JSON contra el documento original.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no aparecen en los metadatos; las etiquetas solo indican arabe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` y del modelo fuente `tahadhiab/aradegdoc-vlm`.
- Caveat de despliegue: la propia model card advierte de que la compatibilidad de vision/mmproj en Ollama depende de la version, y recomienda `llama-server`, `llama-mtmd-cli` o LM Studio para un soporte multimodal garantizado.
- El recuento de parametros del repositorio no esta verificado; el tamano "2B" procede del nombre del modelo y no debe usarse para inferir VRAM sin comprobar los ficheros.
- Modelo con 0 likes y publicado recientemente (diciembre de 2026): no hay historial de uso en produccion ni evaluaciones de terceros.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo fuente (sin cuantizar): https://huggingface.co/tahadhiab/aradegdoc-vlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de llama.cpp (runtime multimodal `llama-mtmd-cli` / `llama-server`): no se proporciona enlace en la informacion disponible
- LM Studio: no se proporciona enlace en la informacion disponible
- Ollama: no se proporciona enlace en la informacion disponible

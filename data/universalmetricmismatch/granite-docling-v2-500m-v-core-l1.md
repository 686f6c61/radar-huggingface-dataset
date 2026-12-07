# UniversalMetricMismatch/granite-docling-v2-500m-V-CORE-L1

## Resumen

`granite-docling-v2-500m-V-CORE-L1` es una version cuantizada y empaquetada del modelo vision-lenguaje `ibm-granite/granite-docling-v2-500m` de IBM, publicada por el usuario UniversalMetricMismatch bajo el ecosistema denominado V-CORE (Optimus v6). El modelo original esta disenado para conversion de documentos a formatos estructurados (DocTags) y tareas OCR sobre imagenes de paginas. Esta variante aplica una mezcla de cuantizacion INT4 y FP16 sobre las capas del transformer, reduciendo el peso en disco de aproximadamente 1,15 GB a unos 526 MB, con una similitud coseno de logits declarada de 0,99503 frente a la referencia BF16.

El paquete incluye ademas un bundle propietario en formato `.vcore` de 540 MB con un "pasaporte" de pruebas formales en Lean 4 (27 modulos, cero `sorry`) y utilidades de despliegue propias (`vcore-web`, `vcore-ui`, `vcore-serve`). El modelo se distribuye con licencia Apache 2.0 y esta pensado para ejecucion en dispositivos con menos de 3 GB de RAM de pico, lo que lo hace candidato a entornos edge o portatiles sin GPU dedicada.

Es relevante ahora porque combina un modelo de documento de IBM con una tecnica de compresion agresiva que mantiene, segun el autor, la validez de salida en DocTags al 100%. No obstante, conviene tratar con cautela las afirmaciones de "verificacion formal" y los benchmarks autoinformados: no hay validacion independiente disponible y el repositorio de GitHub asociado no aparece referenciado por IBM ni por la comunidad de Docling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (image-text-to-text), derivado de granite-docling-v2-500m |
| Parametros totales | 371.365.306 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 + FP16 mixtos (311 capas INT4, 232 capas FP16 segun model card); tag del repo: int4, 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, bundle propietario `.vcore` |

## Arquitectura y entrenamiento

El modelo base es un transformer vision-lenguaje de IBM orientado a la conversion de documentos a DocTags, el formato estructurado que emplea la libreria Docling. La variante V-CORE no reentrena el modelo: aplica una politica de cuantizacion mixta capa a capa (311 capas en INT4 y 232 en FP16, con 310 capas descartadas o "filtradas por Optimus" segun la model card) y empaqueta el resultado en safetensors y en un bundle `.vcore`. El autor reporta una compresion de 2,19x en tamano (de 1.153,2 MB a 526,2 MB) y una reduccion del pico de RAM en CPU de aproximadamente 4,20 GB a 2,76 GB.

La model card menciona una "certificacion L1" mediante pruebas formales en Lean 4 sobre 27 modulos, con cero `sorry`, y un DOI de Zenodo. Esta verificacion, en el mejor de los casos, cubriria propiedades del codigo de inferencia o del empaquetado, no la correccion semantica del modelo. No se aportan detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO; toda esa informacion corresponde al modelo base de IBM y no se reproduce aqui. La carga del modelo requiere `trust_remote_code=True` y el paquete `vcore_l1` del repositorio del autor.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (image-text-to-text).
- OCR y conversion de documentos a DocTags estructurados mediante el token especial `<doclang>`.
- Comprension de layout de pagina: tablas, parrafos, listas y bloques estructurales, heredada del modelo base.
- Conversacion multimodal de un solo turno orientada a extraccion (pipeline `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: empaquetado `.vcore` con visor web interactivo (`vcore-web`, `vcore-ui`, `vcore-serve`).

## Casos de uso

- Digitalizacion de facturas y albaranes en ingles: el modelo recibe la imagen de la pagina y devuelve DocTags que se pueden parsear a JSON o Markdown, adecuado para pipelines de contabilidad con documentos escaneados.
- Extraccion de tablas de informes tecnicos: gracias a su entrenamiento especifico en layout, puede identificar filas y columnas y emitir estructuras tabulares en DocTags para su carga en bases de datos.
- OCR en dispositivos edge: con un pico de RAM inferior a 3 GB, se puede ejecutar en mini-PC, Raspberry Pi de gama alta o portatiles sin GPU dedicada para digitalizar documentos localmente sin enviar datos a la nube.
- Preprocesado para RAG documental: convertir PDFs escaneados a texto estructurado antes de chunking e indexacion en un vector store, usando el modelo como etapa de parsing.
- Archivado y busqueda en repositorios historicos: procesar lotes de documentos en ingles para generar representaciones DocTags indexables y habilitar busqueda por contenido.
- Prototipado rapido con visor web: usar `vcore-web` para validar la calidad de extraccion sobre un conjunto de documentos antes de integrar el modelo en un pipeline de produccion.
- Automatizacion de back-office en entornos con requisitos de residencia de datos: al ser Apache 2.0 y ejecutable en local, permite desplegar OCR sin dependencia de APIs externas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los autoinformados por el autor en la model card. No hay evaluacion independiente.

| Metrica | IBM oficial (BF16) | V-CORE Optimus v6 | Comentario |
|---|---|---|---|
| Tamano del modelo | 1.153,2 MB | 526,2 MB | 2,19x de compresion (-54,4%) |
| Similitud coseno de logits | 1,00000 | 0,99503 | 99,50% de alineamiento vs FP32 |
| Pico de RAM en CPU | ~4,20 GB | 2,76 GB | Cabe en dispositivos < 3 GB |
| OCR de vision (`<doclang>`) | DocTags validos | 100% DocTags validos | Sin degradacion declarada |
| Asignacion de capas | 543 capas FP16 | 311 INT4 + 232 FP16 | 310 capas filtradas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (371 M de parametros en INT4/FP16 mixto) cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM; tambien en CPU con ~2,76 GB de pico de RAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el paquete `vcore_l1`; `vcore-serve` para API; `vcore-web` y `vcore-ui` para interfaz. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-500m-V-CORE-L1 | 371 M | no disponible | Apache 2.0 | Hugging Face + GitHub del autor | Cuantizado INT4/FP16, bundle `.vcore` |
| ibm-granite/granite-docling-v2-500m | ~500 M (nominal) | no disponible | Apache 2.0 | Hugging Face (IBM) | Modelo base oficial en BF16 |
| Docling (pipeline completo) | N/A (herramienta) | N/A | MIT | GitHub / PyPI | Pipeline de conversion que integra modelos de layout y OCR |
| Donut (variantes OCR) | ~200 M | no disponible | MIT | Hugging Face | Alternativa OCR end-to-end en ingles |

La comparativa se limita a la informacion disponible; no se dispone de datos de rendimiento cruzado entre estos modelos.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en la generacion de DocTags: el autor afirma 100% de validez estructural, pero no hay validacion independiente de fidelidad semantica.
- Las afirmaciones de "verificacion formal en Lean 4" y "certificacion L1" no cuentan con respaldo de IBM ni de la comunidad Docling; deben tratarse como marketing del autor hasta que se verifiquen.
- El repositorio de GitHub referenciado (`fomamarkov-creator/vcore-l1-certified`) y el DOI de Zenodo no estan avalados por la organizacion IBM; auditar el codigo antes de usarlo en produccion.
- La carga requiere `trust_remote_code=True` y un paquete de Python externo (`vcore_l1`), lo que introduce superficie de ataque y dependencia de mantenimiento.
- El bundle `.vcore` es un formato propietario sin especificacion publica; no hay garantia de interoperabilidad futura.
- La cuantizacion mixta INT4/FP16 puede degradar casos limite no cubiertos por la similitud de logits global.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de IBM puede tener terminos adicionales que conviene revisar.
- El modelo esta pensado para extraccion de documentos, no para conversacion general ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/granite-docling-v2-500m-V-CORE-L1
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Repositorio V-CORE L1: https://github.com/fomamarkov-creator/vcore-l1-certified
- DOI Zenodo: 10.5281/zenodo.24527692
- Docling (proyecto IBM): https://github.com/docling-project/docling

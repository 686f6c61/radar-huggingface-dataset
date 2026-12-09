# webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-2-8B-A1.3B es un modelo multimodal de tipo image-text-to-text desarrollado por webbrain-one, presentado como un "decision-model" orientado a tareas de decision y extraccion de informacion. Esta distribucion concreta es la version cuantizada en GGUF del modelo base, pensada para su ejecucion con llama.cpp y compatible con endpoints de inferencia estandar. El modelo emplea la arquitectura bailing_moe_v3, un esquema de mezcla de expertos (MoE) con 7.906.811.808 parametros totales y aproximadamente 1.300 millones de parametros activos por token, segun indica el sufijo A1.3B del nombre.

La relevancia de esta publicacion radica en su enfoque dual: por un lado ofrece cuantizaciones listas para produccion (Q4_K_M y Q6_K) junto con el proyector multimodal mmproj en BF16 y F16, y por otro incluye cabezas auxiliares calibradas (decision_head y span_head) que permiten separar la tarea de decision/extraccion de la generacion de texto libre. Esta combinacion lo hace adecuado para pipelines donde se necesita clasificar, decidir o extraer fragmentos estructurados a partir de entradas multimodales.

El repositorio ocupa 21,6 GB e incluye tanto los pesos cuantizados como los ficheros de contrato de codificacion (encoding_contract.json) y el codigo de la cabeza de decision (hf_decision_head.py). La licencia es "other", lo que obliga a revisar los terminos especificos del autor antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (mezcla de expertos, multimodal image-text-to-text) |
| Parametros totales | 7.906.811.808 (aproximadamente 7,9 mil millones) |
| Parametros activos | aproximadamente 1,3 mil millones (segun sufijo A1.3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (modelo); BF16 y F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos especificos del autor) |
| Formato de pesos | GGUF (modelo y mmproj), safetensors (cabezas decision_head y span_head) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura bailing_moe_v3, una variante de mezcla de expertos con aproximadamente 7,9 mil millones de parametros totales pero solo unos 1,3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incorpora un proyector multimodal (mmproj) que permite procesar entradas de imagen junto con texto, y se distribuye como modelo image-text-to-text.

La publicacion incluye ademas dos cabezas auxiliares calibradas: decision_head (cabeza de decision) y span_head (cabeza de extraccion de fragmentos), ambas en formato safetensors, junto con un fichero de contrato de codificacion (encoding_contract.json) y el codigo de implementacion (hf_decision_head.py). Esto sugiere un entrenamiento orientado no solo a la generacion de texto, sino tambien a tareas discriminativas de decision y extraccion estructurada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en el repositorio).
- Procesamiento multimodal image-text-to-text mediante el proyector mmproj.
- Tareas de decision y clasificacion a traves de la cabeza decision_head.
- Extraccion de fragmentos o spans estructurados mediante span_head.
- Integracion con llama.cpp y endpoints compatibles.
- Soporte de cuantizaciones Q4_K_M y Q6_K para distintos niveles de precision y memoria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion y decision automatizada de documentos: usando decision_head, el modelo puede evaluar entradas de texto o imagen y emitir una decision categorica, util en triaje de tickets, moderacion o enrutamiento de solicitudes.
- Extraccion de campos estructurados: span_head permite localizar y extraer fragmentos relevantes (por ejemplo, datos de facturas o formularios escaneados) combinando la entrada de imagen con el texto.
- Procesamiento de documentos escaneados: al ser image-text-to-text, puede recibir imagenes de documentos y generar descripciones o extraer contenido, adecuado para digitalizacion de archivos.
- Asistentes conversacionales multimodales: la etiqueta conversational y el soporte de imagen permiten construir chatbots que responden a consultas con capturas o fotografias.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (4,85 GB) y el esquema MoE con 1,3 mil millones de parametros activos permiten ejecucion en hardware de consumo mediante llama.cpp.
- Pipelines de decision en produccion: la separacion entre cabeza de decision y generacion de texto facilita integrar el modelo en sistemas que requieren salidas deterministas y auditables, con el contrato de codificacion como referencia.
- Prototipado rapido con Ollama o llama.cpp: al estar en GGUF y ser compatible con endpoints, puede probarse localmente antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 4,85 GB para los pesos del modelo, mas 0,88 GB del mmproj, mas overhead de contexto; en torno a 6-8 GB en total segun ventana de contexto.
- VRAM estimada para Q6_K: aproximadamente 6,55 GB para los pesos, mas 0,88 GB del mmproj; en torno a 8-10 GB en total.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070) para Q4_K_M.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas para Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), endpoints compatibles; Ollama y vLLM no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos concretos del autor antes de cualquier uso comercial o redistribucion.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas de entrenamiento.
- Longitud de contexto no disponible: limita la planificacion de casos con entradas largas.
- Riesgo de alucinacion inherente a los modelos generativos; las cabezas de decision y extraccion deben validarse con datos propios.
- Modelo con pocas descargas y un unico "like": madurez y soporte comunitario limitados.
- Las cabezas auxiliares (decision_head, span_head) requieren el codigo hf_decision_head.py y el contrato de codificacion para un uso correcto; un uso incorrecto puede producir salidas invalidas.
- No se han publicado benchmarks: el rendimiento real debe evaluarse empiricamente antes de produccion.
- Fecha de creacion futura (2026-12-08) en los metadatos: conviene verificar la procedencia y estabilidad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF
- Modelo base: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B

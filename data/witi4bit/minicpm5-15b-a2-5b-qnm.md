# WiTi4Bit/MiniCPM5-15B-A2.5B-qnm

## Resumen

MiniCPM5-15B-A2.5B-QNM es una derivada cuantizada del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario WiTi4Bit. El modelo original es un transformer disperso (MoE) de 15.000 millones de parametros totales con 2.500 millones activos por token, desarrollado por OpenBMB y ModelBest, con una ventana de contexto maxima de 524.288 tokens. Esta version cuantizada convierte los pesos a un formato propio denominado QNM1 v3 (un unico archivo `model.qnm` de aproximadamente 8,45 GB) pensado para inferencia local en CPU mediante el runtime `qnm_chat`.

La relevancia de esta publicacion radica en que demuestra un flujo de despliegue autocontenido para modelos MoE de gran contexto en hardware sin GPU: el archivo incluye configuracion de texto, tokenizador y pesos cuantizados, y el runtime expone una API compatible con OpenAI. La cuantizacion es por bloques con busqueda de escala por error cuadratico medio (MSE) tras descomprimir: pesos INT4 Q4_0 (bloque 32, escala float16 y nibbles empaquetados) y pesos de normalizacion INT8 Q8_0. La arquitectura, el enrutado MoE (top-16 de 160 expertos mas un experto compartido) y el resto de detalles se mantienen identicos al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (disperso, gated attention) |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | INT4 Q4_0 (bloque 32, escala f16) para pesos; INT8 Q8_0 (bloque 32) para normalizacion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QNM1 v3 (`model.qnm`, ~8,45 GB); no compatible con safetensors ni con `transformers` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts con 160 expertos enrutados (top-16 activos por token) mas un experto compartido, lo que da 15B parametros totales y 2,5B activos. Incluye gated attention y una ventana de contexto de 524.288 tokens. La version QNM conserva integramente la arquitectura y el enrutado; la unica modificacion es la cuantizacion por bloques con perdida, aplicada con el conversor `qnm_quant` (busqueda de escala por bloque minimizando el MSE de descomprimir, escala almacenada en float16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esos datos corresponden al modelo base y no aparecen en la informacion proporcionada. La innovacion tecnica destacable de esta derivada es el formato QNM1 v3, un contenedor unico autocontenido (config, tokenizador KV QNM y payload de tensores cuantizados) disenado para despliegue en edge sin dependencias de Python, segun la publicacion de Zenodo referenciada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conocimiento general heredados del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Enrutado MoE con 160 expertos y experto compartido, que reduce los parametros activos a 2,5B por token.
- Contexto largo de hasta 524.288 tokens.
- Servidor local con API compatible con OpenAI (`--serve 8080`, endpoint `/v1`), utilizable desde clientes como OpenCode.
- Modo chat interactivo y modo one-shot mediante CLI (`qnm_chat`).
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo cabe en un unico archivo de 8,45 GB y se ejecuta con el runtime C `qnm_chat`, lo que permite desplegar un MoE de 15B en portatiles o servidores sin acelerador grafico.
- Procesamiento de documentos largos: con 524.288 tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre libros, expedientes o bases de codigo extensas en una sola pasada.
- Asistente de chat bilingue ingles-chino: el modelo soporta ambos idiomas y puede integrarse como backend de chat mediante el servidor compatible con OpenAI.
- Integracion en herramientas de desarrollo: el endpoint `/v1` compatible con OpenAI permite conectar el modelo a clientes de edicion asistida como OpenCode sin adaptar el codigo del cliente.
- Prototipado de aplicaciones de IA en entornos air-gapped: al ser un contenedor autocontenido sin dependencias de Python ni descargas adicionales, es adecuado para entornos con conectividad restringida.
- Evaluacion comparativa de cuantizacion: investigadores pueden medir la perdida de calidad de Q4_0/Q8_0 frente al modelo base en tareas de generacion y razonamiento.
- Despliegue en edge con presupuesto de memoria limitado: el enrutado MoE activa solo 2,5B parametros por token, lo que reduce el coste computacional por token frente a un modelo denso de 15B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para GPU; el runtime `qnm_chat` es CPU-only y puro C.
- Memoria RAM: el archivo de pesos ocupa aproximadamente 8,45 GB, por lo que se recomienda un minimo de 10-12 GB de RAM para cargar el modelo y mantener el contexto; la memoria adicional depende de la longitud de contexto utilizada (no se proporcionan cifras exactas).
- GPU: no requerida; el diseno es para inferencia en CPU. No se especifican GPU recomendadas.
- Cabe en hardware consumer: si, en cualquier equipo con suficiente RAM (ordenador de sobremesa o portatil con 16 GB o mas).
- Opciones de despliegue: runtime `qnm_chat` (C, CPU-only) con compilacion para Linux y Windows; servidor local compatible con OpenAI en el puerto 8080. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato QNM1 no es safetensors ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-QNM (este) | 15B totales, 2,5B activos | 524.288 | Apache 2.0 | QNM1 v3, runtime C CPU-only |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales, 2,5B activos | 524.288 | Apache 2.0 | Safetensors, `transformers` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base: misma arquitectura, mismos parametros y mismo contexto, con la diferencia de la cuantizacion Q4_0/Q8_0 y el formato de despliegue. No se dispone de datos de rendimiento para comparar con otros modelos MoE o cuantizados.

## Limitaciones y advertencias

- La cuantizacion es con perdida (per-block quantization); puede degradar la calidad respecto al modelo base, aunque no se cuantifica el impacto en la informacion disponible.
- El archivo `model.qnm` no es cargable con `transformers` ni con safetensors; requiere exclusivamente el runtime `qnm_chat`.
- El runtime `qnm_chat` se distribuye bajo licencia CC BY-NC 4.0 (no comercial), separada de la licencia Apache 2.0 del modelo; el uso comercial del runtime queda restringido por esa licencia.
- El modelo solo soporta ingles y chino; no hay soporte declarado de otros idiomas, incluido el castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se proporcionan datos especificos de evaluacion.
- Esta derivada no esta respaldada por OpenBMB ni por ModelBest, segun la propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- La fecha de creacion del repositorio (2026-12-14) y la publicacion de Zenodo asociada (2026) indican que se trata de una publicacion muy reciente; no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/WiTi4Bit/MiniCPM5-15B-A2.5B-qnm
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime `qnm_chat`: https://github.com/WiTi4Bit/runtime-openbmb-MiniCPM5-15B-A2.5B
- Publicacion de Zenodo (QNM): https://doi.org/10.5281/zenodo.25215806

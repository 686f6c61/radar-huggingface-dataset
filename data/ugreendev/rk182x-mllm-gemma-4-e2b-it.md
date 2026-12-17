# UGREENDEV/RK182X-MLLM-Gemma-4-E2B-it

## Resumen

RK182X-MLLM-Gemma-4-E2B-it es una conversion a formato RKNN del modelo multimodal google/gemma-4-E2B-it, publicada por UGREENDEV para ejecutarse en el acelerador NPU Rockchip RK1828 (familia RK182X). El repositorio no contiene pesos en safetensors ni GGUF para GPU convencional, sino artefactos compilados para el runtime RKNN v1.1.0, con cuantizacion w4a16 en vision, audio y LLM, y dos configuraciones diferenciadas por el tipo de KVCache (int4 o fp16) y la longitud de contexto resultante (102912 y 45568 tokens respectivamente).

El modelo es de tipo any-to-any: procesa imagen (384x384), audio (hasta 756 mel_frames) y texto, y genera texto. Su interes radica en que permite desplegar un MLLM de la familia Gemma 4 en hardware embebido Rockchip con 8 nucleos NPU dedicados a cada modalidad, algo poco habitual en el ecosistema open source, donde las conversiones suelen limitarse a LLM de texto. El repo ocupa 8.2 GB e incluye checksums SHA-256 y documentacion de configuracion.

La licencia declarada en Hugging Face es Apache 2.0, heredada del modelo base, aunque el uso queda sujeto tambien a los terminos del RKNN Toolkit y del RKNN Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; conversion RKNN para NPU) |
| Parametros totales | no disponible (la nomenclatura E2B del base sugiere ~2B efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 102912 tokens (config KVCache int4) / 45568 tokens (config KVCache fp16) |
| Tipos de cuantizacion | w4a16 en vision, audio y LLM; KVCache int4 o fp16 segun configuracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (mas terminos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card solo indica que se trata de una conversion del modelo google/gemma-4-E2B-it a RKNN, con pipeline any-to-any y relacion "quantized" respecto al base. La conversion separa el modelo en tres componentes ejecutables: vision (entrada 384x384, 8 nucleos NPU), audio (756 mel_frames, 8 nucleos NPU) y LLM (8 nucleos NPU), todos cuantizados a w4a16.

Tampoco hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo original. La unica innovacion tecnica documentada es la propia conversion: dos variantes de KVCache que intercambian memoria por contexto (int4 permite 102912 tokens; fp16 reduce a 45568).

## Capacidades

- Generacion de texto conversacional (pipeline conversational, endpoints_compatible).
- Procesamiento multimodal any-to-any: entrada de imagen a 384x384, audio en chunks de 756 mel_frames y texto.
- Razonamiento y comprension visual y auditiva heredados del modelo base Gemma 4 E2B it (no detallados en la informacion).
- Ejecucion en NPU Rockchip RK1828 con 8 nucleos por modalidad.
- Contexto largo de hasta 102912 tokens en la configuracion con KVCache int4.
- Soporte de tool calling, agentes o thinking mode: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo acepta audio en chunks de 756 mel_frames y texto, por lo que puede integrarse en altavoces inteligentes o terminales con RK1828 para transcripcion y respuesta conversacional local sin nube.
- Analisis de imagen en camaras o equipos de inspeccion: con entrada de vision a 384x384 y 8 nucleos NPU, es adecuado para clasificacion, descripcion o QA visual en el borde.
- Documentos escaneados con contexto largo: la configuracion con KVCache int4 y 102912 tokens permite procesar lotes extensos de texto o transcripciones en una sola pasada.
- Automatizacion industrial con entrada combinada de imagen y audio: por ejemplo, diagnostico de maquinaria a partir de fotogramas y sonido ambiente, ejecutado localmente.
- Terminales de atencion al cliente con privacidad: al ejecutarse en NPU local, los datos de imagen, voz y texto no salen del dispositivo, util en entornos regulados.
- Prototipado de pipelines any-to-any en Rockchip: sirve como referencia para validar el runtime RKNN v1.1.0 y las cuantizaciones w4a16 antes de llevar un modelo propio a produccion.
- Integracion en aplicaciones compatibles con endpoints: la etiqueta endpoints_compatible facilita exponer el modelo mediante una API compatible con el formato de endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1828 (familia RK182X). No es un modelo para GPU convencional: los pesos estan en formato RKNN, no en safetensors ni GGUF.
- VRAM estimada: no aplica; el modelo se ejecuta en memoria del NPU/sistema del SoC. El repo completo ocupa 8.2 GB, pero cada configuracion se descarga por separado.
- GPU recomendadas: no disponibles; el modelo no esta pensado para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no, al no existir pesos en formatos estandar para GPU.
- Despliegue: RKNN Runtime v1.1.0 con driver compatible; verificar version en el dispositivo con `rknn-smi -v`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion.
- Nota de memoria: la configuracion con KVCache int4 permite 102912 tokens de contexto; la fp16 se limita a 45568.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-MLLM-Gemma-4-E2B-it (este) | no disponible (base E2B) | 102912 / 45568 | RKNN | Apache 2.0 + terminos RKNN | Hugging Face, solo RK1828 |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | safetensors (presumible) | Apache 2.0 segun este repo | Hugging Face |
| Otros MLLM convertidos a RKNN | no disponible | no disponible | RKNN | variable | no disponible en la informacion |

La comparativa con alternativas concretas de la misma categoria (MLLM en NPU Rockchip o MLLM de ~2B) no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base google/gemma-4-E2B-it, del que esta ficha solo conoce lo declarado en el repo.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU ni CPU sin reconversion.
- Los archivos de una configuracion deben usarse conjuntamente; mezclar directorios de configuracion puede producir fallos.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes del despliegue.
- La licencia Apache 2.0 del modelo base se complementa con los terminos del RKNN Toolkit y del RKNN Runtime, que pueden imponer restricciones adicionales para uso comercial.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin validacion.
- Al ser una cuantizacion w4a16, es esperable cierta perdida de calidad frente al modelo base, aunque no se documenta su magnitud.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion.
- El repo tiene 0 likes y 625 descargas en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-MLLM-Gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Descarga por revision: `hf download UGREENDEV/MLLM-Gemma-4-E2B-it-T20 --revision v1.1.0 --local-dir ./MLLM-Gemma-4-E2B-it-T20`
- Documentacion de configuracion: subdirectorios `Gemma-4-E2B-it-384x384-756frames-w4a16-8-102912-kv-int4/README.md` y `Gemma-4-E2B-it-384x384-756frames-w4a16-8-45568/README.md` dentro del repositorio.

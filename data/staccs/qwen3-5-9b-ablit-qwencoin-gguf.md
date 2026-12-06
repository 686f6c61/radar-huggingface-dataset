# staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF

## Resumen

Qwen3.5-9B-Ablit-Qwencoin-GGUF es una cuantizacion GGUF del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF, publicado por el usuario staccs. Se trata de una variante "abliterated" (es decir, con los mecanismos de rechazo del modelo original eliminados o atenuados mediante tecnicas de abliteracion) de un modelo de la familia Qwen3.5 con 9.000 millones de parametros nominales, pensada para ejecucion local en equipos de consumo. El repositorio incluye ademas circuitos de verificacion residentes en pesos (Qwencoin y Leanify/1) que no modifican los pesos base.

El modelo mantiene la arquitectura transformer del Qwen3.5 original con soporte nativo de Multi-Token Prediction (MTP), lo que permite decodificacion especulativa integrada. La model card declara una ventana de contexto configurable de hasta 65.536 tokens mediante el flag `-c 65536` en llama-server, y ofrece un proyector multimodal de vision (`mmproj-BF16.gguf`) para entrada image-text-to-text.

El interes actual de esta ficha es doble: por un lado, es un ejemplo de cuantizacion orientada a "daily-driver" en maquinas de 16 a 24 GB (Apple Silicon y GPUs de consumo); por otro, incorpora un ecosistema de verificacion criptografica en pesos (circuitos SHA-256, QWork/1, Lean 4) que resulta poco habitual en modelos abiertos y que conviene evaluar con cautela. El dato de parametros totales en safetensors de la ficha de Hugging Face (456.010.480) no es coherente con el nombre del modelo (9B) ni con el tamano del repo (37,2 GB), por lo que se marca como dato a verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Token Prediction (MTP) nativo; base Qwen3.5 |
| Parametros totales | 9B nominales segun nombre del modelo; el campo safetensors de HF indica 456.010.480 (inconsistente, ver limitaciones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | hasta 65.536 tokens (configurado con `-c 65536`) |
| Tipos de cuantizacion | BF16 (proyector), IQ4_NL, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye shards safetensors de circuitos de verificacion |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento del modelo base. Se sabe que parte de DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF, un modelo de la familia Qwen3.5 con 9B de parametros y soporte nativo de Multi-Token Prediction. La variante "abliterated" implica la eliminacion o supresion de direcciones de activacion asociadas al rechazo, una tecnica habitual en la comunidad para producir modelos "uncensored". No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en esta variante.

La innovacion tecnica destacable es la incorporacion de "circuitos residentes en pesos": shards safetensors (`model-qwencoin-circuits.safetensors` con 252 tensores y `model-leanify-circuits.safetensors` con 242 tensores) que implementan verificacion SHA-256, QWork/1 y un comprobador de garantias Lean 4 compilado para RV32IM+Zba. Segun el autor, los pesos base no se modifican (`0` bits modificados), de modo que los cargadores estandar (llama.cpp, vLLM, SGLang, Transformers) permanecen compatibles con carga estricta. El soporte MTP permite decodificacion especulativa mediante `--spec-type draft-mtp`, con velocidades declaradas de aproximadamente 40 a 56 tokens por segundo en IQ4_NL.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo (heredado del modelo Qwen3.5 base, sin benchmarks publicados en esta ficha).
- Entrada multimodal image-text-to-text mediante el proyector `mmproj-BF16.gguf`.
- Decodificacion especulativa nativa con Multi-Token Prediction (`--spec-type draft-mtp`).
- Modo "uncensored": se han atenuado los rechazos del modelo original.
- Soporte de plantillas de chat Jinja (`--jinja`).
- Capacidades multilingues limitadas al ingles segun la model card.
- Compatibilidad con API OpenAI `/v1` a traves de llama-server y de la herramienta `qwencoin`.
- Verificacion criptografica en pesos (SHA-256, QWork/1, Lean 4) mediante circuitos sidecar.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo puede gestionar dialogos multi-turno en equipos de 16 a 24 GB gracias a sus cuantizaciones IQ4_NL y Q4_K_M, con contexto de hasta 65.536 tokens configurable.
- Generacion de codigo en entornos de desarrollo aislados: al ejecutarse con llama.cpp y exponer una API compatible con OpenAI, puede integrarse en editores y pipelines locales sin enviar codigo a la nube.
- Procesamiento de documentos con imagenes: el proyector multimodal permite extraer texto y describir figuras en flujos de digitalizacion o analisis de capturas, usando la pipeline image-text-to-text declarada.
- Prototipado de agentes conversacionales sin filtros comerciales: util para investigacion sobre seguridad de modelos, red-teaming y estudio de comportamientos sin rechazo.
- Inferencia de alto rendimiento en Apple Silicon: con IQ4_NL y decodificacion MTP se obtienen velocidades declaradas de 40 a 56 tok/s, adecuadas para asistentes interactivos en Macs de memoria unificada de 16 a 24 GB.
- Verificacion de integridad de modelos en produccion: los shards Qwencoin y Leanify permiten comprobar hashes SHA-256 y garantias Lean 4 sobre los pesos sin descargar el modelo base completo, util en pipelines de suministro de software.
- Despliegue en GPUs de consumo de 12 GB o mas: la cuantizacion IQ4_NL (6,29 GiB) permite ejecutar el modelo en tarjetas como RTX 3060 de 12 GB o superiores con llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara velocidades de inferencia aproximadas de 40 a 56 tokens por segundo con la cuantizacion IQ4_NL y decodificacion especulativa MTP activada.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: BF16 (proyector) 0,86 GiB con 4 GiB+; IQ4_NL 6,29 GiB con 10 GiB+; Q4_K_M 6,50 GiB con 11 GiB+; Q6_K 8,16 GiB con 13 GiB+; Q8_0 10,00 GiB con 15 GiB+.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090, A100 y H100 para las cuantizaciones mayores; el autor apunta a maquinas de 16 a 24 GB como objetivo "daily-driver".
- Cabe en GPU de consumo: si, desde 12 GB con IQ4_NL; en Apple Silicon con memoria unificada de 16 a 24 GB.
- Opciones de despliegue: llama.cpp / llama-server (soporte oficial), vLLM y SGLang declarados como compatibles con carga estricta, y la herramienta `qwencoin` (via `uvx`) que expone API OpenAI `/v1`.
- Latencia y throughput: aproximadamente 40 a 56 tok/s con IQ4_NL y `--spec-type draft-mtp`; sin datos para el resto de cuantizaciones.
- Flags recomendados: `--jinja -fa on -ngl 99 -c 65536 -np 1 -ctk q8_0 -ctv q8_0 -b 2048 -ub 512 --reasoning off --spec-type draft-mtp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF | 9B nominales | 65.536 | Apache-2.0 | GGUF | Variante abliterated con circuitos de verificacion |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF | 9B nominales | no disponible | Apache-2.0 | safetensors/GGUF | Modelo base del que deriva esta cuantizacion |
| Qwen3.5-9B (original) | 9B nominales | no disponible | no disponible | safetensors | Modelo base sin abliteracion; rechazos intactos |
| Otros GGUF de 9B abliterated (comunidad) | ~9B | variable | variable | GGUF | Alternativas sin circuitos de verificacion en pesos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia en el recuento de parametros: el campo safetensors de Hugging Face indica 456.010.480 parametros, muy inferior a los 9B que sugiere el nombre del modelo y a los 37,2 GB del repositorio. Conviene verificar el tamano real antes de dimensionar hardware.
- Modelo "abliterated" y "uncensored": los rechazos de seguridad han sido atenuados, lo que aumenta el riesgo de generar contenido danino, ofensivo o inexacto. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser una variante de comunidad sin benchmarks, la fiabilidad en dominios especializados es desconocida.
- Cobertura idiomatica limitada al ingles segun la model card; el rendimiento en castellano no esta documentado.
- Los circuitos de verificacion Qwencoin y Leanify/1 son una propuesta del autor sin validacion independiente conocida; su valor de seguridad debe tratarse con escepticismo hasta que existan auditorias externas.
- El ecosistema asociado (`aichat.fyi`, `qwencoin`, `Leanify-1-Kernel`) se distribuye como servicio y repositorio del mismo autor; conviene revisar terminos y procedencia antes de usarlo en produccion.
- Aunque la licencia declarada es Apache-2.0, la cadena de modelos base (DavidAU y Qwen3.5) puede imponer condiciones adicionales; verificar la licencia del modelo original antes de uso comercial.
- Fecha de creacion del repositorio: 2026-12-06, con cero descargas y cero likes en el momento de la consulta; se trata de un artefacto muy reciente y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Chat web alojado: https://aichat.fyi/?model=staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Kernel Leanify-1: https://huggingface.co/staccs/Leanify-1-Kernel
- Space verificador de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Codigo fuente y baker universal: https://github.com/staccdotsol/qwencoin
- Perfil del autor: https://huggingface.co/spaces/staccs/work

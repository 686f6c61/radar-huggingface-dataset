# parser-tech/UltraQwen-35B-A3B-JA

## Resumen

UltraQwen-35B-A3B-JA es una cuantizacion en precision mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) afinado para japones por SkillBridge (satost112) y empaquetado por parser-tech. El objetivo declarado es ejecutar chat en japones en una GPU de consumo RTX 3060 de 12 GB combinada con 64 GB de RAM de sistema, manteniendo los 256 expertos enrutables y el experto compartido en las 40 capas, ademas de la tabla n-gram (PLE) y la cabeza MTP del modelo original. El resultado es un unico archivo GGUF de unos 34,6 GB listo para llama.cpp, sin necesidad de conversion.

El modelo no anade entrenamiento propio: toma los pesos del ajuste japones `satost112/Qwen4-35B-A3B-ja-clean` (que a su vez incorpora las proyecciones de atencion y la cabeza de salida de las seis ultimas capas desde el Qwen4 base) y aplica una mezcla de cuantizaciones K-quant y Q8_0 sobre las distintas familias de tensores. La relevancia practica esta en que permite servir un modelo MoE de gran tamano en hardware modesto mediante offload selectivo de expertos a RAM y cache parcial en GPU, un patron de despliegue cada vez mas habitual en llama.cpp.

El repositorio tiene cero descargas y cero likes en el momento de la consulta, y su `safetensors` no es compatible con `AutoModel.from_pretrained` de Transformers: requiere un cargador personalizado o la conversion incluida a GGUF. Se trata, por tanto, de un artefacto de despliegue orientado a llama.cpp, no de un checkpoint para fine-tuning directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 40 capas, 256 expertos enrutables por capa mas experto compartido, tabla n-gram (PLE) y cabeza MTP |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 16.384 tokens en el ejemplo de despliegue (`-c 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: Q4_K (gate/up de expertos), Q5_K (down de expertos), Q4_0 (tabla n-gram), Q8_0 (matrices densas, embeddings, cabeza de salida), F32 (router, normalizaciones, matrices pequenas) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (34.618.053.088 bytes) y safetensors en layout propietario (34.618.121.216 bytes); 912 tensores en ambos |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 40 capas con 256 expertos enrutables y un experto compartido por capa, acompanado de una tabla n-gram de embedding por capa (PLE) que se consulta de forma perezosa desde disco, y una cabeza MTP (multi-token prediction). El modelo base es Qwen4-35B-A3B; el ajuste japones `ja-clean` de SkillBridge modifica las proyecciones de atencion y la cabeza de salida de las seis ultimas capas. UltraQwen no realiza entrenamiento adicional: es exclusivamente una receta de cuantizacion y empaquetado.

La innovacion tecnica del artefacto no esta en el entrenamiento sino en el esquema de cuantizacion por familia de tensores y en el soporte de despliegue: los expertos pueden residir en RAM del host (`--cpu-moe`) con una cache en VRAM configurable (`--moe-cache-mib`), la tabla PLE se lee desde SSD solo las filas necesarias (`-ot per_layer_token_embd=CPU`) y el resto de matrices densas se mantiene en GPU. Los dos formatos contienen exactamente los mismos pesos en precision mixta, sin recuantizacion; el script `to_gguf.py` convierte el safetensors a GGUF verificando el SHA-256 de entrada y sin sobrescribir salidas existentes. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con modo razonamiento desactivable (`--reasoning off`, `--reasoning-effort off`).
- Razonamiento multi-paso y generacion de codigo heredados del modelo base Qwen4 (no verificados con benchmarks en la informacion disponible).
- Soporte de API compatible con el endpoint `/v1/chat/completions` de llama.cpp (`endpoints_compatible` en los tags).
- Inferencia con cabeza MTP incluida, lo que habilita decodificacion especulativa en implementaciones compatibles.
- Capacidades multilingues limitadas a japones e ingles; el autor advierte de mezcla ocasional de caracteres de otros idiomas en respuestas en japones.
- Sin soporte de vision ni de entrada de imagenes.
- Sin tool calling ni function calling documentado en la model card.

## Casos de uso

- Chat en japones en estaciones de trabajo con GPU de 12 GB: el esquema `--cpu-moe` con cache de 2.048 o 4.608 MiB permite servir el modelo en una RTX 3060 manteniendo VRAM pico entre 7,0 y 9,6 GB, segun las mediciones del autor.
- Asistente local de atencion al cliente en japones: con contexto de 16.384 tokens y una unica ranura (`-np 1`) se pueden gestionar conversaciones multi-turno con historial extenso sin salir del equipo.
- Generacion de documentacion tecnica bilingue ja/en: el modelo produce texto en ambos idiomas y puede alternarse segun la peticion, util para equipos con documentacion duplicada.
- Prototipado de pipelines RAG en japones: el endpoint compatible con OpenAI permite conectar el servidor llama.cpp a frameworks de orquestacion existentes sin adaptadores adicionales.
- Evaluacion de modelos MoE en hardware de consumo: sirve como banco de pruebas para medir el impacto de la cache de expertos (`--moe-cache-mib`) en throughput y VRAM antes de escalar a GPUs mayores.
- Despliegue offline en entornos sin conectividad: el flag `--offline` y el empaquetado en un unico archivo con tokenizer y PLE incluidos facilitan la distribucion en maquinas aisladas.
- Sustitucion de APIs en la nube por motivos de privacidad: al ejecutarse en local, los datos de conversacion no salen del equipo, relevante para textos en japones con informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta mediciones de velocidad de generacion en su hardware de referencia:

| Entorno | Cache de expertos en GPU | Velocidad de generacion (1.ª / 2.ª pasada) | VRAM pico del sistema |
|---|---|---:|---:|
| Windows, RTX 3060 12 GB, Ryzen 9 5900X, 64 GB RAM | 4.608 MiB | 29,94 / 39,69 tok/s | 9.557 MiB |
| Windows, RTX 3060 12 GB, Ryzen 9 5900X, 64 GB RAM | 2.048 MiB | 25,74 / 28,90 tok/s | 6.999 MiB |

Las mediciones corresponden al cargador dedicado sobre el safetensors, con temperatura 0, entrada en japones de 63 tokens y generacion de 160 tokens por pasada, excluyendo el procesamiento de entrada. El autor advierte que son mediciones cortas y que no garantizan las mismas cifras en el GGUF convertido ni en otros entornos.

## Requisitos de hardware

- VRAM: aproximadamente 7 GB con cache de expertos de 2.048 MiB y unos 9,6 GB con 4.608 MiB en el sistema medido; el resto de expertos reside en RAM del host.
- RAM de sistema: 64 GB en la configuracion de referencia; no se documenta un minimo, pero el offload de expertos implica que gran parte del modelo de 34,6 GB debe caber en memoria del host o en cache de disco.
- Almacenamiento: unos 35 GB libres para el GGUF o el safetensors, mas espacio adicional si se convierte entre formatos.
- GPU recomendadas: RTX 3060 12 GB validada por el autor; GPUs con mas VRAM permiten aumentar `--moe-cache-mib` y reducir accesos a RAM. No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con offload de expertos a RAM.
- Despliegue: llama.cpp (version b13171 o superior para el GGUF estandar) mediante `llama-server`; el safetensors requiere un cargador dedicado de UltraQwen v1. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 25,7 a 39,7 tok/s de generacion segun cache, en las condiciones medidas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| UltraQwen-35B-A3B-JA | 56,4B totales (MoE, 3B activos segun denominacion) | 16.384 en el ejemplo de despliegue | Apache 2.0 | GGUF y safetensors propietario | Cuantizacion mixta para 12 GB de VRAM; solo ja/en |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible en la informacion proporcionada | safetensors | Modelo original sin ajuste japones ni cuantizacion |
| satost112/Qwen4-35B-A3B-ja-clean | no disponible | no disponible | no disponible en la informacion proporcionada | safetensors | Ajuste japones del que deriva UltraQwen |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- El autor confirma mezcla ocasional de caracteres y palabras de otros idiomas en respuestas en japones, asi como errores en nombres propios y cuestiones geograficas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sin soporte de vision: las entradas de imagen no estan contempladas.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- El safetensors no se carga con `AutoModel.from_pretrained`; requiere el cargador dedicado o la conversion a GGUF. No es adecuado para fine-tuning directo con Transformers.
- El repositorio no incluye aplicacion de escritorio ni binarios de ejecucion, solo pesos y herramientas de conversion.
- Las cifras de rendimiento son mediciones cortas del autor en un unico equipo y no garantizan el mismo comportamiento en produccion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de `LICENSE`, `NOTICE` y `NOTICE.md` del repositorio, incluida la atribucion de los cambios.
- Modelo con cero descargas y sin validacion de la comunidad en el momento de la consulta; conviene verificar el SHA-256 antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA
- Descarga GGUF: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA/resolve/main/UltraQwen-35B-A3B-JA.gguf?download=true
- Descarga safetensors: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA/resolve/main/UltraQwen-35B-A3B.safetensors?download=true
- Lista de sumas SHA-256: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA/blob/main/SHA256SUMS
- Script de conversion a GGUF: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA/blob/main/to_gguf.py
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Ajuste japones de SkillBridge: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean/tree/d5e2377554931fe176acede04299d147dbb3fc18
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171

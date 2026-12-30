# richanderson00/microgpt-c64-v4.5

## Resumen

microGPT C64 V4.5 es un modelo de generacion de texto de codigo abierto publicado por richanderson00 en Hugging Face el 30 de diciembre de 2026. Se trata de un experimento de arquitectura transformer personalizada y muy pequena (40.448 parametros totales) entrenada con MLX por Rio Model Studio sobre el dataset Wrox V2, con semilla 42, 8.400 actualizaciones y tamano de lote 32. Su nombre hace referencia a Commodore 64, y el autor incluye un exportador a C64 junto con un vocabulario BPE original (`bpe.json`) y un checkpoint empaquetado de seis bits (`q6.bin`, formato MGV4).

El modelo resuelve un problema muy acotado: responder preguntas factuales cortas en ingles sobre libros tecnicos del catalogo Wrox, mediante un contrato de prompt estricto (`prepare_question`) que normaliza a mayusculas, colapsa espacios y alinea el ultimo token de la pregunta en la posicion absoluta 72. Su relevancia no es de rendimiento, sino educativa y de investigacion: demuestra un flujo completo de entrenamiento, cuantizacion a seis bits (simulando redondeo tras la actualizacion 6.300) y despliegue offline sin KV cache, con la intencion declarada de portarlo a hardware retro.

El autor advierte explicitamente de que la ejecucion de entrenamiento no implica ninguna puntuacion de benchmark, y la model card no publica resultados de evaluacion. El repositorio ocupa 0,0 GB en el Hub, no registra descargas ni likes, y el codigo requiere `trust_remote_code` al ser una arquitectura custom de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (`microgpt_c64`), atencion causal con pre-norm RMSNorm sin gain aprendido, FFN ReLU pre-norm, conexiones residuales |
| Parametros totales | 40.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | tabla de posiciones finita; el ultimo token de la pregunta se alinea en la posicion absoluta 72 (zero-based) y la generacion termina al agotar la tabla de posiciones o emitir el token 767 |
| Tipos de cuantizacion | FP32 (pesos por defecto) y seis bits (checkpoint `q6.bin`, formato MGV4, cargado con `load_q6`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (pesos FP32 y Q6, tokenizador, configuracion, codigo Python y documentacion); dataset y libros fuente fuera del alcance |
| Formato de pesos | safetensors (FP32) y `q6.bin` empaquetado propietario (MGV4); tokenizador en `bpe.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura propia (`microgpt_c64`) registrada mediante `custom_code`. En cada capa `model.layers.N` hay proyecciones `query`, `key`, `value`, `output`, `expand` y `shrink`, con matrices en orden salida-por-entrada y sin sesgos. La entrada combina filas de `model.embed_tokens` y `model.embed_positions`, seguidas de una normalizacion RMS sin ganancia aprendida. Cada bloque aplica atencion causal con producto escalar escalado en pre-norm y una FFN ReLU en pre-norm, ambos con conexion residual; la salida pasa directamente por `lm_head` sin normalizacion final. La generacion es greedy y recalcula el contexto corto en cada paso sin cache KV.

El entrenamiento se realizo con MLX, semilla 42, 8.400 actualizaciones y lote de 32 sobre el dataset Wrox V2 (contenido derivado de libros tecnicos Wrox; el dataset y los libros fuente no estan cubiertos por la licencia MIT). El plan de referencia simula redondeo a seis bits a partir de la actualizacion 6.300. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO. El contrato de prompt es parte integral del modelo: acepta solo ASCII imprimible y espacios ASCII, pasa a mayusculas, colapsa espacios, elimina interrogantes finales, antepone el token 767 al enunciado codificado, alinea su ultimo token en la posicion absoluta 72 y genera de forma voraz hasta el token 767 (compartido por BOS y EOS) o el final de la tabla de posiciones.

## Capacidades

- Generacion de texto en ingles para preguntas factuales cortas dentro del dominio del dataset Wrox V2.
- Respuesta nativa mediante Q&A con el helper `prepare_question`; las llamadas directas al tokenizador codifican texto crudo sin enmarcado.
- Generacion greedy determinista con terminacion por token de frontera 767 (BOS y EOS compartido).
- Carga opcional de pesos cuantizados a seis bits en memoria mediante `load_q6`, sin necesidad de reinstalar el modelo.
- Ejecucion offline desde un directorio local con Python 3.12, PyTorch 2.16.0 y Transformers 5.24.1, sin Apple GPU ni instalacion de MLX.
- Exportacion potencial a Commodore 64: el repositorio incluye `bpe.json` y `q6.bin` como entradas para un exportador a C64, aunque no es un programa ejecutable directamente en C64.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Demostracion educativa de transformers desde cero: el codigo y la configuracion permiten estudiar embeddings de tokens y posiciones, atencion causal, RMSNorm sin gain y un FFN ReLU en un modelo de 40.448 parametros que se ejecuta en CPU.
- Evaluacion de cuantizacion a seis bits: comparar cualitativamente las respuestas con pesos FP32 frente a `q6.bin` es un ejercicio practico y reproducible con 8.400 actualizaciones y lote 32 documentados.
- Experimentos de contrato de prompt: el modelo implementa un enmarcado estricto (normalizacion ASCII, token 767, alineacion en posicion 72, terminacion voraz) que sirve para ensenar por que el preprocesado forma parte del modelo y no solo del cliente.
- Portabilidad a hardware retro: el flujo `bpe.json` + `q6.bin` + exportador a C64 documenta como preparar pesos de una red diminuta para un Commodore 64, como estudio de caso de despliegue embebido.
- Banco de pruebas de inferencia sin cache KV: al recalcular cada paso el contexto corto, es util para medir el coste de renunciar a la cache en pipelines de generacion determinista.
- Base para investigacion sobre modelos de dominio cerrado: por su tamano (40.448 parametros) y su dependencia del dataset Wrox V2, permite reproducir la relacion entre vocabulario BPE, longitud de contexto fija y calidad de respuestas factuales.
- Validacion de herramientas de Hugging Face: sirve para probar el manejo de arquitecturas `custom_code` con `trust_remote_code`, `AutoConfig`, `AutoModel` y `AutoModelForCausalLM` en entornos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la ejecucion de entrenamiento no implica ninguna puntuacion de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: minimamente exigente. Con 40.448 parametros, los pesos FP32 ocupan aproximadamente 162 KB (40.448 x 4 bytes) y los de seis bits aproximadamente 30 KB (40.448 x 6/8 bytes), sin contar el tokenizador ni el codigo.
- GPU recomendadas: no se recomienda ninguna en particular; el modelo esta pensado para ejecutarse en CPU y el autor indica que el ejemplo funciona offline sin Apple GPU ni MLX.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 30xx, GTX 16xx) y en CPU convencional; no requiere aceleracion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `local_files_only=True` (entorno probado: Python 3.12, PyTorch 2.16.0, Transformers 5.24.1). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no hay mediciones publicadas; la generacion voraz sin cache KV recalcula el contexto en cada paso, lo que anade coste por token aunque en esta escala sea reducido.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (transformers minimos con contrato de prompt y exportacion a Commodore 64) para establecer una comparativa con datos.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: con 40.448 parametros y sin datos de evaluacion, las respuestas factuales pueden ser incorrectas incluso dentro del dominio Wrox V2.
- Contrato de prompt rigido: solo acepta ASCII imprimible y espacios ASCII, convierte a mayusculas, colapsa espacios, elimina interrogantes finales y rechaza cadenas vacias o con `?` restante; las llamadas directas al tokenizador no aplican este enmarcado y pueden producir salidas incoherentes.
- Longitud de contexto limitada y fija: el ultimo token de la pregunta se alinea en la posicion absoluta 72, se rechazan inicios negativos, y la generacion termina al agotar la tabla de posiciones o al emitir el token 767.
- Idioma unico: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Licencia: MIT cubre pesos FP32 y Q6, tokenizador, configuracion, codigo y documentacion, pero el dataset Wrox V2 y los libros fuente quedan fuera del alcance, por lo que el uso comercial del modelo entrenado debe revisarse en funcion de esos materiales.
- Requiere `trust_remote_code=True` al ser una arquitectura custom; el autor recomienda revisar los archivos Python incluidos antes de habilitarlo, incluso en una carpeta local.
- `bpe.json` y `q6.bin` son entradas para el exportador a C64 y no constituyen un programa ejecutable en Commodore 64.
- El modelo no dispone de tool calling, agentes, vision ni audio, y su generacion es exclusivamente greedy sin cache KV.
- Estado del repositorio: creado el 30 de diciembre de 2026, sin descargas ni likes registrados y con tamano de 0,0 GB, lo que refleja un artefacto experimental y no un modelo validado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/richanderson00/microgpt-c64-v4.5
- Licencia MIT incluida en el repositorio: ./LICENSE (no se ha proporcionado URL absoluta)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.

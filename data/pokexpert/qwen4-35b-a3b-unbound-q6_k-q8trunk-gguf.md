# pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF

## Resumen

`pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF` es una cuantizacion GGUF del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v1.4), una variante "uncensored" derivada de `Qwen/Qwen4-35B-A3B`. El modelo base emplea una arquitectura Mixture of Experts (MoE) con 35B de parametros totales y 3B activos por token, segun indica el propio nombre del repositorio. El autor de la cuantizacion es el usuario de Hugging Face `pokexpert`, y el modelo original procede de nokeep.ai.

La relevancia de esta ficha radica en que es una cuantizacion mixta poco habitual: usa Q6_K para los expertos enrutados y Q8_0 para casi todo lo demas (atencion, expertos compartidos, cabezal de salida y tabla N-gram), con el fin de acercarse a la calidad de una cuantizacion de mayor precision (referenciada como HQ5_K_XL de cmod) sin el coste de un Q8 completo. El repositorio ocupa 51,7 GB y los metadatos del Hub reportan 56.376.690.560 parametros totales.

El modelo esta publicado bajo licencia Apache 2.0 y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y runtimes compatibles. No se han publicado resultados de benchmarks ni datos sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con atencion lineal, hyper-connections, tabla N-gram por capa y bloque MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo, no confirmado en la model card) |
| Longitud de contexto | no disponible (la model card menciona una prueba con prompt de 60K tokens) |
| Tipos de cuantizacion | Mixta: Q6_K (expertos enrutados y token embedding), Q8_0 (expertos compartidos, atencion, atencion lineal, hyper-connections, output head, tabla N-gram), BF16 (proyecciones key/value N-gram y indexer de atencion dispersa), Q4_0 (bloque MTP, indexer en BF16), F32 (norms y routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE de 35B parametros totales con 3B activos, segun la nomenclatura del repositorio. La model card de la cuantizacion aporta detalles estructurales del modelo que confirman componentes avanzados: expertos enrutados y compartidos, atencion lineal, hyper-connections, un indexer de atencion dispersa, una tabla N-gram por capa (`per_layer_token_embd`) con proyecciones key y value, y un bloque MTP (multi-token prediction) en `blk.40`. Estos elementos sugieren una arquitectura hibrida con mecanismos de decodificacion especulativa integrados.

La cuantizacion se genero con `llama-quantize` (commit `b03a763b5b` de llama.cpp) a partir de los pesos BF16 de la v1.4, usando una matriz de importancia (`Qwen4-35B-A3B-Unbound-v1.4.imatrix.gguf_file`) y un fichero de tipos de tensor (`layouts/Q6_K-Q8trunk.txt`). El autor indica que el layout es cercano al de `cmod HQ5_K_XL` (v1.1), pero sin error feedback. No hay informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El modelo se presenta como "uncensored", lo que implica que se ha reducido o eliminado la alineacion de rechazo respecto al modelo original.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub) y razonamiento de proposito general.
- Generacion de codigo: el autor reporta que, ejecutado sobre una RTX 3090 con Strata 0.2.33, "genero codigo que se ejecuta".
- Procesamiento de imagenes: la model card indica que leyo texto de una imagen, aunque con un `mmproj` separado no incluido en este repositorio.
- Contexto largo: el autor reporta haber localizado una passkey en un prompt de 60K tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo "uncensored": el modelo ejecuta peticiones que un modelo alineado rechazaria, segun advierte el autor.
- El bloque MTP (multi-token prediction) esta presente en el GGUF, pero el autor indica que no lo ha probado.

## Casos de uso

- Generacion de codigo en entornos de desarrollo: el autor ha verificado que el modelo produce codigo ejecutable en una RTX 3090, lo que lo hace util para asistentes de codigo locales con privacidad de datos.
- Analisis de documentos extensos: con contexto de al menos 60K tokens verificado, es adecuado para resumir o consultar contratos, informes o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes con texto: mediante un `mmproj` externo, puede extraer texto de capturas, escaneos o fotografias para pipelines de digitalizacion.
- Investigacion sobre alineacion y seguridad: al ser un modelo "uncensored", sirve como referencia para estudiar comportamientos no filtrados y evaluar mecanismos de seguridad, siempre en sandbox.
- Despliegue local en estaciones de trabajo: el formato GGUF y el soporte de llama.cpp permiten ejecutarlo en CPU o con expertos parcialmente en RAM, lo que facilita entornos sin GPU de gran memoria.
- Experimentacion con decodificacion especulativa: la presencia del bloque MTP y de la tabla N-gram permite investigar tecnicas de drafting y aceleracion de inferencia con runtimes como Strata o llama.cpp.
- Chat conversacional sin restricciones tematicas: para casos donde se necesita un asistente que no aplique filtros de rechazo, con las precauciones de sandbox correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente "no idea, no benches" y afirma que la cuantizacion "parece sana" sin mediciones formales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 51,7 GB, por lo que la inferencia completa en VRAM requiere del orden de 52-56 GB (no confirmado). Con expertos parcialmente en RAM, el autor lo ejecuto en una RTX 3090 (24 GB).
- GPU recomendadas: A100 80GB, H100 80GB o dos RTX 4090 (48 GB) para cargar el modelo completo; una RTX 3090 o RTX 4090 con offload de expertos a RAM para uso parcial.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con expertos parcialmente en RAM, segun la experiencia reportada por el autor.
- Opciones de despliegue: llama.cpp (commit `b03a763b5b` verificado), Strata 0.2.33 (verificado), y otros runtimes compatibles con GGUF (vLLM, Ollama, TGI) no confirmados en la model card.
- Latencia y throughput: no disponibles. El autor menciona que la configuracion con Strata lee la tabla N-gram desde un fichero BF16 separado y hace drafting con DFlash2, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF | 56,4B totales (3B activos segun nombre) | no disponible (60K verificado) | sin benchmarks | Apache 2.0 | GGUF en HF |
| cmod HQ5_K_XL (v1.1) | mismo modelo base | no disponible | sin benchmarks | Apache 2.0 (base) | GGUF, referencia del autor |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.4) | mismo modelo base | no disponible | sin benchmarks | Apache 2.0 | BF16 en HF |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Apache 2.0 (segun NOTICE) | HF oficial |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de benchmarks que permitan contrastar con arquitecturas distintas. La diferencia entre esta cuantizacion y la de cmod HQ5_K_XL es que la de pokexpert usa Q6_K en los 40 capas de expertos enrutados (gate y up), mientras que HQ5_K_XL usa Q5_K en 32 capas y Q6_K en 8.

## Limitaciones y advertencias

- Modelo "uncensored": ejecutara peticiones que un modelo alineado rechazaria. El autor recomienda explicitamente hacer sandbox de los agentes que lo usen.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad; como cualquier modelo generativo, puede inventar contenido, especialmente en contextos largos.
- Sin benchmarks: no existen mediciones publicadas de calidad, por lo que la afirmacion de que la cuantizacion es "sana" es una impresion del autor, no un dato verificado.
- Bloque MTP sin probar: el autor indica que llama.cpp ignoro el bloque MTP en sus pruebas, por lo que su comportamiento es desconocido.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir un rendimiento multilingue solido.
- Contexto: no se declara la longitud maxima de contexto; solo se ha verificado un prompt de 60K tokens.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite a los ficheros LICENSE y NOTICE del modelo base para condiciones adicionales.
- Versionado inestable: el autor advierte que el upstream sobrescribe `main` en lugar de crear repositorios nuevos, por lo que la version actual puede cambiar sin aviso; la v1.4 esta disponible como tag.
- Dependencia de ficheros externos: la prueba con imagenes requirio un `mmproj` separado no incluido en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF
- Tag v1.4: https://huggingface.co/pokexpert/Qwen4-35B-A3B-Unbound-Q6_K-Q8trunk-GGUF/tree/v1.4
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio GGUF con imatrix: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion alternativa de Beinsezii: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO
- Runtime Strata: https://github.com/Niko1221/Strata
- Autor del modelo base: https://nokeep.ai

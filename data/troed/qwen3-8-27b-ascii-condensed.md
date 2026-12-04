# troed/Qwen3.8-27B-ASCII-Condensed

## Resumen

Qwen3.8-27B-ASCII-Condensed es una cuantizacion GGUF modificada de Qwen/Qwen3.8-27B publicada por el usuario troed. Su particularidad no es el entrenamiento, sino la poda del vocabulario: reduce las filas de los tensores de embedding y de la cabeza de salida de 248.320 a 129.006, limitando el vocabulario a ASCII. Los pesos supervivientes son bit-identicos a los del GGUF de origen, sin desquantizar ni reentrenar, de modo que el modelo conserva el comportamiento del original dentro del subconjunto de tokens que sobrevive.

El objetivo de la poda es liberar VRAM ocupada por la matriz de embedding para reasignarla a cache KV. Segun el autor, esto permite sostener 200.000 tokens de contexto en una GPU de 16 GB, o los 256K completos con una arena mas grande, usando el fork troed/llama.cpp-adaptive-kv-streaming. El repositorio incluye ademas un modelo borrador DFlash2 con el mismo vocabulario condensado, pensado para decodificacion especulativa junto a ngram.

La relevancia practica esta en el binomio contexto largo mas hardware de consumo: en lugar de comprar mas VRAM, se recorta el coste fijo del vocabulario y se gasta ese margen en ventana de contexto. El precio es una cobertura lexica limitada a ASCII, lo que restringe idiomas no latinos y ciertos simbolos. El repo ocupa 12,8 GB y acumula 1.104 descargas y 18 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8), con cabeza MTP embebida y soporte de borrador DFlash2 |
| Parametros totales | 1.863.315.712 (dato de safetensors del repo); el nombre comercial indica 27B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 posiciones declaradas en el GGUF; 200.192 en la configuracion recomendada para 16 GB |
| Tipos de cuantizacion | IQ4_XS a 3,84 bpw (modelo objetivo); Q2_K_S-MIX (borrador DFlash2); cache KV en Q5_1 |
| Idiomas soportados | no disponible; el vocabulario ASCII limita de facto la cobertura a escritura latina basica y descarta alfabetos no ASCII |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8, con atencion FlashAttention y una cabeza MTP (multi-token prediction) embebida que puede usarse como borrador especulativo. Sobre esa base, esta publicacion aplica una transformacion puramente estructural: selecciona las filas del vocabulario que corresponden a tokens ASCII y reescribe el tokenizer para que coincida. No hay desquantizacion, requantizacion ni ajuste fino; el autor afirma que cada peso superviviente es bit-identico al del GGUF byteshape/Qwen3.8-27B-GGUF del que parte, y que el borrador deriva de HermiHg/Qwen3.8-27B-DFlash2-Q2_K_S-MIX-GGUF con la misma poda aplicada a sus tensores de vocabulario.

La innovacion operativa no esta en el entrenamiento sino en la gestion de memoria. El fork de llama.cpp incorpora una arena de streaming KV configurable (`kv-stream-arena-mib`) y rollback recurrente, de modo que la cache se pagina fuera de VRAM y solo se mantiene residente la ventana activa. Combinado con la decodificacion especulativa DFlash2 mas ngram, el autor reporta entre 1,17x y 1,74x la velocidad de decodificacion del esquema MTP5 mas ngram en el rango de 40k a 160k de contexto. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del modelo base Qwen3.8.
- Razonamiento en modo thinking, con etiquetas think preservadas mediante `reasoning = on` y `reasoning-preserve = on`.
- Capacidad multimodal: la model card referencia un mmproj BF16 externo de byteshape/Qwen3.8-27B-GGUF, por lo que el modelo puede operar con vision si se carga ese proyector.
- Contexto largo efectivo de hasta 200K tokens en 16 GB de VRAM y 256K con arena ampliada.
- Decodificacion especulativa con borrador DFlash2 o con la cabeza MTP embebida.
- Compatibilidad con endpoints y plantillas de chat de Qwen 3.8.
- Cobertura lexica limitada al repertorio ASCII por construccion del vocabulario.

## Casos de uso

- Analisis de repositorios completos: con 200K de contexto se puede cargar un arbol de codigo mediano y hacer preguntas transversales sin trocear, aprovechando la ventana larga que la poda de vocabulario hace viable en 16 GB.
- Asistencia sobre documentacion extensa: ingerir manuales o normativa de cientos de paginas y responder con citas, usando el modo thinking para preguntas que requieran encadenar varios pasos.
- Procesamiento de transcripciones y logs: resumir sesiones largas o correlacionar eventos en ficheros de registro extensos, donde el coste por token de contexto es el factor limitante.
- Servicio local de chat con privacidad: desplegar en una unica RTX 5060 Ti para entornos donde los datos no pueden salir de la maquina, con contexto suficiente para conversaciones multi-turno prolongadas.
- Evaluacion de modelos en hardware de consumo: banco de pruebas para medir el efecto de la poda de vocabulario y de la decodificacion especulativa sobre latencia y calidad.
- Generacion de codigo en pipelines locales: integracion via llama-server con plantilla Qwen 3.8, adecuada para autocompletado y refactorizacion dentro de un flujo CI/CD autoalojado.
- Analisis de documentos con vision: cargando el mmproj externo, extraer informacion de capturas, diagramas o PDF renderizados junto a texto largo en la misma ventana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de velocidad en una RTX 5060 Ti de 16 GB con 96 GB de DDR5, medidas el 2026-11-30:

| Contexto | Decodificacion DFlash2 + ngram (t/s) | Decodificacion MTP5 + ngram (t/s) | Prefill (t/s) |
|---|---:|---:|---:|
| 40k | 36,06 | 30,81 | ~840 |
| 80k | 38,39 | 25,99 | ~690 |
| 120k | 28,69 | 22,04 | ~590 |
| 160k | 27,93 | 16,06 | ~510 |

## Requisitos de hardware

- VRAM: el fichero objetivo IQ4_XS ocupa 11,4 GiB; el borrador DFlash2 anade 511 MiB. La configuracion recomendada reserva una arena KV de 3.584 MiB para 200.192 tokens de contexto.
- Contexto completo: 256K requiere ampliar la arena a 3.840 MiB en una GPU de 16 GB, segun las mediciones del autor.
- GPU probada: RTX 5060 Ti de 16 GB con 96 GB de DDR5 como memoria de apoyo. No hay datos publicados para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo de 16 GB; por debajo de esa cifra no hay configuracion validada en la informacion disponible.
- Despliegue: requiere el fork troed/llama.cpp-adaptive-kv-streaming para las opciones de streaming (`kv-stream-arena-mib`, `recurrent-rollback`). Los GGUF cargan en llama.cpp reciente, pero sin esas opciones no se obtiene el contexto largo. El soporte de DFlash2 esta fusionado en llama.cpp upstream.
- Compilacion: es necesario compilar los kernels de FlashAttention para el par de tipos KV en uso (`q5_1-q5_1` en la config recomendada); si falta, se cae silenciosamente a la ruta de conversion F16 y las decodificaciones largas fallan en la transicion de prefill a decode.
- Variables de entorno utiles: `GGML_CUDA_ENABLE_UNIFIED_MEMORY=1` para tolerar pequenos excesos de VRAM y `GGML_CUDA_DISABLE_GRAPHS=1` ante OOM espurios.
- Throughput: 27,93 a 38,39 t/s de decodificacion y 510 a 840 t/s de prefill en el rango de 40k a 160k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-ASCII-Condensed (este) | 27B nominales | 262.144 (200.192 en 16 GB) | IQ4_XS 3,84 bpw | apache-2.0 | Vocabulario ASCII podado; requiere fork para streaming KV |
| byteshape/Qwen3.8-27B-GGUF | 27B nominales | no disponible | IQ4_XS y otras | apache-2.0 | Origen de los pesos; vocabulario completo, mayor coste de VRAM en embeddings |
| HermiHg/Qwen3.8-27B-DFlash2-Q2_K_S-MIX-GGUF | borrador DFlash2 | no disponible | Q2_K_S-MIX | no disponible | Borrador especulativo original; vocabulario completo |
| Qwen/Qwen3.8-27B | 27B nominales | no disponible | safetensors | apache-2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparado entre estas variantes mas alla de las tablas de velocidad del propio autor.

## Limitaciones y advertencias

- La poda del vocabulario a ASCII degrada o impide la generacion en alfabetos no latinos (cirilico, arabe, CJK, devanagari) y en simbolos fuera de ASCII; no es un modelo multilingue pese a heredar el base.
- El tokenizer fue reescrito, por lo que los IDs de token no coinciden con los del modelo Qwen3.8 original; herramientas que asuman el vocabulario estandar fallaran.
- Discrepancia de tamano: el nombre indica 27B pero el dato de safetensors del repo declara 1.863.315.712 parametros. Conviene verificar antes de dimensionar el despliegue.
- El contexto largo depende de un fork no oficial de llama.cpp; sin el, el modelo carga pero no ofrece la ventana completa ni el rendimiento reportado.
- Los kernels de FlashAttention deben compilarse para el par KV exacto; un fallo silencioso a F16 provoca errores en decodificaciones largas.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de calidad ni de tasas de error.
- Sesgos del modelo base no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero la cadena de dependencias (fork de llama.cpp, mmproj externo, herramientas de poda) debe revisarse por separado.
- El mmproj no se incluye en el repo; hay que descargarlo de byteshape/Qwen3.8-27B-GGUF para usar vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/troed/Qwen3.8-27B-ASCII-Condensed
- Fork de llama.cpp con streaming KV adaptativo: https://github.com/troed/llama.cpp-adaptive-kv-streaming
- README del fork (configuraciones de borrador y kernels requeridos): https://github.com/troed/llama.cpp-adaptive-kv-streaming/blob/fuss/README.md
- Fork original de KV streaming de Raymond Huang: https://github.com/RaymondHuang210129/llama.cpp-adaptive-kv-streaming
- Herramientas de poda ASCII-Condensed: https://github.com/bsaleh03/ASCII-Condensed-prune-tools
- GGUF de origen: https://huggingface.co/byteshape/Qwen3.8-27B-GGUF
- Borrador DFlash2 original: https://huggingface.co/HermiHg/Qwen3.8-27B-DFlash2-Q2_K_S-MIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

# SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF es un paquete experimental publicado por el usuario SHINO369 que parte del GGUF oficial INT4 Q4_K de Meta (Muse-Glimmer-1.5-30B) y le incrusta 51 direcciones de rechazo (refusal directions) en FP32 como metadatos personalizados. El objetivo es aplicar una proyeccion por capa, de la capa 1 a la 51, que modifica el comportamiento de rechazo del modelo, en la linea del trabajo de direcciones de rechazo de alesha-pro. No es un modelo nuevo: es un derivado cuantizado de un modelo base multimodal de unos 30B de parametros nominales, con 2.772.159.744 parametros registrados en los metadatos del Hub.

La relevancia tecnica reside en que demuestra un mecanismo de control por vectores incrustados en GGUF que requiere un parche especifico de llama.cpp (commit 22089e2be17c78565b3a63f3d3a2285ff008f83e, build b13494) para que la proyeccion se aplique; un lector estandar puede cargar el archivo e ignorar silenciosamente los metadatos. El paquete incluye ademas un drafter DFlash-2 opcional para decodificacion especulativa y un codificador de percepcion opcional para imagenes y video, con una longitud de contexto declarada de 1.048.576 tokens.

El autor advierte explicitamente de que el parche altera el comportamiento de rechazo y puede debilitar las protecciones de seguridad, por lo que recomienda inferencia local y revision de salidas antes de permitir que herramientas actuen. Las pruebas publicadas solo miden la integracion del mecanismo, no la seguridad, la inteligencia, la tasa de rechazo ni la calidad en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; el paquete es un GGUF cuantizado con proyeccion de direcciones por capa) |
| Parametros totales | 2.772.159.744 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (limite del archivo principal; el ejemplo de uso reserva 262.144) |
| Tipos de cuantizacion | Q4_K (INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (segun el autor del paquete y las fuentes del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: reempaqueta el GGUF Q4_K oficial de Meta (Muse-Glimmer-1.5-30B) y anade la extension de metadatos `muse_project.v1.directions`, que contiene un array en orden de filas de 51 x 6.656 floats (51 direcciones de rechazo, una por capa, en FP32). El runtime parcheado valida dimensiones y normas unitarias y aplica una proyeccion despues de las capas 1 a 51. El autor indica que se preservaron las 731 entradas de tensores y los bytes originales de los tensores, y que eliminar los metadatos anadidos y restaurar la cabecera original reproduce el SHA-256 upstream.

El paquete incorpora dos componentes opcionales sin modificar: `dflash2.gguf` (drafter oficial DFlash-2 para decodificacion especulativa, con `--spec-type draft-dflash2` y hasta 7 tokens de borrador) y `mmproj.gguf` (codificador de percepcion oficial para imagenes y video). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la arquitectura interna (transformer, MoE, hibrida) mas alla de la etiqueta de pipeline image-text-to-text.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Entrada multimodal imagen-texto via `mmproj.gguf`; el autor probo reconocimiento de formas en PNG y ordenacion de fotogramas rojo-a-azul en MP4.
- Entrada de video: MP4 probado como data URL en linea; la comprension de audio no se probo.
- Decodificacion especulativa con el drafter DFlash-2 opcional (acepto tokens de borrador en las tres peticiones de prueba).
- Contexto largo declarado de hasta 1.048.576 tokens, con ejemplo funcional a 262.144 tokens.
- Endpoint local compatible con Chat Completions (`http://127.0.0.1:8097/v1/chat/completions`), con contenido visual pasado como `image_url` o `video_url`.
- Modificacion del comportamiento de rechazo mediante proyeccion de 51 direcciones por capa (control vector embebido).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre direcciones de rechazo: el paquete permite reproducir y comparar la proyeccion embebida frente a la implementacion con vector externo, ya que el autor verifico texto final y numero de tokens identicos en tres prompts greedy de 8K (aritmetica, relato corto y resumen) en una RTX 5090 con Windows.
- Analisis de seguridad y red-teaming de mecanismos de control: util para estudiar como una proyeccion lineal por capa altera la tasa de rechazo, siempre en entorno local y con revision humana de salidas, tal como recomienda el autor.
- Procesamiento de video local: con `mmproj.gguf` y el endpoint Chat Completions se pueden enviar MP4 como data URL para tareas de ordenacion temporal o descripcion de fotogramas, como la prueba rojo-a-azul documentada.
- Prototipado de inferencia con contexto muy largo: el ejemplo de 262.144 tokens con DFlash-2 y vision sirve para validar despliegues de ventana extendida antes de escalar, aunque el autor no ha probado una sesion de 1M.
- Evaluacion de decodificacion especulativa: el drafter DFlash-2 permite medir aceptacion de tokens de borrador en un servidor llama.cpp parcheado con `-np 1` y `-fa on`.
- Reproducibilidad de builds personalizados de llama.cpp: el parche de 5 KB y las instrucciones de compilacion con CUDA permiten montar un servidor aislado para experimentos controlados.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines con herramientas autonomos, dado que el propio autor advierte de que el parche puede debilitar las protecciones de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones del autor son pruebas de integracion: tres prompts greedy de 8K con texto final y conteo de tokens identicos entre la implementacion embebida y la de vector externo, y una sesion de 262.144 tokens con DFlash-2 y vision que supero comprobaciones cortas de aritmetica, reconocimiento de formas en PNG y ordenacion de fotogramas en MP4. El autor indica explicitamente que no constituyen un benchmark de recuperacion a 256K ni establecen seguridad, inteligencia, tasa de rechazo o calidad en contexto largo.

## Requisitos de hardware

- VRAM estimada: el archivo principal Q4_K ocupa 15,69 GB en decimal; con `mmproj.gguf` (1,66 GB) y `dflash2.gguf` (1,88 GB) el total ronda 19,2 GB, coherente con el tamano del repo. El ejemplo de 262.144 tokens reserva memoria para una sola ranura (`-np 1`).
- GPU recomendadas: el autor probo en una RTX 5090 con Windows y `-ngl 99`, `-fa on`. No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: cabe en GPU consumer de 24 GB o superior solo con el archivo principal y contexto moderado; el autor recomienda empezar con 32K en una GPU desconocida y ajustar `-c` al presupuesto de memoria.
- Opciones de despliegue: llama.cpp parcheado (build b13494, commit 22089e2be17c78565b3a63f3d3a2285ff008f83e) con `llama-server`; el parche es obligatorio para que la proyeccion se aplique. vLLM, Ollama y TGI no estan mencionados ni soportados en la informacion disponible.
- Latencia y throughput: no disponibles. El rendimiento en CPU no ha sido evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF | 2.772.159.744 (metadatos Hub); 30B nominal | 1.048.576 | GGUF Q4_K + parche llama.cpp | Apache 2.0 | Proyeccion de 51 direcciones de rechazo embebida; experimental |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B nominal | No disponible | GGUF Q4_K oficial | Apache 2.0 | Modelo base oficial de Meta, sin modificacion de rechazo |
| alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction | No disponible | No disponible | No disponible | Apache 2.0 | Fuente de las direcciones de rechazo; implementacion con vector externo |

## Limitaciones y advertencias

- El parche modifica el comportamiento de rechazo y puede debilitar las protecciones de seguridad; el autor recomienda inferencia local y revision de salidas antes de permitir acciones de herramientas.
- Un lector estandar de llama.cpp puede cargar el modelo e ignorar silenciosamente los metadatos; hay que verificar en el log la linea `Embedded Muse projection active: layers 1..51, strength 1, 51 unit vectors validated`.
- El runtime rechaza anadir otro control vector o sobrescribir el existente.
- La politica de uso de Meta (seccion 1.8) aborda la elusion o eliminacion intencionada de restricciones de uso o medidas de seguridad; este experimento puede afectar a esas medidas y el autor no reclama aval ni excepcion de Meta.
- Las pruebas publicadas son cortas y de integracion; no establecen calidad en contexto largo, tasa de rechazo ni seguridad.
- La sesion de 1M tokens no ha sido probada; el ejemplo funcional es de 262.144 tokens con una sola ranura.
- El rendimiento en CPU no ha sido evaluado y la comprension de audio no se probo.
- Idiomas soportados: no disponible.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta y es una modificacion independiente, no oficial.

## Enlaces

- Hugging Face: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF
- Modelo base oficial GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Direcciones de rechazo (alesha-pro): https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction/tree/d2a2f6e4244269d284c3bd76bc737a5c5eb0c709
- Codigo fuente de llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/22089e2be17c78565b3a63f3d3a2285ff008f83e
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md

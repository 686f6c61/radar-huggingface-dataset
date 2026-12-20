# SHINO369/Muse-Glimmer-1.5-30B-Project

## Resumen

Muse-Glimmer-1.5-30B-Project es un paquete GGUF experimental derivado de Muse-Glimmer-1.5-30B, un modelo multimodal de Meta con arquitectura transformer y capacidad de entrada de imagen, texto y video. El autor, SHINO369, ha incrustado 51 direcciones de rechazo (refusal directions) en FP32 dentro de los pesos cuantizados Q4_K oficiales, de modo que el runtime aplica una proyeccion por capa tras las capas 1 a 51 para modificar el comportamiento de rechazo del modelo.

El paquete incluye ademas el drafter oficial DFlash-2 para decodificacion especulativa, el encoder de percepcion para imagen y video, y un parche de codigo fuente para llama.cpp en el commit b13494. Es relevante porque demuestra una via de personalizacion de comportamiento a nivel de pesos GGUF sin reentrenar, pero tambien porque altera salvaguardas de seguridad del modelo base, por lo que su uso debe limitarse a entornos locales y controlados.

Los metadatos del Hub declaran 2.772.159.744 parametros de pesos completos, aunque el nombre del modelo indica 30B; esta discrepancia no se aclara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub; el nombre del modelo indica 30B (discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (limite del archivo principal); 32K recomendado como inicio; sesion de 1M no probada |
| Tipos de cuantizacion | Q4_K (INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelos base y este paquete) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, de Meta, con pipeline image-text-to-text y capacidad de procesar imagen y video mediante un encoder de percepcion separado (`mmproj.gguf`, 1,66 GB). El paquete anade una extension de metadatos `muse_project.v1.directions` que contiene un array row-major de 51 x 6.656 floats (FP32) con direcciones de rechazo por capa, extraidas del modelo `alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction`. El runtime parcheado valida dimensiones y normas unitarias y aplica una proyeccion despues de las capas 1 a 51.

El parche modifica llama.cpp en el commit 22089e2be17c78565b3a63f3d3a2285ff008f83e y mantiene intactos los 731 tensores originales y sus bytes; al eliminar los metadatos anadidos y restaurar la cabecera original se reproduce el SHA-256 upstream. Se incluye un drafter DFlash-2 (`dflash2.gguf`, 1,88 GB) para decodificacion especulativa con hasta 7 tokens de borrador. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con ventana de contexto de hasta 1.048.576 tokens (no probada a 1M).
- Entrada multimodal de imagen y video (PNG y MP4 probados; audio no probado).
- Razonamiento aritmetico basico y generacion de texto creativo (cuento corto, resumen) verificados en pruebas cortas.
- Decodificacion especulativa mediante DFlash-2, con aceptacion de tokens borrador en las tres peticiones de prueba.
- Endpoint local compatible con Chat Completions (`/v1/chat/completions`) via llama-server.
- Modificacion del comportamiento de rechazo mediante proyeccion de direcciones por capa.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre control de comportamiento en modelos cuantizados: permite estudiar como la proyeccion de direcciones de rechazo en capas intermedias altera las respuestas sin reentrenar, usando el parche de llama.cpp y comparando con el modelo base.
- Analisis de seguridad y robustez de salvaguardas: util para medir tasas de rechazo antes y despues de la proyeccion en un entorno aislado, siempre que se documente que las pruebas del autor solo miden integracion.
- Procesamiento local de imagen y video con contexto largo: el encoder `mmproj.gguf` permite describir imagenes PNG y secuencias MP4 junto con prompts de hasta 262K tokens en una GPU de 32 GB como la RTX 5090.
- Generacion de texto con decodificacion especulativa: el drafter DFlash-2 acelera la inferencia en llama-server con `--spec-type draft-dflash2` y hasta 7 tokens de borrador por paso.
- Evaluacion de pipelines de cuantizacion GGUF: el paquete conserva los tensores originales y permite verificar la reproducibilidad del SHA-256 upstream, lo que sirve para auditar herramientas de empaquetado.
- Prototipado de asistentes conversacionales locales: el endpoint compatible con Chat Completions facilita integrar el modelo en clientes existentes en un equipo con GPU consumer, con el contexto ajustado al presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas (tres prompts greedy de 8K con slot, y un slot de 262.144 tokens con DFlash-2 y vision) miden solo la integracion y no establecen seguridad, inteligencia, tasa de rechazo ni calidad en contexto largo.

## Requisitos de hardware

- VRAM estimada: el archivo principal Q4_K ocupa 15,69 GB; con `mmproj.gguf` (1,66 GB) y `dflash2.gguf` (1,88 GB) el total ronda los 19,2 GB de pesos, mas cache KV para el contexto elegido.
- GPU recomendadas: el autor probo en una RTX 5090 (32 GB) con slots de 8K y 262.144 tokens; para 1M de contexto se requiere mas memoria y no ha sido probado.
- GPU consumer: cabe en GPUs de 24 GB o mas con contexto moderado (32K recomendado como inicio); en 16 GB habria que reducir contexto o descargar capas a CPU.
- Despliegue: llama.cpp parcheado (commit b13494) con `llama-server`, compilado con `-DGGML_CUDA=ON`; el autor indica que el rendimiento en CPU no ha sido evaluado. No se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo confirma que DFlash-2 acepto tokens borrador en las tres peticiones de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Project (este) | 2.772.159.744 segun Hub (nombre indica 30B) | 1.048.576 | Apache 2.0 | GGUF en Hugging Face | Requiere llama.cpp parcheado; direcciones de rechazo incrustadas |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face | Modelo base oficial de Meta, sin modificaciones |
| alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction | no disponible | no disponible | Apache 2.0 | Hugging Face | Fuente de las direcciones de rechazo externas |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El parche cambia el comportamiento de rechazo y puede debilitar las protecciones de seguridad; el autor recomienda mantener la inferencia en local y revisar las salidas antes de permitir que las herramientas actuen.
- Un lector estandar de GGUF puede cargar el modelo e ignorar silenciosamente los metadatos personalizados; hay que verificar en el log la linea `Embedded Muse projection active: layers 1..51, strength 1, 51 unit vectors validated`.
- La politica de uso de Meta (seccion 1.8) aborda la elusion o eliminacion intencionada de restricciones de uso y medidas de seguridad; este experimento puede afectar a esas medidas y no cuenta con respaldo ni excepcion de Meta.
- No se han probado sesiones de 1M de contexto ni el rendimiento en CPU; el audio no ha sido probado.
- La discrepancia entre los 2.772.159.744 parametros declarados en el Hub y los 30B del nombre no esta aclarada.
- Riesgo de alucinacion y sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- No se debe anadir otro control vector; el runtime rechaza sobrescrituras en este paquete.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo califica como experimento independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Project
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Direcciones de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction/tree/d2a2f6e4244269d284c3bd76bc737a5c5eb0c709
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/22089e2be17c78565b3a63f3d3a2285ff008f83e
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md

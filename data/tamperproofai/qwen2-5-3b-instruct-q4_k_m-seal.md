# tamperproofai/Qwen2.5-3B-Instruct-Q4_K_M-seal

## Resumen

`tamperproofai/Qwen2.5-3B-Instruct-Q4_K_M-seal` es un paquete cifrado con formato propietario `SEALPKG1` que envuelve los pesos cuantizados en Q4_K_M del modelo base `Qwen/Qwen2.5-3B-Instruct`, publicado por el usuario `tamperproofai` el 30 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una distribucion protegida contra manipulacion del checkpoint de Qwen2.5-3B-Instruct, con un tamano de 2032,60 MiB y hash SHA-256 `ea67f54bd26b116776b9e5ed4a708c92796b6ae64faa60520898e9e96131d82f`.

El problema que aborda es la integridad y confidencialidad de los pesos en despliegues locales: el paquete aplica una rotacion ortogonal de la base residual (denominada Haar-Seal) junto con cifrado AEAD sobre los pesos, de modo que el modelo solo puede ejecutarse a traves del runtime `seal` y no puede leerse ni modificarse directamente con las herramientas habituales de GGUF. Segun la model card, se ha verificado de extremo a extremo con `seal_ggml_run --forward-llm` y se anuncia compatibilidad de despliegue con OpenCode, Ollama, MLX LM, LM Studio, Jan y Msty.

Su relevancia es limitada pero especifica: interesa a equipos que necesitan distribuir modelos abiertos a terceros sin exponer los pesos en claro, o que quieren detectar alteraciones del artefacto antes de servirlo en produccion. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta detalles de entrenamiento, evaluaciones ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-3B-Instruct (detalle de capas no disponible); empaquetado con rotacion ortogonal Haar-Seal y cifrado AEAD |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); no disponible el desglose del checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, sin dato explicito) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor cifrado `SEALPKG1` (2032,60 MiB) sobre pesos GGUF cuantizados Q4_K_M; etiquetado tambien como `mlx` |

## Arquitectura y entrenamiento

El artefacto no incorpora entrenamiento propio: es un fine-tune/derivado declarado sobre `Qwen/Qwen2.5-3B-Instruct` segun los metadatos de Hugging Face (`base_model:finetune:Qwen/Qwen2.5-3B-Instruct`). La capa diferencial la aporta el esquema de proteccion: una rotacion ortogonal de la base residual del modelo, descrita en la model card como Haar-Seal, combinada con cifrado autenticado con datos asociados (AEAD) de los pesos. Esta combinacion impide la inspeccion directa de los tensores y permite detectar modificaciones no autorizadas del paquete.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento. Tampoco se describe ningun mecanismo de decodificacion especulativa, atencion lineal u otra innovacion adicional mas alla del propio empaquetado criptografico.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, heredada del modelo base Qwen2.5-3B-Instruct (la lista concreta de idiomas no esta disponible).
- Razonamiento basico y respuesta a instrucciones en formato chat, al ser una variante Instruct.
- Generacion y explicacion de codigo, asi como tareas de matematicas elementales, segun las capacidades tipicas del checkpoint base (sin datos verificados en esta ficha).
- Ejecucion exclusivamente a traves del runtime `seal` (comando `seal serve`); no funcional con cargadores GGUF convencionales sin el proceso de descifrado.
- Integracion anunciada con OpenCode, Ollama, MLX LM, LM Studio, Jan y Msty.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.
- No se documenta soporte explicito de function calling o agentes multi-paso.

## Casos de uso

- Distribucion de modelos a terceros con pesos protegidos: permite entregar un checkpoint Qwen2.5-3B-Instruct a clientes o partners sin exponer los tensores en claro, ya que el paquete solo se ejecuta mediante `seal serve`.
- Verificacion de integridad en pipelines de despliegue: el hash SHA-256 declarado y el esquema AEAD permiten comprobar que la copia desplegada en produccion coincide con el artefacto publicado y no ha sido alterada.
- Prototipos locales en equipos con GPU de consumo: al estar cuantizado en Q4_K_M y ocupar 2,1 GB en disco, cabe en portatiles y estaciones con 4-8 GB de VRAM o con ejecucion en CPU, siempre que se use el runtime compatible.
- Asistentes de codigo en IDE (OpenCode, Jan, LM Studio, Msty): la model card anuncia verificacion con estas herramientas, lo que permite usarlo como asistente local de completado y explicacion de codigo sin llamadas a API externas.
- Despliegue via Ollama o MLX LM en flujos internos: util para equipos que ya estandarizan en Ollama o en el stack MLX de Apple y necesitan una variante del checkpoint con garantias de integridad.
- Auditoria y ensayos de seguridad en cadena de suministro de modelos: sirve como caso de estudio para probar rotaciones ortogonales y cifrado AEAD sobre pesos ya cuantizados, y para validar que el runtime `seal_ggml_run` reproduce la inferencia correctamente.
- Evaluacion comparativa frente al checkpoint Qwen2.5-3B-Instruct original: permite medir si el empaquetado cifrado introduce sobrecoste de latencia o degradacion numerica en tareas de generacion de texto e instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-3 GB para el checkpoint Q4_K_M de 3B (2032,60 MiB en disco); no hay cifras oficiales publicadas para este empaquetado.
- GPU recomendadas: no disponible informacion especifica; por tamano del modelo, tarjetas de consumo como RTX 3060 8 GB, RTX 4060 o RTX 4090 son suficientes en VRAM, y el stack MLX apunta tambien a Apple Silicon.
- Cabe en GPU de consumo: si, siempre que el runtime `seal` este disponible para la plataforma; el formato cifrado `SEALPKG1` puede impedir el uso directo con otros cargadores.
- Opciones de despliegue: comando `seal serve --seal-file hf://tamperproofai/Qwen2.5-3B-Instruct-Q4_K_M-seal --port 8080`, con integracion anunciada con Ollama, MLX LM, LM Studio, Jan, Msty y OpenCode; no se indica soporte de vLLM, llama.cpp ni TGI sin descifrado previo.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo ni sobrecoste respecto al GGUF sin cifrar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tamperproofai/Qwen2.5-3B-Instruct-Q4_K_M-seal | 3B | No disponible | SEALPKG1 (Q4_K_M) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en la informacion proporcionada | Safetensors y GGUF | Apache 2.0 (modelo base) | Hugging Face |
| Otros GGUF Q4_K_M de Qwen2.5-3B-Instruct | 3B | No disponible | GGUF sin cifrar | Apache 2.0 (heredada) | Multiples repos en Hugging Face |

La diferencia clave frente al checkpoint base y frente a otras cuantizaciones Q4_K_M del mismo modelo es exclusivamente el empaquetado cifrado y la rotacion ortogonal; no hay indicios de mejoras de calidad o capacidades adicionales, y la comparativa de rendimiento numerico no esta disponible.

## Limitaciones y advertencias

- La model card no documenta datos de evaluacion, por lo que no hay evidencia publicada de que el empaquetado conserve exactamente la calidad del checkpoint Qwen2.5-3B-Instruct original.
- El formato `SEALPKG1` es propietario y depende de un runtime concreto (`seal`); sin ese runtime el artefacto no es utilizable, lo que introduce un punto unico de dependencia y riesgo de mantenimiento.
- No se especifica la lista de idiomas soportados, ni si la rotacion ortogonal o el cifrado afectan a la tokenizacion, al chat template o a la ventana de contexto.
- Al ser un modelo de 3B, se esperan limitaciones en razonamiento complejo, matematicas avanzadas y generacion larga, ademas de un riesgo de alucinacion apreciable; no hay evaluaciones publicadas para acotarlo en este empaquetado.
- No se detalla si el cifrado AEAD limita el uso en entornos multiusuario, el cacheo de KV o la distribucion de copias, ni si existe clave por defecto o gestion de claves documentada.
- El repo presenta 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad y la validacion independiente son practicamente inexistentes.
- La licencia del paquete es Apache 2.0, pero la model card no aclara el regimen de uso comercial del esquema de cifrado ni del runtime `seal`, que es un componente separado del modelo.
- No se han publicado requisitos de hardware, latencia ni throughput, por lo que las cifras de VRAM son estimaciones basadas en el tamano del checkpoint y no en mediciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamperproofai/Qwen2.5-3B-Instruct-Q4_K_M-seal
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Papel, blog, repositorio del runtime `seal` o demos: no disponibles en la informacion proporcionada

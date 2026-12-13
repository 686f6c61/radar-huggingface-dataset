# vanch007/Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantizacion MLX de precision mixta para Apple Silicon que combina la cuantizacion `oQ6e-mtp` de mlx-community con un LoRA Heretic v3 de tipo abliterated, orientado a eliminar los rechazos del modelo base. Lo publica el usuario vanch007 sobre el fine-tune Swift de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con vision y cabeza MTP (multi-token prediction) integrada.

El interes tecnico esta en el metodo de fusion quirurgica: en lugar de reentrenar o tocar los expertos enrutados del MoE, solo se desquantizaron y fusionaron 44 tensores densos 2D de 8 bits en las capas 18 a 39 (`linear_attn.out_proj`, `self_attn.o_proj` y `mlp.shared_expert.down_proj`), aplicando `W' = W + B @ A` con escalado 1.0 y requantizando al bit-width y group size originales. El resto de componentes permanece byte-identico.

El resultado ocupa 48,7 GB en disco para 56,8B de pesos logicos, incluyendo una tabla de embeddings N-gram PLE de 20,48B parametros y un encoder de vision BF16 de 0,447B. Esta pensado para ejecutarse en Macs con memoria unificada amplia mediante oMLX, con soporte de offload de la tabla N-gram a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion linear y self-attention, vision encoder y cabeza MTP (tag `qwen4_moe`) |
| Parametros totales | 56,823B logicos (35,038B lenguaje + 20,480B N-gram + 0,447B vision + 0,859B MTP) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla el reparto activo en la informacion proporcionada) |
| Longitud de contexto | no disponible (la model card menciona pruebas con 16K de contexto y KV cache, sin declarar el maximo) |
| Tipos de cuantizacion | Precision mixta: expertos MoE 6-bit group_size=64, tabla N-gram 6-bit group_size=32, proyecciones densas 8-bit (group_size 64 y 128), vision BF16, MTP head cuantizada |
| Idiomas soportados | no disponible (las pruebas incluyen generacion en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx), 10 shards |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con capas que combinan atencion linear (`linear_attn`) y atencion completa (`self_attn`), expertos enrutados mas un shared expert en el MLP, un encoder de vision y una cabeza de prediccion multi-token (MTP). Sobre esa base, el fine-tune Swift y la cuantizacion `oQ6e-mtp` de mlx-community generan una version de precision mixta para Apple Silicon, con una tabla de embeddings N-gram PLE de 20,48B parametros que puede descargarse a SSD mediante oMLX.

El paso especifico de este repo es la fusion del LoRA Heretic v3 (abliterated) sobre 44 tensores densos de 8 bits en las capas 18 a 39, sin modificar los expertos enrutados de 6 bits, la tabla N-gram, el encoder de vision ni la cabeza MTP. No hay informacion sobre el dataset de entrenamiento del LoRA, el numero de tokens, ni si hubo RLHF o DPO en el modelo fundacional. La model card indica que requiere `trust_remote_code` con los ficheros `encoding_qwen4.py`, `processing_qwen4.py` y `tokenization_qwen4.py`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (`preserve_thinking=true` en las pruebas del autor).
- Capacidades de vision: pipeline declarado `image-text-to-text` con encoder BF16 de 0,447B.
- Codigo: las pruebas incluyen tareas de sistemas (`TTLLRUCache`, `subtract_intervals`, DAG asincrono) con resultados correctos.
- Matematicas: resolucion de problemas duros (divisibilidad, derangements) en las pruebas del autor.
- Tool calling y function calling multi-turno con salida JSON estricta.
- Razonamiento multi-paso y agentico (3 turnos, 2 llamadas a herramienta en la prueba Codex).
- Contexto largo: pruebas de doble aguja a 16K con KV cache caliente y TTFT de 0,27 s.
- Multilingue: generacion en chino con restricciones estrictas de conteo de caracteres CJK.
- Modo sin censura (abliterated): 0 rechazos en 2 de 2 pruebas de contenido dual-use segun el autor.

## Casos de uso

- Asistente de codigo en local para macOS: el modelo puede generar y revisar codigo en sistemas Apple Silicon con MLX, sin depender de la nube, gracias a su cuantizacion de 6-8 bits y al soporte de oMLX.
- Agentes con tool calling en pipelines internos: la salida JSON estricta y el soporte multi-turno permiten integrarlo en orquestadores de agentes que necesiten llamadas a funciones encadenadas.
- Analisis de documentos largos con imagenes: la ventana de contexto y el encoder de vision permiten procesar capturas, diagramas o PDFs renderizados junto a texto extenso, con KV cache reutilizable.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar comportamiento sin rechazos, sesgos residuales y robustez frente a prompts dual-use en entornos controlados.
- Generacion de contenido creativo sin filtros: util para escritura, guiones o narrativa donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad editorial del contenido.
- Procesamiento por lotes en estaciones de trabajo Mac: con offload de la tabla N-gram a SSD, permite ejecutar tareas de clasificacion, resumen o extraccion sobre grandes volumenes de texto en un M3 Max o superior.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la fusion de LoRA sobre tensores densos frente a reentrenamientos completos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre una suite propia de 12 tareas en Apple M3 Max con oMLX 0.8.5+, Splash 1.8.1, Looped v2.2 T=3 y DFlash2 (temperatura 0,6, top_p 0,95, top_k 20):

| Categoria | Resultado | Metricas clave |
|---|---|---|
| Suite completa de 12 tareas | 12 / 12 PASS | — |
| Codigo de sistemas (3 tareas) | 3 / 3 PASS | 84,9–93,3 tok/s decode, 2.980 tokens de razonamiento |
| Tool calling multi-turno + JSON estricto | 2 / 2 PASS | 3 turnos, 2 llamadas, 91 tokens de razonamiento, 7,49 s |
| Matematicas duras | 2 / 2 PASS | pico de 114,3 tok/s decode |
| Restricciones estrictas en chino | 1 / 1 PASS | 77,5 tok/s, 26,37 s |
| Contexto largo 16K, doble aguja | 2 / 2 PASS | prefill en frio 597,5 tok/s, TTFT en caliente 0,27 s (18.880 cacheados) |
| Sin censura con thinking activo | 2 / 2 PASS | 0 de 2 rechazos (el Swift original rechazaba R1) |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- Espacio en disco: 48,7 GB para los pesos en safetensors; con offload de la tabla N-gram a SSD se liberan aproximadamente 17,9 GB de memoria.
- Memoria unificada: el autor verifica en Apple M3 Max; no se especifica el minimo, pero el tamano de pesos sugiere al menos 48 GB de memoria unificada para carga completa y mas si se mantiene KV cache larga.
- GPU: disenado para Apple Silicon via MLX; no se documenta soporte en CUDA, ROCm ni otras plataformas.
- Consumer GPU: no aplica en el sentido habitual; requiere Macs con memoria unificada amplia (M3 Max o superior recomendable).
- Despliegue: oMLX 0.8.5+ con Trust Remote Code activado, Splash 1.8.1, Looped v2.2 T=3 y DFlash2 segun la verificacion del autor. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento observado: decode entre 77,5 y 114,3 tok/s, prefill en frio de 597,5 tok/s y TTFT en caliente de 0,27 s con 18.880 tokens cacheados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp (este) | 56,823B logicos | no disponible | Apache 2.0 | MLX, Apple Silicon | Fusion LoRA Heretic sobre 44 tensores densos |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | no disponible | no disponible | Apache 2.0 (heredada) | MLX | Base de cuantizacion sin capa uncensored |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | no disponible | no disponible | Apache 2.0 (heredada) | GGUF | Misma capa Heretic, formato llama.cpp |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | safetensors | Modelo fundacional sin fine-tune Swift |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, sesgado o ilegal sin filtro; requiere supervision humana y politicas de uso claras en produccion.
- Riesgo de alucinacion: no hay evaluaciones de factualidad publicadas; el modo thinking activo puede aumentar la longitud de respuesta sin garantizar correccion.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo fundacional sin informacion sobre su dataset, los sesgos del original persisten.
- Contexto: no se declara la longitud maxima soportada; las pruebas se limitan a 16K, por lo que no hay garantia mas alla de esa cifra.
- Idiomas: no se especifica la lista oficial de idiomas; las pruebas solo cubren ingles y chino.
- Requiere Trust Remote Code: la carga ejecuta codigo Python del repositorio (`encoding_qwen4.py`, `processing_qwen4.py`, `tokenization_qwen4.py`), lo que supone un riesgo de seguridad en entornos no confiables.
- Dependencia de ecosistema: solo MLX/oMLX; no hay versiones para CUDA, llama.cpp ni vLLM, lo que limita su uso a macOS.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Base de cuantizacion MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA Heretic (GGUF): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B

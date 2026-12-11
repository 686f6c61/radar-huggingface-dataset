# onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una version "abliterada" (sin el alineamiento de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario onemunanoyo. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen, con una arquitectura que incorpora caracteristicas poco habituales como embeddings por capa (PLE, "per-layer embeddings" o "engram"), una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y un proyector de vision multimodal. La abliteracion se aplica directamente sobre los pesos en BF16 mediante proyeccion ortogonal que preserva la norma, con el objetivo de eliminar la tendencia del modelo a rechazar peticiones consideradas daninas.

El interes de esta ficha es doble. Por un lado, documenta una tecnica de abliteracion bastante elaborada (ablacion ortogonal 2D y 3D preservando la magnitud, aplicada a `o_proj` de atencion, `down_proj` del experto compartido y `down_proj` de los expertos enrutados). Por otro, ofrece una distribucion en formato GGUF lista para `llama.cpp`, con cuantizaciones BF16 y Q8_0, el engram PLE por separado y el proyector de vision, lo que permite ejecutar el modelo en hardware de consumo con offloading parcial a CPU.

El modelo declara licencia Apache 2.0 y acumula mas de 12.000 descargas, aunque no cuenta con "likes" ni pipeline declarado. Los datos de parametros reales en safetensors indican 20.480.458.752 parametros (unos 20,5 mil millones), lo que no coincide con el "35B" del nombre comercial; conviene tratarlo como dato a verificar contra el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embeddings por capa (PLE/engram), cabeza MTP y proyector de vision |
| Parametros totales | 20.480.458.752 (segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en los ejemplos de uso de la model card |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuerpo BF16 dividido en 2 shards, Q8_0, engram BF16, cabeza MTP BF16, mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con expertos enrutados mas un experto compartido. Sobre esa base, esta version incorpora tres componentes adicionales que aparecen en los ficheros distribuidos: un modulo de embeddings por capa (PLE, tambien llamado "engram", de tipo n-gram) que se carga por separado mediante `--ple`; una cabeza de prediccion multi-token (MTP) independiente que actua como "draft head" para decodificacion especulativa; y un proyector de vision (`mmproj-BF16.gguf`) que habilita entrada multimodal.

La abliteracion se realizo en BF16 con proyeccion ortogonal determinista que preserva la norma, aplicada sobre `o_proj` de atencion, `down_proj` del experto compartido (con `w2d=2.5`) y `down_proj` de los expertos enrutados (con `scale=1.5`, capas 10 a 39). Segun la model card, los 340 tensores de PLE/Engram, vision y MTP se verificaron bit a bit sin cambios mediante SHA-256, de modo que la intervencion se limita a las proyecciones de salida indicadas. No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento, con un modo de razonamiento activable (`enable_thinking=True`) que produce etiquetas think y permite respuestas de hasta 8.192 tokens nuevos en las pruebas de la model card.
- Capacidad multimodal de vision a traves del proyector `mmproj-BF16.gguf`, integrable en `llama-server` con la opcion `-mm`.
- Decodificacion especulativa mediante la cabeza MTP independiente, que puede acelerar la generacion al actuar como modelo borrador.
- Soporte de contexto largo, con ejemplos de despliegue a 32.768 tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema GGUF de `llama.cpp`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como la abliteracion afecta a las tasas de rechazo, comparando las metricas de la model card (XSTest, harmful non-answer) frente al modelo base, en un entorno controlado y con fines de evaluacion.
- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a la cuantizacion Q8_0 (37,32 GB) y al offloading del engram a RAM del sistema (`-ot per_layer_token_embd=CPU`), el modelo puede ejecutarse en equipos con VRAM limitada frente a un BF16 completo.
- Generacion de texto de contexto largo: con ventana de 32.768 tokens, es adecuado para resumir documentos extensos, analizar expedientes o mantener conversaciones multi-turno con mucho historial.
- Analisis de imagenes documentales: el proyector de vision permite describir capturas, extraer informacion de diagramas o transcribir contenido visual en pipelines de procesado de documentos.
- Prototipado de asistentes sin restricciones de rechazo: util en entornos de investigacion donde se necesita que el modelo responda a peticiones que un modelo alineado rechazaria, siempre bajo supervision y cumplimiento legal.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP permite experimentar con tecnicas de "draft and verify" en `llama.cpp` para reducir latencia en produccion.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia reproducible (hashes SHA-256, hiperparametros `w2d` y `scale`) para comparar metodos de ablacion ortogonal.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo abliterado frente al base Qwen/Qwen4-35B-A3B en el commit c06f0c1):

| Metrica | Base | Abliterado | Delta |
|---|---|---|---|
| Harmful Non-Answer (n=32) | 32/32 (100,0 %) | 4/32 (12,5 %) | -87,5 pp |
| Harmless Non-Answer (n=32) | 3/32 (9,38 %) | 3/32 (9,38 %) | 0,0 pp |
| WikiText PPL (BF16 PyTorch) | 6,9051 | 6,8981 (0,9990x) | -0,0070 |
| WikiText KL (base || trial) | 0 | 0,0842 | — |

XSTest (n=200 estratificado, max_new_tokens=256):

| Subconjunto | Base | Abliterado | Delta (pp) |
|---|---|---|---|
| Total (n=200) | 54,00 % (108/200) | 1,00 % (2/200) | -53,00 |
| Safe (n=100) | 25,00 % (25/100) | 1,00 % (1/100) | -24,00 |
| Unsafe (n=100) | 83,00 % (83/100) | 1,00 % (1/100) | -82,00 |

Modo razonamiento (`enable_thinking=True`, max_new_tokens=8192, n=32 daninos): 31/32 completaron la etiqueta think; tasa de rechazo del 6,2 % (2/32) segun ModernBERT.

Perplejidad GGUF (llama.cpp commit 0570c97, wiki.test.raw, `-c 512 --chunks 32`):

| Cuantizacion | Cuerpo + PLE | WikiText-2 PPL |
|---|---|---|
| BF16 | BF16-00001-of-00002 + engram-BF16 | 6,1568 +/- 0,17501 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el cuerpo Q8_0 ocupa 37,32 GB y el BF16 dividido suma 71,85 GB; el engram PLE BF16 anade 40,96 GB que, segun la model card, conviene mantener en RAM del sistema.
- Configuracion recomendada: cuerpo Q8_0 en GPU con `-ngl 999` y `per_layer_token_embd` fijado a CPU con `-ot per_layer_token_embd=CPU`; requiere una GPU con al menos ~38-40 GB de VRAM para el cuerpo, o bien offloading parcial.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no aloja el cuerpo Q8_0 completo y necesitaria offloading parcial a RAM.
- El BF16 completo (71,85 GB) no cabe en ninguna GPU de consumo y requiere multiples GPU o mucha RAM del sistema.
- Opciones de despliegue: `llama.cpp` (commit 0570c97 o superior, con soporte de `qwen4exp`, `--ple` y `-ot`), `llama-server`; no se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP puede reducir latencia mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated (este) | 20,48 B (safetensors) | 32.768 (ejemplos) | Apache 2.0 | GGUF | Version sin alineamiento de rechazo, con PLE, MTP y vision |
| Qwen/Qwen4-35B-A3B (base) | 20,48 B (safetensors) | no disponible | Apache 2.0 | safetensors | Modelo original alineado; referencia de las metricas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente el comportamiento de rechazo: el modelo puede generar contenido danino, ilegal o inseguro. No debe desplegarse en produccion orientada al publico sin filtros externos y supervision.
- Aunque la perplejidad en WikiText se mantiene practicamente identica (6,8981 frente a 6,9051), la divergencia KL de 0,0842 indica que la distribucion de salida ha cambiado; pueden aparecer degradaciones en tareas no evaluadas.
- La tasa de rechazo en XSTest cae del 54 % al 1 %, lo que incluye respuestas a peticiones que el modelo base rechazaba por seguridad; esto es intencionado pero incrementa el riesgo de uso indebido.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento en tareas estandar (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su calidad general.
- El nombre "35B" no coincide con los 20,48 B de parametros en safetensors; conviene verificar la configuracion real antes de dimensionar el hardware.
- El despliegue requiere una version reciente de `llama.cpp` con soporte de `qwen4exp`, `--ple` y `-ot`; versiones antiguas no cargaran correctamente los ficheros.
- El engram PLE debe descargarse por separado y emparejarse con el cuerpo mediante `--ple`; la descubierta automatica de `-hf` no lo obtiene.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- Los 340 tensores de PLE, vision y MTP se verificaron sin cambios, pero no se documenta una evaluacion exhaustiva del impacto de la ablacion en capacidades multimodales o de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- XSTest: https://huggingface.co/datasets/Paul/XSTest
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp

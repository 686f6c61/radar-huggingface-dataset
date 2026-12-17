# p0ny/tiger-mixed-ime

## Resumen

Tiger Mixed IME es un conjunto de artefactos precompilados para el motor de método de entrada (IME) `tiger-mixed-ime`, escrito en Rust seguro (`#![forbid(unsafe_code)]`) y orientado a la entrada mixta de codigos Tiger 2/3/4 y texto en ingles sin cambio de modo. El repositorio `p0ny/tiger-mixed-ime` distribuye dos familias de binarios: modelos de lenguaje de 5-gramas de etapa 1 (`TGRLM06`, `TGRLM05`, `TGRLM04`) y rerankers neuronales cuantizados de etapa 2 (`TGRNN03`, `TGRNN02`, `TGRNN01`) derivados de la familia Qwen3.

La relevancia tecnica del proyecto reside en su enfoque de inferencia en el dispositivo: los rerankers `TGRNN03` emplean arquitecturas compactas (10 capas con `d=512` y 20 capas con `d=1024`), cuantizacion int4 por grupos, transformadas WHT-128 y kernels SIMD multiarquitectura (`Tile4x128`), con latencias de cola declaradas de 0,132 ms p99 en modo asincrono. El paquete completo mas pequeno ocupa 44,21 MiB, lo que permite despliegue en movil y WebAssembly.

No se trata de un modelo de proposito general para generacion de texto abierta, sino de un componente especializado de decodificacion y reranking para IME, con soporte declarado de chino y ingles y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compacto (familia Qwen3 destilada) para `TGRNN03`/`TGRNN02`; trie succincto de contexto inverso para los 5-gramas `TGRLM06` |
| Parametros totales | No disponible de forma explicita; el artefacto mayor (`tgrnn03-20l`) pesa 152,15 MB en disco con cuantizacion int4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int4 por grupos de 64 (`Group-64 4-bit` affine), `e4_l4`, `Tile4x128` con `s4+f16`, `WHT-128`; calibracion QAT (`SOUP-50`, `SOUP-70QAT`) |
| Idiomas soportados | Chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios propietarios `.tgrnn` (reranker neuronal) y `.bin` (trie de 5-gramas); no se distribuyen safetensors ni GGUF |

Dimensiones internas declaradas por variante:

| Variante | Capas | d_model | Cabezas Q/KV | d_ff | Vocabulario | Tamano |
|---|---:|---:|---|---:|---:|---:|
| `tgrnn03-10l` | 10 | 512 | 8Q/4KV (head_dim 64) | 1536 | 24.576 (BPE CJK-first) | 23,76 MB |
| `tgrnn03-20l` | 20 | 1024 | 16Q/8KV (head_dim 128) | 2048 (SwiGLU podado) | 32.768 (BPE CJK-first) | 152,15 MB |
| `tgrnn02-8l-v3` | 8 | 512 | 8h/4kv (head_dim 64) | 1536 | 16.384 (BPE Qwen3) | 21,21 MB |
| `tgrnn02-10l` | 10 | 512 | 8h/4kv (head_dim 64) | 1536 | 16.384 | 25,15 MB |
| `tgrnn02-16l-768` | 16 | 768 | 12h/4kv (head_dim 64) | 2304 | 16.384 | 76,99 MB |

## Arquitectura y entrenamiento

Los rerankers `TGRNN03` y `TGRNN02` son transformadores decoder-only destilados de la familia Qwen3. `TGRNN03` incorpora `Tile4x128` con precision mixta `s4+f16` sobre SIMD multiarquitectura, transformada de Walsh-Hadamard de tamano 128 (`WHT-128`) y calculo exacto de la constante de particion en streaming por lotes (`log Z_t`), lo que elimina aproximaciones tipo SNLM. `TGRNN02` usa cuantizacion `e4_l4` con embeddings atados en int4 por grupos de 64 (`FLAG_EMB_INT4_G64`), normalizacion QK y el mismo esquema de `log Z_t` exacto.

El entrenamiento combina destilacion desde profesores de mayor tamano (`Qwen3-0.6B-Base`, `Qwen3-8B-Base` y `Qwen3-14B-Base`), proyeccion de subespacios emparejados con alineacion RoPE para GQA, poda estructural BI (por ejemplo, 2 de 10 capas en `8l-v3`), cura posterior y calibracion mediante QAT en lattice con mezcla de profesores especialistas y LLM. La calibracion se realizo con validacion cruzada 5-fold sobre cuatro regimenes y 2.943 filas conjuntas de desarrollo y validacion. Los 5-gramas `TGRLM06` se construyen como tries succinctos de historial inverso con rango `G_2`, cierre de bigramas del 100 % y vocabulario extendido adaptativo de 19.500 simbolos.

## Capacidades

- Reranking neuronal de candidatos de entrada para IME de frase completa, con combinacion de codigos Tiger 2/3/4 y texto en ingles sin cambio de modo.
- Modelado de lenguaje de 5-gramas para puntuacion y desambiguacion de candidatos.
- Inferencia en el dispositivo con latencia de cola declarada de 0,132 ms p99 en modo asincrono para el par compacto.
- Soporte declarado de chino e ingles (los binarios `tgrnn02-16l-768` indican 100,00 % en chino e ingles integrados).
- Ejecucion en WebAssembly y entornos moviles gracias al tamano reducido de los artefactos.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente.

## Casos de uso

- Integracion en un IME de escritorio en Rust: el motor `tiger-mixed-ime` carga los binarios desde `data/` mediante `Engine::load_from_dir`, que monta automaticamente `tiger-fivegram-tgrlm06-max.bin` y `tiger-qwen3-tgrnn03-10l.tgrnn` como configuracion por defecto.
- IME movil o WebAssembly: el par `tgrlm06-21m` + `tgrnn03-10l` ocupa 44,21 MiB y mantiene 98,91 % en el conjunto estandar y 92,67 % en el regimen 2code, adecuado para dispositivos con memoria limitada.
- Entrada mixta de codigos Tiger en chino con palabras en ingles intercaladas: el reranker de etapa 2 puntua frases completas y evita el cambio manual de modo de entrada.
- Escritorio de alta precision: el par `tgrlm06-max` + `tgrnn03-20l` ocupa 171,98 MiB y alcanza 99,60 % estandar, 95,74 % en 2code y 96,44 % con contexto, con una aceleracion declarada de 4,4x a 9,6x frente a `TGRNN02-0.6B-28L`.
- Despliegue con techo de precision: el par `trie98m` + `tgrnn03-20l` (241,95 MiB) reporta 99,50 % estandar, 96,44 % en 2code y 97,13 % con contexto, sin regresiones (+82/-0).
- Evaluacion e investigacion de cuantizacion: los artefactos sirven como referencia reproducible para estudiar QAT en lattice, destilacion Minitron y cuantizacion int4 por grupos en modelos de menos de 200 MB.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas internas del IME, no benchmarks academicos estandar. Se reproducen tal cual:

| Configuracion | Tamano combinado | Estandar | 2code | Contexto | Notas |
|---|---:|---:|---:|---:|---|
| `tgrlm06-max` + `tgrnn03-10l` | 49,54 MiB | 98,91 % | 93,27 % | 93,86 % | `fast_p99` asincrono 0,132 ms |
| `tgrlm06-21m` + `tgrnn03-10l` | 44,21 MiB | 98,91 % | 92,67 % | 93,37 % | Movil / WebAssembly |
| `tgrlm06-max` + `tgrnn03-20l` | 171,98 MiB | 99,60 % | 95,74 % | 96,44 % | 4,4x-9,6x mas rapido que `0.6B-28L` |
| `trie98m` + `tgrnn03-20l` | 241,95 MiB | 99,50 % | 96,44 % | 97,13 % | +82/-0 regresiones |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el mayor artefacto individual pesa 152,15 MB, por lo que la huella de memoria es inferior a 1 GB en todos los casos.
- GPU recomendadas: no se especifican; la inferencia es compatible con CPU mediante SIMD multiarquitectura (`Tile4x128`).
- Cabe en cualquier GPU consumer actual y en dispositivos moviles; el par compacto de 44,21 MiB esta pensado para WebAssembly.
- Opciones de despliegue: el motor Rust `tiger-mixed-ime` con `Engine::load_from_dir`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que los formatos `.tgrnn` y `.bin` son propietarios.
- Latencia: `fast_p99` asincrono de 0,132 ms para el par compacto; el par de 20 capas reporta 4,4x-9,6x menos latencia que `TGRNN02-0.6B-28L`. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Tiger Mixed IME (`tgrnn03-20l`) | No disponible (152,15 MB en disco) | No disponible | 99,60 % estandar / 95,74 % 2code | Apache 2.0 | `.tgrnn` propietario |
| `TGRNN02-0.6B-28L` (referencia interna) | 0,6 B | No disponible | Inferior segun la model card; 2,04x mas grande | No disponible | `.tgrnn` |
| `Qwen3-0.6B-Base` (profesor) | 0,6 B | No disponible | No disponible | Apache 2.0 | safetensors |
| `Qwen3-8B-Base` (profesor) | 8 B | No disponible | No disponible | Apache 2.0 | safetensors |

La comparativa con modelos de IME de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en IME de codigos Tiger y texto chino/ingles; no es adecuado para generacion de texto abierta ni para tareas generales de razonamiento.
- Solo se declaran los idiomas `zh` y `en`; no hay soporte verificado de otros idiomas.
- Los formatos `.tgrnn` y `.bin` son propietarios y requieren el motor `tiger-mixed-ime`; no son cargables directamente en vLLM, llama.cpp u Ollama.
- Las metricas publicadas son internas del proyecto (porcentajes de acierto en conjuntos propios) y no equivalen a benchmarks academicos comparables.
- La cuantizacion int4 por grupos y la poda estructural pueden introducir degradacion en entradas fuera de la distribucion de calibracion; la model card reporta calibracion 5-fold sobre 2.943 filas, pero no se detalla la cobertura fuera de dominio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero los artefactos derivados de Qwen3 deben respetar tambien las condiciones de los modelos base utilizados en la destilacion.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion libre, pero el reranker puede puntuar incorrectamente candidatos ambiguos fuera de los regimenes calibrados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/p0ny/tiger-mixed-ime
- Proyecto `tiger-mixed-ime` en GitHub: https://github.com/RainbowDashy/tiger-mixed-ime
- Familia Qwen3 (modelo base de la destilacion): no se proporciona enlace en la informacion disponible.
- Paper, blog o demo adicionales: no disponible.

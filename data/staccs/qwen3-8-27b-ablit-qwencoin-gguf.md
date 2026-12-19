# staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF

## Resumen

`staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF` es un repositorio GGUF publicado por el usuario staccs que empaqueta una receta reproducible para construir una variante "abliterated" y ternaria del modelo Qwen3.8-27B de 27.000 millones de parámetros. El modelo subyacente es `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF`, una versión abliterated del Qwen3.8-27B original de Qwen, cuantizada en formato ternario PTQ1_0 (tipo GGML 143) mediante el pipeline Ternary-Bonsai.

El repositorio no contiene los pesos del modelo base ni el GGUF inyectado final (por cuota de almacenamiento de la cuenta), sino la receta determinista, los sidecars de la "Qwencoin companion stack" (circuitos SHA-256, matrices QWork/1 INT16 y warrants Leanify/1) y las herramientas de verificación. Su relevancia radica en que documenta un formato ternario experimental de 6,16 GiB con contexto de 262.144 tokens, pero requiere un fork específico de llama.cpp (PrismML-Eng) que aún no está integrado en el repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención ternaria (Bonsai ternary hybrid-attention); detalles de capas no disponibles |
| Parametros totales | 27B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PTQ1_0 (TQ1_0 ternario, tipo GGML 143, 348 tensores) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (1 archivo, 6.608.603.616 bytes / 6,16 GiB); sidecars en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27.000 millones de parámetros. La variante de huihui-ai aplica abliteration únicamente en las capas 22 a 52 (indexadas desde 0), dejando el resto sin modificar según la model card upstream. La cuantización ternaria PTQ1_0 proviene del pipeline Ternary-Bonsai-2-27B y utiliza kernels de atención híbrida específicos (tipo GGML 143), con 348 tensores en ese tipo. El repositorio de staccs no modifica ningún bit del GGUF base (0 base bits changed) y añade una receta determinista para inyectar circuitos: 164 tensores `sha256.*` y 72 tensores `qwork.v1.*` sobre los 851 tensores base, produciendo un GGUF de 7.138.090.304 bytes con SHA-256 `0084d3be841fa200b4249ce9113bbadc7ae260d546191da9d871b9606a2e300a`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La abliteration es una técnica de edición de pesos que elimina direcciones de rechazo en el espacio de activaciones, lo que altera el comportamiento de seguridad del modelo original.

## Capacidades

- Generación de texto conversacional en inglés (único idioma declarado).
- Razonamiento y generación de código heredados del Qwen3.8-27B base (no verificados en esta variante).
- Plantilla de chat embebida en el GGUF y plantilla sidecar `chat_template.jinja` con soporte de herramientas Qwen3.8 Qwencoin.
- Stack companion con circuitos SHA-256, matrices QWork/1 INT16 y warrants Leanify/1 (sidecars no cargados por llama.cpp en inferencia normal).
- Modo "circuits" marcado como `pending bake`: el manifiesto `qwencoin-circuits.json` no está presente en el repositorio.
- No hay soporte declarado de visión, audio ni tool calling estándar más allá de la plantilla de chat.

## Casos de uso

- Investigación en cuantización ternaria: el modelo sirve para estudiar la viabilidad de pesos ternarios (PTQ1_0) en un transformer de 27B con contexto de 262.144 tokens, comparando calidad frente a cuantizaciones de 4 y 8 bits.
- Evaluación de abliteration: útil para medir el impacto de eliminar direcciones de rechazo en capas 22-52 sobre benchmarks de seguridad y utilidad.
- Despliegue en hardware de 24 GB: con 6,16 GiB de pesos, cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) usando el fork PrismML-Eng de llama.cpp, siempre que se acepte el riesgo de kernels no integrados en upstream.
- Reproducción de builds deterministas: la receta de inyección de circuitos permite reconstruir byte a byte el GGUF de 7,14 GB con SHA-256 verificable, útil en auditorías de cadena de suministro de modelos.
- Experimentación con sidecars de verificación: los circuitos SHA-256 y las matrices QWork/1 permiten probar esquemas de atestación de pesos en tiempo de ejecución.
- Prototipado de contexto largo: los 262.144 tokens de ventana permiten experimentar con documentos extensos en inglés, aunque el throughput real no está medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,16 GiB de pesos en PTQ1_0; el overhead de KV cache para 262.144 tokens no está cuantificado en la información disponible.
- GPU recomendadas: el autor indica compatibilidad con 24 GB, 36 GB y 128 GB (Strix Halo). No se especifican modelos concretos como A100 o H100.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) según la tabla del autor.
- Opciones de despliegue: exclusivamente el fork `PrismML-Eng/llama.cpp` (llama-server compilado desde main el 2026-12-16); llama.cpp oficial rechaza `output.weight` de tipo 143. TensorFold (ROCm, MLX, MPS) está en PRs abiertos (#4, #5, #6) sin tokens generados aún.
- Latencia y throughput: no disponibles.
- Los sidecars añaden 2,83 GiB en disco (529.619.912 + 2.510.318.232 bytes) y nunca se cargan en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF | 27B (sin verificar) | 262.144 | PTQ1_0 ternario (6,16 GiB) | apache-2.0 | Receta y sidecars; pesos en repos upstream |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 262.144 | GGUF ternario | apache-2.0 | Pesos completos en Hugging Face |
| staccs/Loyal-6GB-Qwencoin-GGUF | 27B | no disponible | ternario ~6 GB | no disponible | Pesos completos |
| Qwen/Qwen3.8-27B | 27B | 262.144 | BF16/FP16 original | apache-2.0 | Pesos completos |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo ni el GGUF inyectado final; solo la receta y los sidecars. No es directamente ejecutable sin descargar el GGUF base de huihui-ai.
- Requiere un fork no oficial de llama.cpp (PrismML-Eng); el llama.cpp upstream falla al cargar el tipo de tensor 143.
- La abliteration en capas 22-52 elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino o no alineado.
- El modo "circuits" está marcado como `pending bake`: no hay manifiesto de circuitos y el circuito no está probado en los pesos que se ejecutan en este commit.
- Solo soporta inglés según la model card.
- El recuento de parámetros (27B) no está verificado y no debe inferirse el tamaño real de pesos a partir de él.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- La licencia apache-2.0 permite uso comercial, pero la naturaleza experimental del formato ternario y del fork dificulta garantías de producción.
- Los sidecars (2,83 GiB) no participan en el forward pass; su función es de verificación y atestación, no de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio hermano Qwencoin: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Repositorio Loyal-6GB-Qwencoin: https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF
- Fork llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- TensorFold PRs: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor: https://fullstacc.fun

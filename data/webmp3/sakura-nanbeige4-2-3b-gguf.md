# webmp3/Sakura-Nanbeige4.2-3B-GGUF

## Resumen
Sakura-Nanbeige4.2-3B-GGUF es una cuantización comunitaria en formato GGUF del modelo Nanbeige4.2-3B, un modelo de lenguaje compacto orientado a razonamiento y agentes desarrollado por Nanbeige LLM Lab. El repositorio, publicado por webmp3 dentro de la línea Sakura, ofrece dos archivos GGUF de distinto tamaño construidos mediante una asignación de bits por tensor guiada por sensibilidad medida con divergencia KL real, en lugar de reglas fijas.

El modelo base tiene aproximadamente 4.169.800.704 parámetros (etiquetado como 3B/4.2B por el autor) y una arquitectura particular: 22 capas que se ejecutan dos veces en bucle, con soporte para inglés y chino. La relevancia de esta publicación radica en que permite ejecutar el modelo en llama.cpp con presupuestos de memoria ajustados (1,65 GiB o 2,38 GiB) manteniendo una divergencia KL entre un 5 % y un 17 % inferior a las recetas por defecto de llama.cpp a tamaños equivalentes.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio está pensado para despliegue local con llama.cpp en versiones que soporten la arquitectura `nanbeige` (b11259 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 22 capas ejecutadas en dos bucles (arquitectura nanbeige en llama.cpp) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, Q3_K, IQ3_XXS, Q4_K (archivo de 1,65 GiB); Q5_K, IQ4_XS, Q4_K, Q6_K (archivo de 2,38 GiB) |
| Idiomas soportados | Inglés y chino (según la model card del base); no se listan códigos de idioma en el Hub |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: 1,65 GiB a 3,40 bpw y 2,38 GiB a 4,89 bpw) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.2-3B emplea una arquitectura transformer de 22 capas que se ejecutan en dos bucles, lo que implica que el número de capas efectivas es mayor que el número de capas almacenadas. El conteo de bucles está guardado en los metadatos GGUF y requiere una build de llama.cpp con soporte para la arquitectura `nanbeige`. Los parámetros totales registrados en el Hub son 4.169.800.704, aunque la nomenclatura del autor lo etiqueta como 4.2B/3B.

La cuantización se realizó a partir de los pesos BF16 originales convertidos con `convert_hf_to_gguf.py`. Se generó una importance matrix con `llama-imatrix` sobre 96 chunks de 512 tokens en una mezcla de alemán, inglés y texto de calibración público. Cada matriz de pesos grande se cuantizó una vez por cada tipo candidato (Q2_K, IQ2_S, IQ3_XXS, IQ3_S, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) y se midió un factor de sensibilidad por grupo de tensores mediante divergencia KL real, moviendo cada grupo a un tipo de menor precisión y comparando el impacto. Finalmente, una asignación exacta de presupuesto de bytes (problema de mochila múltiple) eligió un tipo por matriz para cada tamaño objetivo, ensamblando el modelo final a partir de los tensores ya cuantizados sin recuantizar. Las normas, tensores pequeños y capas de multi-token-prediction se mantienen en alta precisión.

## Capacidades
- Generación de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y comportamiento de agente según la model card del modelo base.
- Capacidad multilingüe limitada a inglés y chino según la información disponible del base; el autor también reportó evaluación sobre alemán como texto de calibración, pero no como español.
- No se documentan capacidades de visión, audio ni tool calling en la información proporcionada.
- No se documenta un modo "thinking" explícito en la información disponible; si la model card del base lo incluyera, esta ficha no dispone de ese dato.

## Casos de uso
- Ejecución local en equipos con poca VRAM: los dos archivos GGUF permiten desplegar el modelo en GPUs consumer o en CPU mediante llama.cpp, eligiendo 1,65 GiB o 2,38 GiB según el presupuesto de memoria disponible.
- Prototipado de agentes conversacionales en inglés o chino: el modelo base está orientado a razonamiento y agentes, por lo que es adecuado para validar flujos multi-turno antes de usar modelos mayores.
- Integración en aplicaciones de escritorio con llama.cpp: al ser GGUF estándar y usar tipos ggml convencionales, los archivos funcionan en builds stock de llama.cpp (b11259 o superior con arquitectura `nanbeige`).
- Evaluación comparativa de técnicas de cuantización: la publicación incluye tablas detalladas de KLD y perplejidad frente a recetas por defecto, útil para investigadores que comparan métodos de asignación de bits.
- Inferencia CPU-only en servidores sin GPU: con 1,65 GiB y 2,38 GiB de pesos, el modelo es viable en entornos con RAM moderada mediante llama.cpp en CPU.
- Experimentación con arquitecturas de bucle recurrente: la estructura de 22 capas ejecutadas dos veces resulta interesante para estudiar modelos con parámetros compartidos en bucle.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor publica exclusivamente métricas de fidelidad de cuantización (divergencia KL y perplejidad frente al modelo BF16 de referencia) sobre textos retenidos en alemán, inglés, código y enciclopedia:

| Cuantización | Origen | Tamano | KLD de | KLD en | KLD dev | KLD wiki | PPL de | Mismo top token (media) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Sakura-Nanbeige4.2-3B-1.66GiB.gguf | Este repositorio | 1,66 GiB | 0,3776 | 0,2101 | 0,1704 | 0,6095 | 5,108 | 81,7 % |
| IQ3_XXS | llama.cpp por defecto (misma imatrix) | 1,66 GiB | 0,4899 | 0,2390 | 0,1979 | 0,7472 | 5,073 | 80,5 % |
| IQ4_XS | llama.cpp por defecto (misma imatrix) | 2,21 GiB | 0,1348 | 0,0437 | 0,0345 | 0,1762 | 4,176 | 91,1 % |
| Sakura-Nanbeige4.2-3B-2.38GiB.gguf | Este repositorio | 2,38 GiB | 0,0969 | 0,0357 | 0,0518 | 0,1412 | 4,151 | 91,7 % |
| Q4_K_M | llama.cpp por defecto (misma imatrix) | 2,40 GiB | 0,0951 | 0,0437 | 0,0558 | 0,1382 | 4,165 | 91,8 % |

Referencia BF16: PPL de 3,938 (de), 2,314 (en), 2,134 (dev), 23,541 (wiki). La medición cubre 12 chunks de 512 tokens por texto.

## Requisitos de hardware
- Memoria para inferencia: aproximadamente 1,65 GiB de pesos para el archivo pequeño y 2,38 GiB para el grande, más overhead de contexto KV.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con ≥3-4 GB de VRAM puede alojar el archivo pequeño y ≥4-5 GB el grande, además de ejecución en CPU.
- Cabe en GPUs consumer: sí, por tamaño de pesos (GTX 1060 6 GB, RTX 3050, RTX 4060, etc.); no hay confirmación oficial de compatibilidad específica.
- Opciones de despliegue: llama.cpp (requiere build con soporte `nanbeige`, oficial b11259 o superior). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Nanbeige4.2-3B-1.66GiB (este repo) | ~4,17B | no disponible | KLD media 17 % inferior a IQ3_XXS a igual tamaño | Apache-2.0 | Hugging Face (GGUF) |
| Sakura-Nanbeige4.2-3B-2.38GiB (este repo) | ~4,17B | no disponible | KLD media 5 % inferior a Q4_K_M a tamaño ligeramente menor | Apache-2.0 | Hugging Face (GGUF) |
| Nanbeige/Nanbeige4.2-3B (BF16 original) | ~4,17B | no disponible | Referencia BF16 (PPL de 3,938 en alemán, 2,314 en inglés) | Apache-2.0 | Hugging Face (Safetensors) |
| IQ3_XXS por defecto de llama.cpp | ~4,17B cuantizado | no disponible | Baseline, KLD superior a Sakura 1,66 GiB | Apache-2.0 (heredada) | Generable localmente |
| Q4_K_M por defecto de llama.cpp | ~4,17B cuantizado | no disponible | Baseline, KLD ligeramente inferior en alemán y wiki, superior en inglés | Apache-2.0 (heredada) | Generable localmente |

No se dispone de comparativas frente a otros modelos de la misma categoría (3B-4B) porque la información proporcionada no incluye esos datos.

## Limitaciones y advertencias
- La evaluación se limita a divergencia KL y perplejidad sobre textos cortos retenidos; no hay mediciones de benchmarks de tareas, por lo que el mejor KLD no garantiza mejor calidad funcional.
- La cuantización siempre introduce pérdida de calidad; el archivo pequeño (1,65 GiB) presenta pérdidas visibles según el propio autor.
- Los archivos se asignaron con la mejor de dos ejecuciones de calibración (alemán + inglés, o código + inglés), lo que puede introducir sesgo hacia esos dominios.
- El modelo base ejecuta 22 capas en dos bucles: requiere una build de llama.cpp con soporte para la arquitectura `nanbeige` (b11259 o superior); builds anteriores no cargan el modelo.
- No se publican elecciones por tensor ni detalles completos del proceso de asignación, lo que limita la reproducibilidad exacta.
- Idiomas soportados oficialmente: inglés y chino; no hay soporte declarado de español.
- No se han detectado restricciones adicionales a Apache-2.0 en la información disponible; verificar términos del modelo base para uso comercial.
- La cuantización es comunitaria, no oficial de Nanbeige LLM Lab.

## Enlaces
- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Nanbeige4.2-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Colección Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2

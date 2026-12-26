# netprojects/Swift-Bonsai-2-27B-MLX-1.75bit

## Resumen
Swift-Bonsai-2-27B-MLX-1.75bit es un repack cuantizado a 1,75 bits del modelo Swift Bonsai 2 27B de UkisAI, a su vez un ajuste fino del Ternary Bonsai 2 27B de Prism ML. Lo publica netprojects (Paris Michalas) para Macs con Apple Silicon, con el objetivo de reducir el peso en disco y memoria del modelo sin perder calidad. El texto ocupa 6,07 GB frente a los 7,21 GB del GGUF 2-bit original, y la parte de visión añade 0,92 GB.

El repack mantiene exactamente los pesos ternarios del original (-1, 0 o +1 multiplicados por una escala compartida cada 128 pesos), pero empaqueta cinco pesos por byte en lugar de cuatro, lo que da 1,75 bits por peso (escalas incluidas). Según el autor, no hay recuantización: cada capa empaquetada se comparó valor a valor con el origen y no se encontró ninguna diferencia, por lo que las métricas de calidad del modelo original aplican sin cambios.

Es relevante ahora porque permite ejecutar un modelo de razonamiento multimodal de 27B en memoria unificada de Apple Silicon con un consumo de memoria considerablemente menor, a través de `mlx-ternary-pack` o `mlx-lm`, y porque el ajuste de UkisAI reduce el número de tokens de pensamiento en tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Bonsai 2 de Prism ML), pesos ternarios con escala compartida, multimodal (texto e imagen) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; nombre comercial: 27B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,75 bits (5 pesos por byte + escala); modo "fast" descomprime a 2 bits en carga |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, empaquetado ternario `mlx-ternary-pack`) |

## Arquitectura y entrenamiento
El modelo base es Ternary Bonsai 2 27B de Prism ML, un transformer con pesos ternarios cuantizados (valores -1, 0 o +1 con una escala compartida por cada 128 pesos). UkisAI publicó un ajuste fino de ese modelo orientado a reducir los tokens de razonamiento, y netprojects lo ha reempaquetado para MLX con un esquema de 1,75 bits por peso. La parte de visión y el tokenizador proceden sin cambios del build MLX de Bonsai 2 27B de PrismML.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El detalle técnico verificable del repack es el siguiente: los tensores se leyeron de `Swift-Bonsai-2-PQ2_0.gguf` (revisión `cfe7caff`) y se compararon bit a bit con el original, con 0 diferencias; el resultado ocupa 6,07 GB para el modelo de texto y 0,92 GB para la parte de visión. El autor ofrece dos modos de ejecución: "small" (por defecto, pesos empaquetados en memoria, 43 tok/s, 6,1 GB) y "fast" (descomprime a 2 bits al cargar, 44 tok/s, 7,7 GB, texto idéntico al original). Las mediciones se hicieron en un MacBook Pro M5 Max con MLX 0.33 y mlx-lm 0.32.2, con decodificación greedy tras un prompt de 2.048 tokens y mediana de tres ejecuciones.

## Capacidades
- Generación de texto y razonamiento, con modo de pensamiento basado en etiquetas think.
- Ajuste específico para reducir tokens de razonamiento: en GPQA-Diamond, según UkisAI, 39,8% menos tokens de pensamiento en la mediana y 19,0% en la media, con puntuación sin cambios (84,34% frente a 84,18%) en una versión anterior del ajuste.
- Razonamiento matemático: en AIME 2025 la versión actual obtuvo 93,33% frente a 92,00% del modelo de referencia, usando algo más de tokens.
- Entrada de imagen (pipeline image-text-to-text): descripción de imágenes y preguntas sobre imágenes mediante `vlm-generate`.
- Conversacional multirrondo (etiqueta conversational).
- Multilingüe limitado: solo inglés (`en`).
- No consta soporte de tool calling, agentes ni audio en la información disponible.

## Casos de uso
- Razonamiento local en Mac: ejecutar un modelo de 27B con modo de pensamiento en un MacBook con Apple Silicon ocupando 6,1 GB de memoria, útil para prototipos y pruebas sin GPU dedicada.
- Descripción y análisis de imágenes: mediante la parte de visión (0,92 GB adicionales) se pueden generar descripciones o responder preguntas sobre una imagen enviada al servidor compatible con OpenAI que expone `mlx-ternary-pack server`.
- Asistente de desarrollo con servidor local: el comando `server` ofrece una API compatible con OpenAI en el puerto 8080, lo que permite conectarlo a clientes existentes para generación de código y consultas técnicas en inglés.
- Experimentación con cuantización ternaria: sirve como banco de pruebas para investigadores que quieran estudiar el impacto de formatos de 2 bits frente a 1,75 bits sin recuantizar, comparando los modos "small" y "fast".
- Evaluación de eficiencia de razonamiento: el ajuste de UkisAI reduce tokens de pensamiento en tareas como GPQA-Diamond, por lo que es adecuado para comparar coste de pensamiento frente a precisión en bancos de razonamiento.
- Procesamiento de documentos con texto e imágenes en inglés: entrada image-text-to-text y contexto conversacional permiten resumir o extraer información de capturas y figuras en flujos de trabajo de oficina locales.

## Benchmarks y rendimiento

| Benchmark | Swift-Bonsai-2 (tune de UkisAI) | Referencia |
|---|---|---|
| GPQA-Diamond (versión anterior del ajuste) | 84,34% | 84,18% |
| AIME 2025 (versión actual) | 93,33% | 92,00% |
| Tokens de pensamiento GPQA-Diamond (mediana) | -39,8% | — |
| Tokens de pensamiento GPQA-Diamond (media) | -19,0% | — |
| Decodificación (M5 Max, modo small) | 43 tok/s | — |
| Decodificación (M5 Max, modo fast) | 44 tok/s | — |

Los resultados de GPQA-Diamond y AIME corresponden al modelo Swift Bonsai 2 de UkisAI, no a mediciones independientes del repack; el autor indica que la calidad es equivalente al original porque no hay recuantización. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM/memoria para inferencia: 6,1 GB para el modelo de texto en modo "small"; 7,7 GB en modo "fast"; añadir 0,92 GB si se usa la parte de visión.
- Plataforma: exclusivamente Apple Silicon (formato MLX); no es compatible con GPUs NVIDIA directamente.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon con al menos unos 8-9 GB de memoria unificada disponible (más margen para el contexto).
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat`, `server` con API compatible con OpenAI, `vlm-generate`, `verify`) o `mlx-lm` 0.32.2 o superior con `--trust-remote-code` y el runtime `mlx_ternary_pack_model.py` incluido.
- Rendimiento medido: 43 tok/s (small) y 44 tok/s (fast) en un MacBook Pro M5 Max tras un prompt de 2.048 tokens, greedy, mediana de tres ejecuciones.
- Ajustes recomendados por UkisAI: temperatura 1.0, top-p 0.95, top-k 20, sin penalización de repetición.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamaño de texto | Vision | Licencia | Plataforma |
|---|---|---|---|---|---|
| netprojects/Swift-Bonsai-2-27B-MLX-1.75bit | 1,75 bit | 6,07 GB | sí (0,92 GB) | Apache 2.0 | Apple Silicon (MLX) |
| ukisai/Swift-Bonsai-2-GGUF | 2 bit | 7,21 GB | no incluida | no disponible en la info | GGUF |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 2 bit | no disponible | sí (parte de visión original) | no disponible en la info | Apple Silicon (MLX) |

La ventaja del repack es el menor tamaño (6,07 GB frente a 7,21 GB) manteniendo los mismos valores de pesos, con velocidad prácticamente idéntica. En su contra, el formato de 1,75 bits puede elegir otra palabra en respuestas largas cuando dos candidatas están casi empatadas en el modo "small", y solo funciona en Apple Silicon. No se dispone de datos de benchmarks propios del repack ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés: no hay soporte declarado de otros idiomas, incluido el español.
- Longitud de contexto no disponible; no debe asumirse una ventana amplia sin verificar la del modelo base.
- En el modo "small", el orden de suma distinto al 2-bit de MLX puede alterar la elección de palabra en respuestas largas cuando dos candidatas están casi empatadas; el modo "fast" reproduce el texto exacto del original a cambio de 7,7 GB de memoria.
- No hay resultados de benchmarks publicados por el repack; las cifras de calidad son las del modelo de UkisAI y dependen de que la verificación bit a bit se haya hecho correctamente (el autor publica checksums y el comando `verify`).
- Riesgo de alucinación habitual en modelos de razonamiento, acentuado en tareas fuera del dominio de entrenamiento y en inglés únicamente.
- Sesgos no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso de licencia incluido del original; el repack no está afiliado a UkisAI ni a Prism ML.
- Dependencia de la librería `mlx-ternary-pack` o de `mlx-lm` con `--trust-remote-code`; el código remoto debe auditarse antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Swift-Bonsai-2-27B-MLX-1.75bit
- Modelo base (UkisAI): https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF
- Modelo original de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Repositorio de la herramienta: https://github.com/internet-projects/mlx-ternary-pack
- Colección de modelos 1.75-bit Ternary MLX: https://huggingface.co/collections/netprojects/175-bit-ternary-mlx-6b280f204ebe9eb3b7331397
- Autor del repack: https://netprojects.com

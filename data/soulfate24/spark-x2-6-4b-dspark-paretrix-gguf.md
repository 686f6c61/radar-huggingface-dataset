# Soulfate24/Spark-X2.6-4B-DSpark-Paretrix-GGUF

## Resumen

Spark-X2.6-4B-DSpark-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B, un transformer denso de 4.112 millones de parámetros (aproximadamente 4,1 mil millones) orientado a generación de texto, razonamiento agéntico y conversación. La publica el usuario Soulfate24 bajo licencia Apache 2.0, y su rasgo distintivo no es el modelo en sí, sino el método de cuantización empleado: la suite Paretrix, que planifica cada nivel de compresión midiendo la respuesta real de cada clase de tensor al cambio de tipo, en lugar de aplicar una familia de bits uniforme a toda la red.

El repositorio incluye además un módulo de decodificación especulativa (DSpark draft) que acelera la inferencia entre un 70 % y un 238 % según la variante y el tipo de caché KV, medido sobre una RTX 4060 de 8 GB. El paquete ofrece trece niveles de cuantización con nombres propios (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc, entre otros), cada uno con métricas de perplejidad, divergencia KL y acuerdo top-p frente a los logits en BF16.

Es relevante ahora porque demuestra una vía práctica para exprimir modelos de 4B en hardware de consumo: el nivel Compact-33pc ocupa 2.648 MiB con una perplejidad de 15,04, mejor que el Q5_K_M-imx estándar (2.840 MiB, PPL 15,93), y el nivel Pico-24pc cabe en menos de 2 GB manteniendo una PPL de 14,94. El modelo base solo declara soporte para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Spark2.5, según las claves del draft); detalles internos no disponibles |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; las pruebas del autor usan prefijos de 16.000 tokens con `-c 16384` |
| Tipos de cuantizacion | GGUF en 13 niveles: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería declarada: transformers; motor de cuantización: llama.cpp / gguf-py) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4,1 mil millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; la model card se centra en el proceso de cuantización y no en el preentrenamiento. Las claves internas del módulo draft (`dflash.backbone = spark2_5`) indican que la familia arquitectónica se denomina Spark2.5 y que incorpora soporte nativo para decodificación especulativa mediante un cabezal de borrador (draft) acoplado.

La innovación técnica destacable está en la cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-puro), mueve cada clase de tensor de forma aislada a cada tipo posible y mide el resultado contra los logits en BF16. Con esas celdas de medida, un problema de mochila exacto planifica cada nivel, y un duelo al régimen de veredicto (contexto 4.096 × 8) decide si el plan sustituye al campeón vigente. El resultado son niveles que dominan estrictamente a las cuantizaciones uniformes de llama.cpp: por ejemplo, Compact-33pc (2.648 MiB, PPL 15,04, KLD 0,0435) supera a Q5_K_M-imx (2.840 MiB, PPL 15,93, KLD 0,0526) gastando un 7 % menos de espacio. Los módulos draft se ofrecen en tres variantes: el oficial (415 MiB), `draft-32K` (453 MiB, capas oficiales con readout propio) y `draft-lite` (209 MiB, podado y reentrenado).

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat aplicada en todas las pruebas del autor.
- Razonamiento agéntico: el repositorio está etiquetado como `agent`, lo que indica orientación a flujos con herramientas y pasos múltiples.
- Decodificación especulativa integrada: el paquete incluye módulos draft que multiplican la velocidad de generación sobre el modelo objetivo.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita el despliegue como servicio.
- Inferencia en llama.cpp con soporte para Spark2.5 y DSpark (requiere un build con la PR #31372 hasta que se fusione en upstream).
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional en local para equipos con GPU de consumo: el nivel Pico-24pc (1.976 MiB) o Nano-27pc (2.200 MiB) caben en tarjetas de 4-6 GB y permiten desplegar un chatbot multi-turno en inglés o chino sin conexión a la nube.
- Agente de automatización de tareas con herramientas: la etiqueta `agent` y la compatibilidad con endpoints permiten integrarlo en pipelines donde el modelo decide qué función invocar; el nivel Compact-33pc ofrece el mejor equilibrio tamaño/calidad para este uso.
- Servicio de generación de texto de bajo coste: con Fidelity-48pc (3.770 MiB, PPL 14,82, KLD 0,0067) se obtiene una fidelidad casi idéntica a Q8_0 gastando un 10 % menos de memoria, adecuado para APIs internas con presupuesto de VRAM ajustado.
- Aceleración de inferencia en producción: el módulo `draft-lite` (209 MiB) proporciona un factor de 2,38× con caché KV q5_1 sobre Compact-33pc, lo que reduce la latencia por token en servidores con llama.cpp y permite atender más peticiones concurrentes.
- Evaluación comparativa de técnicas de cuantización: investigadores pueden usar los trece niveles y sus métricas publicadas (PPL, KLD, RMS Δp, top-p) como banco de pruebas reproducible para estudiar el compromiso tamaño/calidad en modelos de 4B.
- Prototipado rápido en portátiles: el nivel Femto-21pc (1.747 MiB) permite ejecutar el modelo en una GPU integrada o en CPU con llama.cpp, suficiente para validar prompts y plantillas de chat antes de escalar a un nivel superior.
- Despliegue en entornos con restricciones de memoria (edge, contenedores pequeños): Mini-30pc (2.425 MiB, PPL 14,93) mantiene la perplejidad por debajo de la del Q8_0 estándar con un 42 % menos de espacio.

## Benchmarks y rendimiento

Datos de cuantización publicados por el autor (perplejidad y divergencia frente a BF16):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4172 | 14,9008 | +0,1397 | 0,0037 | 1,43 % | 97,7 % |
| Fidelity-48pc | 3770 | 14,8181 | +0,0570 | 0,0067 | 1,97 % | 96,7 % |
| Precision-42pc | 3320 | 14,9739 | +0,2128 | 0,0113 | 2,63 % | 95,9 % |
| Q6_K-imx (stock) | 3223 | 14,8588 | +0,0977 | 0,0147 | 3,07 % | 95,2 % |
| Quality-36pc | 2871 | 15,2463 | +0,4852 | 0,0263 | 4,05 % | 93,2 % |
| Q5_K_M-imx (stock) | 2840 | 15,9322 | +1,1711 | 0,0526 | 5,48 % | 90,5 % |
| Compact-33pc | 2648 | 15,0401 | +0,2790 | 0,0435 | 5,07 % | 91,0 % |
| Mini-30pc | 2425 | 14,9293 | +0,1682 | 0,0742 | 6,54 % | 87,9 % |
| IQ4_XS-imx (stock) | 2266 | 14,9546 | +0,1935 | 0,1194 | 8,15 % | 85,2 % |
| Nano-27pc | 2200 | 15,2016 | +0,4405 | 0,0995 | 7,60 % | 86,0 % |
| Pico-24pc | 1976 | 14,9354 | +0,1743 | 0,2012 | 11,02 % | 80,2 % |
| IQ3_M-imx (stock) | 1949 | 19,8151 | +5,0540 | 0,4533 | 16,82 % | 72,3 % |
| Femto-21pc | 1747 | 15,4887 | +0,7276 | 0,3634 | 14,64 % | 74,3 % |

Rendimiento de los módulos draft (objetivo Compact-33pc, draft en Paretrix-Balanced, build 12868, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---:|---|---|
| Oficial | 415 MiB | 100,6 t/s · ×1,81 | 100,7 t/s · ×2,23 |
| `draft-32K` | 453 MiB | 108,5 t/s · ×1,85 | 95,2 t/s · ×2,12 |
| `draft-lite` | 209 MiB | 100,5 t/s · ×1,70 | 107,9 t/s · ×2,38 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 1,75 GB (Femto-21pc) hasta 4,17 GB (Q8_0), pasando por 2,65 GB (Compact-33pc) y 3,77 GB (Fidelity-48pc). Hay que sumar la caché KV, cuyo tamaño depende de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para los niveles bajos; 6-8 GB para Compact-33pc o Fidelity-48pc con contexto moderado. El autor valida el rendimiento en una RTX 4060 de 8 GB.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40 con 6 GB o más; los niveles Pico-24pc y Femto-21pc pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp (requiere build con soporte Spark2.5 y DSpark, PR #31372 hasta su fusión), Ollama si se empaqueta el GGUF, y servidores compatibles con endpoints. La librería declarada es transformers, aunque el formato de pesos es GGUF.
- Latencia y throughput: con Compact-33pc y `draft-lite` sobre caché KV q5_1 se alcanzan 107,9 t/s (×2,38 frente al modelo solo) en RTX 4060; con el draft oficial y KV q8_0, 100,6 t/s (×1,81). El modelo objetivo sin draft no tiene cifra absoluta publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Spark-X2.6-4B-DSpark-Paretrix | 4,11 B | No disponible | Apache 2.0 | GGUF en HF |
| Qwen2.5-3B | 3,09 B | 32.768 tokens | Apache 2.0 | Múltiples formatos |
| Llama 3.2-3B | 3,21 B | 128.000 tokens | Llama 3.2 Community | Múltiples formatos |
| Phi-3.5-mini | 3,82 B | 128.000 tokens | MIT | Múltiples formatos |

La comparación con alternativas de la misma categoría se limita a parámetros, contexto y licencia, porque no hay benchmarks de capacidades publicados para este modelo. Frente a Qwen2.5-3B y Llama 3.2-3B, el paquete Paretrix ofrece un abanico de cuantizaciones con métricas de fidelidad explícitas y módulos de decodificación especulativa incluidos, algo que los repositorios estándar de esos modelos no suelen aportar. A cambio, su soporte idiomático es más reducido (solo inglés y chino) y su contexto declarado no está documentado.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Contexto: no se documenta la longitud máxima nativa; las pruebas usan 16.384 tokens, pero no se confirma que sea el límite del modelo.
- Alucinación: no hay evaluaciones de veracidad ni de sesgos publicadas; al ser un modelo de 4B, la tasa de alucinación en tareas de conocimiento factual será superior a la de modelos mayores.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base XHToken/Spark-X2.6-4B, ya que el paquete es una cuantización derivada.
- Dependencia de build: la decodificación especulativa exige un llama.cpp con la PR #31372; los builds anteriores ignoran la clave `dflash.backbone` y no cargarán los drafts correctamente. Los archivos anteriores al 2026-12-01 fallaban al arrancar el servidor por falta de `blk.0.attn_q_norm.weight`.
- Los niveles por debajo de Nano-27pc degradan notablemente el acuerdo top-p (80,2 % en Pico-24pc, 74,3 % en Femto-21pc) y la divergencia KL (0,20 y 0,36 respectivamente), lo que puede afectar a tareas sensibles a la distribución de probabilidad.
- Las métricas de perplejidad y KLD se miden con contexto 4.096 × 8; el comportamiento con contextos mucho más largos no está validado.
- El repositorio ocupa 89,7 GB por incluir todos los niveles y drafts; descargar solo el nivel necesario para evitar consumo de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Spark-X2.6-4B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Draft oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- PR de soporte Spark2.5/DSpark: https://github.com/ggml-org/llama.cpp/pull/31372

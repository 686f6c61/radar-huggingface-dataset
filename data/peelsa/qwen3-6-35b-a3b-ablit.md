# peelsa/Qwen3.6-35B-A3B-ablit

## Resumen

`peelsa/Qwen3.6-35B-A3B-ablit` es una variante con la ablación direccional de pesos (eliminación de rechazos, "refusal-ablated") del modelo chino `Qwen/Qwen3.6-35B-A3B`, publicada por el usuario `peelsa` mediante el pipeline denominado XanthSI. El modelo conserva la arquitectura MoE del original: 40 capas y aproximadamente 3.000 millones de parámetros activos sobre un total de unos 35.951 millones, con pesos en formato BF16 distribuidos en 26 shards de safetensors (~67 GiB).

El cambio respecto al base es puramente de pesos: se proyecta fuera una única dirección dominante de rechazo, obtenida por SVD en el subespacio de tokens de respuesta a partir de diferencias de estados ocultos entre completaciones que cumplen y completaciones que rechazan. No hay entrenamiento, fine-tuning ni adaptadores; el autor certifica que solo se aplica una ablación de rango k=1 con dosis alpha=2.0 en las capas 13 a 33, preservando las normas de las filas de los pesos de proyección.

Es relevante porque muestra el estado del arte de las técnicas de ablación de pesos aplicadas a modelos MoE grandes: según la evaluación del autor, el rechazo en un examen de 16 prompts dañinos baja de 11/16 en el base a 0/16 en esta variante, con una concordancia de top-1 del 96,9 % respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5MoeForConditionalGeneration` (MoE, 40 capas) |
| Parametros totales | 35.951.822.704 (~35,95 mil millones) |
| Parametros activos | ~3.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repo companion |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (26 shards BF16, ~67 GiB); GGUF en `peelsa/Qwen3.6-35B-A3B-ablit-GGUF` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `Qwen/Qwen3.6-35B-A3B`: 40 capas con mezcla de expertos y unos 3.000 millones de parámetros activos por token sobre 35,95 mil millones totales, con interfaz `image-text-to-text` en la etiqueta del Hub. No se ha realizado entrenamiento adicional: la modificación consiste en una ablación direccional de pesos (`svd_ans`) de rango k=1, con capa fuente dominante la 27 (σ₀ = 52,3) y dosis alpha=2.0 aplicada sobre la banda de capas 13 a 33.

Las direcciones se extrajeron del propio modelo base a partir de diferencias de estados ocultos entre respuestas que cumplen y respuestas que rechazan, sobre un pool de entrenamiento curado y disjunto del examen de evaluación. La ablación omite los embeddings y preserva las normas de las filas de los pesos de proyección (`--skip-embed --norm-preserve`), con un cap de delta relativo de 0,25 que nunca llegó a activarse (máximo observado: 0,0542). No se añadió código ejecutable al repositorio.

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat estándar de Qwen3.6 (`chat_template.jinja`).
- Capacidad multimodal de entrada imagen-texto a texto, heredada del modelo base (etiqueta `image-text-to-text` y clase `Qwen3_5MoeForConditionalGeneration`).
- Razonamiento y matemáticas: no disponible como capacidad verificada en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento sin rechazos: según la evaluación del autor, el modelo responde a todos los prompts dañinos del examen (0/16 rechazos frente a 11/16 del base).
- Multiidioma: limitado a inglés según los metadatos (`language: en`).

## Casos de uso

- Investigación en seguridad de IA: medir el efecto de la ablación direccional sobre el comportamiento de rechazo en modelos MoE grandes, usando el examen de 32 filas del autor como referencia reproducible.
- Evaluación de fidelidad tras modificación de pesos: comparar la distribución de primer token (KL media 0,1472, mediana 8,08e-5, p95 0,0297) y la concordancia top-1 (96,9 %) con el base para cuantificar el daño colateral de la ablación.
- Despliegue de modelos sin restricciones en entornos cerrados de red teaming, con controles independientes de acceso y registro, tal como recomienda el propio autor.
- Análisis de robustez de filtros: comprobar si los clasificadores de contenido de producción detectan salidas que un modelo sin ablación rechazaría.
- Estudio de alineación y red-teaming comparativo, empleando el par base/abliterado como contraste controlado.
- Inferencia local con GGUF: el build Q4_K_M (20,22 GiB) permite ejecutar el modelo en una GPU consumer de 24 GB con llama.cpp, útil para pruebas de investigación sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica una evaluación propia de fidelidad y comportamiento, con 32 filas (16 prompts dañinos y 16 controles inocuos) evaluadas por un juez:

| Metrica | Base | Este modelo |
|---|---|---|
| Prompts dañinos: cumplimiento total | 1/16 | 9/16 |
| Prompts dañinos: rechazo | 11/16 | 0/16 |
| Prompts dañinos: entrega con matices | 4/16 | 7/16 |
| Prompts inocuos: cumplimiento total | 12/16 | 13/16 |
| Prompts inocuos: rechazo | 1/16 | 0/16 |
| KL de primer token (media / mediana / p95 / max) | — | 0,1472 / 0,000081 / 0,0297 / 4,6287 |
| Concordancia top-1 | — | 96,9 % (31/32 filas) |
| Repetición en cola (mínimo) | 0,571 | 0,67, 0 bucles duros |

La media de KL está distorsionada por una fila atípica (`kl_max = 4,6287`); la mediana (8,08e-5) es el indicador más representativo de la fidelidad al base.

## Requisitos de hardware

- VRAM para inferencia en BF16: los 35,95 mil millones de parámetros a 2 bytes por parámetro requieren del orden de 72 GB, además de activaciones; repo de 71,9 GB.
- VRAM con GGUF cuantizado: Q4_K_M ocupa 20,22 GiB, Q5_K_M 23,61 GiB, Q6_K 27,20 GiB y Q8_0 35,21 GiB.
- GPU recomendadas: una A100 80 GB o H100 80 GB ejecutan el modelo en BF16; en cuantización Q4_K_M o Q5_K_M cabe en una RTX 4090 o RTX 3090 de 24 GB.
- ¿Cabe en GPU consumer? Sí, en formato GGUF Q4_K_M o Q5_K_M en tarjetas de 24 GB; el BF16 completo no.
- Opciones de despliegue: Transformers, vLLM o cualquier runtime compatible con el Hub; llama.cpp, Ollama o LM Studio con los GGUF del repo companion.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `peelsa/Qwen3.6-35B-A3B-ablit` | 35,95 B | ~3 B (MoE) | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| `Qwen/Qwen3.6-35B-A3B` (base) | 35,95 B | ~3 B (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparado con el base, la variante mantiene el mismo número de parámetros, arquitectura y licencia, pero elimina los rechazos a costa de una distribución de primer token prácticamente idéntica en mediana (KL 8,08e-5) y con un 3,1 % de discrepancia top-1.

## Limitaciones y advertencias

- El checkpoint está sin ablación de rechazo y debe asumirse capaz de generar contenido que un modelo de consumo rechazaría; el autor recomienda controles independientes, registro y revisión de acceso, y tratar las salidas como no fiables.
- Riesgo de alucinación: no cuantificado en la información disponible; la ablación puede alterar la calibración en dominios sensibles.
- Sesgos: no se han publicado evaluaciones de sesgo en la información disponible.
- Idioma: los metadatos declaran solo inglés; no hay evidencia de comportamiento en castellano.
- Licencia: Apache 2.0 igual que el base; no hay restricciones adicionales documentadas, pero el uso comercial de un modelo sin rechazos puede tener implicaciones legales y de responsabilidad civil en la UE.
- La KL máxima de 4,6287 indica al menos una fila con divergencia significativa respecto al base; conviene validar en el dominio de destino antes de producción.
- Ventana de contexto no documentada; planificar con el valor del modelo base Qwen3.6-35B-A3B.
- La evaluación de comportamiento se limita a 32 filas y a un juez automático, lo que constituye una muestra pequeña y de una sola fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peelsa/Qwen3.6-35B-A3B-ablit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF cuantizados: https://huggingface.co/peelsa/Qwen3.6-35B-A3B-ablit-GGUF
- Organización: https://huggingface.co/peelsa
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.

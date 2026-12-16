# ToprakGundogdu/Ulam-2-Small-E23

## Resumen

Ulam-2-Small-E23 es un derivado experimental del modelo Ulam-2-Small de Ulam AI, publicado por ToprakGundogdu. No se trata de un modelo entrenado desde cero, sino de una intervención quirúrgica en el espacio de pesos (weight-space programming) que reconstruye de forma determinista un checkpoint concreto denominado E23. La intervención copia tres tensores `mlp.down_proj.weight` de las capas 1, 2 y 3 del modelo Ulam-1-Small original y modifica dos filas de la matriz de embeddings/outputs atada (la fila 151666 correspondiente a la etiqueta think y la fila 151643 correspondiente a EOS) mediante multiplicaciones escalares en FP32 con redondeo a BF16.

El modelo tiene 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) en BF16, con arquitectura Qwen2 y licencia MIT. Su relevancia radica en que demuestra un caso reproducible de edición de pesos que mejora la eficiencia de razonamiento matemático: en una comparación congelada sobre las 30 preguntas de AIME-2026, E23 obtuvo 27/30 respuestas completas correctas frente a 19/30 del original, generando un 36,7 % menos de tokens. Es un artefacto de investigación, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluación usa hasta 32.768-65.536 tokens de salida) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Ulam-2-Small (`ulamai/Ulam-2-Small@e9811dfe49f9916d043e6048780c61ec0c2676de`), con matriz de embeddings y capa de salida atadas (weight tying). No se ha entrenado ningún modelo nuevo: la intervención E23 consiste en copiar literalmente los tensores `model.layers.{1,2,3}.mlp.down_proj.weight` del modelo Ulam-1-Small (`ulamai/Ulam-1-Small@e01a22ff9a3fea57b40922ac6bdbf3d17831a13a`) y aplicar dos escalados en la matriz atada. La fila 151666 (etiqueta think) se multiplica por 2,25 en FP32, se redondea a BF16, se multiplica por 5/6 en FP32 y se redondea de nuevo a BF16; la fila 151643 (EOS) se multiplica por 1,125 en FP32 y se redondea a BF16. Los redondeos separados forman parte de la definición del checkpoint.

En total cambian 16.779.993 de 3.085.938.688 elementos numéricos (0,5437565 %), con un desplazamiento L2 relativo del 0,0561947 %. Los 434 hashes de tensores esperados coinciden con la cápsula E23 archivada. No hay actualización GRPO fusionada en estos pesos; las comparaciones GRPO del informe adjunto corresponden a checkpoints experimentales separados. La reconstrucción es reproducible con los scripts `rebuild_e23.py` y `verify_release.py`, que requieren PyTorch, safetensors, NumPy y Python 3.11+.

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa heredada de Ulam-2-Small.
- Razonamiento matemático de tipo competición (AIME, MATH) con cadenas de razonamiento largas; el modelo puede generar hasta 32.768-65.536 tokens de salida en problemas difíciles.
- Modo de razonamiento con etiquetas think, cuya fila de embedding se refuerza en esta intervención.
- Generación de código y matemáticas en el dominio de los modelos base Qwen2/Ulam.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: parcialmente, vía cadenas de razonamiento largas, aunque no se documenta integración con frameworks de agentes.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidad especial: reducción del número de tokens generados en problemas matemáticos (36,7 % menos en AIME-2026) gracias al reescalado de las filas think y EOS.

## Casos de uso

- Investigación en edición de pesos: el caso principal. Permite reproducir y auditar una intervención concreta sobre un modelo open source, verificando 434 hashes de tensores para confirmar que el checkpoint coincide byte a byte con la cápsula E23.
- Evaluación de eficiencia en razonamiento matemático: usar el modelo para medir el impacto de reescalar embeddings de etiquetas especiales sobre el número de tokens generados en problemas de competición (AIME, MATH), comparando contra Ulam-2-Small original.
- Banco de pruebas para protocolos de verificación de checkpoints: los scripts `rebuild_e23.py` y `verify_release.py` sirven como plantilla para pipelines de auditoría de modelos derivados en entornos de investigación.
- Generación de soluciones matemáticas con presupuesto de tokens ajustado: gracias a la reducción del 36,7 % de tokens en AIME-2026, puede usarse donde el coste de inferencia por problema sea crítico, siempre con verificación matemática independiente.
- Estudio de mecanismos de terminación de generación: la modificación de la fila EOS (×1,125) permite analizar cómo afecta el escalado de logits de terminación a la tasa de respuestas completas frente a razonamientos sin terminar.
- Reproducción de experimentos GRPO: el informe adjunto describe un piloto con 32 problemas de desarrollo × 4 muestras y 96 problemas MATH sellados; el modelo sirve como política base para replicar esos experimentos.
- Educación e investigación en IA open source: material didáctico para entender weight-space programming y sus límites, dado que el modelo documenta explícitamente qué cambia y qué no.

## Benchmarks y rendimiento

Comparación congelada sobre las 30 preguntas de AIME-2026, decodificación greedy con límite de 32.768 tokens de salida:

| Metrica | Ulam-2 original | E23 |
|---|---:|---:|
| Respuestas completas correctas | 19/30 | 27/30 |
| Respuestas correctas encontradas (incluyendo razonamiento sin terminar) | 26/30 | 27/30 |
| Tokens generados de media | 22.324 | 14.126 |

Piloto GRPO de diciembre (32 problemas de desarrollo × 4 respuestas, límite 8.192):

| Metrica | Original | E23 |
|---|---:|---:|
| Respuestas completas correctas | 97/128 | 106/128 |
| Corrección diagnóstica | 110/128 | 111/128 |
| Reducción de tokens | — | 17,8 % |

Sobre 96 problemas MATH sellados (límite 16.384): corrección completa inicial 84/96 para el original y 88/96 para E23. El autor advierte de que son experimentos de una sola semilla, que la contaminación de MATH en el preentrenamiento no está excluida y que la comparación de AIME es un conjunto pequeño, no una afirmación de benchmark amplia. La comparación pública de ErdősBench (14 problemas) está planificada pero no ejecutada; no se hace ninguna afirmación de puntuación en ErdősBench.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB de pesos más overhead de activaciones y KV cache; el repositorio ocupa 6,2 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación con presupuestos de 32.768-65.536 tokens de salida; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo en BF16 con margen.
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o más si se cuantiza a 8 bits o 4 bits (aunque no se publican checkpoints cuantizados oficiales).
- Opciones de despliegue: transformers con `device_map="auto"` y `dtype="bfloat16"` (documentado en la model card); compatible con text-generation-inference y endpoints_compatible según los tags del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. El autor indica que se necesitan 32.768-65.536 tokens de presupuesto para pruebas duras, lo que implica latencias altas en problemas matemáticos complejos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ulam-2-Small-E23 | 3,09 B | no disponible | MIT | Hugging Face (0 descargas) | Derivado experimental de Ulam-2-Small |
| Ulam-2-Small (original) | 3,09 B | no disponible | MIT | Hugging Face | Base oficial de Ulam AI |
| Ulam-1-Small | no disponible | no disponible | MIT | Hugging Face | Donante de los tensores MLP copiados |
| Qwen2-3B (familia base) | ~3 B | no disponible | Apache 2.0 (según versión) | Hugging Face | Arquitectura subyacente; no confirmado como base exacta |

No se dispone de comparativas con modelos de razonamiento matemático de tamaño similar (por ejemplo, Qwen2.5-Math o DeepSeek-Math) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo experimental, no una release oficial de Ulam AI; el autor lo declara explícitamente.
- Las comparaciones de AIME y MATH son de una sola semilla y con conjuntos pequeños; no constituyen evidencia de capacidad de razonamiento nueva.
- La contaminación de MATH en el preentrenamiento no está excluida.
- Las salidas requieren verificación matemática independiente: completar o declarar una solución no equivale a una prueba válida.
- El modelo solo soporta inglés según los metadatos del Hub.
- Los resultados de GRPO describen checkpoints separados, no los pesos publicados en este repositorio.
- No se ha ejecutado la comparación de ErdősBench; no hay puntuación publicada.
- La reconstrucción exige versiones fijadas de los repositorios fuente y no se deben colapsar los dos redondeos BF16; usar fuentes sin fijar invalida la reproducibilidad.
- Licencia MIT: permite uso comercial, pero el modelo no está diseñado para producción y carece de garantías de calidad.
- Sin datos de sesgos, alucinación o seguridad más allá de las advertencias del autor sobre verificación matemática.

## Enlaces

- Hugging Face: https://huggingface.co/ToprakGundogdu/Ulam-2-Small-E23
- Modelo base: https://huggingface.co/ulamai/Ulam-2-Small
- Modelo donante: https://huggingface.co/ulamai/Ulam-1-Small
- Detalles de evaluación AIME: AIME_2026_EVALUATION.md (en el repositorio)
- Informe del piloto GRPO: GRPO_PILOT_REPORT.md (en el repositorio)
- Receta de reconstrucción: rebuild_e23.py (en el repositorio)
- Script de verificación: verify_release.py (en el repositorio)
- Manifiesto de release: release_manifest.json (en el repositorio)
- Recibo de verificación: verification_receipt.json (en el repositorio)

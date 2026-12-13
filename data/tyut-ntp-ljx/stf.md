# TYUT-NTP-ljx/STF

## Resumen

STF (Symmetric Translation Fusion) es un conjunto de checkpoints de investigación para clasificación de imágenes de radar de apertura sintética (SAR), concretamente para reconocimiento automático de objetivos (ATR) sobre el conjunto ATRNet-STAR SOC-40 de vehículos civiles. Lo desarrolla el grupo TYUT-NTP-ljx y acompaña al artículo *Symmetric Translation Fusion for Occluded SAR Target Recognition*. El repositorio público no contiene pesos entrenados nuevos: aloja 17 variantes de modelos congelados en las semillas 128, 129 y 130, y el mismo checkpoint se emplea para todas las vistas.

El interés del repositorio es fundamentalmente reproducibilidad: incluye un manifiesto de checkpoints con tamaños y hashes SHA-256, resultados numéricos completos (CSV por semilla, comparaciones emparejadas y auditoría) y un procedimiento de descarga verificable sin necesidad de autenticación en Hugging Face. La evaluación completa emplea 51 checkpoints congelados sobre 29.169 chips de test por condición, cubriendo una condición limpia y 14 perturbaciones digitales, además de una comparación de presupuesto de vistas y ángulos con radio cinco.

Se trata de un artefacto de investigación, no de un modelo de propósito general: no es un modelo generativo ni conversacional, no tiene tokenizador ni ventana de contexto en el sentido habitual, y su uso previsto es la evaluación de técnicas de fusión multi-vista bajo oclusión en imágenes SAR. El código fuente, el manuscrito completo, los archivos de replay y el dataset original están fuera de este repositorio, y el proyecto en GitHub permanece privado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de clasificación de imágenes (ResNet-18 y variantes derivadas de DINOv3 y SUMMIT, entre otras) con módulo de fusión Symmetric Translation Fusion |
| Parametros totales | no disponible (depende de cada checkpoint; el repositorio incluye 17 variantes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes SAR) |
| Licencia | no disponible a nivel de repositorio; los checkpoints derivados de DINOv3 se rigen por la licencia DINOv3 (LICENSE-DINOV3.md) |
| Formato de pesos | checkpoints PyTorch originales (.pt) |
| Tamano del repositorio | 5,2 GB |
| Tarea | image-classification (reconocimiento de objetivos SAR, ATR) |
| Dataset de evaluación | ATRNet-STAR SOC-40 (vehículos civiles), 29.169 chips de test por condición |
| Semillas | 128, 129, 130 |

## Arquitectura y entrenamiento

El repositorio no describe en detalle la arquitectura interna de STF más allá de que se trata de un mecanismo de fusión por traslación simétrica aplicado a clasificadores de imágenes SAR, y de que el mismo checkpoint se usa para todas las vistas. Los checkpoints incluidos corresponden a modelos base de referencia, entre ellos ResNet-18 y variantes derivadas de DINOv3 y de la arquitectura SUMMIT de los autores. STF, según la model card, no añade pesos entrenados propios: el repositorio empaqueta los clasificadores congelados sobre los que se evalúa la técnica de fusión.

La evaluación reportada cubre 17 modelos y tres semillas sobre una condición limpia y 14 perturbaciones digitales. Los resultados indican que, sobre los 16 clasificadores de transferencia, la precisión media con perturbación sube del 52,25 % al 55,09 %, una ganancia de 0,29 puntos porcentuales frente a una línea base uniforme de tres vistas en esquina. La mejora en condición limpia es mayor que en condición perturbada. No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset de entrenamiento ni si hubo ajuste fino con RLHF/DPO (no procede en un modelo de clasificación).

## Capacidades

- Clasificación de imágenes SAR de vehículos civiles en 40 clases (SOC-40) sobre el benchmark ATRNet-STAR.
- Reconocimiento de objetivos bajo oclusión mediante fusión de múltiples vistas con traslación simétrica.
- Robustez evaluada frente a 14 perturbaciones digitales (condiciones degradadas).
- Comparación de presupuesto de vistas y ángulos con radio cinco.
- Verificación de integridad de pesos mediante hashes SHA-256 incluidos en el manifiesto.
- Evaluación reproducible con resultados por semilla y comparaciones emparejadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de modo de razonamiento.

## Casos de uso

- Investigación en ATR sobre SAR: servir como línea base reproducible para comparar nuevas técnicas de fusión multi-vista bajo oclusión, usando los checkpoints congelados y las semillas 128, 129 y 130.
- Evaluación de robustez frente a perturbaciones: emplear los CSV de resultados y el protocolo de 14 perturbaciones para medir la degradación de clasificadores SAR en condiciones adversas.
- Reproducción de experimentos publicados: descargar los checkpoints verificando su hash SHA-256 con el manifiesto para replicar las cifras del artículo sin depender del código fuente (que es privado).
- Auditoría de resultados: utilizar los ficheros de comparaciones emparejadas y el manifiesto de auditoría para revisar la significancia de las diferencias entre variantes.
- Replay offline: ejecutar la reproducción con etiquetas archivadas y estadísticas agrupadas sin necesidad de imágenes SAR ni inferencia en GPU, útil para validar pipelines de evaluación en entornos sin acelerador.
- Estudio de arquitecturas base para SAR: comparar el comportamiento de ResNet-18, DINOv3 y SUMMIT como extractores en tareas de clasificación de radar, aislando el efecto del módulo de fusión.
- Docencia y formación: usar el repositorio como ejemplo de buenas prácticas de empaquetado de checkpoints de investigación con verificación criptográfica e informes de resultados estructurados.

## Benchmarks y rendimiento

Los únicos datos numéricos disponibles en la información proporcionada son los agregados del estudio completo:

| Metrica | Valor |
|---|---|
| Precisión media con perturbación (16 clasificadores de transferencia) | 52,25 % (sin STF) → 55,09 % (con STF) |
| Ganancia frente a línea base uniforme de tres vistas en esquina | +0,29 puntos porcentuales |
| Chips de test por condición | 29.169 |
| Condiciones evaluadas | 1 limpia + 14 perturbaciones digitales |
| Checkpoints congelados en la evaluación completa | 51 |
| Modelos en el estudio principal | 17 |
| Semillas | 3 (128, 129, 130) |

No se han publicado en la información disponible resultados desglosados por modelo (MMLU, HumanEval, GSM8K u otros no aplican; para ATR no se aportan tablas por clase ni por perturbación en el texto disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un clasificador tipo ResNet-18 en FP32 se sitúa típicamente en el rango de 1-2 GB, pero el repositorio no publica esta cifra.
- GPU recomendadas: no especificadas; al tratarse de clasificadores de imagen, cualquier GPU con soporte CUDA es suficiente (por ejemplo, RTX 3060 o superior). El replay offline no requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, dado el tamaño de los clasificadores; no confirmado por el autor.
- Opciones de despliegue: PyTorch nativo (checkpoints .pt); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 5,2 GB; conviene descargar solo los checkpoints necesarios mediante `hf_hub_download`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| STF (este repositorio) | Clasificador SAR multi-vista | no disponible | no aplica | 55,09 % medio con perturbación | no disponible (DINOv3 para derivados) | Público en HF, código privado |
| ResNet-18 (checkpoint incluido) | Clasificador CNN | ~11,7 M | no aplica | Línea base del estudio | BSD-3 (upstream) | Público |
| DINOv3 (checkpoints derivados) | Vision Transformer auto-supervisado | no disponible | no aplica | Excluido de la media de transferencia | Licencia DINOv3 | Público |
| SUMMIT (checkpoints derivados) | Arquitectura de los autores | no disponible | no aplica | Incluido en el estudio | no disponible | Solo vía este repositorio |

No se dispone de comparaciones con otros modelos ATR-SAR públicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso operativo en sistemas de reconocimiento real.
- Sesgos conocidos: el benchmark SOC-40 se limita a vehículos civiles con identidades y fondos compartidos; los resultados no garantizan generalización a otros dominios SAR ni a objetivos militares.
- Riesgo de sobreajuste al benchmark: las perturbaciones son digitales y proceden de un único conjunto de evaluación.
- Licencia no disponible a nivel de repositorio: antes de cualquier uso comercial es imprescindible aclarar los términos, especialmente para los checkpoints derivados de DINOv3, sujetos a su propia licencia.
- Código fuente, manuscrito completo, archivos de replay y dataset original no están incluidos; el proyecto en GitHub es privado, lo que limita la reproducibilidad completa.
- No es un modelo generativo: no admite prompts en lenguaje natural, tool calling, agentes ni conversación multi-turno.
- Idiomas: no aplica; no hay soporte lingüístico.
- Fecha de creación y actualización del repositorio (diciembre de 2026) posterior a la fecha habitual de consulta; verificar la revisión concreta antes de descargar.
- El repositorio no aporta pesos nuevos de STF: quien espere un modelo entrenado específicamente con la técnica de fusión no lo encontrará aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TYUT-NTP-ljx/STF
- Manifiesto de checkpoints: https://huggingface.co/TYUT-NTP-ljx/STF/blob/main/checkpoints.json
- Resultados completos (2026-12-13): https://huggingface.co/TYUT-NTP-ljx/STF/tree/main/results/full-20261213
- Resumen de tres semillas: https://huggingface.co/TYUT-NTP-ljx/STF/blob/main/results/full-20261213/three-seed.csv
- Comparaciones emparejadas: https://huggingface.co/TYUT-NTP-ljx/STF/blob/main/results/full-20261213/paired.csv
- Manifiesto SHA-256 de resultados: https://huggingface.co/TYUT-NTP-ljx/STF/blob/main/results/full-20261213/manifest.json
- Tablas del artículo y auditoría: https://huggingface.co/TYUT-NTP-ljx/STF/tree/main/results/full-20261213/tables
- Licencia DINOv3: https://huggingface.co/TYUT-NTP-ljx/STF/blob/main/LICENSE-DINOV3.md
- Checkpoint de ejemplo (ResNet-18, semilla 128): https://huggingface.co/TYUT-NTP-ljx/STF/blob/main/baselines/resnet18/seed-128/best.pt

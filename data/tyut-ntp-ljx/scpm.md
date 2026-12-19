# TYUT-NTP-ljx/SCPM

## Resumen

SCPM (Source-Conditioned Prototype Matching) es un conjunto de checkpoints de PyTorch publicados por el grupo TYUT-NTP-ljx para reproducir los experimentos del artículo "Source-Conditioned Prototype Matching for Black-Box Targeted Adversarial Transfer in SAR with Azimuth-Limited Surrogates", enviado a ICML 2027 (v2). No es un modelo generativo de lenguaje, sino un paquete de artefactos de investigación sobre robustez adversarial en clasificación de imágenes SAR (Synthetic Aperture Radar) con el benchmark MSTAR SOC-10.

El repositorio contiene 434 ficheros (13,525 GB) que incluyen clasificadores surrogate, evaluadores de azimut completo, generadores adversariales SCPM para tres particiones de azimut y tres semillas, generadores de referencia target-only, variantes de ablación, generadores con objetivo fijo y estadísticas de prototipos de clase. El método aborda el problema de transferencia adversarial targeted en escenario de caja negra cuando el surrogate solo ha visto un subconjunto limitado de azimuts.

Es relevante ahora porque proporciona los pesos congelados necesarios para reproducir una línea de investigación sobre ataques adversariales en SAR, un dominio sensible para la evaluación de robustez de sistemas ATR (Automatic Target Recognition). El repositorio no incluye imágenes MSTAR, código de entrenamiento ni predicciones por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (ResNet-18/34/101, DenseNet-121, ResNeXt-50, MobileNetV2, EfficientNet-B2, GhostNet, InceptionV3, ShuffleNetV2) segun fichero; generadores adversariales propios del metodo SCPM |
| Parametros totales | No disponible (depende de la arquitectura de cada checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 128x128 chips) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | No aplica (vision por computador) |
| Licencia | other (sin licencia concedida para uso operativo ni comercial) |
| Formato de pesos | PyTorch checkpoints (.pt) |

## Arquitectura y entrenamiento

El paquete agrupa clasificadores surrogate y evaluadores basados en arquitecturas CNN estándar de visión (rn18, rn34, dn121, rn101, rnx50, mnv2, enb2, gln, incv3, snv2), junto con generadores adversariales SCPM que producen perturbaciones digitales pixel-wise con cota 16/255 sobre chips de 128x128. El protocolo usa el dataset MSTAR SOC-10 con diez clases y tres particiones de azimut (`half`, `sector`, `interleaved`), donde los azimuts de entrenamiento del surrogate son un subconjunto estricto del entrenamiento de círculo completo del evaluador.

El método SCPM (Source-Conditioned Prototype Matching) se entrena con tres semillas (128, 129, 130) y se compara con diez generadores baseline. El repositorio incluye además 20 configuraciones de ablación (barrido de capa 2/3/penúltima con beta 0, 0.25, 0.5, 0.75 y 1; variantes Euclidean, auxiliary-CE, source-only y online-mean) y 13 ficheros de estadísticas de prototipos. Los generadores finales son los de capa 3 con beta=0.5. No se proporcionan detalles del número de tokens ni del proceso de entrenamiento (no aplica en visión), y no se incluye código de entrenamiento en el repositorio.

## Capacidades

- Generación de perturbaciones adversariales targeted en imágenes SAR de 128x128 con cota L-infinito de 16/255.
- Transferencia black-box entre arquitecturas CNN: los generadores SCPM se evalúan sobre nueve evaluadores cross-architecture distintos.
- Evaluación de robustez de clasificadores SAR ATR bajo ataque dirigido con mapeo cíclico fijo de clases.
- Estudio de objetivo fijo (BRDM2, T72) y de ablaciones de capa y componente.
- Clasificación de imágenes SAR en diez clases del benchmark MSTAR SOC-10 (via los checkpoints surrogate y evaluadores).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reproducción de experimentos del artículo ICML 2027: cargar los checkpoints SCPM y los evaluadores para recalcular las tasas de éxito de transferencia reportadas en las tablas del paper, usando el manifest.json para verificar integridad SHA-256.
- Evaluación de robustez de clasificadores SAR ATR propios: usar los generadores SCPM como ataque de referencia para medir la tasa de éxito adversarial de un clasificador candidato sobre MSTAR SOC-10.
- Estudio de transferencia cross-architecture: comparar el rendimiento de los diez métodos baseline frente a SCPM sobre las arquitecturas rn18, rn34, dn121, rn101, rnx50, mnv2, enb2, gln, incv3 y snv2.
- Análisis de ablaciones: reproducir el barrido de capa y beta (20 configuraciones x 3 semillas) para estudiar el efecto de la capa de extracción de prototipos en la transferibilidad.
- Investigación sobre surrogate con azimut limitado: evaluar cómo la restricción de azimuts de entrenamiento del surrogate afecta la transferencia en las particiones `half`, `sector` e `interleaved`.
- Validación de pipelines de defensa adversarial: usar los generadores como conjunto de ataques de referencia para entrenar o validar defensas en clasificadores SAR.
- Docencia e investigación en seguridad de ML: material congelado para cursos o trabajos sobre ataques adversariales en dominios de teledetección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye predicciones por imagen ni tablas de resultados; el paquete de reproducción estadística (297 filas agregadas) se ofrece a los autores bajo petición.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 13,525 GB en disco (434 ficheros), pero la inferencia de un único checkpoint CNN sobre chips de 128x128 es ligera (del orden de cientos de MB a pocos GB según arquitectura).
- GPU recomendadas: no disponible; al tratarse de CNN de visión sobre entradas 128x128, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia de un checkpoint individual.
- Cabe en GPU consumer: sí, para checkpoints individuales; el conjunto completo requiere almacenamiento de ~14 GB.
- Opciones de despliegue: no se documentan; los ficheros son checkpoints PyTorch (`torch.load`) que requieren las definiciones de modelo del proyecto (no son auto-descriptivos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información; el repositorio es un paquete de artefactos de investigación específico de un método adversarial SAR, sin alternativas directas documentadas en la model card.

## Limitaciones y advertencias

- Uso previsto exclusivamente para reproducibilidad de investigación y evaluación de robustez sobre el benchmark público MSTAR; no hay validación física ni operativa.
- Los pesos son de doble uso; el usuario es responsable de cumplir los términos de los datos MSTAR, los requisitos de revisión institucional y la normativa de control de exportaciones aplicable.
- No se concede licencia para uso operativo ni comercial (licencia "other").
- No usar contra sistemas operativos.
- El repositorio no incluye imágenes MSTAR, código de entrenamiento ni predicciones por imagen; los checkpoints no son auto-descriptivos y requieren las definiciones de modelo del proyecto.
- Las perturbaciones son digitales (cota pixel-wise 16/255) sobre chips de 128x128; no hay garantía de transferencia a condiciones físicas reales.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TYUT-NTP-ljx/SCPM
- Paper PDF (v2) SHA-256: `aa43a2808cc61aa26b902cc130d6fddf466808704c04cd06641e60e03d606e0c` (no se proporciona URL directa)
- Paquete de reproducción estadística: disponible bajo petición a los autores (no se proporciona URL)

# treasurenleanya/Synhedrion-1.0

## Resumen

Synhedrion 1.0 es un ensemble enrutado de modelos de imagen médica y modelos vision-language de código abierto, publicado por Kynox AI bajo el identificador `treasurenleanya/Synhedrion-1.0`. No es un modelo único entrenado, sino un registro de pesos upstream (encoders, votantes, escritores, revisores y cabezas de percepción) que un router selecciona por modalidad en cada petición. El registro declara unos 625B de parámetros agregados, pero solo se sirven unos 114B por petición, sin cargar nunca el registro completo de forma simultánea.

El sistema cubre radiografía, TC/3D, resonancia/neuro, patología, retina, ecografía, mamografía, endoscopia y dermatología, e incorpora una capa de votación entre familias independientes de VLM médicos con reglas de consenso (dos familias independientes, ninguna con más del 60% del peso). Su relevancia actual es acotada: es una publicación de investigación, no un dispositivo médico, con licencias upstream mixtas y sin métricas de precisión publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble enrutado de encoders de imagen médica y VLM heterogéneos (sin promediado de pesos) |
| Parámetros totales | ~625B registrados (profundidad del registro, no una pasada) |
| Parámetros activos | ~114B servidos por petición (subconjunto enrutado, nunca co-residente) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (encoders), INT4/FP8 (votantes), BF16 (escritores); GGUF para edge |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-upstream (con fuentes solo-investigación o no comerciales que requieren aprobación) |
| Formato de pesos | safetensors (transferidos desde upstream; no alojados en el repositorio); GGUF para edge |

## Arquitectura y entrenamiento

Synhedrion 1.0 es un ensemble enrutado compuesto por 34 slots de encoder (X-ray, CT, MRI/neuro, patología, retina, US, mamografía, endoscopia, dermatología, segmentación), 10 slots de votante (familias VLM médicas independientes), 2 escritores (informe y co-escritor), 2 revisores (verificación cruzada entre familias) y 6 cabezas de percepción (cuerpo extraño, hemorragia intracraneal, fractura, neumotórax, nódulo, lesión mamaria). El router decide la modalidad a partir de los píxeles, nunca del nombre de archivo.

El flujo de inferencia es: encoders en FP16 para representación y recuperación; cabezas de percepción devuelven cajas, contornos o máscaras cuando están configuradas; los votantes responden de forma independiente y un hallazgo solo se acepta con dos familias independientes, soporte ponderado suficiente y ninguna familia con más del 60% del peso; los escritores redactan el informe y pueden añadir observaciones no confirmadas, etiquetadas y marcadas, que no cuentan como hallazgos de votante; por último, un barrido de seguridad comprueba cuerpos extraños, dispositivos, fractura, hemorragia, neumotórax, masa/nódulo, artefacto y manipulación sintética en todos los estudios, aunque no se soliciten. El ensemble fusiona predicciones y evidencia, no tensores, porque las arquitecturas heterogéneas no admiten promediado de pesos. No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de decodificación; los pesos son releases upstream sin capa de adaptadores.

## Capacidades

- Análisis de imagen médica multimodal en múltiples modalidades: radiografía, TC/3D, resonancia/neuro, patología, retina, ecografía, mamografía, endoscopia y dermatología.
- Generación de informes clínicos mediante escritores dedicados (informe y co-escritor) con separación explícita entre hallazgos confirmados y observaciones no confirmadas.
- Verificación cruzada entre familias de VLM médicos mediante revisores independientes.
- Cabezas de percepción para detección y segmentación: cuerpo extraño, hemorragia intracraneal, fractura, neumotórax, nódulo y lesión mamaria; devuelven cajas, contornos o máscaras cuando están configuradas.
- Barrido de seguridad automático en cada estudio (cuerpos extraños, dispositivos, fractura, hemorragia, neumotórax, masa/nódulo, artefacto, manipulación sintética).
- Bloqueo de imágenes sintéticas para diagnóstico cuando se declaran o se detectan.
- Soporte de recuperación imagen-texto en varias modalidades.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Triaje de radiografía de tórax: el router selecciona los encoders de X-ray y los votantes correspondientes para detectar neumotórax, nódulos o cuerpos extraños; el barrido de seguridad garantiza que estos hallazgos se comprueben aunque el usuario no los solicite.
- Apoyo a radiología de urgencias en TC: los encoders 3D (CT-FM, 3DINO, VISTA3D, MedSAM2) y las cabezas de percepción de hemorragia intracraneal y fractura permiten generar un borrador de informe con hallazgos marcados como confirmados o no confirmados.
- Patología digital: los encoders de patología (UNI, CONCH, Virchow2, Prov-GigaPath, Phikon-v2, H-optimus-0, Hibou-L) permiten recuperación imagen-texto y representación de láminas para revisión asistida por patólogo.
- Cribado de retina y mamografía: RETFound y Mammo-CLIP aportan representación especializada; la votación entre familias independientes reduce el riesgo de un único modelo sesgado.
- Investigación en ensembles multimodales: el harness de benchmark compara el panel enrutado frente a su mejor miembro individual y reporta abstención, útil para estudiar calibración y consenso en IA médica.
- Despliegue en edge con llama.cpp (GGUF) para entornos con recursos limitados donde no es viable cargar los votantes en vLLM.
- Auditoría de seguridad de estudios: el barrido automático de artefactos y manipulación sintética sirve para detectar imágenes alteradas antes de cualquier análisis clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reportan números de precisión, latencia ni disponibilidad sin un manifiesto de ejecución, y que el harness compara el panel enrutado con su mejor miembro individual y reporta abstención.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra cerrada; depende del subconjunto enrutado por petición (~114B servidos, nunca co-residentes). Los encoders usan FP16, los votantes INT4/FP8 y los escritores BF16.
- GPU recomendadas: no disponible en la información proporcionada; el despliegue documentado usa ONNX Runtime (FP16) para encoders, ONNX/Triton para percepción, vLLM (INT4/FP8) para votantes, vLLM (BF16) para escritores y llama.cpp (GGUF) para edge.
- Cabe en consumer GPU: no disponible; el registro completo (~625B) no cabe, y el subconjunto servido (~114B) excede con claridad una GPU de consumo.
- Opciones de despliegue: ONNX Runtime, Triton, vLLM y llama.cpp (GGUF).
- Latencia y throughput: no disponibles; el objetivo de análisis en frío de 20 segundos se declara como objetivo, no como medición. Reglas de cold-start: hornear o montar pesos, fijar revisiones, calentar una inferencia antes de readiness y mantener una réplica caliente.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información; el propio autor indica que el harness compara el panel enrutado con su mejor miembro individual, pero no se publican esos resultados.

## Limitaciones y advertencias

- Publicación de investigación: no es un dispositivo médico; requiere revisión por un clínico.
- Licencias upstream mixtas: algunas fuentes son solo-investigación o no comerciales y requieren aprobación explícita; el script de descarga las rechaza sin `--accept-noncommercial`.
- Los pesos no están alojados en el repositorio; deben transferirse desde upstream con verificación SHA-256, tamaño y revisión.
- No hay detector no solicitado de bala o fractura todavía; la segmentación solicitada sí funciona.
- Las imágenes sintéticas se bloquean para diagnóstico cuando se declaran o detectan, pero la detección no es infalible.
- `confidence` es una cuota de acuerdo ponderado, no una probabilidad de diagnóstico: un acuerdo 3-de-4 es 3/4, no "75% de certeza".
- Sin métricas de precisión, latencia ni disponibilidad publicadas; cualquier número debe ir acompañado de un manifiesto de ejecución.
- Riesgo de alucinación en los escritores: pueden añadir observaciones no confirmadas, que se etiquetan y marcan pero no deben tratarse como hallazgos.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto no disponible.
- Seis entradas presentan desajuste de bundle (optimizador o múltiples archivos) cuyos bytes en bruto no equivalen al tamaño FP16 de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/treasurenleanya/Synhedrion-1.0
- Licencias: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/LICENSES.md
- Fuentes: `sources.json` (en el repositorio del modelo)
- Documentación de ensemble: `docs/ENSEMBLE_MATH.md` (en el repositorio del modelo)
- Documentación de despliegue: `docs/DEPLOY.md` (en el repositorio del modelo)
- Script de descarga: `scripts/pull_safetensors.py` (en el repositorio del modelo)

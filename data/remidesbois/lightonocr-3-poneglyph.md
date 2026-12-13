# Remidesbois/LightOnOCR-3-Poneglyph

## Resumen

LightOnOCR-3-Poneglyph es un ajuste fino del modelo LightOnOCR-3-0.8B de LightOn, especializado en la transcripción de bocadillos (speech bubbles) de manga en francés. Lo desarrolla Remidesbois dentro del proyecto Poneglyph, una aplicación de traducción y transcripción de manga que integra varios motores OCR. El modelo resuelve un problema muy concreto: dado un recorte RGB de un solo bocadillo de manga, devuelve su texto preservando mayúsculas, acentos y puntuación, sin generar coordenadas ni geometría.

Se trata de un fine-tune nativo de 852.985.920 parámetros sobre la arquitectura Qwen3.5 (`qwen3_5`), con el modelo de visión y el merger parcialmente ajustados. Su relevancia radica en el dominio: el manga presenta tipografías estilizadas, onomatopeyas y rotulación manual que degradan los OCR genéricos, y este modelo reporta un 0,3880 % de CER y un 92,06 % de coincidencia exacta sobre un conjunto de test congelado de 1.612 recortes.

La licencia es Apache 2.0 y los pesos se publican en safetensors BF16, además de assets ONNX validados para despliegue en navegador vía WebGPU. El modelo está pensado exclusivamente para el francés y para la tarea de transcripción de un único bocadillo por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`qwen3_5`), transformer multimodal image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 65.536 a 1.048.576 píxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; assets ONNX validados) |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), ONNX |

## Arquitectura y entrenamiento

El modelo parte de `lightonai/LightOnOCR-3-0.8B` (revisión `36d8636925327c671bd8e479c517a004f7566bd9`) y conserva la arquitectura nativa Qwen3.5 con un codificador visual y un merger que proyecta las características de imagen al espacio del decoder. El procesador aplica un redimensionado Qwen que preserva la relación de aspecto, con un rango de 65.536 a 1.048.576 píxeles por recorte. La entrada es una única imagen RGB de un bocadillo; la salida es únicamente texto, sin coordenadas ni geometría.

El ajuste fino cubrió 793.333.056 de los 852.985.920 parámetros: el modelo de lenguaje completo, el merger y los cuatro últimos bloques de visión. Se usaron pesos maestros en FP32 con estados AdamW, autocast BF16, AdamW fusionado, SDPA, FLA Gated DeltaNet con causal-conv1d SM120, Liger RMSNorm/SwiGLU y entropía cruzada ponderada solo sobre el asistente. El entrenamiento tuvo dos fases: la primera con LR del decoder de 1,2e-5, seis épocas, 60 actualizaciones de warmup, decaimiento coseno y batch efectivo de 32 recortes, con augmentación fotométrica suave; la segunda partió del checkpoint 1175 con LR de 3e-6, tres épocas, diez warmups, sin augmentación y peso de la pérdida EOS duplicado. Los multiplicadores de LR para visión y merger fueron 0,25 y 0,5 respectivamente. El checkpoint retenido es el `checkpoint-1175`, seleccionado únicamente por CER de validación nativa (0,4510 % tras preservar comillas visibles); la consolidación posterior no mejoró esa métrica.

El conjunto de datos es un split congelado y disjunto por página: 7.496 recortes de entrenamiento (860 páginas), 1.648 de validación (184 páginas) y 1.612 de test (185 páginas), con auditoría a nivel de píxel que no encontró recortes idénticos entre splits. La auditoría de anotaciones inspeccionó 34 recortes locales: 16 de entrenamiento fueron consistentes, pero dos anotaciones de validación resultaron claramente incorrectas (recuento de repeticiones y una onomatopeya), y las convenciones de capitalización son mixtas, especialmente en onomatopeyas.

## Capacidades

- Transcripción de texto de un único recorte RGB de bocadillo de manga en francés, preservando mayúsculas, acentos, puntuación y comillas visibles.
- Manejo de tipografías estilizadas, rotulación manual y onomatopeyas, con peso extra en la pérdida para textos cortos y onomatopeyas.
- Salida de solo texto: no genera coordenadas, bounding boxes ni geometría.
- Inferencia con prompt oficial vacío (solo imagen) y `enable_thinking=False`; no se admiten instrucciones de texto adicionales en el flujo validado.
- Despliegue en navegador mediante assets ONNX y WebGPU, con 0,3937 % de CER y una mediana de 176 ms por bocadillo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al francés.
- No dispone de modo de razonamiento (thinking) en la configuración validada.

## Casos de uso

- Traducción asistida de manga: el modelo transcribe cada bocadillo recortado y el pipeline de Poneglyph encadena la traducción; su CER de 0,3880 % reduce las correcciones manuales frente a OCR genéricos en tipografías estilizadas.
- Digitalización de catálogos de manga en francés: procesado por lotes de 1.612 recortes con 92,06 % de coincidencia exacta permite reconstruir el guion de una obra con revisión humana mínima.
- Lectura accesible en el navegador: la versión ONNX/WebGPU a 176 ms por bocadillo permite transcribir páginas en el cliente sin enviar imágenes a un servidor, útil para lectores con discapacidad visual.
- Herramientas de autoría y fansubbing: integración como paso de OCR en editores que necesitan texto plano por bocadillo, con revisión posterior de las onomatopeyas, que concentran la mayoría de errores de capitalización.
- Control de calidad de escaneos: comparar la transcripción del modelo con el texto original para detectar páginas mal escaneadas o recortes defectuosos en un proceso de digitalización.
- Investigación en OCR de dominios estilizados: el conjunto de test congelado y las métricas publicadas permiten reproducir la evaluación y comparar con Surya bajo un protocolo idéntico.
- Preprocesado para pipelines de traducción automática: la salida limpia y sin geometría se puede inyectar directamente en un traductor, ya que el modelo no añade metadatos que haya que filtrar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recortes / páginas de test | 1.612 / 185 |
| CER | 0,3880 % |
| WER | 1,4490 % |
| Coincidencia exacta | 92,06 % |
| Intervalo CER al 95 % (bootstrap por clúster de página) | 0,2977–0,4881 % |
| Salidas vacías o limitadas por tokens | 0 / 0 |
| CER en validación nativa BF16 | 0,4510 % |
| CER en port WebGPU (mediana 176 ms/bocadillo) | 0,3937 % |

Candidatos evaluados antes del test, por CER de validación nativa BF16: `rtx5090-20261012-bubble` 0,4510 %, `rtx5090-20261012-bubble-cer-refinement` 0,5335 %, `rtx5090-20261012-bubble-average` 0,4950 %. La comparación pareada con Surya no estableció una ventaja de CER sobre este último. La evaluación es de dominio local y no constituye una afirmación sobre otros conjuntos de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,7 GB en BF16 para los 852.985.920 parámetros, más el coste de activaciones del codificador visual según la resolución del recorte (hasta 1.048.576 píxeles).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; el autor reporta entrenamiento en una RTX 5090.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs integradas vía WebGPU con los assets ONNX.
- Opciones de despliegue: Transformers (carga nativa validada), ONNX Runtime con WebGPU para navegador, y exportación a otros runtimes a partir de los pesos safetensors.
- Latencia y throughput: mediana de 176 ms por bocadillo en el port WebGPU; no se publican cifras de throughput en GPU nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-Poneglyph | 852.985.920 | recorte de 65.536–1.048.576 px | 0,3880 % | Apache 2.0 | Hugging Face, ONNX |
| Surya (OCR) | no disponible | no disponible | sin ventaja establecida frente a Poneglyph en comparación pareada | no disponible | no disponible |
| poneglyph-lightonocr2-1b-bubble-fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| poneglyph-surya-ocr2-bubble-fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo procesa francés; no se ha validado en otros idiomas.
- Está diseñado para un único recorte de bocadillo por inferencia; la detección de página y las bounding boxes requieren el modelo hermano `poneglyph-lightonocr3-page-fr`.
- No genera coordenadas ni geometría, por lo que no sirve para tareas de layout.
- La auditoría de anotaciones detectó dos etiquetas de validación claramente incorrectas y convenciones de capitalización mixtas, especialmente en onomatopeyas, lo que introduce ruido en las métricas y en el comportamiento esperado.
- La comparación con Surya no estableció una ventaja de CER, así que la elección entre ambos debe basarse en otros factores (latencia, integración, licencia).
- Riesgo de alucinación no cuantificado: no se reportan tasas de salidas inventadas fuera del conjunto de test, y el modelo no se evaluó en dominios distintos del manga francés.
- La evaluación es de dominio local sobre un test congelado; no hay garantías de generalización a otros estilos de manga, escaneos de baja calidad o tipografías no representadas.
- El uso comercial está permitido por Apache 2.0, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Requiere el prompt oficial vacío y `enable_thinking=False`; otros prompts no están validados y pueden degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/LightOnOCR-3-Poneglyph
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo de detección de página: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
- Modelo relacionado Surya: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr
- Modelo relacionado LightOnOCR-2: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Resultados de benchmark: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr/blob/main/benchmark_native.json

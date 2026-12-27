# Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix

## Resumen
PaddleOCR-VL-1.8-Tenstorrent-Tensix es una versión cuantizada en formatos nativos de hardware Tenstorrent (tile-packed `bfloat8_b` y `bfloat4_b`) del modelo de visión-lenguaje PaddleOCR-VL-1.8 de PaddlePaddle, orientado al parseo de documentos y reconocimiento óptico de caracteres. El repositorio lo mantiene Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y distribuye pesos empaquetados a 8 y 4 bits (BFP) para ejecutar el decodificador de texto en chips Tensix (Blackhole).

El modelo base es un VLM de aproximadamente 0,9 mil millones de parámetros con codificador visual NaViT y decodificador ERNIE-4.5, tarea `image-text-to-text`. La relevancia de esta conversión radica en que permite desplegar un OCR-VLM compacto sobre aceleradores Tenstorrent con un tamaño de pesos reducido: 1,53 GB en la variante `bfp8-packed` y 1,40 GB en `bfp4-packed`, frente al modelo base en precisión completa. La licencia es Apache-2.0, idéntica a la del modelo original.

Conviene subir un aviso importante: el runtime `tensix-runner` soporta actualmente solo texto para este modelo y no lee imágenes ni documentos, por lo que, en el estado publicado, la funcionalidad OCR que da nombre al modelo no es ejecutable de extremo a extremo fuera de un entorno de validación propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: codificador visual NaViT + decodificador ERNIE-4.5 (transformer) |
| Parametros totales | ~0,9 B (modelo base; el repo cuantizado ocupa 2,9 GB en total, con carpetas de 1,53 GB y 1,40 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8 tile-packed) y `bfloat4_b` (BFP4 tile-packed); en `bfp4-packed`, el decodificador de texto usa BFP4 calibrado por activaciones y visión/connector permanecen en BFP8; embeddings, LM head, MLP de visión de anchura 4304, normas y sesgos se mantienen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tile-packed para Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`), con utilidades de verificación y desempaquetado a BF16 |
| Libreria declarada | transformers (pipeline `image-text-to-text`) |
| Matrices empaquetadas | 237 matrices lineales empaquetadas (111 de visión/connector y 126 del decodificador de texto) |
| Modelo base / revision | PaddlePaddle/PaddleOCR-VL-1.8, commit `7ce6ff8e4aac` |
| Fecha de publicacion del repo | 20 de diciembre de 2026 (actualizado el 24 de diciembre de 2026) |

## Arquitectura y entrenamiento
El modelo base combina un codificador visual NaViT (procesamiento de imágenes con resolución dinámica) con un decodificador de lenguaje de la familia ERNIE-4.5, siguiendo el esquema habitual de VLM con codificador visual, conector multimodal y decodificador textual. Xylolabs no entrena el modelo: realiza una cuantización post-entrenamiento orientada al formato de datos que consumen los núcleos Tensix de Tenstorrent, empaquetando 237 matrices lineales en bloques con sus escalas; el resto de tensores (embeddings, cabeza de salida, MLP de visión de 4304 canales, normas y sesgos) se conserva en BF16 para no degradar la precisión.

No hay información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO ni sobre técnicas como decodificación especulativa. Tampoco se describe el detalle de calibración de activaciones empleado para los pesos BFP4 del decodificador, más allá de indicarse que es "activation-calibrated".

## Capacidades
- Generación de texto a partir de imágenes en el modelo base (tarea declarada `image-text-to-text`), orientada a parseo de documentos y OCR.
- Reconocimiento de documentos: el modelo base PaddleOCR-VL-1.8 está especializado en extracción de contenido de documentos según la documentación del proyecto original.
- Inferencia de texto con el runtime `tensix-runner` en chip Blackhole; la tarjeta indica explícitamente que la imagen no se procesa en ese flujo.
- Cuantización dual disponible: BFP8 (mayor fidelidad) y BFP4 (menor huella) seleccionables según requisitos de memoria y exactitud.
- Verificación de integridad y desempaquetado a BF16 mediante las herramientas `tensix-bfp-gptq`.
- Soporte de tool calling, agentes, modo de razonamiento (etiquetas think), audio o multimodalidad completa: no disponible en la información proporcionada.

## Casos de uso
- Parseo de documentos impresos en entornos Tenstorrent: en el modelo base, el flujo típico de PaddleOCR-VL sería extraer texto, tablas y estructura de páginas escaneadas; en esta conversión sería aplicable una vez se añada soporte de entrada de imagen al runtime, hoy inexistente.
- Evaluación de cuantización BFP: comparar la fidelidad de `bfp8-packed` frente a `bfp4-packed` respecto a BF16 usando los informes `BENCHMARKS.md` y `quant_report.json` incluidos en el repo, útil para fijar la política de precisión en despliegues.
- Integración en pipelines de digitalización masiva: con las 237 matrices empaquetadas y un peso de 1,4-1,53 GB, encaja en infraestructura de memoria limitada si el runtime completa el soporte visual.
- Prototipado sobre Blackhole: ejecutar prompts de texto con `tensix-runner` para validar que los pesos cuantizados cargan e infieren correctamente en hardware Tenstorrent antes de desarrollo adicional.
- Desempaquetado a BF16 para fine-tuning o validación cruzada: usar `python -m tensix_bfp.packed unpack` para recuperar pesos BF16 y compararlos con el modelo base original en pipelines PyTorch.
- Investigación en cuantización de VLMs: el repo documenta de forma separada el comportamiento de cuantización del decodificador de texto frente a visión y conector, lo que permite analizar el impacto por subsistema.
- Auditoría de reproducibilidad: los archivos `MANIFEST`, `NOTICE` y `quant_report.json` facilitan reconstruir el proceso de cuantización desde la revisión `7ce6ff8e4aac` del modelo base.

## Benchmarks y rendimiento
La tarjeta proporciona métricas de fidelidad de la cuantización medidas en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado), comparando cada variante frente a BF16 en WikiText-2 (40x512) y texto retenido (40x512):

| Variante | Tamano | KL WikiText-2 | Top-1 Wiki | KL retenido | Top-1 retenido | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1,53 GB | 0,014634 | 89,12 % | 0,017107 | 90,29 % | 0,015870 |
| `bfp4-packed/` | 1,40 GB | 0,486887 | 53,07 % | 0,482881 | 52,74 % | 0,484884 |

En `bfp4-packed/`, las 126 matrices del decodificador de texto usan BFP4 calibrado por activaciones y las 111 de visión/connector permanecen en BFP8. La caída de top-1 en BFP4 (del orden de 52-53 % frente a ~90 % en BFP8) indica una pérdida de fidelidad muy significativa apta solo para escenarios tolerantes o experimentales.

No se han publicado resultados de benchmarks de la tarea OCR (por ejemplo ruedas de reconocimiento de caracteres o evaluación de tablas) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: chip Tenstorrent Blackhole (ejecucion via `tensix-runner` v0.2.1 o posterior); también se menciona Wormhole en los avisos de marcas, pero no se especifica soporte de ejecución.
- Huella de pesos: 1,53 GB (`bfp8-packed`) y 1,40 GB (`bfp4-packed`); el repo completo ocupa 2,9 GB.
- Fidelidad medida en NVIDIA H200: las cifras de KL y top-1 se obtuvieron en H200 con PyTorch, no en hardware Tenstorrent.
- VRAM para GPU consumer: no disponible; el runtime de referencia es tensix-runner, no vLLM/llama.cpp.
- Opciones de despliegue: `tensix-runner` (inferencia solo texto con este modelo) y `tensix-bfp-gptq` (verificación y desempaquetado a BF16); vLLM, TGI, llama.cpp u Ollama no aparecen en la documentación.
- Latencia y throughput: no disponibles.
- Requisitos de memoria del chip, número de núcleos Tensix usados y reparto de tensores entre chips: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix (`bfp8-packed`) | ~0,9 B | no disponible | safetensors tile-packed BFP8 para Tensix | Apache-2.0 | Texto solo via tensix-runner |
| Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix (`bfp4-packed`) | ~0,9 B | no disponible | safetensors tile-packed BFP4/BFP8 mixto para Tensix | Apache-2.0 | Fidelidad muy reducida (top-1 ~53 %) |
| PaddlePaddle/PaddleOCR-VL-1.8 (modelo base) | ~0,9 B | no disponible | BF16 safetensors (PyTorch/transformers) | Apache-2.0 | OCR/document parsing completo |
| Otros OCR-VLMs equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la información proporcionada para comparar frente a alternativas como Qwen2.5-VL, GOT-OCR o dots.ocr.

## Limitaciones y advertencias
- El runtime `tensix-runner` para este modelo solo procesa texto: no lee imágenes ni documentos, por lo que la capacidad OCR del modelo base no es utilizable de extremo a extremo con las herramientas actualmente documentadas.
- La variante `bfp4-packed` degrada notablemente la fidelidad: top-1 de 53,07 % en WikiText-2 y 52,74 % en texto retenido, frente a ~89-90 % en `bfp8-packed`. No es recomendable para producción salvo escenarios experimentales.
- Las métricas de exactitud se han medido en NVIDIA H200 en PyTorch, no en hardware Tenstorrent; el rendimiento real en Blackhole no está publicado.
- No se documentan sesgos, idiomas soportados ni evaluación de alucinación; el repo no incluye evaluaciones sobre la tarea OCR.
- La tarjeta contiene notas internas del autor sin resolver (comentarios `TODO` sobre la cadena de licencia y el `base_model`), lo que indica documentación incompleta: la nota afirma que el papel original indica que 1.8 parte de PaddleOCR-VL-1.6, en contradicción con el campo `base_model` del Hub.
- Licencia Apache-2.0 permite uso comercial, pero las marcas de Tenstorrent no pueden usarse como aval; el proyecto es independiente y no está patrocinado por Tenstorrent Inc.
- No hay información sobre longitud de contexto, tipos de documento soportados (manuscrito, tablas, fórmulas) ni idiomas, lo que impide valorar la cobertura real de casos de uso.
- Riesgo de dependencia de un ecosistema muy específico (Blackhole + tensix-runner + tensix-bfp-gptq) con bajo soporte comunitario aparente (0 descargas y 0 likes en el momento de la consulta).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio del modelo base (PaddleOCR): https://github.com/PaddlePaddle/PaddleOCR
- Runtime de inferencia `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización/empaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en tags: arxiv:2612.04209
- Archivos incluidos en el repo: `BENCHMARKS.md`, `quant_report.json`, `MANIFEST`, `LICENSE`, `NOTICE`

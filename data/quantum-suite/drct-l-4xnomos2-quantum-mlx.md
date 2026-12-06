# quantum-suite/DRCT-L-4xNomos2-Quantum-MLX

## Resumen

DRCT-L-4xNomos2-Quantum-MLX es una conversión a formato MLX del modelo de superresolución de imagen 4xNomos2_hq_drct-l, desarrollado originalmente por Philip Hofmann (Phips). El modelo original emplea la arquitectura DRCT-L (Dense Residual Connection Transformer, variante Large) y fue entrenado sobre el conjunto de datos nomosv2 para realizar un aumento de escala 4x de fotografías. Esta versión concreta, publicada por quantum-suite, no es un lanzamiento oficial del autor original, sino una copia en float16 preparada específicamente para Apple Silicon mediante la librería MLX, pensada para integrarse en el ecosistema Quantum Suite (concretamente en la aplicación Quantum Image Upscaler).

La relevancia de este repositorio radica en que permite ejecutar un modelo de superresolución de alta calidad en hardware Apple Silicon sin necesidad de PyTorch ni de CUDA, con un consumo de memoria unificado medido de aproximadamente 1,2 GB para una salida de 1024x1024 y un requisito recomendado de 4 GB. El repositorio es de tamaño reducido (0,1 GB) y contiene un único archivo de pesos safetensors de 113,5 MB en float16, junto con un manifiesto de conversión que documenta hashes SHA-256 y la procedencia exacta del modelo upstream.

Se trata de un modelo de visión por computador especializado exclusivamente en image-to-image (upscaling), no de un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Su utilidad es acotada pero concreta: restauración y ampliación de fotografías en flujos de trabajo sobre macOS con chip de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DRCT-L (Dense Residual Connection Transformer, variante Large) |
| Parametros totales | no disponible (pesos float16 de 113,5 MB; el archivo upstream float32 es de 242.543.780 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | float16 (única variante publicada, sin cuantización adicional) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) + manifiesto JSON de conversión (qiu-model.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DRCT (Dense Residual Connection Transformer), presentada en el paper "DRCT: Saving Image Super-Resolution Away from Information Bottleneck" (Hsu, Lee y Chou, CVPR Workshops 2024). DRCT introduce conexiones residuales densas dentro del transformer para mitigar el cuello de botella de información que afecta a las arquitecturas de superresolución basadas en transformers profundos. La variante L corresponde al tamaño Large de la familia. El modelo original fue entrenado por Philip Hofmann sobre el dataset nomosv2, orientado a fotografías de alta calidad, y realiza un factor de escala fijo de 4x.

Esta versión concreta no ha sido reentrenada, ajustada ni fusionada: la conversión consiste únicamente en un cast de todos los tensores de float32 a float16 mediante la herramienta `qiu-engine --convert drct` (commit c94e1959e316cb29addc1a4f876ebe145a83d5ce), manteniendo nombres, formas y valores salvo el redondeo propio del float16. La conversión es determinista: reejecutarla produce un archivo byte a byte idéntico (SHA-256 `721215dd7cd7d47e39bb3123792fed8deb2e232476df73b254711f1ca381f410`). No se documenta información sobre el número de tokens, composición del dataset ni técnicas de RLHF/DPO, ya que no aplican a un modelo de superresolución.

## Capacidades

- Superresolución de imagen con factor de escala fijo 4x (image-to-image).
- Restauración de detalle en fotografías de alta calidad, gracias al entrenamiento sobre nomosv2.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de CUDA ni PyTorch.
- Integración con el motor `qiu-engine` y la aplicación Quantum Image Upscaler.
- Validación mínima publicada: un recorte de 256x256 ampliado a 1024x1024 con salida finita y distinta de un reescalado bicúbico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Restauración de fotografías en macOS: ampliar imágenes de 256x256 a 1024x1024 en equipos con chip M1/M2/M3/M4 aprovechando el backend MLX y el consumo medido de ~1,2 GB de memoria unificada.
- Preparación de material gráfico para impresión: ampliación 4x de recortes fotográficos antes de maquetación, con la ventaja de ejecutarse localmente sin enviar imágenes a servicios en la nube.
- Integración en la aplicación Quantum Image Upscaler: el modelo se instala y ejecuta a través del almacén compartido de Quantum Suite (`qiu-engine`), por lo que encaja directamente en ese flujo de trabajo de escritorio.
- Procesamiento por lotes en portátiles Apple: al requerir solo 4 GB de memoria unificada recomendados, permite ampliar lotes de imágenes en un MacBook sin GPU dedicada.
- Prototipado de pipelines de restauración de imagen: sirve como componente de upscaling dentro de experimentos que ya usan MLX, evitando mezclar stacks de PyTorch y MLX en el mismo entorno.
- Archivado y digitalización: mejora de recortes de baja resolución de documentos fotográficos o escaneos antes de almacenarlos, siempre que se acepte un factor fijo de 4x y no se requiera control fino del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación funcional (un recorte de 256x256 ampliado a 1024x1024, salida finita y distinta de bicúbico) y un pico de memoria medido de aproximadamente 1,2 GB para esa salida, sin métricas de calidad como PSNR o SSIM.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB (pico medido ≈ 1,2 GB para una salida de 1024x1024).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este repositorio; para CUDA/PyTorch debe usarse el modelo upstream Phips/4xNomos2_hq_drct-l.
- Cabe en cualquier Mac con chip de la serie M con al menos 8 GB de memoria unificada; el requisito de 4 GB deja margen para el resto del sistema.
- Despliegue: exclusivamente a través de `qiu-engine` / Quantum Image Upscaler; no es compatible como drop-in con PyTorch ni neosr, ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRCT-L-4xNomos2-Quantum-MLX (este) | no disponible (113,5 MB float16) | no aplica | sin benchmarks publicados | CC BY 4.0 | Hugging Face, MLX |
| Phips/4xNomos2_hq_drct-l (upstream) | no disponible (242,5 MB float32) | no aplica | sin benchmarks en esta ficha | CC BY 4.0 | Hugging Face, PyTorch/neosr |
| Otros modelos DRCT (familia DRCT del paper CVPR 2024) | no disponible | no aplica | métricas en el paper original, no reproducidas aquí | según release | GitHub ming053l/DRCT |

La comparación directa con alternativas de la misma categoría (por ejemplo, otros upscalers 4x como Real-ESRGAN o SwinIR) no está disponible en la información proporcionada; no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un lanzamiento oficial del autor original; es una conversión de terceros (quantum-suite) y debe citarse como tal.
- El cast a float16 puede introducir diferencias numéricas frente al original float32; no se ha publicado una evaluación de calidad que lo cuantifique.
- Factor de escala fijo 4x: no admite otros factores ni control fino del resultado.
- Sin benchmarks de calidad (PSNR, SSIM, LPIPS) publicados; la única validación es funcional.
- Exclusivo para Apple Silicon con MLX; no es drop-in para PyTorch/neosr ni para GPUs NVIDIA.
- Dependencia de la aplicación Quantum Image Upscaler y del motor `qiu-engine`; no se documenta una API independiente.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a Philip Hofmann (Phips) y mención de los cambios realizados (cast a float16 y adición del manifiesto).
- La model card upstream presenta una discrepancia menor en la licencia ("CC-BY-0.4" en el cuerpo frente a `cc-by-4.0` en los metadatos); este repositorio adopta CC BY 4.0.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de artefactos o detalles inventados propios de los modelos de superresolución; no se documenta su comportamiento en rostros, texto o imágenes médicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/DRCT-L-4xNomos2-Quantum-MLX
- Modelo upstream: https://huggingface.co/Phips/4xNomos2_hq_drct-l/tree/b2a537e13edc4c1108506df04ee0807ffc927d74
- Releases del autor original: https://github.com/Phhofm/models/releases/tag/4xNomos2_hq_drct-l
- Repositorio de la arquitectura DRCT: https://github.com/ming053l/DRCT
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

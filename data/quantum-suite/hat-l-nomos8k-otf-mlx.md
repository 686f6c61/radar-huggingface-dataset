# quantum-suite/HAT-L-Nomos8k-otf-MLX

## Resumen

HAT-L-Nomos8k-otf-MLX es una conversión a float16 y formato MLX del checkpoint de superresolución de imágenes `4xNomos8kHAT-L_otf`, entrenado por Philip Hofmann (Phhofm) sobre la arquitectura HAT (Hybrid Attention Transformer) de XPixelGroup. El modelo realiza upscaling fotográfico de factor 4x y está entrenado con degradaciones on-the-fly, lo que le permite manejar cierto nivel de compresión JPEG, desenfoque y ruido en la entrada. Según el autor del checkpoint original, es el más nítido y lento de los upscalers fotográficos de la suite Quantum Upscaler.

El repositorio lo publica quantum-suite como parte de su catálogo de modelos para Apple Silicon, empaquetado en el layout que carga el motor Quantum Upscaler (manifest `quantum-model.json` más pesos en `native/model/model.safetensors`). No es un lanzamiento oficial de Phhofm: se trata de una conversión de pesos sin reentrenamiento, fine-tuning, merging ni pruning; los valores difieren del original únicamente por el redondeo a float16.

Es relevante para desarrolladores que trabajen en pipelines de restauración y ampliación fotográfica sobre macOS con chips Apple Silicon, ya que integra un modelo de superresolución de referencia (HAT-L) en el ecosistema MLX con verificación de procedencia (SHA-256 del origen y del resultado) y pruebas de paridad numérica frente a la implementación oficial en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HAT (Hybrid Attention Transformer), red HAT-L |
| Parametros totales | no disponible (82.327.406 bytes en fp16, 1710 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | solo fp16 (sin cuantizar); el autor indica que no hay variantes cuantizadas |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (fp16), layout PyTorch original; no es layout nativo MLX |

## Arquitectura y entrenamiento

La red es HAT-L, un transformer híbrido para restauración de imágenes de XPixelGroup (commit `1638a9a822581657811867bf670717f8371fc3e5`, licencia Apache-2.0). El checkpoint original, `4xNomos8kHAT-L_otf.safetensors` (SHA-256 `80fbb305d7bdcdc00ef0281f2180d2d7fdb2b573c7c159755957b4f32c7bd0bf`), fue entrenado por Philip Hofmann con degradaciones on-the-fly sobre su propio dataset de fotografías, lo que explica su tolerancia a JPEG, blur y ruido. El repositorio no documenta el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplica en este dominio).

La conversión realizada por quantum-suite carga el checkpoint original verificando su SHA-256, usa la entrada `params_ema` cuando existe (o el state dict plano en su defecto), elimina los contadores `num_batches_tracked` de BatchNorm (sin papel en inferencia), castea todos los tensores a float16 y los escribe como safetensors conservando los nombres y layouts PyTorch (convoluciones `[out, in, kH, kW]`); el motor de Quantum Upscaler transpone al cargar. El conversor es `tools/photo_convert.py` (SHA-256 `50debb3585449f656e0cbb5de54058d84120667fa74ab3ef7a238a4ef218ff4b`). Las pruebas de paridad del motor reportan un error relativo máximo de 2,7e-6 frente al port en fp32 y una desviación absoluta máxima de 0,0062 en fp16 (imágenes en rango 0..1), con tiling equivalente a `tile_process` del código oficial.

## Capacidades

- Superresolución fotográfica 4x: amplía imágenes manteniendo textura fina (ejemplo del autor: 800x533 a 3200x2132).
- Robustez ante degradaciones: entrenado con degradaciones on-the-fly, tolera compresión JPEG, desenfoque y ruido moderados en la entrada.
- Procesamiento por teselas: soporta tiling con el mismo esquema `tile_process` del código oficial, lo que permite imágenes de mayor tamaño con memoria acotada.
- Enfoque en calidad sobre velocidad: el autor lo describe como el más nítido y el más lento de los upscalers fotográficos de la suite.
- Inferencia en Apple Silicon mediante MLX a través del motor Quantum Upscaler.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de archivo fotográfico: ampliar fotografías escaneadas de baja resolución a 4x preservando detalle de textura, adecuado cuando la calidad prima sobre el tiempo de proceso.
- Preparación de material para impresión: escalar imágenes de 800x533 a 3200x2132 para salidas a mayor tamaño sin pérdida apreciable de nitidez.
- Recuperación de fotos comprimidas: al haberse entrenado con degradaciones on-the-fly, puede aplicarse a imágenes con artefactos JPEG o ligero desenfoque para recuperar definición.
- Pipelines de edición en macOS: integración en flujos de trabajo sobre Apple Silicon a través de Quantum Upscaler, con carga desde el almacén compartido de modelos (id de catálogo `hat-l-nomos8k-otf`).
- Procesado por lotes con tiling: ampliación de imágenes de resolución media-alta dividiéndolas en teselas para limitar el pico de memoria, replicando el `tile_process` oficial.
- Evaluación y comparación de upscalers: al estar empaquetado con manifest de procedencia y hashes, sirve como referencia reproducible para comparar frente a otros modelos de la misma suite.
- Investigación en superresolución: reproducción de resultados de HAT-L en entornos MLX con paridad numérica verificada frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la información disponible. El repositorio solo documenta pruebas de paridad numérica frente a la implementación oficial:

| Prueba | Resultado |
|---|---|
| Error relativo máximo, salida fp32 frente a referencia oficial fp32 en CPU | 2,7e-6 |
| Desviación absoluta máxima, fp16 frente al port fp32 (imágenes 0..1) | 0,0062 |
| Tiling | equivalente a `tile_process` del código oficial |

El autor advierte explícitamente de que no se han medido la calidad visual en la aplicación, la velocidad, el pico de memoria en producción ni imágenes por encima de 1 MP, y que `recommendedMemoryGB` del manifest es un marcador de posición, no una medición.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible como medición; el manifest incluye `recommendedMemoryGB` pero es un valor provisional. Los pesos ocupan 82,3 MB en fp16, por lo que el modelo en sí es muy ligero; el consumo real depende de la resolución y del tiling.
- GPU recomendadas: el repositorio está orientado a Apple Silicon (MLX). No se documentan requisitos para GPU NVIDIA o AMD.
- GPU de consumo: por tamaño de pesos (82 MB) cabría en cualquier GPU moderna, pero la ruta soportada y probada es Apple Silicon vía Quantum Upscaler.
- Opciones de despliegue: motor Quantum Upscaler (ruta principal); para PyTorch, chaiNNer u otros motores se recomienda usar el archivo original de Phhofm, ya que este safetensors no está en layout nativo MLX.
- Latencia y throughput: no disponibles; el autor describe el modelo como el más lento de la suite, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada solo menciona otros upscalers de la suite Quantum Upscaler sin dar nombres, parámetros ni resultados comparables, por lo que no es posible construir una tabla rigurosa.

## Limitaciones y advertencias

- No es un lanzamiento oficial del autor del checkpoint; es una conversión de pesos sin reentrenamiento. Cualquier cambio de comportamiento frente al original se debe al redondeo a fp16.
- No se ha evaluado la calidad visual en la aplicación ni con imágenes por encima de 1 MP; las pruebas de paridad son numéricas, no perceptuales.
- El bound de fp16 está medido contra el port en fp32, no contra la red oficial en fp16.
- `recommendedMemoryGB` del manifest es un marcador de posición, no una medición de memoria.
- Los derechos sobre los datos de entrenamiento (dataset de fotografías del autor) no quedan establecidos por este repositorio.
- Licencia CC BY 4.0: permite uso comercial con atribución a Philip Hofmann (Phhofm) y a la arquitectura HAT (Xiangyu Chen et al., Apache-2.0); es necesario conservar la atribución y el NOTICE.
- El archivo no está en layout nativo MLX: los nombres y layouts son los de PyTorch y el motor transpone al cargar; usarlo fuera de Quantum Upscaler requiere adaptación.
- Modelo lento por diseño: el propio autor lo sitúa como el más lento de la suite, poco adecuado para procesado en tiempo real.
- Sin capacidades de lenguaje, tool calling ni agentes; no debe evaluarse con métricas de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/HAT-L-Nomos8k-otf-MLX
- Checkpoint original: https://github.com/Phhofm/models/releases/download/4xNomos8kHAT-L_otf/4xNomos8kHAT-L_otf.safetensors
- Repositorio de modelos de Phhofm: https://github.com/Phhofm/models
- Arquitectura HAT (XPixelGroup): https://github.com/XPixelGroup/HAT (commit `1638a9a822581657811867bf670717f8371fc3e5`)
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

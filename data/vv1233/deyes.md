# vv1233/DEYES

## Resumen

DEYES es un modelo de eliminación de ruido (denoising) orientado a renderizado Monte Carlo y path tracing, desarrollado por Vaibhav Vavilala y D. A. Forsyth y publicado por el usuario vv1233 en Hugging Face. Su propósito es reconstruir imágenes HDR lineales limpias a partir de renderizados con muy pocas muestras por píxel, un cuello de botella clásico en producción gráfica, usando además información geométrica auxiliar (profundidad, normales, albedo y movimiento).

Se publican dos variantes: DEYES-default, basada en ConvNeXt-S, con lectura de 3 fotogramas pasados y 3 futuros, y DEYES-interactive, basada en ConvNeXt-T y de naturaleza causal para uso interactivo. Ambas disponen de versiones tras un ajuste fino con cuantización INT8 (QAT) que sirven de origen para motores TensorRT.

El modelo parte de pesos preentrenados de DINOv3, y la ficha reporta 35,53 dB (default) y 34,70 dB (interactive) sobre el conjunto de test de Mitsuba con 39 escenas y 4 muestras por píxel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-S (DEYES-default) y ConvNeXt-T (DEYES-interactive), inicializados desde DINOv3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; default lee 3 fotogramas pasados y 3 futuros) |
| Tipos de cuantizacion | fp32 (por defecto); INT8 tras QAT (pesos fp32 + rangos INT8) |
| Idiomas soportados | no disponible |
| Licencia | DINOv3 License (etiqueta `license: other`, `dinov3-license`) |
| Formato de pesos | `.pt` (PyTorch); motor TensorRT generado a partir de la variante QAT |

## Arquitectura y entrenamiento

DEYES emplea una red de tipo convolucional moderno (ConvNeXt) inicializada a partir de DINOv3, el modelo de autoaprendizaje visual de Siméoni et al. (2025). El modelo recibe como entrada color HDR lineal ruidoso, profundidad, normales, albedo y, en secuencias, movimiento, con un filtro de píxel en forma de caja de como máximo 1 píxel de ancho, y produce color HDR lineal limpio. La variante default (ConvNeXt-S) agrega contexto temporal de 3 fotogramas hacia atrás y 3 hacia delante; la variante interactive (ConvNeXt-T) es causal para responder en tiempo real.

El entrenamiento utiliza Noisebase SampleSet v1, un conjunto de datos de renderizado con ruido que no se distribuye en el repositorio. No se especifica en la información disponible el número de tokens o el volumen exacto de escenas, ni si se aplicó RLHF o DPO (no aplica a un modelo de reconstrucción de imagen). La contribución técnica destacada es el uso de priors visuales preentrenados (DINOv3) para el denoising espacio-temporal de Monte Carlo, junto con un flujo de cuantización INT8 (QAT) pensado para despliegue con TensorRT.

## Capacidades

- Eliminación de ruido en renderizados Monte Carlo y path tracing con muy pocas muestras por píxel (reportado con 4 spp).
- Reconstrucción de color HDR lineal a partir de entradas HDR lineales, profundidad, normales, albedo y vectores de movimiento.
- Procesamiento de secuencias espacio-temporal: la variante default incorpora 3 fotogramas pasados y 3 futuros.
- Inferencia causal en tiempo real con la variante interactive (ConvNeXt-T).
- Compatibilidad con cuantización INT8 mediante QAT para aceleración con TensorRT.
- No es un modelo de texto ni de visión general: no soporta tool calling, agentes, razonamiento multilingüe ni capacidades de audio.

## Casos de uso

- Renderizado offline de animación: usar DEYES-default para limpiar secuencias renderizadas con 4 spp, reduciendo el coste de cómputo de render por fotograma al ampliar la ventana temporal de 3 fotogramas pasados y 3 futuros.
- Revisión interactiva en viewport: emplear DEYES-interactive, que es causal y de menor tamaño (ConvNeXt-T), para previsualizar escenas con ruido bajo mientras el artista ajusta materiales e iluminación.
- Producción de visualización arquitectónica: reconstruir imágenes HDR lineales con profundidad y normales auxiliares antes del tone mapping, manteniendo rangos dinámicos altos.
- Integración en pipelines de DCC: pipeline image-to-image que recibe los AOVs (profundidad, normales, albedo) de motores como Mitsuba o Blender Cycles y aplica DEYES como paso de postproceso.
- Despliegue en producción con TensorRT: usar las variantes QAT (`deyes_default_qat.pt`, `deyes_interactive_qat.pt`) para generar motores TensorRT con precisión INT8 y reducir latencia.
- Evaluación e investigación en denoising: servir como baseline reproducible sobre Noisebase SampleSet v1 y sobre el test de Mitsuba de 39 escenas.
- Prototipado en navegador: la variante interactiva permite demos web (existe una demo pública en deyes-webdemo.pages.dev) para validar calidad antes de desplegar localmente.

## Benchmarks y rendimiento

| Modelo | Conjunto de test | Muestras por píxel | PSNR |
|---|---|---|---|
| DEYES-default (ConvNeXt-S) | Mitsuba, 39 escenas | 4 spp | 35,53 dB |
| DEYES-interactive (ConvNeXt-T) | Mitsuba, 39 escenas | 4 spp | 34,70 dB |

No se han publicado en la información disponible resultados adicionales (SSIM, LPIPS, tiempos de inferencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- El repositorio pesa 0,7 GB en total; cada variante fp32 es de tamaño reducido (ConvNeXt-S/T), por lo que la inferencia cabe con holgura en GPU de consumo.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos, es previsible que se sitúe en el orden de pocos GB, aunque no se ha publicado la cifra.
- GPU recomendadas: no disponible. Por el soporte explícito de TensorRT, se orienta a GPU NVIDIA (Ampere, Ada o Hopper); también debería ser viable en RTX 4090, RTX 3090 y gamas inferiores.
- Opciones de despliegue: inferencia PyTorch con los `.pt`, exportación a TensorRT a partir de las variantes QAT (INT8). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto temporal | PSNR (Mitsuba, 4 spp) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DEYES-default | ConvNeXt-S + DINOv3 | 3 pasados + 3 futuros | 35,53 dB | DINOv3 License | Hugging Face + GitHub + demo web |
| DEYES-interactive | ConvNeXt-T + DINOv3 | Causal | 34,70 dB | DINOv3 License | Hugging Face + GitHub + demo web |

No se han identificado en la información disponible otros modelos comparables con datos numéricos publicados; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Licencia DINOv3 License: es una licencia con condiciones específicas (no es Apache 2.0 ni MIT); hay que revisar `LICENSE.md` antes de cualquier uso comercial o de redistribución.
- Los pesos derivan de DINOv3, por lo que heredan las restricciones de dicha licencia.
- El modelo está especializado en denoising de renderizados Monte Carlo: no sirve para generación de imagen, texto ni tareas generales de visión.
- Requiere como entrada los AOVs auxiliares (profundidad, normales, albedo, movimiento) y color HDR lineal; no funciona con imágenes LDR o sin esas capas.
- Limitado a un filtro de píxel en forma de caja de como máximo 1 píxel de ancho; filtros más anchos pueden degradar el resultado.
- El conjunto de entrenamiento (Noisebase SampleSet v1) no se incluye en el repositorio.
- Riesgo de artefactos o alucinación visual en escenas muy ruidosas o fuera de la distribución de entrenamiento; consúltese la sección de límites del paper.
- No se han publicado datos de sesgo ni evaluación multilingüe (no aplica).
- Verificar la integridad de los pesos con `sha256sum -c SHA256SUMS` antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vv1233/DEYES
- Paper (arXiv): https://arxiv.org/abs/2612.41484
- Página del proyecto: https://deyes-denoise.pages.dev/
- Demo en navegador: https://deyes-webdemo.pages.dev/
- Código, inferencia y entrenamiento: https://github.com/vibe007/DEYES
- Noisebase SampleSet v1: https://github.com/balintio/noisebase
- Licencia DINOv3 (referencia): https://github.com/facebookresearch/dinov3

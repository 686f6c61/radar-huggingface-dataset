# y0urOy/Video-Mirai

## Resumen

Video-Mirai es un generador de vídeo texto-a-vídeo autorregresivo y causal desarrollado por y0urOy (Yonghao Yu, Lang Huang, Runyi Li, Zerun Wang y Toshihiko Yamasaki), presentado en NeurIPS 2026 bajo el título "Autoregressive Video Diffusion Models Need Foresight". El modelo parte del backbone Wan2.1-T2V-1.3B de Wan-AI y lo entrena con un objetivo de anticipación de segmentos futuros, de modo que el generador causal predice lo que vendrá en lugar de limitarse a reproducir el pasado. Resuelve el problema de la degradación de consistencia cuando se generan vídeos largos de forma autorregresiva.

Se publican dos checkpoints de 1.3B parámetros que comparten arquitectura y difieren solo en cuántos fotogramas latentes generan por paso autorregresivo: la variante chunk-wise (3 fotogramas latentes por paso) y la frame-wise (1 fotograma latente por paso). Ambos producen clips de 5 s (81 fotogramas) y de 30 s (489 fotogramas) a 832 × 480 y 16 fps con el mismo checkpoint descargado. La relevancia actual está en que demuestra que una estrategia de entrenamiento con "foresight" permite mantener coherencia de sujeto y fondo durante 30 s con un modelo de solo 1.3B parámetros, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de vídeo difusivo causal autorregresivo sobre backbone Wan2.1-T2V-1.3B |
| Parametros totales | 1.3B (generador Causal-Forcing) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; genera clips de 5 s (81 fotogramas) y 30 s (489 fotogramas) a 16 fps |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; los prompts del ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) más fichero de configuración `inference.yaml` |

## Arquitectura y entrenamiento

Video-Mirai es un modelo de difusión para vídeo de tipo causal y autorregresivo construido sobre el generador Wan2.1-T2V-1.3B. La innovación principal es el entrenamiento con "foresight": el generador causal se entrena para anticipar segmentos futuros del vídeo, lo que mitiga el error acumulado típico de la generación autorregresiva de vídeo largo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en el material proporcionado.

Los dos checkpoints publicados difieren en la granularidad del paso autorregresivo. La variante chunk-wise genera 3 fotogramas latentes por paso y la frame-wise genera 1 fotograma latente por paso. Para la variante frame-wise, la clave `generator` del checkpoint contiene los pesos EMA usados en la evaluación de 5 s. El repositorio ocupa 11.6 GB e incluye los pesos de ambas variantes junto con sus ficheros `inference.yaml`.

## Capacidades

- Generación de vídeo texto-a-vídeo de forma autorregresiva y causal.
- Generación de clips de 5 s (81 fotogramas) y de 30 s (489 fotogramas) a 832 × 480 y 16 fps.
- Coherencia de sujeto y de fondo a lo largo de 30 s, medida con las métricas de consistencia de VBench.
- Dos modos de generación: chunk-wise (3 fotogramas latentes por paso) y frame-wise (1 fotograma latente por paso).
- Evaluación reproducible con VBench (16 dimensiones a 5 s; 3 métricas de consistencia a 30 s sobre 200 prompts de MovieGen).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Publicidad y contenido para redes sociales: generar clips de 5 s de producto o paisaje a partir de un prompt de texto, usando la variante chunk-wise por su mayor puntuación VBench (84.62) y su menor coste de pasos autorregresivos.
- Vídeo de formato largo para fondos y cabeceras: producir clips de 30 s a 832 × 480 con consistencia de sujeto y fondo, adecuados como fondo animado en webs o presentaciones.
- Prototipado rápido de ideas audiovisuales: iterar prompts en inglés con la variante frame-wise (83.60 en VBench 5 s) para explorar conceptos antes de una producción mayor.
- Investigación en generación de vídeo autorregresiva: reproducir los experimentos de VBench con los scripts `scripts/benchmark.py` para comparar estrategias de foresight frente a generadores causales sin anticipación.
- Generación de material sintético para entrenamiento de modelos de visión: crear clips controlados de 5 s y 30 s con prompts específicos para aumentar datasets de vídeo.
- Demostraciones y evaluación de calidad: usar los 200 prompts fijos de MovieGen para medir consistencia a 30 s y comparar variantes chunk-wise y frame-wise en un entorno controlado.
- Integración en pipelines de creación de contenido: descargar el checkpoint y el backbone Wan2.1-T2V-1.3B, ejecutar `scripts/inference.sh` con `DURATION=5s` o `30s` y recoger los resultados en `samples/$VARIANT/`.

## Benchmarks y rendimiento

Resultados publicados en la model card (tablas 5 y 7 del paper):

| Modelo | Fotogramas latentes por paso | VBench 5 s (Total) | VBench 30 s Consistencia Sujeto / Fondo / Global |
|---|---|---|---|
| Chunk-wise | 3 | 84.62 | 88.47 / 91.94 / 25.03 |
| Frame-wise | 1 | 83.60 | 76.90 / 85.07 / 23.66 |

En los mismos 200 prompts de MovieGen, el checkpoint frame-wise publicado obtiene 79.37 / 86.28 / 23.96 a 30 s. La puntuación total de 5 s combina calidad (80 %) y semántica (20 %). La evaluación de 5 s cubre las 16 dimensiones de VBench con cinco semillas; la de 30 s evalúa las tres métricas de consistencia con una semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 11.6 GB y el backbone es de 1.3B parámetros, pero no se declara el pico de memoria.
- GPU recomendadas: no disponible en la model card; el setup requiere entorno CUDA según el repositorio de código.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: inferencia mediante el repositorio oficial (`scripts/inference.sh`, `inference.py`) con entorno CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | VBench 5 s | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Video-Mirai (chunk-wise) | 1.3B | 5 s y 30 s | 84.62 | Apache 2.0 | Hugging Face y GitHub |
| Video-Mirai (frame-wise) | 1.3B | 5 s y 30 s | 83.60 | Apache 2.0 | Hugging Face y GitHub |
| Wan2.1-T2V-1.3B | 1.3B | no disponible en la información | no disponible | no disponible en la información | Hugging Face (Wan-AI) |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos; se desconoce su comportamiento en prompts sensibles.
- Riesgo de alucinación visual y de deriva semántica en generaciones largas: la métrica global de consistencia a 30 s es baja (25.03 en chunk-wise y 23.66 en frame-wise), lo que indica que la coherencia global con el prompt se degrada con la duración.
- Los idiomas soportados no están declarados; los ejemplos de la model card usan prompts en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el backbone Wan2.1-T2V-1.3B se distribuye por Wan-AI y sus términos deben verificarse por separado.
- El repositorio pesa 11.6 GB y requiere descargar además el backbone Wan2.1-T2V-1.3B; no se documentan requisitos de VRAM ni latencias, por lo que el coste de despliegue debe medirse en el entorno objetivo.
- No se documentan cuantizaciones ni formatos alternativos a `model.pt`; no hay soporte declarado para motores de inferencia estándar como vLLM u Ollama.
- La evaluación de 30 s usa una sola semilla sobre 200 prompts fijos, por lo que la variabilidad entre ejecuciones no está caracterizada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/y0urOy/Video-Mirai
- Paper (arXiv): https://arxiv.org/abs/2606.03971
- Código: https://github.com/y0urOy/Video-Mirai
- Página del proyecto y demos: https://y0uroy.github.io/Video-Mirai/
- Checkpoint chunk-wise: https://huggingface.co/y0urOy/Video-Mirai/blob/main/chunkwise/model.pt
- Checkpoint frame-wise: https://huggingface.co/y0urOy/Video-Mirai/blob/main/framewise/model.pt
- Backbone Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B

# ussoewwin/SeedVR2-ConvRot-INT8-and-w4a8

## Resumen

SeedVR2-ConvRot-INT8-and-w4a8 es un repositorio de pesos cuantizados del Diffusion Transformer (DiT) de SeedVR2, un modelo de reescalado de vídeo (video upscaler) desarrollado originalmente por ByteDance Seed. El autor del repositorio, ussoewwin, publica versiones cuantizadas en INT8 y W4A8 con una transformación ortogonal Hadamard denominada ConvRot, diseñadas para ejecutarse de forma nativa en ComfyUI y TensorRT.

El problema que resuelve es el alto coste de memoria del DiT original: el modelo 7B en FP16 ocupa 15,35 GB, mientras que la variante W4A8 lo reduce a 4,44 GB (una reducción del 71,1 %) y la INT8 a 8,12 GB. Esto permite inferencia de vídeo de baja precisión en GPUs de consumo con un pico de VRAM de 5,69 GiB (W4A8) u 8,53 GiB (INT8), con una aceleración reportada de hasta 9,0x frente al baseline FP16.

El repositorio incluye checkpoints para los modelos base y "sharp" de 7B y 3B, con licencia Apache 2.0 y formato safetensors. Es relevante ahora porque la cuantización W4A8 con rotación ortogonal permite mantener la fidelidad de trayectoria (coseno latente medio de 0,98672 en 7B W4A8) mientras se reduce drásticamente el footprint de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), variante NaDiT de SeedVR2 |
| Parametros totales | 7B y 3B (segun checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 tensorwise (`int8_tensorwise`) y W4A8 asimetrico (`asym_w4a8_int8`), ambos con ConvRot |
| Idiomas soportados | No disponible (modelo de video-to-video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT4 empaquetado en `torch.int8` para W4A8) |

## Arquitectura y entrenamiento

SeedVR2 es un Diffusion Transformer (DiT) para reescalado de vídeo, con variantes NaDiT de 7B y 3B parámetros. La cuantización aplicada por este repositorio es W4A8 asimétrica: los pesos se almacenan en INT4 empaquetado en `torch.int8` con forma `[out_features, in_features // 2]`, y las activaciones en INT8. La innovación técnica central es ConvRot, una transformación ortogonal Hadamard normalizada ($H_{256} \cdot H_{256}^T = I$) aplicada offline sobre la dimensión de reducción K con grupos de 256 canales, que mitiga los outliers de activación y peso que degradan la precisión al truncar a 4 bits.

El esquema de escalado es jerárquico de dos niveles: una escala por canal en FP32 multiplicada por una escala relativa por grupo en FP8 (`e4m3fn`), con tamaño de grupo de 16 canales para los pesos. En el modelo 7B se cuantizan 288 capas de proyección 2D de atención y MLP de los bloques transformer, mientras que 842 capas sensibles (norms, biases, RoPE, embeddings y cabezas de salida) se mantienen estrictamente en FP16. No se dispone de información sobre los datos de entrenamiento originales ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Reescalado de vídeo (video-to-video upscaling) mediante difusión.
- Inferencia de baja precisión nativa en ComfyUI con TensorRT.
- Cuantización W4A8 asimétrica con rotación ortogonal ConvRot para preservar la fidelidad de trayectoria.
- Variantes "sharp" orientadas a mayor nitidez en la salida.
- Checkpoints para modelos de 7B y 3B, en versiones base y sharp.
- Preservación en FP16 de capas sensibles (norms, biases, RoPE, embeddings, cabezas de salida).
- No se reportan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo de vídeo.

## Casos de uso

- Restauración y reescalado de vídeo en ComfyUI: el modelo se integra como nodo de video-to-video con pesos W4A8 o INT8, permitiendo procesar vídeo en GPUs de consumo con pico de 5,69 GiB (W4A8).
- Upscaling de material de archivo en producción audiovisual: la variante 7B W4A8 reduce el footprint a 4,44 GB en disco y 5,69 GiB de VRAM, adecuada para estaciones de trabajo con RTX de gama alta.
- Pipelines de vídeo en tiempo casi real: la aceleración reportada de ~9,0x (14,32 s frente a 129,41 s del baseline FP16) permite flujos de trabajo interactivos.
- Despliegue en entornos con VRAM limitada: la variante 3B W4A8 ocupa 2,21 GB en disco y mantiene 5,69 GiB de pico, útil en GPUs de 8 GB.
- Investigación en cuantización de DiT: el repositorio incluye scripts de benchmark multi-seed (`seedvr2_w4a8_traj_compare.py`, `seedvr2_int8_traj_compare.py`) para evaluar fidelidad de trayectoria.
- Producción con requisitos de nitidez: las variantes "sharp" (7B Sharp W4A8 con 11,18 s de tiempo de pared) ofrecen mayor nitidez a costa de un coseno latente menor (0,97682).
- Integración en TensorRT: los pesos están preparados para el plugin ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT.

## Benchmarks y rendimiento

Resultados de benchmark multi-seed (25 semillas deterministas, de 42 a 99999) reportados en la model card:

| Modelo y modo | Tiempo de inferencia | VRAM pico | Coseno latente medio | Rango de coseno | Veredicto misma imagen | Bifurcaciones |
|---|---:|---:|---:|---:|---:|---:|
| 7B ConvRot INT8 | 24,51 s | 8,53 GiB | 0,99892 | 0,99870 ~ 0,99902 | 25/25 | 0/25 |
| 7B ConvRot W4A8 | 14,32 s | 5,69 GiB | 0,98672 | 0,98579 ~ 0,98759 | 25/25 | 0/25 |
| 7B Sharp ConvRot INT8 | 24,50 s | 8,53 GiB | 0,99766 | 0,99707 ~ 0,99796 | 25/25 | 0/25 |
| 7B Sharp ConvRot W4A8 | 11,18 s | 5,69 GiB | 0,97682 | 0,97505 ~ 0,97789 | N/A (alta nitidez) | 0/25 |
| 3B ConvRot INT8 | 9,55 s | 5,69 GiB | 0,99724 | 0,99679 ~ 0,99750 | 25/25 | 0/25 |
| 3B ConvRot W4A8 | 9,02 s | 5,69 GiB | 0,97093 | 0,96981 ~ 0,97230 | N/A | 0/25 |
| Baseline FP16 7B | 129,41 s | 16,04 GiB | 1,00000 | 1,00000 | Referencia | 0 |

La model card indica 0/25 bifurcaciones en todas las semillas, lo que atribuye a una alineación estricta de trayectoria sin colapso semántico.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,69 GiB de pico para W4A8 (7B y 3B) y para 3B INT8; 8,53 GiB de pico para 7B INT8; 16,04 GiB para el baseline FP16 7B.
- GPU recomendadas: la model card menciona hardware RTX de consumo para W4A8; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, W4A8 con 5,69 GiB de pico es compatible con GPUs de 8 GB o superiores; INT8 7B requiere al menos 8,53 GiB.
- Opciones de despliegue: ComfyUI con TensorRT (plugin ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de vídeo).
- Latencia y throughput: 14,32 s (7B W4A8), 24,51 s (7B INT8), 9,02 s (3B W4A8), 9,55 s (3B INT8) y 129,41 s (baseline FP16 7B) en el benchmark multi-seed reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Tamano en disco | VRAM pico | Licencia |
|---|---|---|---|---|---|
| SeedVR2 7B ConvRot W4A8 | 7B | W4A8 + ConvRot | 4,44 GB | 5,69 GiB | Apache 2.0 |
| SeedVR2 7B ConvRot INT8 | 7B | INT8 + ConvRot | 8,12 GB | 8,53 GiB | Apache 2.0 |
| SeedVR2 3B ConvRot W4A8 | 3B | W4A8 + ConvRot | 2,21 GB | 5,69 GiB | Apache 2.0 |
| SeedVR2 7B FP16 (baseline) | 7B | FP16 | 15,35 GB | 16,04 GiB | Apache 2.0 |

No se dispone de datos de otros modelos de upscaling de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4A8 introduce una pérdida de fidelidad medible: el coseno latente medio baja a 0,98672 en 7B W4A8 y a 0,97093 en 3B W4A8, frente a 0,99892 en 7B INT8.
- Las variantes "sharp" no tienen veredicto de misma imagen (marcado como N/A) y presentan un coseno latente menor (0,97682 en 7B Sharp W4A8).
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- No se dispone de información sobre sesgos, idiomas (no aplica a un modelo de vídeo) ni riesgos de alucinación específicos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a ByteDance Seed y se recomienda verificar los términos del modelo original.
- El tamaño del repo es de 31,7 GB, lo que implica un coste de almacenamiento considerable al descargar todos los checkpoints.
- Requiere el plugin de ComfyUI con TensorRT; no se documentan alternativas de despliegue fuera de ese ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ussoewwin/SeedVR2-ConvRot-INT8-and-w4a8
- Repositorio SeedVR original: https://github.com/ByteDance-Seed/SeedVR
- Plugin ComfyUI con TensorRT: https://github.com/ussoewwin/ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT
- Script de benchmark W4A8: https://github.com/ussoewwin/ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT/blob/main/benchmark/seedvr2_w4a8_traj_compare.py
- Script de benchmark INT8: https://github.com/ussoewwin/ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT/blob/main/benchmark/seedvr2_int8_traj_compare.py
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/SeedVR2

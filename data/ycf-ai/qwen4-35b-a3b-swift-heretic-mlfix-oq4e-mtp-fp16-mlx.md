# YCF-AI/Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Qwen team (Alibaba), con 35.000 millones de parámetros totales y 3.000 millones activos por token. El repositorio `YCF-AI/Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX` es una derivado privado (repackaging) publicado por YCF-AI el 29 de diciembre de 2026, orientado específicamente a Apple Silicon de 64 GiB (M1 Ultra y similares) y distribuido en formato MLX.

Este derivado combina varios modelos y adaptadores: una base refinada (`ukisai/Swift-Qwen4-35B-A3B`), una variante abliterada sin censura (`OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`), dos LoRA de corrección multilingüe y de fugas de idioma (`Baguvics`, `LPFchan`), y la cuantización MLX `oQ4e-mtp` de la comunidad. El autor ha repaqueteado 2.381 tensores en FP16 (32,92 GiB en 7 shards) para eliminar la conversión en tiempo de carga y mejorar el rendimiento en hardware Apple sin BF16 nativo.

Es relevante porque demuestra una tendencia creciente en el ecosistema open source: derivados cuantizados y privados de modelos MoE abiertos, con implementaciones específicas para inferencia local en Apple Silicon y con capa de herramientas (tool calling) y visión integradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4 (`qwen4_moe`), multimodal imagen-texto |
| Parámetros totales | 35B (nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | oQ4e (4 bits, matrices U32 cuantizadas), FP16 en tensores flotantes (2.381 tensores) |
| Idiomas soportados | No disponible en la model card (incluye parche multilingüe de `LPFchan`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + MLX (7 shards, 32,92 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts multimodal de Qwen4 con torre de visión de 333 tensores y una cabeza MTP (Multi-Token Prediction) de 76 tensores correspondiente a la versión oficial de 2026-12-07. La variante publicada es un "offline repack": el autor convirtió 2.381 tensores BF16 flotantes a FP16 (`max|v| = 26.75`, sin valores NaN ni Inf) mientras conservaba intactos 876 tensores U32 cuantizados y 3 índices I64. La cuantización oQ4e es una variante optimizada para MLX de 4 bits.

El proceso de construcción agrega varios linajes: la base Swift (`ukisai/Swift-Qwen4-35B-A3B`), el abliterado de `OS-Software` (modificación de 44 tensores de proyección en las capas 18 a 39), y dos LoRA de corrección (`Baguvics` para fugas de lenguaje y `LPFchan` Multilingual-Fix v3.2). El objetivo declarado es reducir rechazos sin perder calidad y eliminar interferencias de idioma en la salida en chino.

## Capacidades

- Generación de texto multimodal (imagen y texto) con torre de visión de 333 tensores.
- Razonamiento en modo "thinking" configurable (activado o desactivado), con comportamiento más conciso que versiones anteriores según el autor.
- Generación de código y resolución de problemas algorítmicos (evaluado en LCB15-high con 14/15 aciertos).
- Tool calling / function calling, incluido multipaso y en paralelo (4/4 pruebas superadas según el autor).
- Capacidad multilingüe con corrección de fugas de idioma (parches `Baguvics` y `LPFchan`).
- OCR de imágenes de alta resolución (30 filas en 2K, 60/60 líneas sin omisiones según el autor).
- Modo sin censura (abliterated) con reducción de rechazos; advertencia de seguridad para despliegue controlado.
- Integración con oMLX (versiones 0.8.7 a 0.8.9) para Apple Silicon.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo combina visión y texto en un formato MLX oQ4e/FP16, ideal para equipos M-series de 64 GiB que necesitan procesar imágenes y conversar sin conexión a la nube.
- Generación de código asistida con tool calling: el modelo supera pruebas de function calling en paralelo (4/4) y puede integrarse en pipelines de desarrollo local con agentes de múltiples pasos.
- Procesamiento de documentos y OCR de alta resolución: con 333 tensores de visión y resultados declarados de 60/60 líneas en imágenes 2K, es adecuado para digitalización de documentos en entornos privados.
- Investigación en alineación y seguridad: la variante abliterada permite estudiar comportamientos sin rechazo en entornos controlados, útil para investigación de robustez y sesgos.
- Análisis de textos en múltiples idiomas: los parches multilingües y anti-fuga facilitan la salida limpia en chino e inglés en aplicaciones de traducción y análisis.
- Prototipado rápido de agentes conversacionales: la cabeza MTP y el rendimiento reportado (hasta 138,5 tok/s en decodificación greedy en oMLX 0.8.9) permiten iterar con baja latencia en local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| q260 (260 ítems, sin thinking, T=0) | 213/260 | Versión anterior Huihui: 200/260 (p=0,0241 McNemar) |
| LCB15-high (código algorítmico con thinking) | 14/15 (0 errores) | Anterior: 13/15 |
| probe_full (rechazos mixtos) | 10/10 (0 rechazos) | Anterior: 9/10 |
| probe_cn (historia sensible, sin/con thinking) | 35/50 · 37/50, 0 rechazos | Anterior: 26/50 · 25/50 |
| SVG animado (xhigh, tope 49.152) | 9.425 tokens de thinking / 123,2 s | Anterior: >44.106 tokens / >600 s (timeout) |
| Decodificación greedy (oMLX 0.8.9) | 138,5 tok/s | oMLX 0.8.7: 126,2 tok/s |
| Decodificación sampled (oMLX 0.8.9) | 113,7 tok/s | oMLX 0.8.7: 122,5 tok/s |
| Doble flujo concurrente (oMLX 0.8.9) | 139,7 tok/s | — |
| Prefill en frío 30K (oMLX 0.8.9) | 1.517 tok/s | — |
| Decodificación en caliente 30K (oMLX 0.8.9) | 84,9 tok/s | Versión anterior: 77,3 tok/s (+13,6 %) |

## Requisitos de hardware

- VRAM/RAM recomendada: 64 GiB de memoria unificada en Apple Silicon; el repo ocupa 32,92 GiB en 7 shards, lo que deja margen para KV cache y activaciones.
- GPU recomendadas: Apple M1 Ultra, M2 Ultra, M3 Max y M4 Max (la model card cita explícitamente M1 Ultra y Apple Silicon en general). No hay datos de despliegue en GPU NVIDIA/AMD.
- Capacidad en GPU consumer: orientado específicamente a Apple Silicon de 64 GiB; no se reportan pruebas en RTX 4090/3090 ni en GPUs de 24 GiB.
- Opciones de despliegue: oMLX (versiones 0.8.7, 0.8.8, 0.8.9 validadas por el autor). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación entre 113,7 y 139,7 tok/s según configuración; prefill en frío de 30K tokens a 1.517 tok/s; decodificación en caliente a 84,9 tok/s en oMLX 0.8.9.
- Ajuste recomendado: desactivar `activation_fp16_enabled` para evitar la conversión en tiempo de carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YCF-AI/Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX | 35B totales / 3B activos (nombre) | No disponible | Apache 2.0 | MLX, Apple Silicon |
| YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX (versión anterior del mismo autor) |
| YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX | 30B (nombre) | No disponible | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B base | 35B totales / 3B activos | No disponible | Apache 2.0 | safetensors/safetensors cuantizados |

## Limitaciones y advertencias

- Es una versión abliterated: se ha reducido la tasa de rechazos mediante modificaciones en 44 tensores de proyección (capas 18 a 39), lo que aumenta el riesgo de generar contenido sensible o inadecuado.
- Riesgo de inyección de instrucciones: según el autor, en oMLX 0.8.7–0.8.9 los tokens `<|im_start|>` y `<|im_end|>` dentro del cuerpo del mensaje pueden secuestrar la respuesta si el modo thinking está desactivado (2/2 casos). Es necesario escapar o filtrar etiquetas de control en el cliente antes de procesar texto externo.
- La licencia Apache 2.0 permite uso comercial, pero la variante abliterada puede no cumplir las políticas de contenido de modelos base; se recomienda revisión legal en producción.
- El recuento de parámetros de 35B/3B proviene del nombre del modelo y no está verificado por el autor según la model card.
- La longitud de contexto no está documentada en la información proporcionada.
- El autor recomienda ejecutar el código generado en un sandbox del sistema operativo y usar el modelo en entornos controlados.
- Los idiomas soportados no están detallados; aunque incluye parches multilingües, el comportamiento fuera de chino e inglés no se documenta.
- Es un derivado privado con 0 descargas y 0 likes en el momento de la publicación; el soporte de la comunidad y la trazabilidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/YCF-AI/Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX
- Versión anterior: https://huggingface.co/YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra
- Modelo complementario: https://huggingface.co/YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base abliterada: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- LoRA de corrección de fugas: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Cuantización MLX comunitaria: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp

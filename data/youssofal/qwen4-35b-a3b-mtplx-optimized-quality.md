# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Quality es un empaquetado cuantizado en 8 bits del modelo Qwen4-35B-A3B de Qwen (Alibaba), preparado por el usuario Youssofal para su ejecución local en Macs con Apple Silicon mediante el motor de inferencia MTPLX. El modelo base es un Mixture-of-Experts (MoE) de 35 mil millones de parámetros totales con 3 mil millones activos por token, y una ventana de contexto de 1 millón de tokens. Este paquete ocupa 52,22 GB de descarga e incluye la torre de visión, lo que habilita tareas de imagen-texto a texto.

La relevancia de este empaquetado radica en que permite ejecutar un modelo de razonamiento y programación de gama alta de forma completamente local en hardware de consumo Apple (M3, M4 y M5 con 64 GB de memoria unificada o más), reduciendo la divergencia KL respecto al modelo original en BF16 a 0,0213 (media en textos de más de 12.000 tokens) y manteniendo un 95,2 % de coincidencia en el primer token más probable. El autor ha medido velocidades de hasta 639 tokens por segundo en tareas de edición de código en un M5 Max y ha documentado el comportamiento con agentes concurrentes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de n-gramas de 20B parámetros, cabecera de borrador propia y torre de visión |
| Parametros totales | 35B (modelo base); ~20B adicionales en tabla de n-gramas |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits en grupos de 64 (expertos, atención, tabla de palabras, salida y cabecera de borrador); tabla de n-gramas en 4 bits; torre de visión en BF16 original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX/mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts en la que 35 mil millones de parámetros residen en el modelo, pero solo 3 mil millones se activan por token generado. Incluye además una tabla de n-gramas de 20 mil millones de parámetros (4 bits en este empaquetado, 12,80 GB de la descarga) y una cabecera de borrador (draft head) específica. Soporta decodificación especulativa y multi-token prediction (MTP), etiquetado con el componente propietario "dflash2" de MTPLX. La ventana de contexto alcanza 1.000.000 de tokens.

El empaquetado cuantizado aplica 8 bits en grupos de 64 a todos los componentes activos (expertos, atención, tabla de palabras, salida y cabecera de borrador), sin rotación de Hadamard ni GPTQ, ya que a 8 bits no los requiere. La tabla de n-gramas se mantiene en 4 bits y la torre de visión conserva los valores originales en BF16. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO).

## Capacidades

- Generación de texto, razonamiento y programación (coding).
- Capacidades de visión: pipeline image-text-to-text con torre de visión en BF16.
- Soporte de tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso (medido con 5 agentes concurrentes de 34.700 tokens cada uno).
- Multilingüística: no se especifican los idiomas soportados.
- Decodificación especulativa y multi-token prediction nativas (cabecera de borrador incluida).
- Integración con herramientas de desarrollo: Claude Code, Codex, OpenCode, Pi y Hermes.
- Servidor compatible con API de OpenAI y Anthropic (`mtplx serve` en 127.0.0.1:8000).
- Modo "Lossless" y "S-Mode" seleccionables; muestreo por defecto de Qwen: temperature 1.0, top-p 0.95, top-k 20.

## Casos de uso

- Asistentes de programación locales con agentes: el modelo se integra directamente con Claude Code, Codex, OpenCode, Pi y Hermes, ejecutándose en la máquina del usuario sin conexión a la nube, con 1M de tokens de contexto para repositorios completos.
- Edición de código en archivos extensos: con 639 tokens/s en un M5 Max al reescribir un archivo de 310 líneas con 5 cambios, permite flujos de edición iterativa sobre ficheros grandes con latencia mínima.
- Pipelines de agentes concurrentes: soporta 5 agentes simultáneos de 34.700 tokens cada uno con 10 segundos hasta el primer token del último (en MTPLX 3.2.0 sobre M5 Max), adecuado para orquestación multi-agente local.
- Análisis multimodal de documentos e imágenes: la torre de visión incluida en BF16 permite extraer y razonar sobre contenido visual (capturas, diagramas, documentos escaneados) sin servicios externos.
- Atención al cliente o chat largo en local: la ventana de 1M de tokens y velocidades de 146 tokens/s en chats de 200.000 tokens permiten conversaciones extensas con historial completo.
- Automatización de refactorizaciones en CI/CD local: mediante el servidor compatible con OpenAI/Anthropic en 127.0.0.1:8000, se puede conectar a herramientas que llamen a la API local para tareas de generación y corrección de código.
- Prototipado de investigación con privacidad: investigadores con Macs de 64 GB o más pueden desplegar un MoE de 35B con visión y contexto de 1M sin salida de datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los datos proporcionados son de fidelidad de cuantización y velocidad:

| Pack | Cuantización expertos | Descarga | Divergencia KL media | Coincidencia top-1 | KL en chats de código |
|---|---|---:|---:|---:|---:|
| Bare Speed | 4-bit | 35,72 GB | 0,0379 | 93,4 % | 0,0182 |
| Optimized Speed | 4-bit (19 capas en 8-bit) | 38,32 GB | 0,0339 | 94,0 % | 0,0158 |
| **Optimized Quality** | 8-bit | 52,22 GB | 0,0213 | 95,2 % | 0,0094 |

Velocidad por Mac (tokens/s, respuestas largas de código sin límite de longitud, MTPLX 3.0.0):

| Mac | Lossless (por defecto) | S-Mode | Lectura 4.000 tokens en caliente |
|---|---:|---:|---:|
| M5 Max, 40 núcleos GPU, 128 GB | 115,8 | 122,2 | 5.679 |
| M5 Ultra, 80 núcleos GPU, 512 GB | 250,6 | 231,4 | 7.516 |

En M5 Max con MTPLX 3.2.0: primer token de una pregunta corta en 0,10 s; código corto a 219 tokens/s; 639 tokens/s en la reescritura de un archivo de 310 líneas; primer token tras 32.000 tokens nuevos en 7,0 s; escritura en chat de 200.000 tokens a 146 tokens/s; primer token del último de 5 agentes concurrentes en 10 s.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 64 GB en Apple Silicon M3, M4 o M5; el paquete ocupa 52,22 GB en disco y unos 40 GiB de memoria al ejecutarse.
- En máquinas con 36-47 GB (M3/M4/M5) el autor recomienda el pack Bare Speed; con 32 GB recomienda Inkling 2 Mini (Bare Speed arranca con ~4.000 tokens de margen). Por debajo de 32 GB no cabe; en M1/M2 se recomiendan variantes FP16.
- La tabla de n-gramas (12,80 GB) permanece en SSD en máquinas de hasta 128 GB de memoria y se carga en memoria a partir de 192 GB.
- GPU recomendadas: Apple M3, M4 y M5; específicamente M5 Max (40 núcleos GPU, 128 GB) y M5 Ultra (80 núcleos GPU, 512 GB) han sido medidos.
- No cabe en GPU de consumo NVIDIA con VRAM estándar: el empaquetado es específico para MLX/Apple Silicon.
- Despliegue: app MTPLX (macOS 14 o posterior, MTPLX 3.0+) o `mtplx serve` (API OpenAI y Anthropic en 127.0.0.1:8000). Instalación por Homebrew (`brew install youssofal/mtplx/mtplx`) o `pip install mtplx`.
- Latencia y rendimiento: ver tabla de benchmarks (0,10 s hasta primer token; hasta 639 tokens/s en edición de código; 5.679-7.516 tokens/s en lectura en caliente).

## Comparativa con modelos similares

| Pack | Expertos | Descarga | Memoria recomendada | KL media | Top-1 | Licencia |
|---|---|---:|---|---:|---:|---|
| Optimized Quality (este) | 8-bit | 52,22 GB | 96 GB o más (M3/M4/M5) | 0,0213 | 95,2 % | Apache 2.0 |
| Optimized Speed | 4-bit, 19 capas 8-bit | 38,32 GB | 48-95 GB | 0,0339 | 94,0 % | Apache 2.0 |
| Bare Speed | 4-bit | 35,72 GB | 36-47 GB | 0,0379 | 93,4 % | Apache 2.0 |
| Qwen4-35B-A3B original (BF16) | BF16 | no disponible | no disponible | 0 (referencia) | 100 % | Apache 2.0 |

## Limitaciones y advertencias

- Divergencia KL de 0,0213 respecto al original BF16: no es idéntico; el 4,8 % de los primeros tokens más probables difieren.
- La tabla de n-gramas es de 4 bits en todos los packs y consume 12,80 GB; en máquinas de hasta 128 GB permanece en SSD, lo que puede afectar a la latencia inicial.
- Requiere macOS 14 o posterior y Apple Silicon exclusivamente; no hay soporte para CUDA ni GPU de consumo estándar.
- En máquinas de 32 GB Bare Speed arranca con solo ~4.000 tokens de margen; no se recomienda para contextos largos.
- Los benchmarks de velocidad se midieron en M5 Max y M5 Ultra; no hay datos publicados para otros chips.
- En el M5 Max el autor reporta calentamiento tras respuestas de más de 40.000 tokens (caída de 198,7 a 115,8 tokens/s).
- Los idiomas soportados no están documentados.
- No se publican datos de entrenamiento ni de sesgos del modelo base.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones estándar de atribución y avisos; no se detallan restricciones adicionales en la información disponible.

## Enlaces

- [Hugging Face: Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [MTPLX](https://mtplx.com)
- [Pack Optimized Quality FP16](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16)
- [Pack Optimized Speed](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed)
- [Pack Optimized Speed FP16](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16)
- [Pack Bare Speed](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed)
- [Inkling 2 Mini Bare Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed)
- [Inkling 2 Mini Bare Speed FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16)

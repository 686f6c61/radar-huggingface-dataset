# oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA

## Resumen

Qwen3.5-2B-SoloSpec-LoRA es un adaptador LoRA (PEFT) de 48,0 MiB publicado por oneiron-dev que convierte a Qwen/Qwen3.5-2B en un modelo borrador (*drafter*) para decodificación especulativa mediante el método SoloSpec de NVIDIA. La idea central es que un único modelo base, con el adaptador activado en las filas de borrador y desactivado en las filas de verificación, genera y valida predicciones dentro de una misma pasada, sin necesidad de cargar un segundo modelo en la GPU.

El adaptador está pensado exclusivamente para acelerar la inferencia de Qwen3.5-2B en una RTX 4090 con decodificación greedy y un solo usuario. Según el autor, eleva el rendimiento de extremo a extremo de 619,24 a 873,56 tok/s (1,41x) y el rendimiento de decodificación a 1004,59 tok/s (1,48x), con un pico de VRAM de 5230 MiB y cero diferencias en los tokens generados respecto al modelo base en un panel de 581 prompts.

Su relevancia es práctica: demuestra que la decodificación especulativa puede aplicarse con un único modelo y un adaptador ligero, sin duplicar pesos ni memoria, aunque actualmente requiere un runner CUDA propio porque llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para esta arquitectura de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-2B; método SoloSpec para decodificación especulativa |
| Parametros totales | No disponible (adaptador de 48,0 MiB; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor solo probó respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | W4A16 en el runner CUDA incluido (build_w4.sh); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se apoya en SoloSpec, un método de decodificación especulativa de NVIDIA que reutiliza un único modelo como borrador y verificador. En cada pasada de 16 filas, el LoRA se activa para las filas de borrador (que proponen los siguientes tokens) y se desactiva para las filas de verificación (que comprueban las propuestas anteriores). El adaptador pesa 48,0 MiB y está vinculado a la revisión concreta `15852e8c16360a2fea060d615a32b45270f8a8fc` de Qwen/Qwen3.5-2B; el autor advierte explícitamente de que no debe fusionarse en los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. El repositorio incluye un runner CUDA temporal para RTX 4090 (SM 89) con kernels W4A16, compilado mediante `build_w4.sh` y ejecutado con `infer.py`. El autor indica que no existía otro adaptador SoloSpec público para Qwen/Qwen3.5-2B en Hugging Face en la fecha de publicación (22 de diciembre de 2026).

## Capacidades

- Aceleración de la generación de texto de Qwen3.5-2B mediante decodificación especulativa con un único modelo.
- Generación greedy de hasta 64 tokens nuevos por respuesta en el entorno de pruebas del autor.
- Mantenimiento de la salida idéntica al modelo base: cero diferencias en los 581 prompts del panel de evaluación.
- Modo de pensamiento (*thinking*) desactivado en las pruebas; no se ha validado con etiquetas think activas.
- No soporta sampling, múltiples usuarios simultáneos, contextos largos, imágenes ni GPUs distintas de la RTX 4090 según las pruebas realizadas.
- No es un modelo autónomo: requiere Qwen/Qwen3.5-2B como base y el runner CUDA incluido en el repositorio.

## Casos de uso

- Inferencia de baja latencia en una sola RTX 4090: el adaptador permite servir Qwen3.5-2B con un 41% más de rendimiento de extremo a extremo sin cargar un segundo modelo borrador, lo que resulta útil en estaciones de trabajo con VRAM limitada (pico de 5230 MiB).
- Evaluación de técnicas de decodificación especulativa: investigadores que quieran reproducir o comparar SoloSpec frente a otros métodos (por ejemplo, DSpark) disponen de un runner CUDA y un panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) como referencia.
- Prototipado de asistentes de código en local: con respuestas cortas (hasta 64 tokens) y decodificación greedy, el modelo puede generar sugerencias de código en un entorno de desarrollo personal sobre una RTX 4090.
- Investigación sobre adaptadores LoRA de borrador: el repositorio sirve como ejemplo práctico de cómo un LoRA pequeño puede desempeñar el papel de drafter dentro de un esquema de verificación en la misma pasada.
- Benchmarking de hardware: el runner W4A16 y las métricas de tok/s permiten medir el impacto de SoloSpec en GPUs consumer con kernels SM 89.
- Base para integraciones futuras: cuando llama.cpp, vLLM, SGLang o mlx-lm incorporen SoloSpec para Qwen3.5, este adaptador podrá migrarse a esos motores sin cambios en los pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en un panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificación greedy, un solo usuario, hasta 64 tokens nuevos, RTX 4090 con runner CUDA W4A16:

| Metrica | Valor |
|---|---|
| Rendimiento de extremo a extremo (tok/s) | 873,56 |
| Aceleración de extremo a extremo frente a decodificación simple | 1,4107x |
| Rendimiento de decodificación (tok/s) | 1004,59 |
| Aceleración de decodificación frente a decodificación simple | 1,4805x |
| Tokens aceptados de media por ronda | 1,7486 |
| Rendimiento de referencia sin adaptador (tok/s) | 619,24 |
| Pico de VRAM (modelo base + adaptador) | 5230 MiB |
| Diferencias de tokens frente al modelo base | 0 de 581 |

El autor también menciona que Qwen3.5-2B-DSpark-GGUF alcanzó 1,57x en una prueba anterior medida por separado, no en comparación directa.

## Requisitos de hardware

- VRAM estimada: 5230 MiB de pico para Qwen3.5-2B más el adaptador en el runner W4A16 sobre RTX 4090.
- GPU recomendada: NVIDIA RTX 4090 (SM 89) con CUDA; es la única GPU probada.
- No se ha validado en otras GPUs consumer ni en A100, H100 u otras arquitecturas.
- Opciones de despliegue: únicamente el runner CUDA incluido en el repositorio (`build_w4.sh` e `infer.py`). llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para esta arquitectura de Qwen3.5 en la fecha de publicación.
- Rendimiento estimado: 873,56 tok/s de extremo a extremo y 1004,59 tok/s en decodificación con un solo usuario y decodificación greedy, según las mediciones del autor.
- Requisitos de software: descarga separada de Qwen/Qwen3.5-2B, verificación de `SHA256SUMS` y compilación de kernels SM 89.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-SoloSpec-LoRA (este) | LoRA drafter para SoloSpec | 48,0 MiB de adaptador sobre base de 2B | No disponible | 873,56 tok/s E2E (1,41x) en RTX 4090 | Apache 2.0 | Hugging Face, runner CUDA propio |
| Qwen3.5-2B (base) | Modelo de texto | 2B | No disponible | 619,24 tok/s E2E en el mismo panel | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-DSpark-GGUF | Drafter GGUF para decodificación especulativa con modelo separado | No disponible | No disponible | 1,57x en prueba anterior, medida por separado | No disponible | Hugging Face |

No se dispone de otros adaptadores SoloSpec públicos para Qwen/Qwen3.5-2B según el autor.

## Limitaciones y advertencias

- Solo validado con decodificación greedy, un único usuario, respuestas de hasta 64 tokens nuevos y modo de pensamiento desactivado; no se ha probado sampling, contextos largos, imágenes ni otras GPUs.
- El adaptador está fijado a la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` de Qwen/Qwen3.5-2B y no funcionará con otras revisiones o modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificación requieren el adaptador desactivado.
- La garantía de cero diferencias (0/581) es frente al propio runner del autor, no frente a otro programa, y no promete nada para prompts no probados.
- Requiere un runner CUDA temporal específico para RTX 4090 (SM 89); no hay soporte en llama.cpp, vLLM, SGLang ni mlx-lm en la fecha de publicación.
- El modelo solo declara soporte de inglés.
- Los benchmarks están marcados como no verificados por el autor.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso en producción queda condicionado por la falta de soporte en motores estándar y por las limitaciones de validación descritas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Método SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Alternativa GGUF del autor: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Datos de publicación en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-2B-SoloSpec-LoRA/resolve/main/oneiron-release.json

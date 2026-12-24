# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantización a 6 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, realizada por Xylolabs para su uso en `mlx-lm` y `oMLX` sobre hardware Apple Silicon. El modelo base es un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, diseñado para inferencia eficiente tanto en local como en servidor.

El modelo resuelve el problema del despliegue de un modelo de gran tamaño en equipos con memoria unificada limitada: la cuantización de 6 bits reduce el repositorio a 47,1 GB, lo que permite ejecutarlo en Mac Studio con 128 GB o 256 GB de memoria unificada con ventanas de contexto de 128K y 256K respectivamente. Incluye además un drafter MTP (multi-token prediction) de 8 bits para decodificación especulativa.

Su relevancia actual radica en que el ecosistema MLX permite aprovechar el hardware de Apple para modelos MoE de frontera con pérdida de precisión medida y documentada (KL de 0,0297 en WikiText-2 frente a la referencia BF16), algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención híbrida (atención lineal + atención dispersa) y embeddings n-gram |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, según el sufijo A3B) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; en esta cuantización MLX: hasta 128K en Mac Studio M5 Max (128 GB) y 256K en Mac Studio M5 Ultra (256 GB) |
| Tipos de cuantizacion | 6 bits MLX (esta variante); el mismo autor publica variantes de 8, 6, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), más `model-mtp.safetensors` (913 MB, drafter MTP de 8 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B de parámetros totales y 3B activos por token. Qwen4 introduce una combinación de atención lineal y atención dispersa que reduce el tamaño de la caché KV y acelera la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Además incorpora embeddings n-gram para mejorar la calidad sin coste computacional adicional.

El modelo está orientado a tareas agénticas de largo horizonte y a la productividad profesional, con mejoras específicas en generación de código para entregables visuales y creativos (desarrollo frontend, modelado 3D y desarrollo de videojuegos). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

La cuantización MLX de Xylolabs convierte los pesos de texto del modelo base (commit `e45bb9529f`) al formato MLX y los cuantiza a 6 bits. Se acompaña de un drafter MTP de 8 bits con 76 tensores `mtp.*`, destinado a decodificación especulativa en `oMLX >= 0.8.6rc1`. La evaluación de precisión se realizó en `mlx-lm` frente a la referencia BF16 sobre WikiText-2 (80 fragmentos), Chat (40 fragmentos) y un conjunto reservado de coreano, código y prosa (40 fragmentos).

## Capacidades

- Generación de texto en modo conversacional y base.
- Pipeline declarado `image-text-to-text`, aunque la cuantización se describe como "text-only" (solo texto) en la model card.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso, según los objetivos declarados del modelo base Qwen4.
- Generación de código, incluyendo código para entregables visuales y creativos (frontend, 3D y videojuegos).
- Soporte de tool calling y function calling en el modelo base (el servicio Qwen Cloud menciona herramientas integradas oficiales; no se detalla el soporte en la variante cuantizada).
- Decodificación especulativa mediante el drafter MTP de 8 bits incluido.
- Capacidades multilingües: no disponible (la evaluación de precisión incluyó coreano, pero no se listan idiomas soportados).

## Casos de uso

- Asistente de programación local en Mac: con 47,1 GB de pesos y una ventana de 128K–256K en Mac Studio, el modelo puede mantener el contexto de un repositorio completo y generar parches o explicar código sin salir del equipo.
- Automatización de tareas agénticas de largo horizonte: el modelo base está diseñado para tareas que requieren entrega sostenida, por lo que esta cuantización sirve para flujos de trabajo de varios pasos con tool calling ejecutados en local.
- Procesamiento de documentos extensos: la ventana de contexto de hasta 1.000.000 de tokens del modelo base (limitada a 128K–256K por la memoria de la cuantización) permite analizar libros completos, expedientes o bases de código sin fragmentar.
- Desarrollo frontend y de videojuegos asistido: el modelo base incorpora mejoras específicas en código para entregables visuales y creativos, lo que lo hace adecuado para generar componentes, escenas o scripts de motor de juego.
- Investigación y prototipado sin nube: al ejecutarse con `mlx-lm` y `oMLX` sobre Apple Silicon, permite experimentar con un MoE de 35B sin enviar datos a un proveedor externo.
- Generación de documentación técnica multilingüe: la evaluación sobre coreano, código y prosa indica cierto grado de generalización multilingüe; puede usarse para redactar documentación en varios idiomas siempre que se valide la calidad por idioma.
- Servir como referencia cuantizada para comparativas: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio permiten usar esta variante como punto medio entre las versiones de 8 y 4 bits en estudios de degradación por cuantización.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a métricas de fidelidad de la cuantización frente a la referencia BF16 en `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

La variante de 6 bits mantiene el resultado 7/7 en el chequeo de 7 preguntas, igual que la de 8 bits, con un KL de algo menos del doble en WikiText-2 pero todavía por debajo de 0,03. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 47,1 GB; la model card indica que no cabe en MacBook Pro o Mac mini con 48 GB de memoria unificada (M4/M5 Max).
- MacBook Pro o Mac Studio con 64 GB: cabe, pero requiere elevar el límite de memoria de la GPU de macOS.
- Mac Studio M5 Max con 128 GB: cabe y permite contexto de 128K.
- Mac Studio M5 Ultra con 256 GB: cabe y permite contexto de 256K.
- GPU NVIDIA: esta variante está empaquetada para MLX, por lo que solo es ejecutable en Apple Silicon; para A100, H100 o RTX 4090 habría que usar los pesos originales de Qwen4-35B-A3B en formato Transformers con vLLM, SGLang o TokenSpeed.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y el soporte de Qwen4 introducido en el PR #2140) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para aprovechar el drafter MTP.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit (esta ficha) | 35B totales / 3B activos, 6 bits MLX | hasta 256K según hardware | KL 0,0297 en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, 2.305 descargas |
| Qwen4-35B-A3B-MLX-8bit (mismo autor) | 35B / 3B, 8 bits MLX | igual que la de 6 bits | KL 0,0269 en WikiText-2 (ligeramente mejor) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX-4bit (mismo autor) | 35B / 3B, 4 bits MLX | igual, con menos margen de memoria | KL 0,0536 en WikiText-2; 6/7 en el chequeo | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B en BF16 | 1.000.000 de tokens nativo | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes o con otras arquitecturas MoE.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce pérdida medible de precisión frente a BF16: KL de 0,0297 en WikiText-2 y 0,0331 en el conjunto reservado, con una concordancia top-1 de 93,2 % y 93,7 % respectivamente.
- Es una cuantización "text-only": aunque el pipeline declarado es `image-text-to-text`, la model card especifica que solo se convirtieron y cuantizaron los pesos de texto, por lo que no cabría esperar capacidades de visión plenas.
- Dependencia estricta de Apple Silicon y de versiones concretas de software: `mlx >= 0.32.5` y `mlx-lm` con el PR #2140 sin fusionar; `oMLX >= 0.8.6rc1` para el drafter MTP.
- Con 64 GB de memoria unificada hay que subir el límite de memoria de la GPU de macOS, lo que puede afectar a otros procesos del sistema.
- No se listan idiomas soportados; la evaluación incluyó coreano, pero la calidad por idioma no está documentada.
- Riesgo de alucinación inherente a los modelos de lenguaje: no se han publicado evaluaciones de factualidad del modelo base en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero no se han detallado restricciones adicionales del modelo base Qwen4 en esta información.
- El alcance del recuento de parámetros está sin verificar por Hugging Face; no debe inferirse el tamaño en memoria ni la VRAM a partir de ese dato, sino del tamaño real del repositorio (47,1 GB).
- La model card recomienda el servicio gestionado Qwen Cloud para producción con herramientas oficiales integradas, lo que sugiere que la experiencia de uso agéntico puede ser más completa allí que en la variante cuantizada local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-6bit/
- Repositorio de utilidades de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- PR #2140 de `mlx-lm` (soporte de Qwen4): https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Servicio Qwen Cloud: https://www.qwencloud.com
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- `accuracy-by-size.csv`: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/accuracy-by-size.csv

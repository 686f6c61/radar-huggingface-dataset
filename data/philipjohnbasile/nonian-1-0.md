# philipjohnbasile/Nonian-1.0

## Resumen

Nonian 1.0 es una redistribución cuantizada en MLX del modelo Qwen4-35B-A3B, publicada por Wisp Science Lab (bajo el usuario philipjohnbasile) para ejecución en Apple Silicon. No se trata de un modelo entrenado desde cero: los pesos base no se reentrenan, sino que se recuantizan en precisión mixta (Fast-MixQ 4/4/4) y se acompañan de un runtime de servido propio con recuperación de bucles, escalado del presupuesto de razonamiento y un modelo borrador opcional DFlash2 para decodificación especulativa.

El modelo se distribuye en dos variantes: Turbo (Fovea-EN), orientada a inglés y código, con el vocabulario podado a 129.657 IDs de salida; y Studio, que conserva el vocabulario multilingüe completo de 248.320 filas pero renuncia a la decodificación especulativa. La propuesta de valor no es una mejora de precisión del modelo base, sino una reducción notable del tiempo por respuesta correcta (entre 3,15x y 5,13x en las seis suites emparejadas reportadas) y del consumo de memoria en Mac (23,24 GiB de RSS frente a 30,43 GiB del Qwen4-35B-A3B de 4 bits de mlx-community).

Es relevante ahora porque demuestra una vía práctica de servir un MoE de 35B parámetros totales y 3B activos en un solo Mac de 128 GB con latencias competitivas, a costa de sacrificar conformidad de idioma explícita en la variante Turbo y de no garantizar equivalencia exacta con la decodificación serial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, cuantizada en MLX con Fast-MixQ 4/4/4 |
| Parámetros totales | 35B (según el identificador `qwen4-35b-a3b` del modelo base) |
| Parámetros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en precisión mixta (Fast-MixQ 4/4/4); modelo borrador DFlash2 en 4 bits con group size 32 |
| Idiomas soportados | Inglés (variante Turbo); multilingüe en la variante Studio (vocabulario completo de 248.320 filas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Tamaño del repositorio | 37,1 GB |
| Librería / runtime | MLX, con runtime de servido propio (`nonian_cli.py`) y cliente opcional MetalBar para macOS |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: quantized) |
| Pipeline | text-generation |
| Descargas / likes | 177 descargas, 0 likes |

## Arquitectura y entrenamiento

Nonian 1.0 no incluye entrenamiento nuevo: los pesos provienen de Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos. El trabajo del autor se concentra en la recuantización en precisión mixta Fast-MixQ 4/4/4 para MLX, en la construcción de un modelo borrador DFlash2 (4 bits, group size 32) para decodificación especulativa, y en un runtime de inferencia que añade recuperación de bucles, escalado del presupuesto de razonamiento (el servidor eleva la petición a think + 2.048 tokens) y verificación especulativa exacta.

La variante Turbo (Fovea-EN) poda el vocabulario de salida a 129.657 IDs, lo que reduce el coste de la capa de salida y acelera la generación en inglés y código. La variante Studio mantiene las 248.320 filas del vocabulario original y funciona con decodificación greedy simple, sin DFlash2. En las pruebas reportadas, el runtime reprodujo 40/40 respuestas de MBPP byte a byte frente a una ejecución emparejada anterior, pero el propio autor advierte que la salida de la decodificación especulativa no está garantizada como idéntica a la decodificación serial.

## Capacidades

- Generación de texto en inglés y generación de código, con foco declarado en tareas de programación (MBPP, HumanEval).
- Razonamiento con presupuesto de tokens escalable: el servidor amplía automáticamente el límite de salida para acomodar el bloque de razonamiento y 2.048 tokens adicionales.
- Decodificación especulativa mediante el borrador DFlash2 en la variante Turbo, con verificación exacta solicitada por el servidor.
- Recuperación de bucles durante la generación, lo que reduce los cortes por límite de salida (8 de 1.720 ítems frente a 151 del modelo stock).
- Capacidades multilingües únicamente en la variante Studio; la variante Turbo no debe usarse para idiomas distintos del inglés.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- Generación de código en local sobre Apple Silicon: la variante Turbo con DFlash2 alcanza 228,0 tokens/s de media en MBPP y 257,1 tokens/s en HumanEval, lo que la hace adecuada para asistentes de código interactivos en un Mac de 128 GB sin depender de la nube.
- Evaluación y benchmarking reproducible de cuantizaciones: el repositorio incluye un ledger emparejado (`gate1_paired_ledger.json`) y un runtime con servidor local en `127.0.0.1:8097`, útil para comparar configuraciones de cuantización y decodificación especulativa bajo las mismas condiciones.
- Servicio de completado de código en pipelines internos: el servidor MLX expone una API local que puede integrarse en herramientas de desarrollo o scripts de revisión de código, con un consumo de memoria de 23,24 GiB de RSS en ejecución emparejada.
- Prototipado de asistentes en inglés con razonamiento extendido: el escalado automático del presupuesto de razonamiento permite tareas de varios pasos sin ajustar manualmente el límite de tokens de salida.
- Despliegue multilingüe en Mac: la variante Studio conserva el vocabulario completo y superó 31/31 prompts de IFEval con restricción de idioma, por lo que es la opción indicada cuando la respuesta debe respetar el idioma solicitado.
- Cliente de escritorio en macOS: MetalBar.app ofrece una interfaz de barra de menús para el servidor local, pensada para uso individual en estaciones de trabajo Apple Silicon con macOS 15 o superior.
- Investigación sobre decodificación especulativa: el par Turbo + DFlash2 sirve como banco de pruebas para medir la relación entre velocidad, tasa de acierto del borrador y divergencia respecto a la decodificación serial.

## Benchmarks y rendimiento

Los datos provienen de seis suites emparejadas (1.720 ítems por sistema, 3.440 ejecuciones) en un Apple M5 Max de 128 GB, temperatura 0, una pasada por ítem, build de servidor `a6226f60`. El modelo stock de comparación es `mlx-community/Qwen4-35B-A3B-4bit-text` sobre MLX-LM. Turbo solicitó 2.048 tokens de salida (el runtime puede extender el razonamiento) y el stock 12.288.

| Métrica | Stock Qwen4-35B-A3B 4-bit | Nonian 1.0 Turbo + DFlash2 |
|---|---|---|
| Velocidad en MBPP (257 tareas), tokens/s medios | 78,8 | 228,0 (2,90x) |
| Tiempo por respuesta correcta en MBPP | 18,97 s | 4,34 s (4,37x menos) |
| Velocidad en HumanEval (164 tareas), tokens/s medios | 78,1 | 257,1 (3,29x) |
| Respuestas cortadas por límite de salida (1.720 ítems) | 151 | 8 |
| Memoria pico (RSS del servidor) | 30,43 GiB | 23,24 GiB (carga en frío: 33-34 GiB) |
| Tiempo por respuesta correcta, 541 prompts IFEval | referencia | 5,13x menos (Turbo); 4,01x menos (Studio, indicativo) |
| IFEval con restricción de idioma (31 prompts) | 24/31 | 9/31 (Turbo); 31/31 (Studio) |

En las seis suites emparejadas, Turbo empleó entre 3,15x y 5,13x menos tiempo de reloj por respuesta correcta que el stock de 4 bits. La precisión fue superior en cinco suites (HumanEval sin diferencia significativa) e inferior en una. El autor señala que buena parte de la brecha de precisión se debe a que el modelo stock agota su límite de salida. No se publican cifras absolutas de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 23,24 GiB de RSS pico en ejecución emparejada; la carga en frío alcanza aproximadamente 33-34 GiB. El autor recomienda 48 GB o más de memoria unificada.
- Hardware medido: un único Apple M5 Max con 128 GB. No se han medido otros equipos.
- GPU compatibles: exclusivamente Apple Silicon (MLX); no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 48 GB o superior; no se garantiza en configuraciones de 32 GB.
- Opciones de despliegue: runtime propio `runtime/nonian_cli.py` con subcomando `mlx-serve` en el puerto 8097; cliente opcional MetalBar.app (macOS 15 o superior). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 228,0 tokens/s en MBPP y 257,1 tokens/s en HumanEval con Turbo + DFlash2; 78,8 y 78,1 tokens/s respectivamente con el stock de 4 bits.
- Latencia: 4,34 s por respuesta correcta en MBPP y un tiempo por respuesta correcta 5,13x inferior al stock en los 541 prompts de IFEval (Turbo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian 1.0 Turbo | 35B totales / 3B activos (MoE, 4-bit MLX) | No disponible | 228 tokens/s en MBPP; 9/31 en IFEval de idioma | Apache-2.0 | Hugging Face, solo MLX |
| Nonian 1.0 Studio | 35B totales / 3B activos (MoE, 4-bit MLX) | No disponible | Sin DFlash2; 31/31 en IFEval de idioma | Apache-2.0 | Hugging Face, solo MLX |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B totales / 3B activos (MoE, 4-bit MLX) | No disponible | 78,8 tokens/s en MBPP; 24/31 en IFEval de idioma | Apache-2.0 (heredada) | Hugging Face, MLX-LM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Referencia de precisión del modelo base | Apache-2.0 | Hugging Face |

La comparación se limita al ecosistema MLX y al propio modelo base, ya que la información disponible no incluye alternativas de otros formatos o familias.

## Limitaciones y advertencias

- La variante Turbo obtiene 9/31 en IFEval con restricción de idioma (frente a 24/31 del stock): el autor indica explícitamente que no debe usarse para idiomas distintos del inglés.
- La decodificación especulativa con DFlash2 no garantiza una salida idéntica a la decodificación serial; una prueba separada mostró diferencias respecto a respuestas seriales, aunque el runtime reprodujo 40/40 respuestas de MBPP byte a byte frente a una ejecución previa.
- La variante Studio es más lenta al no usar DFlash2; su mejora de 4,01x en tiempo por respuesta correcta es indicativa y se midió en un día distinto.
- Los pesos base no se reentrenan: cualquier sesgo o limitación de Qwen4-35B-A3B se hereda sin corrección.
- Solo se ha medido en un Apple M5 Max de 128 GB; el comportamiento en otros chips o configuraciones de memoria es desconocido.
- La carga en frío requiere 33-34 GiB, por lo que equipos con 32 GB de memoria unificada pueden no ser viables.
- El repositorio ocupa 37,1 GB y requiere descargar runtime, pesos y borrador DFlash2 por separado.
- MetalBar.app no incluye pesos ni Python, y el arranque de un servidor real desde su interfaz no ha sido verificado por el autor.
- El recuento de parámetros del repositorio no está verificado; los datos de 35B/3B proceden del identificador del modelo base.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no deben asumirse en producción.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones del modelo base deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo stock de comparación: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Colección Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Laboratorio: https://wisp.science/
- Informe técnico WSL-TR-2026-01: https://wisp.science/research/wsl-tr-2026-01/
- Resultados negativos: https://wisp.science/negative-results/
- Ledger emparejado: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/gate1_paired_ledger.json
- Paper referenciado en tags: arxiv:2403.10444 (https://arxiv.org/abs/2403.10444)

# Xylolabs/phi-4-Tensix-BFP8

## Resumen

phi-4-Tensix-BFP8 es una cuantización del modelo microsoft/phi-4 (14.659.507.200 parámetros) realizada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una redistribución de los pesos originales de phi-4 recomprimidos en formatos de coma flotante por bloques (BFP4 y BFP8) que el hardware Tensix procesa de forma nativa a través de tt-metal y ttnn. El objetivo es permitir desplegar phi-4 en aceleradores Tenstorrent con un consumo de memoria sustancialmente menor que en bf16.

El repositorio empaqueta dos variantes de precisión en carpetas independientes: una BFP8 (atención y MLP en bfloat8_b, el resto en bf16, 16,539 GB empaquetados) y una BFP4 (atención y MLP gate/up en bfloat4_b, MLP down en bfloat8_b, el resto en bf16, 11,559 GB). Ambas incluyen una versión "packed" con los pesos almacenados directamente como tiles Tensix, cargable con tensix-runner. La fidelidad respecto a bf16 se mide mediante divergencia KL sobre 16.280 posiciones de texto en inglés y coreano.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantización específico para hardware no-GPU (Tenstorrent) con métricas de degradación publicadas; por otro, mantiene la licencia MIT del modelo base, lo que facilita su uso comercial. El modelo conserva las capacidades del phi-4 original (razonamiento, matemáticas, código) y un contexto largo, aunque la cuantización introduce una pérdida medible que conviene evaluar según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/phi-4); cuantización BFP para Tensix |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de phi-4) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP), BFP4 (bfloat4_b en atención y MLP gate/up, bfloat8_b en MLP down), resto bf16 |
| Idiomas soportados | en (inglés); evaluación KL incluye coreano |
| Licencia | MIT |
| Formato de pesos | safetensors; variantes packed en tiles Tensix (bfloat8_b/bfloat4_b) |
| Tamano del repo | 81,6 GB (incluye bfp4, bfp4-packed, bfp8, bfp8-packed) |
| Libreria | transformers, ttnn, tt-metal, tt-forge, tensix-runner |
| Hardware objetivo | Tenstorrent Tensix NPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/phi-4, un transformer decoder-only de aproximadamente 14,7 mil millones de parámetros. Este repositorio no reentrena el modelo: aplica una cuantización post-entrenamiento (el repositorio de código se denomina tensix-bfp-gptq) que reasigna determinados tensores a formatos de coma flotante por bloques. En la variante BFP8, las matrices de atención y de las capas MLP se almacenan en bfloat8_b y el resto permanece en bf16. En la variante BFP4, las matrices de atención y las proyecciones gate y up del MLP usan bfloat4_b, la proyección down del MLP usa bfloat8_b y el resto se mantiene en bf16.

La evaluación de fidelidad se realiza mediante divergencia KL frente a bf16 sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. Los valores publicados son 0,00071 para BFP8 y 0,02224 para BFP4, lo que indica que la variante BFP8 es prácticamente indistinguible del original en términos de distribución de salida, mientras que BFP4 introduce una desviación mayor. Las carpetas packed contienen exactamente los mismos valores que sus equivalentes sin empaquetar (salvo el signo del cero), por lo que comparten las mismas métricas de precisión. El despliegue sobre Tensix requiere tt-metal v0.81.1 y la opción `--use_hf_rope`, y las versiones packed necesitan tensix-runner e4361257 o posterior.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de phi-4.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y comprensión de código.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingües limitadas: la model card declara únicamente inglés como idioma soportado, aunque la evaluación KL incluye coreano.
- Ejecución en hardware Tenstorrent Tensix mediante ttnn y tt-metal, con formatos bfloat8_b y bfloat4_b nativos.
- Carga en transformers en bf16 para inspección o uso fuera de Tensix.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explícito, visión o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar phi-4 sobre NPU Tensix usando la carpeta bfp8 para obtener una fidelidad casi idéntica a bf16 (KL 0,00071) con 16,5 GB de pesos, útil en entornos que priorizan eficiencia energética y disponibilidad de hardware no-GPU.
- Despliegue con restricciones severas de memoria: la variante bfp4 (11,5 GB) permite ejecutar el modelo en nodos Tensix con menor capacidad de DRAM, aceptando una degradación mayor (KL 0,02224) en tareas menos sensibles a la distribución exacta de probabilidades.
- Evaluación de cuantización en pipelines de investigación: comparar las salidas bf16, bfp8 y bfp4 sobre el mismo corpus (WikiText-2, Wikipedia coreana) para medir el impacto de la precisión en tareas concretas antes de fijar una variante en producción.
- Generación de código asistida en entornos de desarrollo integrados sobre hardware Tenstorrent, aprovechando las capacidades de phi-4 y la fidelidad de bfp8.
- Razonamiento matemático y resolución de problemas en aplicaciones educativas o de análisis, donde la variante bfp8 conserva el comportamiento del modelo original.
- Chatbot de atención al cliente en inglés: el modelo soporta conversaciones multi-turno mediante plantilla de chat; conviene validar la calidad con la variante bfp4 antes de usarla en producción por su mayor divergencia KL.
- Prototipado e investigación en hardware abierto: usar las carpetas packed con tensix-runner para experimentar con carga de tiles Tensix y comparar el rendimiento de distintos formatos BFP.

## Benchmarks y rendimiento

La información disponible solo incluye métricas de fidelidad de cuantización (divergencia KL frente a bf16), no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| BFP4 | Atención y MLP gate/up bfloat4_b; MLP down bfloat8_b; resto bf16 | 11,559 | 0,02224 |
| BFP4 packed | Mismos valores en tiles Tensix | 11,563 | 0,02224 |
| BFP8 | Atención y MLP bfloat8_b; resto bf16 | 16,539 | 0,00071 |
| BFP8 packed | Mismos valores en tiles Tensix | 16,544 | 0,00071 |

La KL se calcula sobre 16.280 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (no GPU convencional). El repositorio está diseñado para ejecutarse con tt-metal v0.81.1 y ttnn.
- Memoria: la variante bfp8 ocupa 16,539 GB en pesos empaquetados; la bfp4, 11,559 GB. A ello hay que sumar la caché KV y las activaciones, por lo que se necesita DRAM del dispositivo Tensix suficiente para ambos.
- Carga en transformers: requiere aproximadamente 29,3 GB en bf16 para los 14,66 mil millones de parámetros (2 bytes por parámetro), más overhead; viable en GPU con 32 GB o más (A100 40/80 GB, H100, RTX 5090 de 32 GB).
- GPU consumer: no es el objetivo del repositorio; la ejecución en GPU solo tiene sentido para inspección o para usar los pesos como base de otras cuantizaciones.
- Opciones de despliegue: tt-metal/tt-transformers sobre Tensix, tensix-runner para las carpetas packed, y transformers para carga en bf16.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card referencia un comando de pytest (`simple_text_demo.py -k "performance and batch-1"`) para medir rendimiento, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tensix-BFP8 (este) | 14,66 B | no disponible | BFP8 / BFP4 para Tensix | MIT | Tenstorrent Tensix |
| microsoft/phi-4 | 14,66 B | no disponible en la informacion proporcionada | bf16 original | MIT | GPU/CPU |
| Otras cuantizaciones de phi-4 (GGUF, AWQ, GPTQ) | 14,66 B | igual que el base | 4-8 bits enteros | MIT (heredada) | GPU/CPU |

La diferencia principal frente a las cuantizaciones convencionales (GGUF, AWQ, GPTQ) es que este repositorio usa formatos de coma flotante por bloques orientados a las unidades matriciales de Tensix, no a GPUs. No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con esas alternativas.

## Limitaciones y advertencias

- La variante BFP4 presenta una divergencia KL de 0,02224 frente a bf16, unas 31 veces mayor que la de BFP8; puede degradar tareas sensibles a la distribución exacta de probabilidades.
- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado, aunque la evaluación KL incluya coreano.
- Riesgo de alucinación inherente al modelo base phi-4; la cuantización puede amplificarlo en la variante BFP4.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; se heredan los del modelo base.
- El repositorio está pensado para hardware Tenstorrent; fuera de Tensix, la carga en transformers en bf16 requiere ~29 GB de memoria y no aprovecha los formatos BFP.
- Las carpetas packed requieren tensix-runner e4361257 o posterior y tt-metal v0.81.1 con `--use_hf_rope`; versiones distintas pueden no cargar los pesos.
- La licencia es MIT, igual que el modelo base, lo que permite uso comercial; los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0.
- El tamaño del repo (81,6 GB) obliga a descargar solo la carpeta necesaria mediante `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo

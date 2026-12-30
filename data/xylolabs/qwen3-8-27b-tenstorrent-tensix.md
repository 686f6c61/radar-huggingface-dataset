# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix es un paquete de pesos cuantizados de Qwen/Qwen3.8-27B preparado por Xylolabs para ejecutarse en NPUs Tenstorrent (Tensix) de las generaciones Wormhole y Blackhole. El modelo base es un modelo denso de 27.000 millones de parámetros, nativo de visión y lenguaje, desarrollado por el equipo Qwen y heredero de la serie Qwen3.5/Qwen3.6, orientado a tareas de programación, trabajo profesional, investigación y agentes de horizonte largo.

El repositorio no distribuye pesos en BF16 clásico: empaqueta los pesos en formatos de bloque de punto flotante propietarios del stack tt-metal (bfloat4_b y bfloat8_b) y los acompaña de kernels específicos (tensix-kernels) y un runtime (tensix-runner). La variante BFP4 ocupa 19,414 GB empaquetada, con un KL medio de 0,02894 frente al modelo original, y la variante BFP8 ocupa 32,770 GB con un KL medio de 0,00074, lo que da un abanico de calidades y huellas de memoria poco habitual en cuantizaciones de este tamaño.

Su relevancia ahora es doble: por un lado, permite llevar un modelo multimodal de 27B a aceleradores alternativos a GPU con un chip Blackhole de 32 GB para la variante BFP4; por otro, documenta métricas medidas sobre TT-QuietBox 2 (throughput, consumo en vatios y joules por token), algo poco común en fichas de cuantizaciones de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con módulos DeltaNet (según la estructura de capas descrita por el autor); el modelo base es Qwen3.8-27B |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K en el ejemplo de caché del autor (2,1 GB de caché por 32K); no se especifica la ventana máxima soportada en esta ficha |
| Tipos de cuantización | bfloat4_b y bfloat8_b (block floating point de Tenstorrent) sobre BF16 para el resto; empaquetado en bfp4-packed y bfp8-packed; descompresión a BF16 con tensix-bfp-gptq |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos empaquetados para tt-metal/ttnn) |

## Arquitectura y entrenamiento

El modelo base, Qwen3.8-27B, es un modelo denso de 27.000 millones de parámetros con arquitectura transformer clásica, al que se le añade compresión de contexto mediante capas DeltaNet, módulos de atención lineal citados explícitamente en la tabla de carpetas del repositorio, y un encoder de visión que le confiere capacidades image-text-to-text. El pipeline declarado en la ficha de Hugging Face es image-text-to-text, coherente con un modelo nativo de visión y lenguaje que entiende imágenes y vídeos.

Sobre los datos de entrenamiento (número de tokens, composición, uso de RLHF o DPO) no hay información en la ficha ni en la model card. La innovación que aporta este repositorio concreto es el empaquetado de pesos en formatos de bloque de punto flotante de Tenstorrent: bfloat4_b para atención, DeltaNet y MLP en la variante BFP4, bfloat8_b para LM head, y BF16 para el resto. Las métricas de fidelidad publicadas miden la divergencia KL media respecto al modelo de referencia, con valores de 0,02894 (BFP4) y 0,00074 (BFP8). Además, el autor documenta el uso de decodificación trazada sin MTP en las mediciones de latencia.

## Capacidades

- Generación de texto multimodal: procesamiento de imágenes, vídeo y texto en un mismo modelo (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento controlable: el modo thinking está activado por defecto, se puede desactivar por petición, ajustar la profundidad con reasoning_effort y conservar el contexto de razonamiento de mensajes previos con preserve_thinking (etiquetas think en la salida del modelo base).
- Programación y trabajo profesional: la serie Qwen3.8 destaca, según el autor, en tareas de código, trabajo profesional, investigación y tareas agénticas de horizonte largo.
- Ejecución de agentes: planificación autónoma, manejo de retroalimentación del entorno y soporte de harnesses y herramientas de desarrollo populares.
- Integración con ecosistema: el modelo base declara compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed; en el acelerador Tenstorrent la ejecución se realiza con tensix-runner y tensix-kernels.
- Ejecución en NPU Tenstorrent: Wormhole y Blackhole, con soporte de imagen y texto con tensix-runner v0.4.0 o posterior.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes y texto en la misma conversación, por lo que puede gestionar consultas con capturas de pantalla, fotos de productos o recibos, manteniendo contexto de trabajo de hasta 32K tokens según configuración.
- Agentes autónomos de larga duración: con planificación explícita y manejo de retroalimentación del entorno, encaja en flujos donde el agente ejecuta varios pasos (consultas a herramientas, escritura de código, validación) y necesita mantener razonamiento entre pasos con preserve_thinking.
- Despliegue en clústeres de NPU Tenstorrent sin GPU: la variante BFP4 cabe en un chip Blackhole de 32 GB, lo que permite desplegar un modelo de 27B en infraestructura de aceleradores Tenstorrent cuando no hay disponibilidad de CUDA.
- Visión aplicada en entornos de borde o soberanos: para proyectos que requieren modelos open source ejecutándose en hardware no NVIDIA, las variantes BFP4 y BFP8 permiten elegir entre 19,4 GB y 32,8 GB empaquetados con fidelidad conocida (KL 0,02894 y 0,00074 respectivamente).
- Automatización de análisis documental: lectura de imágenes y documentos con salida textual y control de esfuerzo de razonamiento, útil para extracción estructurada en pipelines internos.
- Prototipado de asistentes de código: con soporte para harnesses de desarrollo y tool calling descrito en el modelo base, el modelo puede integrarse en flujos de edición asistida y revisión de código, aunque no hay datos de benchmarks publicados en esta ficha para cuantificar su rendimiento.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia sobre TT-QuietBox 2 con chips Blackhole p300c (límite de placa de 180 W), batch 1 y decodificación trazada sin MTP:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | Vatios | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| bfp4-packed | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| bfp4-packed | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| bfp8-packed | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Fidelidad frente al modelo de referencia:

| Carpeta | KL medio | Tamaño empaquetado (GB) |
|---|---:|---:|
| bfp4-packed | 0,02894 | 19,414 |
| bfp8-packed | 0,00074 | 32,770 |

El autor indica además que las ejecuciones greedy de 32 tokens en configuraciones de 1 y 2 chips coinciden con transformers (32/32, layer PCC >= 0,999978). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria por cuantización: bfp4-packed ocupa 19,414 GB empaquetados y, con la caché de 32K context, 21,6 GB, lo que cabe en un único chip Blackhole de 32 GB. bfp8-packed ocupa 32,770 GB y con caché de 32K sube a 34,9 GB, por lo que necesita al menos dos chips; el autor lo ejecutó en cuatro.
- GPUs: no aplica una recomendación de GPU CUDA; el repositorio está pensado para NPUs Tenstorrent Wormhole y Blackhole. Para ejecutar el modelo base en GPU sería necesario partir del repositorio Qwen/Qwen3.8-27B o descomprimir los pesos a BF16 con tensix-bfp-gptq.
- Cabe en hardware de consumo: no hay información sobre ejecución en GPUs de consumo en la información disponible; sí se documenta ejecución en un solo chip Blackhole.
- Opciones de despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descompresión a BF16 con tensix-bfp-gptq; clave corta qwen3.8:27b en oTensix; el modelo base declara compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: 21,26 tokens/s de generación en 1 chip Blackhole (bfp4) y 38,72 en 4 chips (bfp8); 51,56 en 4 chips (bfp4). Consumo de 77,8 W (1 chip, bfp4) a 252,9 W (4 chips, bfp8), con 3,550 a 6,564 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B | 27B denso | no disponible en esta ficha (la versión hospedada de Qwen Cloud anuncia 1M por defecto) | BF16, HF Transformers, vLLM, SGLang | apache-2.0 | Público en Hugging Face |
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix (este) | 27B denso | 32K en configuraciones medidas | bfloat4_b/bfloat8_b empaquetado, NPU Tenstorrent | apache-2.0 | Público en Hugging Face |
| Otras cuantizaciones del modelo base (GGUF, AWQ, GPTQ) | 27B | depende de la configuración | GGUF/AWQ/GPTQ sobre GPU | apache-2.0 (heredada) | no disponible en esta ficha |

No hay datos de benchmarks de tareas para comparar el rendimiento cualitativo con otros modelos de la misma categoría; la única comparación cuantitativa disponible es la fidelidad KL frente al modelo base y las métricas de inferencia en hardware Tenstorrent.

## Limitaciones y advertencias

- El paquete solo es ejecutable de forma nativa en NPUs Tenstorrent con tirar de tensix-runner y kernels compilados; la primera ejecución compila kernels y tarda más, y el flujo está documentado pero acotado a ese stack.
- La variante BFP4 introduce una divergencia media no nula (KL 0,02894) y puede degradar tareas sensibles a precisión; el autor recomienda medir caso a caso y ofrece BFP8 (KL 0,00074) como alternativa a cambio de memoria.
- La cuantización BFP8 no cabe en un único chip Blackhole con contexto de 32K; requiere al menos dos y el autor usó cuatro.
- No hay datos de sesgos conocidos ni de idiomas soportados en la información disponible; los tags de idioma aparecen como no disponibles en Hugging Face.
- Riesgo de alucinación inherente al modelo base: no se publican evaluaciones de factualidad ni de benchmarks de tareas en esta ficha, lo que impide cuantificarlo.
- La licencia Apache 2.0 se mantiene, pero las modificaciones (cuantización BFP, pesos empaquetados) se documentan en NOTICE; conviene revisar ese archivo antes de redistribuir.
- Aviso de marcas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El modelo base informa de un servicio gestionado en Qwen Cloud con 1M de contexto por defecto y herramientas integradas, pero no está disponible en el momento de redactar la ficha ("coming soon"), por lo que no puede asumirse en producción.
- Repositorio con 25 descargas y 0 likes en el momento de la ficha: muy poca validación comunitaria; el soporte, mantenimiento y corrección de errores del empaquetado no están contrastados por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix

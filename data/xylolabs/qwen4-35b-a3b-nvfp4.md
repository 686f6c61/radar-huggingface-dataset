# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen
Qwen4-35B-A3B-NVFP4 es una cuantización NVFP4 realizada por Xylolabs sobre el modelo base Qwen/Qwen4-35B-A3B. El modelo base es un modelo MoE de la familia Qwen4, la generación más reciente de los modelos abiertos de Qwen, construida sobre una arquitectura híbrida de atención lineal y atención dispersa que permite una ventana de contexto nativa de 1.000.000 de tokens. Qwen4-35B-A3B está orientado a eficiencia de inferencia y a capacidades agénticas de horizonte largo.

La versión de Xylolabs reduce el tamaño del repositorio de 114 GB en BF16 (modelo base) a 46,88 GB en NVFP4, lo que equivale a una reducción aproximadamente de 2,4x. La cuantización aplica FP4 con grupo de 16 a los expertos de las 40 capas, mientras que el resto de componentes permanecen en BF16. Incluye soporte multimodal (pipeline image-text-to-text) y está pensada para despliegue en GPU Blackwell mediante vLLM, SGLang y TensorRT-LLM.

Los datos publicados por el autor muestran una divergencia KL media de 0,06403 (W4A16) y 0,10720 (W4A4) respecto a BF16, con una tasa de acuerdo top-1 del 90,74% y del 87,86% respectivamente. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hybrid (linear attention + sparse attention), Qwen4; vision encoder BF16; MTP drafter BF16 |
| Parametros totales | 35B (nomenclatura del modelo base); parametros activos A3B (aprox. 3B activos) |
| Parametros activos | ~3B |
| Longitud de contexto | 1,000,000 tokens nativo (modelo base); el ejemplo de despliegue usa 32,768 |
| Tipos de cuantizacion | NVFP4 (FP4 grupo-16 en expertos); tablas de embeddings n-gram en FP8; resto en BF16 |
| Idiomas soportados | No disponible (no se detalla en la informacion proporcionada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM, SGLang, TensorRT-LLM |

## Arquitectura y entrenamiento
Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) construido sobre la arquitectura Qwen4, que combina atención lineal con atención dispersa. Según la model card del modelo base, esta arquitectura entrega mayor eficiencia en secuencias largas, con una huella de memoria de caché drásticamente reducida, y habilita una ventana de contexto nativa de 1.000.000 de tokens. Además introduce n-gram embeddings, que mejoran la calidad del modelo sin coste extra de cómputo ni de memoria.

La cuantización de Xylolabs aplica FP4 con grupo de 16 a los expertos de las 40 capas, con escalas de activación que aplican las GPU Blackwell. La tabla de embeddings n-gram se almacena en FP8. Permanecen en BF16 la atención, los expertos compartidos, los embeddings, `lm_head`, el codificador de visión y el drafter MTP. El autor indica que en la última actualización (2026-12-24) se reemplazaron los pesos de modo que las capas que vLLM fusiona comparten una misma escala. No se han detallado en la información disponible los tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO del modelo base.

## Capacidades
- Generación de texto, razonamiento y matemáticas (capacidades implícitas de la familia Qwen4 según la model card del base).
- Compresión de código, incluyendo código de entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos con herramientas profesionales), según el anuncio de Qwen4.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text); el ejemplo de despliegue se ejecutó con texto, imágenes y una llamada a herramienta.
- Soporte de tool calling / function calling mediante el parser `qwen4` y la opción `--enable-auto-tool-choice` en vLLM.
- Capacidades agénticas de horizonte largo (tareas sostenidas de larga duración), destacadas como punto fuerte de Qwen4.
- Modo de razonamiento (reasoning parser `qwen4`), que implica etiquetas think separadas por el parser.
- Arquitectura optimizada para secuencias largas (hasta 1M de tokens nativo) y despliegue local.

## Casos de uso
- **Asistente de código y frontend en autohospedaje**: el modelo comprime entregables creativos (frontend, 3D, juegos) según la model card del base; su tamaño cuantizado de 46,88 GB permite servirlo en una única GPU Blackwell o en sistemas con memoria unificada como la DGX Spark.
- **Agentes de tareas de largo horizonte**: diseñado para workflows de trabajo con entregas sostenidas en el tiempo; la ventana de 1M de tokens nativa y la atención lineal retienen historial largo sin un coste de caché excesivo.
- **Atención al cliente con contexto muy largo**: la ventana nativa de 1M de tokens permite mantener conversaciones multi-turno y documentación de soporte extensa en el mismo contexto.
- **Procesamiento de imágenes y documentos**: el pipeline image-text-to-text admite entradas de imagen junto con texto, útil para extracción de información y análisis de capturas, diagramas o capturas de pantalla.
- **Automatización con llamadas a herramientas**: el soporte de tool calling y de argumentos de herramienta mediante el parser `qwen4` de vLLM permite integrar el modelo en pipelines de CI/CD o workflows que consulten APIs.
- **Análisis de repositorios extensos**: la combinación de atención lineal y n-gram embeddings con 1M de contexto facilita análisis de bases de código o corpus técnicos largos en entornos de desarrollo.
- **Despliegue local en hardware Blackwell**: al estar cuantizado en NVFP4 (W4A16/W4A4), reduce la huella de memoria respecto al BF16 (114 GB) y puede ejecutarse con vLLM 0.36.0 o nightly en una NVIDIA DGX Spark o en GPU H200/Blackwell.

## Benchmarks y rendimiento
El autor publica métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 37 de chat y 40 ventanas reservadas de 512 tokens, aplicando las escalas que emplea vLLM:

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL reservado | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 46,88 GB | 0,07380 | 0,04381 | 0,07449 | 0,06403 | 90,74% | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,12294 | 0,07276 | 0,12589 | 0,10720 | 87,86% | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad reservada |
|---|---|---:|---:|
| Xylolabs NVFP4, DGX Spark | pesos y activaciones | 10,07 | 21,80 |
| Xylolabs NVFP4, H200 | solo pesos | 9,94 | 21,49 |
| BF16, H200 | - | 9,87 | 21,75 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor remite a BENCHMARKS.md y accuracy-by-size.csv para más cifras.

## Requisitos de hardware
- Tamaño de pesos cuantizados: 46,88 GB (consta en la model card; el recuento de parámetros de la tarjeta no está verificado y no debe usarse para derivar VRAM).
- GPU recomendadas: NVIDIA DGX Spark (probado con texto, imágenes y llamada a herramienta), NVIDIA H200 (evaluado solo pesos), GPU Blackwell (las escalas de activación FP4 se aplican en Blackwell).
- No se indica en la información disponible si cabe en GPU de consumo tipo RTX 4090; el tamaño de 46,88 GB supera la VRAM de una 4090 (24 GB), pero no se aporta una estimación oficial.
- Despliegue: vLLM (0.36.0 o nightly; primera versión etiquetada v0.36.0rc0), SGLang, TensorRT-LLM y Transfomers. Comando de referencia:
```bash
vllm serve Xylolabs/Qwen4-35B-A3B-NVFP4 --trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice --gpu-memory-utilization 0.8
```
- La opción `--gpu-memory-utilization 0.8` deja memoria para la CPU, que comparte memoria con la GPU en DGX Spark; en una GPU con memoria dedicada puede omitirse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento (KL vs BF16) | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-NVFP4 | 35B MoE (~3B activos) | 1M nativo (ejemplo 32k) | NVFP4, 46,88 GB | apache-2.0 | KL medio 0,06403 (W4A16), 0,10720 (W4A4) | Hugging Face, 700 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (~3B activos) | 1M nativo | BF16, 114 GB | apache-2.0 | referencia | Hugging Face |
| Otras cuantizaciones del base (por ejemplo, Venezolano indicado en BENCHMARKS.md) | 35B MoE | 1M | diversas | apache-2.0 | no disponible en esta ficha | no disponible |

No hay datos comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta en la model card; como modelo de lenguaje, mantiene el riesgo habitual de generación no fiel.
- Cuantizacion: la conversión NVFP4 introduce pérdida frente al BF16 (KL medio 0,06403 en W4A16 y 0,10720 en W4A4), con mayor desviación en el modo W4A4.
- El soporte de pesos NVFP4 requiere GPU Blackwell para aplicar las escalas de activación FP4; en otros hardware (por ejemplo H200) se ejecuta en modo solo pesos (ver tabla de perplejidad).
- El repositorio tiene 46,9 GB; el despliegue necesita vLLM 0.36.0 o nightly (primera etiqueta: v0.36.0rc0).
- El ejemplo de despliegue limita la longitud a 32.768 tokens, muy por debajo del 1M nativo; no se documenta el comportamiento en contexto completo.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de la licencia (atribución y aviso de cambios).
- La model card advierte de que el recuento de parámetros de la tarjeta no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Se recomienda usar la opción `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (Qwen4-35B-A3B Overview): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks del autor (referenciados): BENCHMARKS.md y accuracy-by-size.csv en el repositorio de la Hugging Face

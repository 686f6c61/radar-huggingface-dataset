# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El repositorio no contiene un modelo nuevo, sino los mismos pesos del modelo base transformados a formatos de bloque de coma flotante (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn, lo que permite desplegar el modelo en hardware Tenstorrent con una huella de memoria muy reducida.

El modelo subyacente Qwen3-4B-Base es un transformer denso de aproximadamente 4.000 millones de parámetros, preentrenado sobre 36 billones de tokens en 119 idiomas, con un contexto nativo de 32.768 tokens. Es un modelo de continuación de texto (no instruido), por lo que no incorpora ajuste por instrucciones ni plantilla de chat funcional, aunque conserva la del modelo base.

La relevancia de esta ficha radica en que es un ejemplo práctico de cuantización post-entrenamiento orientada a hardware específico: Xylolabs publica métricas de divergencia KL frente a BF16 y ofrece los pesos en dos formatos (BFP4 y BFP8), tanto en disposición de rejilla como empaquetados en tiles Tensix, lo que facilita la integración en pipelines de inferencia sobre NPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a BFP4/BFP8 para Tensix |
| Parametros totales | ~4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | 119 idiomas (modelo base); no se detallan por el autor de la cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer denso de la familia Qwen3, preentrenado sobre 36 billones de tokens con una mezcla que incluye datos de código, STEM, razonamiento, libros, multilingüe y datos sintéticos. Qwen3 triplica la cobertura lingüística respecto a Qwen2.5 (119 idiomas) e incorpora mejoras en técnicas de entrenamiento y arquitectura respecto a la generación anterior. No se dispone de detalles adicionales sobre RLHF o DPO en la información proporcionada, y al tratarse de un modelo base no cabe esperar un ajuste por preferencias.

La contribución de Xylolabs es la cuantización post-entrenamiento a formatos de bloque de coma flotante (block floating point) propios de Tenstorrent Tensix. La atención y las capas MLP se convierten a bfloat4_b o bfloat8_b, mientras que el resto de pesos permanece en bf16. Se ofrecen dos variantes por formato: una en disposición de rejilla estándar y otra empaquetada en tiles Tensix (compatible con tensix-runner 1cd8d64 o posterior). Los pesos empaquetados son idénticos a los de rejilla salvo por el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión de la carpeta de rejilla aplican igualmente.

## Capacidades

- Generación de texto y continuación de secuencias (modelo base, no instruido).
- Razonamiento y conocimiento general heredado del preentrenamiento de Qwen3.
- Generación de código y matemáticas (gracias a la mezcla de datos de entrenamiento del modelo base).
- Capacidades multilingües en 119 idiomas.
- No incluye tool calling ni function calling de forma nativa (es un modelo base).
- No incorpora modo de razonamiento explícito ni etiquetas think (el modelo base no está instruido).
- No dispone de capacidades de visión ni audio.
- Compatible con el stack Tenstorrent (ttnn, tt-metal, tt-forge) para inferencia en NPU.

## Casos de uso

- Inferencia sobre NPUs Tenstorrent: el modelo está empaquetado específicamente para Tensix, por lo que se usaría en despliegues con hardware Tenstorrent para aprovechar los formatos BFP4/BFP8 y reducir el consumo de memoria DRAM.
- Generación de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 2,822 GB empaquetada, lo que permite ejecutar un modelo de 4B en dispositivos con poca memoria dedicada.
- Prototipado de pipelines de cuantización: sirve como referencia para validar flujos de cuantización BFP sobre modelos Qwen3, comparando la divergencia KL frente a BF16.
- Evaluación de precisión de cuantización: con métricas KL publicadas (0,04765 para BFP4 y 0,00126 para BFP8), se puede usar para estudiar el impacto de la cuantización en tareas de generación.
- Investigación en eficiencia de hardware: útil para experimentos académicos sobre formatos de bloque de coma flotante en aceleradores especializados.
- Fine-tuning posterior sobre el modelo base: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en tareas concretas antes de volver a cuantizar.
- Generación de texto multilingüe en producción: con contexto de 32.768 tokens, adecuado para tareas de resumen o continuación de documentos largos en cualquiera de los 119 idiomas soportados.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano):

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 2,822 | 0,04765 |
| BFP4 empaquetado (`bfp4-packed/`) | 3,607 | 0,04765 |
| BFP8 (`bfp8/`) | 4,639 | 0,00126 |
| BFP8 empaquetado (`bfp8-packed/`) | 5,424 | 0,00126 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es NPU Tenstorrent; el tamaño de los pesos empaquetados va de 2,822 GB (BFP4) a 5,424 GB (BFP8).
- Hardware recomendado: aceleradores Tenstorrent Tensix (NPU), con el stack tt-metal/ttnn y tensix-runner 1cd8d64 o posterior para los formatos empaquetados.
- GPU consumer: no es el objetivo del repositorio; los pesos están pensados para Tensix, aunque la variante de rejilla puede cargarse en transformers con `dtype="bfloat16"` y `device_map="auto"` (requiere memoria suficiente para el modelo en bf16).
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; transformers para la variante de rejilla; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix | ~4B | 32.768 | Apache 2.0 | BFP4/BFP8 para Tensix |
| Qwen/Qwen3-4B-Base | ~4B | 32.768 | Apache 2.0 | safetensors bf16 |
| Qwen3-4B (instruido) | ~4B | 32.768 | Apache 2.0 | safetensors bf16 |

No se dispone de datos de rendimiento comparativo con otros modelos cuantizados para Tensix en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está instruido, por lo que no sigue instrucciones ni mantiene conversaciones de forma fiable.
- La cuantización BFP4 introduce una divergencia KL media de 0,04765 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 es mucho más fiel (0,00126).
- Riesgo de alucinación inherente al modelo base, no mitigado por ajuste por preferencias.
- Los pesos están orientados a hardware Tenstorrent; su uso en GPU requiere la variante de rejilla y memoria suficiente para bf16.
- No se detallan sesgos específicos del modelo base en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la atribución correspondiente.
- Los formatos empaquetados requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlos correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388

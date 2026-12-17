# Xylolabs/clairic-MLX-4bit

## Resumen

Clairic MLX 4-bit es una conversión cuantizada a 4 bits en formato MLX del modelo Cloudflare/clairic, realizada por Xylolabs para su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo original es un sistema multimodal de 27B parámetros orientado a la extracción estructurada: recibe un estado (texto o JSON), opcionalmente imágenes o documentos, y un esquema de campos tipados, y devuelve valores tipados con información de confianza y probabilidad de nulo.

La versión MLX 4-bit es solo texto: elimina la torre de visión y la cabeza de scoring del modelo original, por lo que no puede procesar imágenes ni devolver puntuaciones de confianza. Su relevancia radica en permitir ejecutar un modelo de 27B en equipos con memoria unificada de Apple mediante cuantización mixta de 4 bits, con una divergencia KL media de 0,012 frente al modelo BF16 en WikiText-2 y un 94,8 % de acuerdo top-1.

El modelo base Qwen3.8-27B y la licencia Apache-2.0 lo hacen apto para uso comercial, aunque la pérdida de capacidades multimodales y de scoring limita su aplicación a tareas de extracción puramente textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 / Qwen3.8-27B como base), cuantizada a 4 bits en MLX |
| Parametros totales | 27B (según model card del modelo base); recuento sin verificar en el repo |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la evaluación de precisión se hizo a 512 tokens) |
| Tipos de cuantizacion | 4-bit mixta (MLX); existe también versión 8-bit de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamaño del repo 17,9 GB |

## Arquitectura y entrenamiento

El modelo deriva de Cloudflare/clairic, cuyo modelo base es Qwen3.8-27B. La arquitectura es un transformer denso de 27B parámetros. El modelo original incorpora una torre de visión para entradas de imagen y una cabeza de scoring que produce confianza de extracción, probabilidades de nulo y cuantiles opcionales para estimaciones y pronósticos. La conversión de Xylolabs a MLX 4-bit elimina tanto la torre de visión como la cabeza de scoring, manteniendo únicamente el backbone de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización empleada es mixta a 4 bits, con una divergencia KL media de 0,012139 y un 94,765 % de acuerdo top-1 frente al modelo BF16 en WikiText-2 a 512 tokens de contexto. En datos de chat la KL sube a 0,079188 (91,510 % top-1) y en held-out a 0,028625 (94,412 % top-1).

## Capacidades

- Generación de texto y extracción estructurada de campos tipados (text, number, date, time, datetime, duration, boolean, list, null).
- Estimación numérica con rangos declarados (min/max) y pronósticos con horizonte e intervalo.
- Soporte de esquemas de salida mediante restricciones de gramática (`xgrammar` en el modelo original).
- Procesamiento de estado en texto plano o JSON.
- En la versión MLX 4-bit: solo texto; sin visión, sin documentos PDF y sin cabeza de scoring.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas en texto: el modelo recibe el texto de una factura y un esquema de campos (proveedor, total, fecha, líneas) y devuelve valores tipados, útil en pipelines de contabilidad automatizada.
- Procesamiento de formularios y documentos escaneados convertidos a texto: extracción de campos estructurados con validación de tipos (fechas, importes con decimales) sin necesidad de reglas ad hoc.
- Pronóstico de demanda a corta distancia: con una serie histórica en el estado, el modelo puede devolver estimaciones y pronósticos con horizonte e intervalo declarados, adecuado para planificación de inventario.
- Enriquecimiento de registros JSON: normalización de campos heterogéneos (fechas en distintos formatos, importes, booleanos) a un esquema fijo antes de ingestar en bases de datos.
- Ejecución local en Mac con Apple Silicon: al estar en formato MLX 4-bit, permite correr un modelo de 27B en equipos con memoria unificada sin GPU dedicada, útil para prototipado y desarrollo offline.
- Clasificación y extracción en lotes de texto: la ventana de contexto y el formato de salida tipado facilitan el procesamiento por lotes de correos, contratos o tickets con resultados homogéneos.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo BF16 de texto a 512 tokens de contexto:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit mixta (Xylolabs) | 17,83 GB | 0,012139 | 94,765 % | 0,079188 | 91,510 % | 0,028625 | 94,412 % |
| MLX 8-bit (Xylolabs) | 28,58 GB | 0,001003 | 98,230 % | 0,009460 | 97,858 % | 0,001054 | 98,451 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 17,9 GB en 4-bit; la versión 8-bit ocupa 28,58 GB.
- Inferencia en Apple Silicon con memoria unificada: se requiere al menos ~18 GB libres para los pesos, más overhead de contexto y KV cache; recomendable 32 GB o más (Mac con chip M-series Pro/Max/Ultra).
- No está pensado para GPU NVIDIA: el formato MLX es específico de Apple Silicon; para CUDA habría que usar el modelo original Cloudflare/clairic en PyTorch/Transformers.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` o la API de Python de mlx-lm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-4bit | 27B | No disponible | MLX 4-bit | Apache-2.0 | Solo texto, sin scoring |
| Xylolabs/clairic-MLX-8bit | 27B | No disponible | MLX 8-bit | Apache-2.0 | Mayor fidelidad (KL 0,001), 28,58 GB |
| Cloudflare/clairic | 27B | No disponible | PyTorch/safetensors | Apache-2.0 | Multimodal completo con visión y scoring |
| Cloudflare/clairic-flash | No disponible | No disponible | No disponible | No disponible | Otro modelo de la familia Clairic |

## Limitaciones y advertencias

- La versión MLX 4-bit elimina la torre de visión: no procesa imágenes ni documentos PDF, a diferencia del modelo original.
- Elimina la cabeza de scoring: no devuelve confianza de extracción, probabilidades de nulo ni cuantiles.
- La divergencia KL en datos de chat (0,079) es notablemente mayor que en WikiText-2 (0,012), con un 91,5 % de acuerdo top-1; puede degradar tareas conversacionales.
- La cuantización a 4 bits introduce error acumulativo en generaciones largas; para producción con requisitos de precisión estrictos se recomienda la versión 8-bit.
- El recuento de parámetros del repo no está verificado; el tamaño de 27B proviene de la model card del modelo base.
- Riesgo de alucinación en extracción de campos cuando el estado no contiene la información solicitada; sin cabeza de scoring no hay señal de confianza para filtrar.
- Idiomas soportados no documentados.
- Restricción de plataforma: MLX solo funciona en Apple Silicon; no es portable a CUDA sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el NOTICE del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Versión 8-bit: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

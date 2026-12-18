# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion en MLX de 2 bits del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una version "abliterated" (con el rechazo eliminado mediante dos pasadas) de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de la familia Mistral 5 Nano desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition.

Se trata de un transformer de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos, ventana de contexto de 1M tokens y capacidad multimodal de entrada texto e imagen. La cuantizacion MLX-2bit reduce el repositorio a 32,48 GB, disenada para caber en memoria unificada de Apple Silicon de 36 GB, lo que permite ejecutar localmente un modelo de escala frontera en un Mac.

Su relevancia radica en combinar tres factores poco frecuentes: razonamiento de nivel frontera con solo 6,7B parametros activos (bajo coste de inferencia), contexto de 1M tokens para documentos largos y sesiones agenticas, y una variante sin censura que elimina las negativas del modelo base, todo empaquetado para hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), familia mistral_large5 |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 2-bit affine (expertos enrutados, group_size=128); 4-bit affine (atencion y FFN compartida, group_size=64); 8-bit affine (embeddings, head y proyecciones latentes, group_size=64); vision en BF16. Precision original del base: MXFP4 |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del base) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Safetensors MLX, tokenizer tekken.json (n4-v6, vocabulario ~262k) |

Datos adicionales: tamano del repo 32,5 GB; bpw 2,59; pipeline image-text-to-text; descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Mistral 5 Nano, coentrenado por Mistral AI y NVIDIA a traves de la Nemotron Coalition. La arquitectura MoE activa solo 6,7B de los 95,2B parametros por token, lo que mantiene el coste de inferencia bajo a alto volumen. El tokenizer es n4-v6 con vocabulario de aproximadamente 262k tokens, y el modelo soporta entrada multimodal (texto e imagen) con salida de texto.

Sobre el modelo base se aplico un proceso de abliteration en dos pasadas (eliminacion de la direccion de rechazo en los pesos) que da lugar a la variante Uncensored de hletrd. Posteriormente Xylolabs aplico una cuantizacion mixta en MLX: los expertos enrutados usan 2-bit affine calibrado con group_size=128, la atencion y la FFN compartida usan 4-bit affine con group_size=64, y embeddings, head y proyecciones latentes quedan protegidos en 8-bit affine. Los pesos de vision se mantienen en BF16. El repositorio incluye un loader Metal independiente (mlx_mistral_large5.py) porque el soporte de mistral_large5 en mlx-lm upstream aun estaba pendiente. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable por peticion: low, high (por defecto) y max.
- Entrada multimodal: texto e imagen en entrada, texto en salida.
- Generacion de codigo y tareas de desarrollo (segun la model card del base, orientado a copilotos y generacion de codigo).
- Contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Flujos agenticos y razonamiento multi-paso, con descomposicion explicita de tareas y definicion de herramientas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Variante uncensored/abliterated: el modelo base ha eliminado el comportamiento de rechazo, lo que permite respuestas sin negativas en dominios que el modelo original filtraria.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible; la model card menciona "definir las herramientas que el modelo puede llamar" en flujos agenticos, pero sin especificacion tecnica del protocolo.

## Casos de uso

- Ejecucion local en Apple Silicon: la cuantizacion de 2 bits ocupa 32,48 GB y cabe en Macs con 36 GB o mas de memoria unificada, permitiendo inferencia privada sin GPU dedicada ni conexion a la nube.
- Procesamiento de documentos extensos: con 1M tokens de contexto, el modelo puede analizar contratos, informes o codebases completos en una sola pasada sin troceado ni recuperacion externa.
- Copilotos y chat de alto volumen: con solo 6,7B parametros activos, el coste por token es bajo, adecuado para atencion al cliente automatizada o asistentes conversacionales multi-turno.
- Generacion de codigo asistida: el modelo base esta orientado a generacion de codigo y copilotos; la variante local permite integrarlo en editores o pipelines sin enviar codigo propietario a terceros.
- Flujos agenticos de multiples pasos: el contexto de 1M tokens y los niveles de esfuerzo de razonamiento permiten mantener estado de tareas largas; conviene usar reasoning_effort="max" para tareas complejas y "low" para llamadas sensibles a latencia.
- Analisis de imagenes con texto: al aceptar imagen y texto en entrada, sirve para descripcion de capturas, extraccion de informacion de documentos escaneados o preguntas sobre diagramas.
- Investigacion sobre abliteration y cuantizacion extrema: el repositorio incluye metricas KL frente al modelo nativo (WikiText-2, chat v15, texto held-out) utiles para estudiar el impacto de la cuantizacion 2-bit en modelos MoE.
- Traduccion y resumen multilingue: con aproximadamente 50 idiomas soportados, cubre resumen y traduccion en flujos de produccion.

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion publicadas por el autor (frente al modelo nativo mistralai/NemoChonk-Nano-95B-A7B-Preview sin modificar, 160x512 tokens, incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 2,59 | 0,26538 | 0,26702 | 0,21294 | 0,31618 | 80,22% | 7/7 |

Benchmarks del modelo base (Mistral 5 Nano Preview, configuracion Max), segun la model card del autor:

| Benchmark | Mistral 5 Nano Preview (Max) | Inkling 2 Small | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next |
|---|---:|---:|---:|---:|
| Intelligence Index total (AA v5.0.2) | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 2 (dato truncado en la fuente) | no disponible | no disponible |

Nota: estas cifras corresponden al modelo base sin cuantizar ni abliterar; la cuantizacion 2-bit introduce una degradacion adicional medida por los valores KL anteriores.

## Requisitos de hardware

- Memoria: el repositorio ocupa 32,48 GB; el autor indica que cabe en 36 GB de memoria unificada de Apple Silicon. No se ha verificado el pico real de memoria durante la inferencia.
- Hardware objetivo de esta cuantizacion: Mac con Apple Silicon (M-series) y Metal; requiere el loader mlx_mistral_large5.py incluido en el repo.
- Hardware del modelo base sin cuantizar: una GPU H100 o H200 (FP8) segun la model card original.
- GPU consumer: no disponible para esta variante, que esta empaquetada exclusivamente para MLX; en el ecosistema CUDA habria que usar el modelo base o generar una cuantizacion GGUF propia.
- Despliegue: MLX (mlx-lm con loader propio), mistral-common para el tokenizer y huggingface-hub para la descarga. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AA Index v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B MLX-2bit (esta ficha) | 95,2B totales / 6,7B activos | 1M | Base: 35,7 (Max); cuantizado: Top-1 80,22%, Mean KL 0,265 | mistral-5-ecosystem-open-weight-license | Hugging Face, solo MLX |
| Inkling 2 Small | 594B totales / 17B activos | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B totales / 3B activos | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B totales / 6B activos | no disponible | 28,2 | no disponible | no disponible |

El modelo base supera a los tres comparables en el indice global de Artificial Analysis, con especial ventaja en AutomationBench-AA (70,2 frente a 45,6-57,9), aunque queda por detras de Inkling 2 Small en GDP.pdf (23,6 frente a 25,2).

## Limitaciones y advertencias

- Alucinacion: como todo LLM, puede generar contenido incorrecto con apariencia de certeza; la model card del base advierte explicitamente de que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Abliteration: la eliminacion del rechazo reduce las negativas de seguridad, lo que aumenta el riesgo de generar contenido inapropiado o danino; no es adecuado para despliegues publicos sin moderacion adicional.
- Cuantizacion agresiva: 2-bit en expertos produce una degradacion medible (Mean KL 0,265, Top-1 80,22% frente al nativo); tareas sensibles a precision pueden verse afectadas.
- Licencia: mistral-5-ecosystem-open-weight-license es una licencia "other" con condiciones especificas que deben revisarse en LICENSE.md antes de uso comercial; no es una licencia permisiva estandar.
- Soporte de software: mlx-lm no soporta aun mistral_large5 de forma nativa; el repo depende de un loader independiente que puede requerir mantenimiento.
- Idiomas: se indica aproximadamente 50 idiomas para el base, pero no se publica lista detallada ni evaluaciones por idioma; el rendimiento en espanol no esta verificado.
- Sin datos de benchmarks propios: no hay evaluaciones del modelo cuantizado y abliterado en tareas estandar (MMLU, HumanEval, GSM8K); las cifras disponibles son KL y Top-1 frente al nativo.
- Repositorio recien creado (0 descargas, 0 likes) y en estado Preview: puede contener errores no detectados por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor en Hugging Face: https://huggingface.co/Xylolabs
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/LICENSE.md

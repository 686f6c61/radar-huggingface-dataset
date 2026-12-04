# netprojects/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es una conversion al framework MLX de Apple Silicon del modelo de traduccion multilingue Hy-MT3-1.8B de Tencent, cuantizado a 8 bits (afin, grupo 64). El modelo original forma parte de la familia Hy-MT3, publicada por Tencent el 24 de noviembre de 2026 en tres tamanos (1.8B, 7B y 30B-A3B), y cubre traduccion entre aproximadamente 100 idiomas y dialectos, incluyendo las 33 lenguas de Hy-MT2, cinco lenguas minoritarias chinas y 64 idiomas anadidos como griego, rumano, hungaro y las lenguas nordicas y balticas.

La version que nos ocupa es la mas pequena de la familia: un transformer denso de 32 capas y 1.791.080.448 parametros, pensado para portatiles y trabajos rapidos. Su relevancia practica esta en que permite ejecutar traduccion multilingue de calidad en un Mac con 8 GB de memoria unificada, sin GPU dedicada ni conexion a servicios en la nube, con un peso de solo 1.9 GB.

El trabajo de conversion lo firma NetProjects (Internet Projects Ltd), no afiliado a Tencent, y mantiene la licencia Apache-2.0 del modelo base. Segun la model card, incluso el modelo de 1.8B supera a servicios comerciales como Microsoft Translator y Qwen-MT-Flash en traduccion general, y frente a Hy-MT2 reduce un 43% los errores de traduccion, un 74% las omisiones o adiciones y un 40% los fallos de seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entradas de hasta ~8K tokens; hasta 4.096 tokens nuevos de salida (recomendacion de Tencent) |
| Tipos de cuantizacion | 8-bit (afin, grupo 64); existe tambien build de 4-bit del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos como griego, rumano, hungaro, nordicas y balticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1.9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32 capas con 1.8B parametros, identificado en los metadatos como `hunyuan_v1_dense`. Esta especializado en traduccion y sigue instrucciones de traduccion con plantillas de prompt especificas: idioma destino, listas de terminologia, estilo requerido, preferencias personales, preservacion de delimitadores y traduccion de datos estructurados (JSON, XML). No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al informe tecnico de Tencent (arXiv 2611.27673), no incluido en la documentacion proporcionada.

La conversion a MLX se realizo con mlx-lm sobre la revision `57bf8ed` del modelo original, verificando que cada fichero del repositorio upstream coincide con los hashes SHA-256 del Hub. La cuantizacion es afin de 8 bits con grupo de 64. El autor reporta que, sobre 10 prompts de traduccion generados de forma codiciosa (hasta 128 tokens) en ocho idiomas destino y dos origen, el 100% de los tokens mas probables coinciden con los del modelo bf16 en cada posicion generada (211 posiciones evaluadas); el build de 4-bit baja al 93,4%. En la prueba de humo de traduccion, el build 8-bit obtiene 10/10 (igual que bf16).

## Capacidades

- Traduccion multilingue entre aproximadamente 100 idiomas y dialectos, incluyendo pares con lenguas minoritarias chinas y lenguas europeas de reciente incorporacion.
- Seguimiento de instrucciones de traduccion: idioma destino explicito, estilo, tono y preferencias del usuario.
- Gestion de listas de terminologia mediante plantillas del tipo "`term` translates to `translation`".
- Traduccion preservando delimitadores y estructuras de datos (JSON, XML).
- Generacion de texto condicionada por prompt de chat (chat template aplicado por el tokenizer).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso; el modelo esta orientado a traduccion.

## Casos de uso

- Traduccion local en portatiles Mac: un Mac con 8 GB de memoria unificada puede ejecutar el modelo (1.9 GB) y traducir documentos o textos sin enviar datos a terceros, util para material confidencial.
- Traduccion de documentacion tecnica: con prompts que fijan terminologia ("`deploy` translates to `desplegar`") se mantiene coherencia terminologica en manuales y guias multilingues.
- Localizacion de aplicaciones: el soporte de traduccion de JSON y XML con preservacion de delimitadores permite traducir ficheros de recursos i18n sin romper la estructura.
- Traduccion de correspondencia y correo electronico: el modelo sigue instrucciones de estilo y tono, adecuado para respuestas de atencion al cliente en varios idiomas desde un servidor OpenAI-compatible levantado con `mlx_lm.server`.
- Preprocesado en pipelines de datos: traduccion por lotes de corpus para experimentos de NLP o para construir datasets multilingues, ejecutable en local sin coste por token.
- Prototipado rapido de funciones de traduccion en apps macOS: la API de `mlx_lm` en Python permite integrar el modelo en scripts y herramientas de escritorio con pocas lineas.
- Traduccion de lenguas menos cubiertas: al incluir 64 idiomas adicionales (griego, rumano, hungaro, balticas, nordicas), sirve para pares que muchos servicios comerciales cubren con menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita cifras relativas de Tencent frente a Hy-MT2 (43% menos errores de traduccion, 74% menos omisiones o adiciones, 40% menos fallos de instrucciones) y afirma que el modelo de 1.8B supera a Microsoft Translator y Qwen-MT-Flash en traduccion general, pero no se incluyen tablas numericas de MMLU, HumanEval, GSM8K ni de benchmarks de traduccion (BLEU, COMET, etc.) en la documentacion proporcionada.

## Requisitos de hardware

- Memoria recomendada por el autor: 8 GB o mas de memoria unificada en Mac (el limite por defecto de GPU debe alojar el pico observado mas 2 GB; documentos largos requieren mas).
- Tamano en disco: 1.9 GB para el build de 8 bits; 1.0 GB para el de 4 bits.
- Hardware probado: MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2.
- Cabe en cualquier Mac Apple Silicon con 8 GB o mas; no esta pensado para GPU NVIDIA (es un build MLX).
- Despliegue: `mlx_lm.generate` (CLI), API Python `mlx_lm.load`/`generate`, y servidor compatible con OpenAI mediante `mlx_lm.server --port 8000`. Requiere `mlx-lm>=0.32.2`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de generacion recomendados por Tencent: temperature 0.7, top_p 0.6, top_k 20, repetition penalty 1.05, hasta 4.096 tokens nuevos, entradas de hasta ~8K tokens, sin system prompt por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-8bit (este) | 1.8B | ~8K entrada / 4K salida | Traduccion, MLX 8-bit | Apache-2.0 | Hugging Face (netprojects) |
| Hy-MT3-1.8B-MLX-4bit | 1.8B | ~8K entrada / 4K salida | Traduccion, MLX 4-bit (1.0 GB) | Apache-2.0 | Hugging Face (netprojects) |
| Hy-MT3-7B-MLX-8bit | 7B | no disponible | Traduccion, MLX 8-bit (8.0 GB) | Apache-2.0 | Hugging Face (netprojects) |
| Hy-MT3-30B-A3B-MLX-6bit | 30B (MoE, A3B) | no disponible | Traduccion, MLX 6-bit (24.4 GB) | Apache-2.0 | Hugging Face (netprojects) |

No se dispone de datos de rendimiento comparativo entre estos builds en la informacion proporcionada, salvo la coincidencia de tokens con bf16 (100% en 8-bit, 93,4% en 4-bit) y la prueba de humo (10/10 en ambos).

## Limitaciones y advertencias

- Modelo especializado en traduccion: no esta disenado para razonamiento general, codigo, matematicas ni generacion creativa; su uso fuera de tareas de traduccion no esta validado.
- No se documentan sesgos especificos, pero al cubrir ~100 idiomas y dialectos puede heredar sesgos de los datos de entrenamiento de Tencent, no detallados en la informacion disponible.
- Riesgo de alucinacion y de omisiones o adiciones en textos largos; la propia model card reporta mejoras frente a Hy-MT2 pero no garantiza ausencia de errores.
- La ventana de contexto practica es de ~8K tokens de entrada; documentos mas largos requieren troceado.
- La cuantizacion 8-bit conserva el 100% de coincidencia de siguiente token con bf16 en la prueba del autor, pero es una muestra limitada (10 prompts, 211 posiciones); en produccion conviene validar con el dominio propio.
- Requiere hardware Apple Silicon y mlx-lm; no es portable a CUDA sin reconversion.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el `LICENSE.txt` de Tencent y citar su trabajo; el autor de la conversion no esta afiliado a Tencent.
- El repositorio es una conversion de terceros: para cambios upstream hay que consultar el modelo original `tencent/Hy-MT3-1.8B`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Build 4-bit del mismo autor: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build 7B 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build 7B 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build 7B 8-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build 30B-A3B 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Informe tecnico citado: arXiv 2611.27673

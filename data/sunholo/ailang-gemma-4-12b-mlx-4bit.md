# Sunholo/ailang-gemma-4-12b-mlx-4bit

## Resumen

AILANG 12B es un ajuste fino del modelo multimodal Gemma 4 12B de Google, desarrollado por Sunholo, especializado en la generacion de codigo en AILANG: un lenguaje funcional puro con tipos de efecto, polimorfismo de filas e inferencia Hindley-Milner, que incorpora verificacion formal de contratos mediante el solver SMT Z3. El modelo resuelve un problema muy concreto: los modelos de 12B sin entrenamiento especifico solo pueden escribir AILANG si se les inyecta un prompt de ensenanza de 27.000 tokens en cada peticion, lo que consume unos 78 GB de memoria de cache KV sobre una ventana de 131k tokens y dispara el consumo de tokens de razonamiento por turno.

Este ajuste comprime ese prompt 13 veces (hasta unos 2.000 tokens) mediante el formato `ft-compact-v1`, e incorpora habitos de autodescubrimiento en tiempo de ejecucion: en lugar de alucinar funciones de biblioteca, el modelo invoca `ailang docs <module>`, lee los diagnosticos del compilador y verifica su salida con `ailang check`, `ailang test` y `ailang run`. La version publicada es la v1.1.0, que anade un release de velocidad en 4 bits `nvfp4` y mantiene la v1.0.0 fijada de forma permanente en la etiqueta `v1.0.0`.

Los pesos del repositorio estan en formato MLX mixto 8-bit/4-bit para Apple Silicon (11,4 GiB para Macs de 32 GB o mas), con capas lineales fusionadas con LoRA en 8 bits, embeddings en 4 bits y torres multimodales de vision y audio. Se distribuye tambien un adaptador LoRA BF16 de 525 MB para combinar con la base cuantizada a 4 bits en equipos de 16 a 24 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `gemma4_unified`), con torres de vision y audio; pesos MLX con capas lineales 8-bit y embeddings 4-bit |
| Parametros totales | 11.907.350.272 (11,9 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 131k tokens en la base; las imagenes Ollama fijan `num_ctx` en 16.384 |
| Tipos de cuantizacion | MLX mixto 8-bit/4-bit (repo principal), `mxfp8` (calidad, Ollama), `nvfp4` 4-bit (velocidad, Ollama), BF16 para el adaptador LoRA |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), imagenes Ollama, adaptador LoRA BF16 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it`, un transformer multimodal con torres de vision y audio, y se ajusta mediante LoRA sobre el codigo fuente de AILANG. La distribucion de pesos del repositorio es mixta: las capas lineales se fusionan con el adaptador LoRA en 8 bits, los embeddings se cuantizan a 4 bits y las torres multimodales se mantienen para conservar las capacidades de vision y audio del modelo base. El adaptador LoRA BF16 independiente (525 MB) permite reconstruir la variante de 7,3 GiB sobre `mlx-community/gemma-4-12b-it-4bit` en equipos de 16 a 24 GB.

El entrenamiento se compone de tres bloques segun la model card: modulos de repositorio verificados por compilador y por `ailang run`, ejemplos y tarjetas de biblioteca estandar, y episodios de contratos Z3 `requires`/`ensures` con tablas de tests en linea; habitos de autodescubrimiento en tiempo de ejecucion (consulta de documentacion, lectura de diagnosticos y verificacion con las herramientas del lenguaje); y destilacion de contexto de la misma familia Gemma 4 para mantener un razonamiento consistente con el canal de pensamiento, ademas de recuperacion on-policy de archivos completos mediante `write` (la model card reporta cero bucles de muerte con `edit` y un 0,00 % de respuestas descartadas de 500 tokens o mas). El modelo se entreno con el modo de pensamiento activado al 100 %, usando las etiquetas think propias de Gemma 4.

## Capacidades

- Generacion de codigo en AILANG: modulos funcionales puros con tipos de efecto (`! {IO, FS, Net}`), polimorfismo de filas e inferencia Hindley-Milner.
- Verificacion formal: escritura de contratos `requires`/`ensures` validables con Z3 mediante `ailang ai-check`, y tablas de tests en linea.
- Autodescubrimiento en tiempo de ejecucion: consulta de documentacion con `ailang docs <module>` y lectura de diagnosticos del compilador en lugar de inventar APIs.
- Verificacion de salida: uso de `ailang check`, `ailang test` y `ailang run` como pasos de validacion dentro del bucle del agente.
- Razonamiento multi-paso y bucles de herramientas: inmunidad a bucles de herramientas y recuperacion mediante reescritura completa de archivos.
- Modo de pensamiento: activado por defecto (`enable_thinking = true`) en la plantilla de chat del repositorio, con etiquetas think de Gemma 4.
- Capacidades multimodales heredadas del modelo base: entrada de imagen y texto (pipeline `image-text-to-text`) y torre de audio conservada en los pesos.
- Soporte de agentes: disenado como sustrato de ejecucion determinista para agentes de IA.
- Multilingue: limitado al ingles.

## Casos de uso

- Generacion de modulos AILANG verificados: el modelo produce modulos completos con contratos Z3 y tests en linea que se validan automaticamente con `ailang check` y `ailang test`, lo que permite integrar la generacion en un pipeline de integracion continua con garantias formales.
- Agentes de codificacion autonomos: al consultar `ailang docs` y leer los diagnosticos del compilador, el modelo puede operar en bucles de varias iteraciones sin alucinar funciones de biblioteca, lo que reduce la supervision humana en tareas de refactorizacion.
- Enjambres de agentes en Apple Silicon: con `OLLAMA_NUM_PARALLEL=4` u 8 sobre Mac Studio de 64 a 128 GB, la model card reporta entre 76 y 178 tokens/s agregados, adecuado para ejecutar varios agentes en paralelo sobre el mismo sustrato.
- Prototipado en portatiles de 16 a 24 GB: la variante `nvfp4` de 8,0 GB permite ejecutar el modelo en un MacBook base M2 a unos 5,2-9,5 tokens/s de decodificacion, suficiente para asistencia interactiva de codigo.
- Verificacion formal asistida: generacion de precondiciones y postcondiciones para funciones existentes, que luego se comprueban con el solver Z3, util en auditorias de codigo critico.
- Educacion y demostraciones de lenguajes con tipos de efecto: el modelo puede explicar y ejemplificar el sistema de efectos y la verificacion de contratos de AILANG en un entorno local sin dependencias de nube.
- Evaluacion comparativa de sustratos de agentes: al comprimir el prompt de ensenanza de 27k a 2k tokens, sirve para medir el impacto del contexto en la latencia y el coste de agentes de codigo.

## Benchmarks y rendimiento

| Metrica | Variante | Resultado |
|---|---|---|
| Held-Out Core (Motoko `ollama_12b`) | `mxfp8` (`:latest`) | 75,0 % |
| Decodificacion, M4 Max | `nvfp4` 4-bit | 48,9 tok/s (mediana de pasada 21,0 s) |
| Decodificacion, M4 Max | `mxfp8` | 33,5 tok/s |
| Decodificacion, M2 base (100 GB/s) | `nvfp4` | 5,2-9,5 tok/s |
| Throughput agregado, Mac Studio | `mxfp8`, 4-8 streams | 76-178 tok/s (2,77x en 4 workers) |
| Mejora de decodificacion `nvfp4` frente a `mxfp8` | 4-bit | +45,7 % |
| Respuestas descartadas de 500 tokens o mas | v1.1.0 | 0,00 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM unificada para inferencia: 7,4-9,5 GB en la variante `nvfp4` de 8,0 GB o con base 4-bit mas LoRA (7,3 GiB); 12-15 GB con los pesos fusionados de 11,4 GiB; 29-45 GB para 4-8 streams con contexto de 16k.
- GPU recomendadas: Apple Silicon M2/M3/M4 base para la variante `nvfp4`; M4 Max y superiores para la variante de calidad; en Linux, GPU con 16 GB de VRAM o mas.
- Cabe en GPU de consumo: si, en Macs de 16 GB o mas con la variante 4-bit; en equipos de 32 GB o mas con la variante fusionada. En escritorios de 24 GB la variante fusionada hace swap.
- Opciones de despliegue: MLX (`mlx-lm >= 0.32.2`), Ollama (`marked/ailang-gemma-4-12b`, etiquetas `:latest`, `:nvfp4`, `:v1.0.0`) y servidor MLX con cache KV.
- Latencia y throughput: 48,9 tok/s en M4 Max con `nvfp4` y 33,5 tok/s con `mxfp8`; 5,2-9,5 tok/s en M2 base; mediana de pasada de 21,0 s en M4 Max con `nvfp4`.
- Requisito critico: el modo de pensamiento debe estar activado; al cargar la base 4-bit con el adaptador hay que pasar `--chat-template-args '{"enable_thinking": true}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AILANG 12B (este modelo) | 11,9B | 131k (16k en Ollama) | Codigo AILANG con verificacion Z3 | Apache 2.0 | Hugging Face, Ollama |
| Gemma 4 12B IT (base) | 11,9B | 131k | Proposito general multimodal | Gemma Terms | Hugging Face |
| `mlx-community/gemma-4-12b-it-4bit` | 11,9B | 131k | Proposito general, cuantizado MLX | Gemma Terms | Hugging Face |

La comparacion con otros ajustes especializados en lenguajes funcionales o verificacion formal no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; al estar entrenado solo en ingles, el comportamiento en otros idiomas no esta caracterizado.
- Alucinacion: el modelo mitiga la invencion de APIs mediante consulta de documentacion, pero sigue siendo un modelo generativo y puede producir contratos o pruebas incorrectas que deben validarse con las herramientas del lenguaje.
- Dependencia del modo de pensamiento: desactivarlo saca al modelo de distribucion y degrada la calidad; es un requisito operativo, no una opcion.
- Contexto: aunque la base soporta 131k tokens, las imagenes Ollama fijan `num_ctx` en 16.384, lo que limita el contexto efectivo en ese despliegue.
- Idioma: solo ingles; no hay soporte declarado de castellano.
- Licencia: Apache 2.0 para el ajuste, pero el modelo base Gemma 4 esta sujeto a los terminos de Google, que deben revisarse para uso comercial.
- Hardware: los pesos estan en formato MLX y estan pensados para Apple Silicon; el despliegue en GPU NVIDIA requiere conversion o el uso de las imagenes Ollama.
- Madurez: el modelo tiene 74 descargas y 0 likes en el momento de la consulta, con historial de versiones reciente (v1.1.0), por lo que la validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Sunholo/ailang-gemma-4-12b-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Base cuantizada MLX: https://huggingface.co/mlx-community/gemma-4-12b-it-4bit
- Sitio de AILANG: https://ailang.sunholo.com
- Ollama Hub: https://ollama.com/marked/ailang-gemma-4-12b

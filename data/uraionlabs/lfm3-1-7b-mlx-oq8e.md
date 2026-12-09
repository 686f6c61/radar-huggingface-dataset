# UraionLabs/LFM3-1.7B-MLX-oQ8e

## Resumen

LFM3-1.7B-MLX-oQ8e es una cuantizacion en formato MLX del modelo LFM3-1.7B de Liquid AI, publicada por Uraion Labs. El modelo original es un transformer tri-hibrido de 1,73 mil millones de parametros disenado especificamente para agentes locales, tool calling y salidas estructuradas, con una ventana de contexto de 262.144 tokens. Esta version cuantizada emplea el preset oQ8e de oMLX (8 bits uniformes, grupo de 64, modo affine) y esta pensada para ejecutarse de forma nativa en Apple Silicon (M1 a M5) mediante oMLX o mlx-vlm.

La relevancia de esta ficha radica en que permite ejecutar un modelo con capacidades agenticas y de razonamiento en hardware de consumo Apple, sin necesidad de GPU dedicada. El peso total del repositorio es de 1,84 GB, lo que lo hace manejable en equipos con 16 GB de memoria unificada o superior. La cuantizacion oQ8e es la variante de maxima fidelidad de la familia oQ, con aproximadamente 8,5 bits efectivos por peso, lo que la situa como la opcion mas cercana al original en BF16 dentro de las alternativas cuantizadas del autor.

El modelo conserva las capacidades del original: razonamiento nativo con etiquetas think, tool calling en formato XML, busqueda diferida de herramientas, soporte para 16 idiomas (incluido el espanol) y una arquitectura que combina convoluciones cortas con atencion de ventana deslizante y atencion global. Es una opcion adecuada para desarrolladores que trabajan en macOS y necesitan un LLM local con contexto largo y capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (lfm3), tri-hibrida: 13 convoluciones cortas con compuerta, 5 atenciones de ventana deslizante (ventana 256), 6 atenciones globales |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrada + salida) |
| Tipos de cuantizacion | oQ8e (8 bits uniformes, grupo 64, affine); familia completa: oQ8e, oQ6e, oQ5e, oQ4e |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco (16) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | MLX safetensors (un unico model.safetensors de 1.837.281.931 bytes) |
| Precision base de pesos | 8 bits |
| Perfil de precision mixta | 8 bits uniforme, sin overrides de capa |
| Embeddings / cabeza de salida (atados) | 8 bits |
| Grupo / modo | 64 / affine (escala y sesgo por grupo) |
| Bits efectivos por peso | ~8,50 |
| Tamano del repositorio | 1,9 GB |
| Libreria | mlx |
| Runtime probado | oMLX 0.7.3, mlx-vlm 0.7.11 |
| Vocabulario | 128.000 tokens |
| Cabezas de atencion | GQA, 16 cabezas de consulta / 4 cabezas KV, dimension de cabeza 128 |
| Capas | 24 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer tri-hibrido denominado `Lfm3ForCausalLM`. De las 24 capas totales, 13 son convoluciones cortas con compuerta, 5 son atenciones de ventana deslizante con ventana de 256 tokens y 6 son atenciones globales. La atencion utiliza GQA con 16 cabezas de consulta y 4 cabezas KV, con dimension de cabeza 128. Esta combinacion busca reducir el coste computacional de la atencion en contextos largos manteniendo capacidad de modelado global, algo especialmente relevante para una ventana de 262.144 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del autor de la cuantizacion no detalla estos aspectos del modelo original. La innovacion tecnica destacable en esta publicacion concreta es el proceso de cuantizacion oQ8e de oMLX, que asigna bits por capa mediante analisis de sensibilidad y aplica cuantizacion affine por grupo de 64, manteniendo la cabeza de salida y los embeddings atados a 8 bits. El resultado son aproximadamente 8,5 bits efectivos por peso.

## Capacidades

- Generacion de texto conversacional y razonamiento nativo mediante etiquetas think.
- Tool calling y function calling en formato XML, con soporte de busqueda diferida de herramientas.
- Salidas estructuradas (structured output) para integracion en pipelines que requieren JSON u otros formatos validables.
- Capacidades agenticas y de razonamiento multi-paso, orientadas a agentes locales.
- Soporte multilingue en 16 idiomas, incluidos espanol, ingles, chino, arabe, japones, coreano, hindi y las principales lenguas europeas.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Integracion con Hermes Agent y OpenClaw segun las etiquetas del repositorio.
- Ejecucion en Apple Silicon mediante MLX, oMLX y mlx-vlm.

## Casos de uso

- Agentes locales en macOS: el modelo puede ejecutarse en un Mac con Apple Silicon y gestionar bucles de razonamiento multi-paso con tool calling XML, lo que permite construir asistentes que consultan APIs, leen archivos o ejecutan comandos sin depender de la nube.
- Atencion al cliente automatizada: con 262.144 tokens de contexto, puede mantener conversaciones multi-turno muy largas y recordar el historial completo de una sesion sin truncamiento, algo util en soporte tecnico prolongado.
- Generacion de codigo en produccion: el soporte de tool calling y salidas estructuradas permite integrarlo en pipelines de CI/CD para generar parches, invocar linters o consultar documentacion mediante funciones definidas por el desarrollador.
- Procesamiento de documentos largos en local: la ventana de contexto completa permite resumir, extraer entidades o responder preguntas sobre contratos, informes o libros sin dividir el texto en fragmentos.
- Asistentes personales on-device: al ejecutarse en un portatil Mac con ~1,84 GB de pesos, es viable mantener un asistente siempre disponible que no envia datos a servidores externos, relevante para entornos con requisitos de privacidad.
- Prototipado rapido de agentes: la combinacion de razonamiento nativo, tool calling y contexto largo permite validar arquitecturas de agente (planificacion, ejecucion de herramientas, reflexion) en una sola maquina antes de escalar a modelos mayores.
- Aplicaciones multilingues: con soporte para 16 idiomas, puede emplearse en herramientas de traduccion asistida, atencion al cliente internacional o generacion de contenido en espanol, arabe, hindi o japones, entre otros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una prueba de humo (smoke test) en la que las cuatro variantes de cuantizacion respondieron correctamente a una comprobacion matematica corta y generaron una llamada de herramienta `get_weather` valida en formato OpenAI a traves del servidor oMLX. El autor indica explicitamente que no se trata de una ejecucion completa de benchmarks.

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (oQ8e) | ~130 tokens/s en Apple M5 Pro (64 GB), macOS 27, oMLX 0.7.3, 800 tokens generados, media de 2 ejecuciones |
| Velocidad de decodificacion (oQ6e) | ~152 tokens/s |
| Velocidad de decodificacion (oQ5e) | ~174 tokens/s |
| Velocidad de decodificacion (oQ4e) | ~203 tokens/s |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | No disponibles |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 1,84 GB en esta variante oQ8e; con overhead de runtime y cache KV para contexto largo, se recomienda al menos 8 GB de memoria unificada, y 16 GB o mas para aprovechar contextos de decenas de miles de tokens.
- GPU recomendadas: exclusivamente Apple Silicon (M1 a M5) por el formato MLX. No es compatible con GPUs NVIDIA o AMD en su estado actual.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M1 o superior; el modelo esta disenado para ejecucion on-device.
- Opciones de despliegue: oMLX 0.7.3 (runtime recomendado) y mlx-vlm 0.7.11 o superior (carga el modelo como texto). El soporte en mlx-lm esta en progreso upstream segun la model card.
- Latencia y throughput: ~130 tokens/s de decodificacion en un M5 Pro con 64 GB; el rendimiento varia con el chip, la longitud de contexto y la configuracion. Las variantes mas agresivas (oQ4e) alcanzan ~203 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-oQ8e (este) | 1,73B | 262.144 | 8 bits uniforme (~8,5 bits efectivos) | LFM Open v1.0 | Apple Silicon (MLX) |
| LFM3-1.7B-MLX-oQ4e | 1,73B | 262.144 | Mixta 4/5/6/8 bits (~1,04 GB) | LFM Open v1.0 | Apple Silicon (MLX) |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 262.144 | BF16 | LFM Open v1.0 | Multiples (segun runtime) |
| LFM3-1.7B-MLX-oQ6e | 1,73B | 262.144 | Mixta 6/8 bits (~1,45 GB) | LFM Open v1.0 | Apple Silicon (MLX) |

La comparativa se limita a las variantes de la misma familia porque no se dispone de datos de benchmarks que permitan contrastar con modelos de otros autores de tamano similar. La eleccion entre variantes depende del equilibrio deseado entre fidelidad y velocidad: oQ8e prioriza calidad, oQ4e prioriza velocidad y huella reducida.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks estandar, por lo que el rendimiento real en tareas como MMLU, HumanEval o GSM8K no esta cuantificado.
- El modelo esta limitado a Apple Silicon; no puede ejecutarse en GPUs NVIDIA, AMD ni en CPU convencional con este formato.
- El soporte en mlx-lm esta en progreso upstream; la model card recomienda oMLX o mlx-vlm 0.7.11+ para su uso hoy.
- La licencia LFM Open v1.0 es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 1,73B parametros; no se han publicado evaluaciones de fidelidad factual.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento original.
- El rendimiento medido (~130 tokens/s) corresponde a un M5 Pro con 64 GB; en chips de gama inferior o con contextos muy largos la velocidad sera menor.
- La cuantizacion a 8 bits puede introducir degradaciones menores frente al BF16 original, aunque el autor la presenta como la variante de maxima fidelidad de la familia.
- Las pruebas realizadas por el autor son smoke tests, no evaluaciones exhaustivas; conviene validar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ8e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante oQ6e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ4e
- Uraion Labs: https://www.uraionlabs.com/
- oMLX: https://github.com/jundot/omlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ8e/blob/main/LICENSE

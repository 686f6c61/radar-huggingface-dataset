# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen

Gemma 4 12B Unified es un modelo multimodal de pesos abiertos desarrollado por Google DeepMind, miembro de la familia Gemma 4. Esta ficha concreta describe la version cuantizada a 4 bits en formato MLX publicada por Xylolabs, derivada del modelo base `google/gemma-4-12B-it`. La variante de Xylolabs conserva unicamente las torres de texto: se han omitido deliberadamente las torres de vision y audio para reducir el tamano del repositorio a 6,9 GB y facilitar su ejecucion en Apple Silicon mediante `mlx-lm`.

El modelo base pertenece a una familia que combina arquitecturas densas y de mezcla de expertos (MoE), con ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas. La version 12B destaca por su enfoque "unificado" y sin codificadores externos: procesa texto, imagen, video y audio de forma nativa, lo que simplifica el despliegue en dispositivos de consumo. Incorpora modos de razonamiento configurables (thinking modes), lo que la hace adecuada para tareas de codigo, matematicas y razonamiento multi-paso.

La relevancia de esta publicacion radica en que ofrece una ruta practica para ejecutar un modelo de 12B en Macs con memoria unificada de 16 GB o superior, manteniendo una fidelidad razonable respecto a los pesos BF16 originales. La cuantizacion a 4 bits introduce una divergencia medible (KL de 1,004 en WikiText-2 frente a los pesos BF16), por lo que conviene evaluar su idoneidad segun la tolerancia al error de cada caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (familia Gemma 4, variante 12B densa), sin codificadores externos |
| Parametros totales | 12B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (la variante 12B es densa; la MoE de la familia es 26B A4B) |
| Longitud de contexto | 256K tokens en el modelo base; 32K recomendado en la tabla de hardware de esta cuantizacion |
| Tipos de cuantizacion | 4 bits (esta publicacion); 8 bits disponible en repo hermano; GGUF disponible |
| Idiomas soportados | mas de 140 idiomas en el modelo base; no especificado para esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm`; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer multimodal unificada que integra procesamiento de texto, imagen, video y audio sin codificadores separados. La familia Gemma 4 combina variantes densas (E2B, E4B, 12B, 31B) y de mezcla de expertos (26B A4B). La variante 12B, sobre la que se construye esta cuantizacion, es densa y esta disenada como razonadora con modos de pensamiento configurables. El modelo base se distribuye en variantes preentrenada e instruction-tuned; esta ultima (`-it`) es la que se ha cuantizado.

Los detalles concretos sobre volumen de tokens de entrenamiento, composicion del dataset y tecnicas de alineacion (RLHF, DPO) no se detallan en la informacion disponible; el informe tecnico referenciado (`arxiv:2607.02770`) es la fuente primaria para esos datos. La innovacion destacable de esta publicacion es la conversion a MLX y la cuantizacion a 4 bits realizada por Xylolabs, que elimina las torres de vision y audio para centrarse en texto y reduce el peso a 6,9 GB. La model card reporta metricas de fidelidad frente a los pesos BF16: KL de 1,004519 y top-1 del 64,735 % en WikiText-2 sin plantilla de chat, y KL de 0,677568 y top-1 del 73,902 % en el conjunto held-out.

## Capacidades

- Generacion de texto y conversacion multi-turno (la cuantizacion conserva solo la torre de texto).
- Razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte multilingue (mas de 140 idiomas en el modelo base).
- Capacidades multimodales (vision, audio, video) presentes en el modelo base, pero **no disponibles** en esta cuantizacion al haberse omitido las torres correspondientes.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible para esta variante.
- Razonamiento agéntico multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de texto local en Mac: ejecutable en Mac mini M4 con 16 GB de memoria unificada mediante `mlx-lm`, adecuado para prototipado y uso personal sin conexion.
- Generacion de codigo en el editor: el modelo base esta disenado para tareas de codigo; esta cuantizacion permite integrarlo en flujos locales de autocompletado o explicacion de fragmentos.
- Razonamiento y analisis de documentos: con contexto recomendado de 32K tokens, puede resumir y responder preguntas sobre documentacion tecnica extensa.
- Traduccion y procesamiento multilingue: apropiado para tareas de traduccion entre los mas de 140 idiomas del modelo base, siempre que la perdida de fidelidad de la cuantizacion sea aceptable.
- Educacion y tutoria: generacion de explicaciones paso a paso gracias a los modos de razonamiento configurables del modelo base.
- Prototipado de agentes conversacionales: util para validar disenos de dialogo en local antes de desplegar en infraestructura mayor, aunque el soporte de tool calling debe verificarse empiricamente.

## Benchmarks y rendimiento

La model card de Xylolabs reporta metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base:

| Variante | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta publicacion) | 6,896 GB | 1,004519 | 64,735 % | 0,677568 | 73,902 % | 6/7 |
| MLX 8-bit | 12,652452 GB | 0,261352 | 83,902 % | 0,211011 | 88,284 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,9 GB de pesos; la model card recomienda al menos 16 GB de memoria unificada para ejecucion comoda con contexto de 32K.
- Hardware validado por el autor: Mac mini M4 (16 GB y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB).
- GPU NVIDIA: no soportadas por `mlx-lm`; para esas plataformas debe usarse la version GGUF del repo hermano.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior (`mlx_lm.generate`, `mlx_lm.chat`); GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it MLX 4-bit | 12B | 256K (32K recomendado) | MLX safetensors | Apache 2.0 | Solo texto; 6,9 GB |
| Xylolabs gemma-4-12B-it MLX 8-bit | 12B | 256K (32K recomendado) | MLX safetensors | Apache 2.0 | Solo texto; 12,65 GB; mayor fidelidad |
| google/gemma-4-12B-it (BF16) | 12B | 256K | safetensors | Apache 2.0 | Multimodal completo (texto, vision, audio) |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia notable respecto a BF16 (KL de 1,004 en WikiText-2, top-1 del 64,7 %); para tareas sensibles a la precision conviene usar la version de 8 bits.
- Las torres de vision y audio han sido eliminadas: esta variante no procesa imagenes, video ni audio.
- El modelo base es instruction-tuned; el uso sobre texto sin plantilla de chat produce alta divergencia segun el propio autor.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos del modelo base de Google y el fichero NOTICE incluido por Xylolabs.
- Requiere hardware Apple Silicon; no es ejecutable directamente en GPU NVIDIA sin convertir a otro formato.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Pesos GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- GitHub de Google Gemma: https://github.com/google-gemma
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# zooai/zen3

## Resumen

Zen 3 (8B) en su edicion MLX 8-bit es una cuantizacion de pesos abiertos del checkpoint canonico `zenlm/zen3`, un modelo de fundacion denso de tercera generacion de la familia Zen con modo de razonamiento conmutable. Lo publica `zooai` como distribucion de investigacion abierta de Zoo Labs Foundation (501(c)(3)) derivada del maestro de Hanzo AI / Zen LM, orientada a investigacion colectiva y evolucion federada en `zoo.network`.

El modelo tiene 8.000 millones de parametros en arquitectura densa (36 capas, 4.096 de dimension oculta) y una ventana de contexto nativa de 40.960 posiciones RoPE. Esta version concreta esta cuantizada a MLX affine 8-bit con `group_size=64`, con un peso en disco de 9,87 GB repartido en 5 shards de `safetensors`, pensada para ejecucion en Apple Silicon mediante `mlx-lm` o `hanzo-engine`.

Su relevancia es practica: permite ejecutar un modelo de razonamiento de 8B con contexto de 40K en hardware Mac sin GPU dedicada, bajo licencia Apache 2.0, lo que facilita su integracion en flujos de desarrollo locales y en investigacion reproducible. La ficha del repositorio no incluye resultados de benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 3 Dense Reasoning Transformer (transformer denso con modo de razonamiento conmutable) |
| Parametros totales | 8B (8.000 millones), densidad completa |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 posiciones RoPE nativas |
| Tipos de cuantizacion | MLX affine 8-bit con `group_size=64` (unica version publicada en este repo) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en 5 shards (9,87 GB); libreria `mlx` |

Datos adicionales de arquitectura: 36 capas y 4.096 de dimension oculta. Tamano del repositorio en Hugging Face: 9,9 GB.

## Arquitectura y entrenamiento

Zen 3 es un transformer denso de 36 capas y 4.096 dimensiones ocultas con 8.000 millones de parametros, y una ventana de contexto nativa de 40.960 posiciones RoPE. Incorpora un modo de razonamiento conmutable ("switchable thinking mode"), es decir, el usuario puede activar o desactivar la emision de trazas de razonamiento antes de la respuesta final. Esta ficha MLX 8-bit se obtiene por cuantizacion directa del checkpoint canonico en BF16 a precision affina de 8 bits (`group_size=64`), sin reentrenamiento posterior declarado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF, DPO o RL, ni sobre innovaciones tecnicas adicionales del entrenamiento. El repositorio etiqueta el modelo como `base_model: zenlm/zen3` con relacion `finetune`. Tampoco se detallan tecnicas de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, salida `conversational`).
- Modo de razonamiento conmutable: permite operar con trazas de pensamiento activadas o desactivadas; la model card menciona etiquetas think para delimitar ese bloque.
- Generacion de codigo, segun el ejemplo de uso del autor (una cache LRU thread-safe en Rust).
- Soporte multilingue con cobertura declarada de ingles, chino y "multilingual".
- Ajuste mediante instrucciones conversacionales de un turno o multi-turno.
- No se declaran capacidades de vision, audio, tool calling ni uso como agente multimodal en la informacion disponible.
- No se declara soporte explicito de function calling en la model card.

## Casos de uso

- Asistente de programacion local en Apple Silicon: el modelo puede generar y completar codigo (el autor propone escribir una cache LRU thread-safe en Rust) y ejecutarse con `mlx-lm` o `hanzo-engine` sin salir del entorno local, lo que encaja en entornos de desarrollo con requisitos de privacidad.
- Procesamiento de documentos largos en escritorio: con 40.960 posiciones de contexto puede analizar contratos, informes o transcripciones extensas sin troceado agresivo, manteniendo coherencia entre secciones del documento.
- Chat multilingue en ingles y chino: util para atencion al usuario o soporte interno en organizaciones que operan en ambos idiomas, con la salvedad de que la cobertura de otros idiomas no se detalla.
- Razonamiento controlado por coste: el modo de razonamiento conmutable permite activar trazas deepen en tareas de matematicas o logica y desactivarlas en tareas simples para reducir latencia y longitud de respuesta.
- Investigacion reproducible en modelos abiertos: al estar bajo Apache 2.0 y provenir de Zoo Labs Foundation con distribucion en `zoo.network`, sirve de base para experimentos de cuantizacion, evaluacion comparada o evolucion federada de checkpoints.
- Prototipado de pipelines de generacion de texto en MLX: integra facilemente en scripts con `mlx_lm.generate` o en un servidor local con `hanzo-engine serve --model zooai/zen3` para pruebas de concepto de aplicaciones conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: el checkpoint MLX 8-bit ocupa 9,87 GB en disco (5 shards de `safetensors`) y ese es el requisito aproximado de memoria unificada o VRAM para cargarlo en 8 bits.
- GPU compatibles: la libreria es `mlx`, por lo que el destino principal es Apple Silicon (series M). No se declara soporte para CUDA ni versiones GGUF en este repositorio.
- Cabe en equipos consumer: si, en Mac con al menos 16 GB de memoria unificada; con 12 GB el margen es muy ajustado y podria requerir offload o cuantizacion adicional.
- Opciones de despliegue declaradas: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine` (`hanzo-engine serve --model zooai/zen3`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion en repo | Licencia | Formato | Idiomas | Benchmarks |
|---|---|---|---|---|---|---|---|
| zooai/zen3 (MLX 8-bit) | 8B denso | 40.960 | MLX affine 8-bit, group_size=64 | Apache 2.0 | safetensors (MLX) | en, zh, multilingual | no disponibles |
| zenlm/zen3 (canonico) | 8B denso | 40.960 | BF16 16-bit | Apache 2.0 | safetensors | en, zh, multilingual | no disponibles |
| Qwen3 8B (referencia sugerida por el tag `qwen3`) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible | no disponibles |

La informacion proporcionada no permite fijar cifras de terceros; la comparacion se limita a lo declarado en el repositorio. El tag `qwen3` sugiere relacion o compatibilidad de ecosistema con la familia Qwen 3, pero los datos concretos de esa comparativa no estan disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinacion: inherente a un modelo de 8B con modo de razonamiento; no se incluyen tasas de error ni evaluaciones de factualidad.
- Limitaciones de contexto e idioma: el contexto nativo es de 40.960 posiciones; la cobertura declarada es en, zh y "multilingual" generico, sin listado de idiomas verificados.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse el `NOTICE` y las atribuciones a Hanzo AI y Zoo Labs Foundation.
- Formato: el checkpoint esta en MLX 8-bit y no es directamente cargable en frameworks CUDA; para uso en GPU NVIDIA habria que recurrir a otras publicaciones del modelo base.
- Verificacion: el repositorio incluye un archivo `SHA256SUMS` para comprobar la integridad de las descargas antes de cargarlas.
- Estado del modelo: la fecha del repositorio corresponde al 1 de enero de 2027 y el recuento de parametros aparece sin verificar; conviene validar el checkpoint en entorno propio antes de llevarlo a produccion.
- No se documentan politicas de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen3
- Modelo base canonico: https://huggingface.co/zenlm/zen3
- Licencia: https://huggingface.co/zenlm/zen3/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen3/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Perfiles de liderazgo citados en la model card: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/

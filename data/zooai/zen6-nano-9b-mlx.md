# zooai/zen6-nano-9b-mlx

## Resumen

Zen 6 Nano 9B MLX 4-bit es una distribucion de investigacion abierta (edicion Zoo Labs Foundation) del modelo denso de 9.000 millones de parametros Zen 6 Nano 9B, publicado por Zoo Labs Foundation a partir del maestro canonico `zenlm/zen6-nano-9b-mlx` y atribuido a Hanzo AI, Inc. y Zoo Labs Foundation. El modelo esta empaquetado especificamente para Apple Silicon mediante MLX, cuantizado en 4 bits con `group_size=64`, y se distribuye bajo licencia Apache 2.0 para investigacion abierta en DeAI y DeSci y para evolucion federada en `zoo.network`.

Tecnicamente es un transformer denso de 32 capas con dimension oculta de 4.096 y una ventana de contexto maxima declarada de 262.144 tokens, lo que le situa en la categoria de modelos compactos de contexto largo. Su pipeline es `text-generation` y la model card lo declara conversacional y multilingue, con ingles y chino como idiomas explicitos.

Su relevancia practica reside en la combinacion de tamano reducido (pesos de 6,44 GB en 4 bits), contexto de 262.144 tokens y un formato nativo para el stack MLX en equipos Apple, lo que permite ejecutar inferencia local en memoria unificada sin GPU dedicada. La informacion disponible no incluye detalles de entrenamiento, benchmarks ni evaluaciones comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas, hidden size 4.096 |
| Parametros totales | 9B (segun la model card; recuento de parametros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (max positions) |
| Tipos de cuantizacion | MLX affine 4-bit, `group_size=64` |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (1.275 tensores en 4 shards, 6.436.808.672 bytes) |
| Libreria / runtime | MLX (`mlx_lm`), Hanzo Engine |
| Plantilla de chat | `chat_template.jinja` |
| Edicion GGUF | `zenlm/zen6-nano-9b` (modelo companion, no incluido en este repo) |
| Modelo base | `zenlm/zen6-nano-9b-mlx` (relacion: finetune) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con hidden size de 4.096 y 262.144 posiciones maximas, segun el `config.json` referenciado en la model card. Los pesos se almacenan en 4 shards safetensors con un total de 1.275 tensores y 6.436.808.672 bytes, cuantizados con MLX affine 4-bit y `group_size=64`. No se documenta en la model card el uso de arquitecturas hibridas, MoE, SSM ni mecanismos de atencion especificos distintos del transformer estandar.

Respecto al entrenamiento, la informacion disponible no incluye el numero de tokens, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o fine-tuning por instrucciones. La model card declara la relacion con el modelo base `zenlm/zen6-nano-9b-mlx` como `finetune` y describe el repositorio como una distribucion derivada de investigacion en el marco de Zoo Labs Foundation, pero sin detalles del proceso de entrenamiento o de la cuantizacion aplicada mas alla del esquema affine 4-bit.

## Capacidades

- Generacion de texto conversacional y completado de prompts, segun el pipeline `text-generation` y la plantilla de chat incluida.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte multilingue declarado, con ingles y chino como idiomas explicitos.
- Ejecucion local en Apple Silicon mediante MLX y despliegue con Hanzo Engine (`hanzo-engine serve`) o `mlx_lm.generate`.
- Capacidades de tool calling, function calling, agentes, modo thinking, vision, audio o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con 262.144 tokens de contexto, el modelo puede procesar contratos, informes o codebases completos en una sola pasada sin troceado, util en flujos de trabajo sobre Apple Silicon con memoria unificada.
- Asistentes privados en estaciones de trabajo macOS: la cuantizacion 4-bit (6,44 GB de pesos) permite ejecutar un modelo de 9B en memoria unificada de un Mac con 16-32 GB, sin enviar datos a la nube.
- Resumen y extraccion de informacion sobre corpus bilingues ingles-chino: el modelo declara soporte para ambos idiomas y puede usarse para tareas de extraccion estructurada y resumen en equipos con documentacion mixta.
- Prototipado de aplicaciones de chat con plantilla Jinja: el repositorio incluye `chat_template.jinja`, lo que simplifica la integracion en interfaces conversacionales mediante `mlx_lm.generate` o Hanzo Engine.
- Investigacion reproducible en DeAI/DeSci: la distribucion incluye sumas SHA-256 (`SHA256SUMS`) y permite fijar revisiones concretas (`--revision <commit-sha>`), lo que facilita experimentos auditables y reproducibles.
- Despliegue en edge sin GPU dedicada: al estar optimizado para MLX, puede servir inferencia de texto en hardware Apple sin CUDA, como alternativa a modelos GGUF desplegados con llama.cpp.
- Evaluacion comparativa en pipelines de investigacion: su contexto de 262.144 tokens y licencia Apache 2.0 permiten usarlo como referencia en estudios sobre ventanas de contexto largas sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos del repositorio suman 6.436.808.672 bytes (aproximadamente 6,44 GB), por lo que la inferencia en MLX 4-bit requiere en torno a ese tamano de memoria unificada mas overhead de KV cache y activaciones; la cifra exacta de VRAM no esta disponible en la informacion proporcionada.
- Al ser un formato MLX, la ejecucion esta orientada a Apple Silicon (chips de la serie M) con memoria unificada; no hay datos publicados de soporte para GPU NVIDIA o AMD con este repositorio.
- Despliegue en GPU dedicada (A100, H100, RTX 4090) no disponible para este repositorio MLX; existe una edicion companion GGUF (`zenlm/zen6-nano-9b`) cuya cuantizacion y requisitos no se detallan en la informacion proporcionada.
- Opciones de despliegue: `mlx_lm.generate` y Hanzo Engine (`hanzo-engine serve -m zooai/zen6-nano-9b-mlx --port 36900`). Compatibilidad con vLLM, TGI, llama.cpp u Ollama para este repositorio concreto: no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de benchmark de Zen 6 Nano 9B en la informacion proporcionada, por lo que luego la comparativa se limita a caracteristicas declaradas frente a alternativas de la misma categoria (modelos densos de ~9B con contexto largo).

| Modelo | Parametros | Contexto | Enfoque de despliegue | Licencia | Datos |
|---|---|---|---|---|---|
| Zen 6 Nano 9B MLX 4-bit (`zooai/zen6-nano-9b-mlx`) | 9B (sin verificar) | 262.144 | Apple Silicon (MLX 4-bit) | Apache 2.0 | Model card |
| Companion GGUF Zen 6 Nano 9B (`zenlm/zen6-nano-9b`) | No disponible | No disponible | GGUF (no especificado) | No disponible en esta ficha | Referenciado |
| Otras alternativas de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parametros (9B) proviene de la model card y aparece marcado como sin verificar; no se debe inferir tamano de pesos ni requisitos de memoria a partir de el sin comprobacion adicional.
- No hay datos publicados de benchmarks, evaluaciones de calidad, seguridad ni alineacion; el riesgo de alucinacion no esta caracterizado en la informacion disponible.
- El soporte multilingue se declara con ingles y chino explicitos; el rendimiento en castellano u otros idiomas no esta documentado ni evaluado en la model card.
- La cuantizacion 4-bit introduce perdida de precision frente a los pesos originales; la magnitud de la degradacion no se reporta en la informacion disponible.
- Formato MLX: el despliegue en plataformas que no sean Apple Silicon requiere recurrir a la edicion GGUF companion u otra conversion, no incluida en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de la licencia y el archivo `NOTICE` con las atribuciones a terceros.
- La model card describe el repositorio como distribucion de investigacion de Zoo Labs Foundation; no se documenta un proceso de soporte ni mantenimiento a largo plazo.
- El modelo fue publicado el 1 de enero de 2027 con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso o validacion.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/zooai/zen6-nano-9b-mlx
- Modelo base / maestro canonico: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Edicion GGUF companion: https://huggingface.co/zenlm/zen6-nano-9b
- Sumas de verificacion SHA-256: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/LICENSE
- Avisos legales y atribuciones: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de evolucion federada: https://zoo.network
- Perfil de la CEO, Antje Worring: https://www.linkedin.com/in/antje-worring/
- Perfil del Founding CTO, Zach Kelling: https://www.linkedin.com/in/zeekay/

# Xylolabs/gemma-4-26B-A4B-it-MLX-4bit

## Resumen

Gemma-4-26B-A4B-it en formato MLX 4-bit es una cuantizacion de los pesos de texto del modelo multimodal google/gemma-4-26B-A4B-it, publicada por Xylolabs para su uso con la libreria `mlx-lm` en Apple silicon. La nomenclatura "A4B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parametros activos por token sobre un total de 25.233.053.440 parametros (unos 26 mil millones). El repositorio pesa 14,5 GB y contiene pesos en safetensors cuantizados a 4 bits.

El modelo base es una iteracion "it" (instruction-tuned) de la familia Gemma 4 de Google, pensada para generacion de texto y conversacion. Esta version concreta elimina la torre de vision del modelo original, por lo que solo conserva las capacidades de texto. La cuantizacion a 4 bits reduce el peso desde los ~52 GB que ocuparia en BF16 hasta 14,5 GB, lo que permite ejecutarlo en equipos Apple con memoria unificada de 128 GB o superior segun la tabla del autor.

La relevancia de esta ficha es practica: es una de las pocas conversiones MLX 4-bit publicadas para Gemma 4 en el momento de su publicacion, con datos de divergencia KL y acuerdo top-1 frente a un GGUF BF16 de referencia. Aun asi, la informacion disponible es limitada: no hay model card del modelo base en la informacion proporcionada, ni datos de entrenamiento, benchmarks estandar (MMLU, HumanEval) o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura A4B del modelo base |
| Parametros totales | 25.233.053.440 (~26B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: la nomenclatura "26B-A4B" indica 26 mil millones de parametros totales con aproximadamente 4 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Esta version es una conversion de pesos a MLX con cuantizacion a 4 bits; no se ha reentrenado ni ajustado, solo convertido y cuantizado, y se ha eliminado la torre de vision del modelo original. La model card no incluye informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion y su evaluacion: el autor reporta divergencia KL y acuerdo top-1 frente a un GGUF BF16 de llama.cpp sobre texto con plantilla de chat. La version 4-bit actual (actualizada el 2026-12-02) alcanza KL 0,076783 y top-1 90,14%, mejorando la version anterior (KL 0,153050, top-1 86,67%). El repositorio incluye graficas de KL y top-1 frente a tamano de fichero, tanto en texto con plantilla como en texto crudo.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruction-tuned.
- Razonamiento y respuesta a preguntas, segun el comportamiento esperado del modelo base Gemma 4 it (no verificado con benchmarks en la informacion disponible).
- Generacion de codigo y matematicas: capacidad esperada del modelo base, sin datos de benchmarks en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: no soportada en esta conversion (la torre de vision se ha eliminado explicitamente).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos Apple con 128 GB o mas de memoria unificada, usando `mlx-lm` como runtime.
- Prototipado rapido de aplicaciones de texto en Apple silicon: al pesar 14,5 GB, se carga en memoria con margen amplio en un Mac Studio o MacBook Pro de gama alta, lo que permite iterar sin GPU dedicada.
- Generacion de codigo en local para desarrolladores: util para autocompletado y explicacion de fragmentos en entornos sin conexion, aprovechando la naturaleza instruction-tuned del modelo base (sin benchmarks verificados en la informacion disponible).
- Resumen y extraccion de informacion de documentos largos: la ventana de 32K tokens permite procesar informes o articulos extensos en una sola pasada.
- Chatbot de atencion al cliente en despliegues con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en entornos con restricciones de soberania de datos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 que permiten al investigador medir el impacto de la cuantizacion 4-bit frente a 8-bit o BF16 en sus propias tareas.
- Fine-tuning ligero o experimentacion con LoRA sobre MLX: el formato safetensors y la libreria `mlx-lm` permiten adaptar el modelo a dominios concretos en hardware Apple.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a un GGUF BF16 de llama.cpp, sobre texto con plantilla de chat:

| Cuantizacion | Tamano | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 14,47 GB | 0,076783 | 90,14% |
| Xylolabs MLX 8-bit | 26,81 GB | 0,005099 | 97,603% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,5 GB de pesos; con overhead de runtime y cache KV para 32K de contexto, se recomienda al menos 24-32 GB de memoria disponible.
- Hardware recomendado por el autor: Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB (tabla de la model card), con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; MLX esta disenado para Apple silicon. Para NVIDIA habria que usar otras conversiones (GGUF, AWQ, etc.).
- Cabe en consumer GPU: no aplica en el sentido habitual; en Apple silicon consumer de gama alta (MacBook Pro M-series con 32-64 GB) es probable que funcione, aunque el autor solo documenta configuraciones de 128 GB o mas.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada por el autor) mediante `mlx_lm.generate`; otras herramientas MLX como `mlx-lm.server` para API compatible con OpenAI, no confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 25,23B totales / ~4B activos | 32K | MLX safetensors 4-bit | Apache 2.0 | 14,47 GB, KL 0,0768, top-1 90,14% |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 25,23B totales / ~4B activos | 32K | MLX safetensors 8-bit | Apache 2.0 | 26,81 GB, KL 0,0051, top-1 97,60% |
| google/gemma-4-26B-A4B-it (BF16) | 25,23B totales / ~4B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo base de referencia, sin cuantizar |

No se dispone de datos de benchmarks estandar para comparar con alternativas de otros fabricantes (p. ej. Qwen MoE o Mixtral) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision se ha eliminado, por lo que no admite imagenes.
- Cuantizacion 4-bit: la divergencia KL de 0,0768 y el top-1 de 90,14% implican una perdida de fidelidad medible frente a BF16; para tareas sensibles a la precision puede ser preferible la variante 8-bit o el modelo base.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue homogeneo sin evaluacion previa.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion de factualidad en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; el modelo base de Google puede heredar sesgos de sus datos de entrenamiento, no detallados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y las condiciones del modelo base de Google antes de desplegar en produccion.
- Dependencia de `mlx-lm==0.32.2`: versiones distintas de la libreria pueden no cargar los pesos correctamente.
- Sin soporte documentado para tool calling ni agentes: verificar antes de disenar flujos que dependan de function calling.
- El autor solo documenta configuraciones de 128 GB o mas de memoria unificada; el rendimiento en equipos con menos memoria no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face

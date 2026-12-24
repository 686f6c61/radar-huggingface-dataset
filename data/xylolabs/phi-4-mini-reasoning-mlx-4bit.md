# Xylolabs/Phi-4-mini-reasoning-MLX-4bit

## Resumen

Phi-4-mini-reasoning-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs. Su proposito es permitir la ejecucion del modelo base de razonamiento de Microsoft en Apple Silicon (chips M1/M2/M3/M4 y superiores) usando el framework MLX de Apple, reduciendo el peso en disco a unos 2,55 GB.

El modelo base pertenece a la familia Phi-4-mini, una arquitectura transformer orientada a tareas de razonamiento de varios pasos y matematicas. Esta variante cuantizada se distribuye en formato safetensors compatible con mlx-lm (la libreria de inferencia LLM de MLX) y se ofrece como alternativa ligera junto a una version de 8 bits del mismo autor.

Es relevante para desarrolladores que quieran prototipar o desplegar modelos de razonamiento en local en equipos macOS sin GPU dedicada, ya que la cuantizacion mixta de 4/6/8 bits en capas de atencion y proyecciones permite cargar el modelo en maquinas con 16 GB de memoria unificada manteniendo una ventana de contexto de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo Phi-3/Phi-4-mini, segun el campo `phi3` del repo; arquitectura exacta no detallada en la model card) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Cuantizacion MLX 4-bit con mezcla de precision 4/6/8 bits, affine con group size g=64, cuantizacion OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible (la model card no lo indica; el modelo base Phi-4-mini-reasoning es multilingue segun Microsoft, pero no se detalla aqui) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | 2,55 GB (segun la model card); 2.6 GB de tamano del repo |
| Libreria de inferencia | mlx-lm (framework MLX de Apple) |
| Modelo base | microsoft/Phi-4-mini-reasoning (`0e3b1e2d`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del original microsoft/Phi-4-mini-reasoning, no un modelo entrenado desde cero. La cuantizacion aplica una estrategia de precision mixta con pesos de 4, 6 y 8 bits, cuantizacion affine con tamano de grupo 64, y mantiene las normas (layernorm), las escalas y los sesgos en BF16 para preservar calidad numerica. El autor denomina a este esquema "MLX 4-bit OBS".

No se detalla en la model card ni la arquitectura interna del modelo base (capas, dimensiones, atencion) ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). Toda la informacion de entrenamiento del original corresponde a la model card de microsoft/Phi-4-mini-reasoning, no incluida aqui.

La innovacion tecnica destacable de esta variant es su esquema de cuantizacion agresivo: en lugar de cuantizar uniformemente todos los pesos a 4 bits, emplea precisiones mixtas (4/6/8 bits) y selecciona componentes criticos (normas, escalas, sesgos) en BF16. El autor reporta metricas de fidelidad frente a la referencia BF16 (ver seccion de benchmarks).

## Capacidades

- Generacion de texto autoregresiva en formato conversacional (`text-generation`, `conversational`).
- Razonamiento de varios pasos: el modelo base Phi-4-mini-reasoning esta disenado para cadenas de razonamiento, con etiquetas think para el modo de pensamiento.
- Resolucion de problemas matematicos y logicos (heredado del modelo base).
- Generacion y analisis de codigo (capacidad del modelo base; no se detalla en esta model card).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes multi-paso: no disponible (no se menciona).
- Capacidades multilingues: no disponible (no se detalla lista de idiomas).
- Vision y audio: no. Es unicamente un modelo de texto.

## Casos de uso

- **Razonamiento matematico en local (offline)**: en entornos sin conexion (educacion, investigacion, auditoria) se puede ejecutar la resolucion paso a paso de problemas de algebra, aritmetica y logica en Apple Silicon con 16 GB de memoria unificada, aprovechando el modo think del modelo base y los 32K tokens de contexto.
- **Asistente de codigo en editor de macOS**: integrado en herramientas de autocompletado o chat (por ejemplo, extensiones que usan mlx-lm) para explicar fragmentos, sugerir refactorizaciones o corregir errores, con latencia aceptable al ejecutarse en el chip neural local.
- **Prototipado de pipelines RAG**: con 32K de contexto se pueden pasar varios documentos recuperados a la vez como contexto para preguntas y respuestas sobre documentacion tecnica, sin necesidad de delegar en la nube.
- **Clasificacion y extraccion estructurada de texto**: en tareas de analisis de documentos con razonamiento intermedio (por ejemplo, extraer datos de informes o facturas) donde la privacidad obliga a procesar localmente.
- **Generacion de cadenas de razonamiento para datasets sinteticos**: usar el modelo cuantizado para producir trazas de razonamiento etiquetadas que luego sirvan de base para entrenamiento o evaluacion de modelos mas grandes.
- **Despliegue en aplicaciones de escritorio para macOS**: como backend embebido de una app nativa (Swift/Python con MLX) que ofrezca un chatbot o asistente de tareas sin conexion a internet, gracias a que los pesos ocupan 2,55 GB y caben en equipos de 16 GB.
- **Benchmarking comparativo de cuantizaciones**: el par 4-bit / 8-bit del mismo autor permite estudiar trade-offs de calidad-fidelidad vs. memoria en un caso controlado sobre el mismo modelo base.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a la referencia BF16 (KL divergencia media y acuerdo top-1 de token), segun la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixed, affine g=64, BF16 norms/scales/biases) | 2.55 GB | 0.941641 | 66.40% | 0.602771 | 67.52% |

No se publican en la informacion disponible resultados de benchmarks de capacidades (MMLU, GSM8K, HumanEval u otros) del modelo cuantizado, ni del modelo base en este repo. Los datos anteriores miden fidelidad respecto al BF16, no rendimiento en tareas.

## Requisitos de hardware

- **Memoria**: el modelo ocupa aproximadamente 2,55 GB en disco y requiere ese espacio en memoria unificada mas el overhead de KV cache. La model card indica que cabe en equipos Mac con 16 GB de memoria unificada y lo recomienda para MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra desde 16 GB hasta 256 GB, siempre con ventana de 32K tokens.
- **GPUs**: unicamente Apple Silicon (MLX no soporta GPU NVIDIA ni AMD). No es ejecutable en GPU CUDA con este formato; para NVIDIA habria que usar una version GGUF o safetensors del modelo base en otro runtime.
- **Consumer GPU**: si, en Mac con 16 GB o mas de memoria unificada (M1/M2/M3/M4 o posterior). No aplica a tarjetas graficas de PC.
- **Opciones de despliegue**: `mlx_lm.generate` (linea de comandos de mlx-lm), y la libreria python `mlx_lm` para integrarlo en aplicaciones. Tambien deberia ser compatible con runtimes que consuman el formato MLX como LM Studio, aunque no se confirma en la model card.
- **Latencia y throughput**: no disponible (no se reportan datos de tok/s ni latencia en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | No disponible | 32K | MLX safetensors, mlx-lm | MIT | Cuantizado 4-bit, 2,55 GB |
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | No disponible | 32K | MLX safetensors, mlx-lm | MIT | Version 8-bit del mismo autor, mayor fidelidad y mayor tamano |
| microsoft/Phi-4-mini-reasoning | No disponible | No disponible en esta ficha (32K segun la model card del cuantizado) | safetensors BF16 (transformers) | MIT | Modelo base sin cuantizar; mayor precision y tamano |

No se dispone de resultados de tareas (benchmarks) para comparar rendimiento entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- **Perdida de fidelidad**: la cuantizacion 4-bit implica una divergencia KL media de ~0,94 en WikiText-2 y acuerdo top-1 del 66,4% respecto al BF16; las tareas que dependen de exactitud numerica (matematicas con paso a paso largo, codigo con detalles sintacticos) pueden degradarse.
- **Sesgos**: no se documentan sesgos conocidos del modelo base en la informacion disponible; el modelo base Phi-4-mini-reasoning puede heredar sesgos presentes en sus datos de entrenamiento.
- **Riesgo de alucinacion**: como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto; en razonamientos largos el riesgo se amplifica, y la cuantizacion puede incrementar errores acumulativos.
- **Idiomas**: la model card no detalla que idiomas soporta; no se debe asumir un soporte multilingue completo.
- **Formato restringido**: los pesos son exclusivos para MLX/Apple Silicon; no se pueden cargar directamente en vLLM, TGI ni llama.cpp sin reconvertirlos.
- **Uso comercial**: la licencia MIT permite uso comercial sin restricciones, pero conviene revisar la licencia y terminos del modelo base de Microsoft (`microsoft/Phi-4-mini-reasoning`) para asegurar que no existan obligaciones adicionales en ese eslabon.
- **Verificacion del repositorio**: el recuento de parametros no esta verificado y la informacion disponible no incluye la configuracion completa del modelo, por lo que los detalles de arquitectura deben confirmarse en la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

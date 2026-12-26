# Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit

## Resumen

Yi-Coder-9B-Chat-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo 01-ai/Yi-Coder-9B-Chat, publicada por Outlier-Ai. El modelo original, desarrollado por 01.AI, es un modelo de lenguaje orientado a generacion de codigo y conversacion, con 9.000 millones de parametros, pensado para tareas de programacion y asistencia tecnica multilingue (ingles y chino).

Esta version cuantizada convierte los pesos del modelo base al formato de MLX en precision de 4 bits, lo que permite ejecutarlo localmente en equipos con Apple Silicon (chips de la serie M1, M2, M3 y M4), incluyendo portatiles como MacBook Air o MacBook Pro y sobremesa como Mac mini o Mac Studio. El objetivo es ofrecer un asistente de codigo ejecutable sin conexion, sin coste por inferencia y con privacidad total sobre las peticiones del usuario.

El repo ocupa 5,0 GB en disco. La ficha resulta relevante porque el despliegue local de modelos de codigo en portatiles Apple se ha convertido en una alternativa realista a los servicios en la nube para desarrolladores que trabajan en entornos con restricciones de conectividad o confidencialidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (decoder-only), segun modelo base |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base 01-ai/Yi-Coder-9B-Chat, un transformer causal de codigo abierto orientado a generacion de codigo y conversacion. Esta version es una cuantizacion post-entrenamiento a 4 bits en formato MLX, realizada por Outlier-Ai, que convierte los tensores del modelo original a un formato optimizado para ejecucion en Apple Silicon mediante Metal.

No se dispone en la informacion proporcionada de datos detallados sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, tecnicas de ajuste como RLHF o DPO, ni innovaciones arquitectonicas especificas. La model card de esta conversion no documenta experimentos de evaluacion ni pruebas de calidad tras la cuantizacion.

## Capacidades

- Generacion de codigo en lenguajes como Python y SQL, segun los ejemplos de la model card.
- Generacion de texto y conversacion multi-turno.
- Tareas de depuracion y refactorizacion de codigo.
- Soporte bilingue en ingles y chino.
- Capacidad de ejecucion local sin conexion en Mac con Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo offline en portatil: el modelo se ejecuta en un MacBook con chip M mediante MLX, permitiendo autocompletado y generacion de funciones sin conectividad.
- Generacion de consultas SQL: la model card incluye un ejemplo de consulta SQL para usuarios por valor de compra, por lo que es util en tareas de analitica con lenguajes declarativos.
- Depuracion y refactorizacion: en un flujo de desarrollo, se puede pegar un fragmento de codigo y pedir una version refactorizada con identificacion de errores.
- Prototipado en entornos con confidencialidad: al ejecutarse localmente, evita enviar codigo propietario a servicios en la nube.
- Formacion y pruebas en sabaticos o entornos sin red: para docencia o desarrollo en iMac/Mac mini con red restringida.
- Automatizacion de tareas de programacion en pipelines locales: uso como herramienta de escritorio para generar fragmentos o explicar codigo legado.
- Integracion en aplicaciones Mac nativas: la libreria mlx-lm facilita la carga del modelo desde scripts Python en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros que menciona la conversion son de experimentos internos y no de pruebas de liberacion; no se incluye tabla concreta con MMLU, HumanEval u otros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 5,0 GB en disco (pesos cuantizados a 4 bits). La memoria unificada necesaria durante la inferencia no esta documentada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con Metal; segun la model card, ejecutable en MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no aplica a GPUs NVIDIA en su formato actual porque MLX esta orientado a Apple.
- Opciones de despliegue: mlx-lm (`python -m mlx_lm.generate --model Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit ...`), y en general la libreria MLX para macOS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|
| Yi-Coder-9B-Chat-MLX-4bit | no disponible | 4-bit MLX | apache-2.0 | Apple Silicon (MLX) |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | no disponible | 4-bit MLX | no disponible | Apple Silicon (MLX) |
| Qwen2.5-Coder-7B-Instruct-MLX-4bit | no disponible | 4-bit MLX | no disponible | Apple Silicon (MLX) |
| Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | no disponible | 4-bit MLX | no disponible | Apple Silicon (MLX) |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento entre estos modelos. Los tres alternativos son tambien conversiones MLX 4-bit de Outlier-Ai con descargas superiores (1.932, 1.450 y 1.598 descargas respectivamente, frente a 259 de este modelo en el momento de la consulta).

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de generacion respecto al modelo base en tareas complejas de codigo; no hay mediciones que cuantifiquen esa perdida.
- El modelo base esta orientado principalmente a ingles y chino; no se garantiza buen rendimiento en castellano.
- La informacion disponible no documenta la longitud de contexto del modelo, por lo que no se puede asegurar el manejo de conversaciones o repositorios extensos.
- Se trata de una conversion de terceros (Outlier-Ai), no del autor original; la model card advierte de que no se distribuye en la aplicacion Outlier.
- La model card incluye un aviso de que los numeros mostrados provienen de experimentos internos, no de pruebas de liberacion, por lo que no deben tratarse como resultados validados.
- No hay datos sobre sesgos, alucinaciones o limitaciones multilingues documentados para esta conversion.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a GPU NVIDIA o CPU generica sin reconversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit
- Modelo base: https://huggingface.co/01-ai/Yi-Coder-9B-Chat
- Aplicacion Outlier: https://outlier.host/
- Datos de benchmarks de Outlier: https://outlier.host/data/
- Nano 4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Lite 9B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Quick 26B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Core 27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Qwen2.5-Coder-7B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit

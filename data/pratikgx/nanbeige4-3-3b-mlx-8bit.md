# pratikgx/Nanbeige4.3-3B-MLX-8bit

## Resumen

Nanbeige4.3-3B-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige LLM Lab. Esta version concreta la publica el usuario pratikgx y esta pensada para ejecutar inferencia en hardware Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer de 4.169.800.704 parametros reales (etiquetado comercialmente como 3B) con una ventana de contexto declarada de 512K tokens y un modo de razonamiento previo a la respuesta.

La relevancia de esta ficha radica en que permite desplegar un modelo de contexto muy largo en un Mac con memoria unificada, sin necesidad de GPUs dedicadas. La cuantizacion es afin de 8 bits con tamano de grupo 64, lo que segun mlx-lm equivale a 8.500 bits por peso, y el repositorio ocupa 4.45 GB en disco. Es una opcion practica para entornos de desarrollo locales y prototipado rapido en macOS.

Conviene subir la version original en safetensors si se necesita maxima fidelidad numerica o despliegue en servidores Linux con CUDA, ya que esta conversion esta atada al ecosistema MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type "nanbeige", num_loops 2) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens (segun model card del modelo original) |
| Tipos de cuantizacion | Afin de 8 bits, group size 64 (8.500 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4.45 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer con identificador de tipo "nanbeige" y un parametro num_loops de 2, lo que sugiere algun tipo de reutilizacion o apilamiento de bloques en la arquitectura, aunque la informacion disponible no detalla el mecanismo exacto. Cuenta con 4.169.800.704 parametros y una ventana de contexto declarada de 512K tokens, cifra que procede de la model card original y no ha sido verificada en esta conversion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo incorpora un modo de razonamiento que genera una traza de pensamiento antes de la respuesta final; la model card menciona etiquetas think para delimitar esa fase. La conversion a MLX se realizo con mlx-lm 0.32.2 sobre mlx 0.32.4 en un Mac mini M5 Pro de 64 GB, aplicando cuantizacion afin de 8 bits con group size 64 mediante el comando `mlx_lm.convert`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat integrada.
- Razonamiento previo a la respuesta mediante traza de pensamiento delimitada por etiquetas think.
- Ventana de contexto muy amplia (512K tokens declarados), adecuada para documentos largos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo de pensamiento lo hace plausible.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Vision, audio u otras modalidades: no disponible.
- Inferencia optimizada para Apple Silicon via MLX.

## Casos de uso

- Prototipado local en macOS: cargar el modelo con mlx-lm en un Mac con memoria unificada suficiente para probar prompts y flujos conversacionales sin GPU dedicada, gracias a los 4.45 GB del repositorio cuantizado.
- Analisis de documentos extensos: la ventana de 512K tokens permite procesar contratos, informes o bases de codigo completas en una sola pasada, util para resumenes y extraccion de informacion.
- Asistente de desarrollo en local: integrable en scripts Python mediante `mlx_lm.generate` para generar codigo o explicar fragmentos sin enviar datos a la nube.
- Educacion e investigacion: ejecutar experimentos de razonamiento con traza de pensamiento en hardware de consumo, observando como el modelo estructura sus respuestas.
- Chatbot de atencion al cliente offline: desplegar un asistente multi-turno en un equipo local para entornos con requisitos de privacidad, aprovechando el contexto largo para mantener historial extenso.
- Evaluacion comparativa de cuantizaciones: usar esta version 8-bit como referencia frente a la original en safetensors para medir la perdida de calidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una prueba de carga y generacion, no un benchmark formal:

| Metrica | Run 1 | Run 2 |
|---|---|---|
| Tokens generados | 260 | 260 |
| Prompt tok/s | 193.006 | 203.803 |
| Generacion tok/s | 25.910 | 25.855 |
| Memoria pico | 4.603 GB | 4.603 GB |

La prueba se ejecuto en un Mac mini M5 Pro de 64 GB con temperatura 0 y max_tokens 1500 sobre el prompt "Explain what a Mac mini is in two sentences.".

## Requisitos de hardware

- Memoria: aproximadamente 4.6 GB de pico observados durante la inferencia con esta cuantizacion de 8 bits.
- Hardware objetivo: Apple Silicon (serie M). La prueba de referencia se hizo en un Mac mini M5 Pro de 64 GB.
- Cabe en GPU de consumo: no aplica directamente, ya que MLX esta orientado a Apple Silicon; en Mac con memoria unificada de 8 GB o superior es viable.
- Opciones de despliegue: mlx-lm (libreria nativa de esta conversion). No compatible de forma directa con vLLM, llama.cpp, Ollama o TGI sin reconvertir el modelo.
- Rendimiento estimado: alrededor de 25.9 tokens/s de generacion y 193-204 tokens/s de procesamiento de prompt en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-8bit (esta ficha) | 4.17B | 512K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (original) | 4.17B | 512K | safetensors | Apache 2.0 | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede introducir perdida de precision respecto al modelo original; no se han publicado evaluaciones de esa degradacion.
- El modelo genera trazas de pensamiento; con max_tokens bajo puede detenerse dentro de la fase de razonamiento sin emitir respuesta final.
- No se especifican idiomas soportados ni sesgos conocidos; se desconoce su comportamiento fuera del ingles.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos de evaluacion de fidelidad.
- La ventana de 512K tokens procede de la model card original y no ha sido verificada en esta conversion.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no es portable a CUDA sin reconversion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/pratikgx/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm

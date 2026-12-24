# Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit

## Resumen
Sophon-Realtime-32B-Flash-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs para su ejecucion nativa en Apple Silicon (chips M-series) mediante mlx-lm. Se distribuye en safetensors con cuantizacion afin de 8 bits y grupo de escala 64, manteniendo las normas, escalas y sesgos en BF16.

El modelo esta orientado a generacion de texto y conversacion (pipeline text-generation y tag conversational), con una arquitectura derivada de la familia Qwen3 segun las etiquetas del repositorio. El repositorio ocupa 34,81 GB y se ofrece como contraparte de alta fidelidad frente a la variante MLX 4-bit (18,98 GB) del mismo modelo, de modo que quienes trabajan en Mac con memoria unificada amplia puedan elegir entre precision y huella de memoria.

Su relevancia actual es practica: permite ejecutar un modelo de 32B en Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada, con una divergencia KL media muy baja respecto a la referencia BF16 (0,001346 en WikiText-2) y una tasa de coincidencia top-1 del 98,54 %, lo que reduce el impacto de la cuantizacion en tareas sensibles. La licencia Apache 2.0 facilita su uso tanto en investigacion como en despliegues comerciales. Los idiomas soportados no estan declarados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (segun tags del repositorio) |
| Parametros totales | 32B por nombre del modelo; numero exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx / mlx-lm |
| Tamano del repositorio | 34,81 GB |
| Modelo base | adventists-ai/Sophon-Realtime-32B-Flash-BF16 (revision 9a08b689) |

## Arquitectura y entrenamiento
La model card de esta ficha no documenta detalles de la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a la familia Qwen3 y a un uso orientado a generacion de texto conversacional. Tampoco se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF, DPO o similar. Todo lo referente a preentrenamiento y alineamiento debe consultarse en la model card del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16.

El trabajo tecnico propio de esta ficha es la cuantizacion para MLX: pesos en 8 bits con parametros affine por grupo de 64 y mantenimiento de normas, escalas y sesgos en BF16. Frente a la variante 4-bit (OBS), la 8-bit conserva una fidelidad casi indistinguible de la referencia en BF16: la divergencia KL media es 0,001346 en WikiText-2 y 0,000927 en prosa reservada, con coincidencia top-1 del 98,54 % y 98,88 % respectivamente. En la 4-bit esos valores empeoran a 0,01923 y 0,01314 de KL, con top-1 de 94,64 % y 95,30 %.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Ejecucion nativa en Apple Silicon mediante mlx-lm.
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no documentado en la informacion disponible.

## Casos de uso
- Asistente conversacional local en Mac: se ejecuta con `mlx_lm.generate` o mediante el servidor de mlx-lm, y es adecuado por su licencia Apache 2.0 y su baja perdida de fidelidad frente a BF16.
- Generacion de documentos largos con contexto extendido: con 32K tokens de ventana puede redactar o resumir documentos extensos en una sola pasada, siempre que el equipo tenga 64 GB o mas de memoria unificada.
- Puesta a punto rapida de prompts (prompt engineering) en estaciones Mac: permite iterar sin enviar datos a servicios en la nube, algo util en entornos con requisitos de privacidad.
- Prototipado de producto sobre Apple Silicon: sirve para validar una idea de aplicacion conversacional antes de migrar a despliegue en GPU en servidor.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente, se puede usar en portatiles Mac en escenarios de campo o auditoria.
- Evaluacion comparativa de cuantizaciones: su tabla de KL y top-1 frente a BF16 y a la variante 4-bit lo convierte en referencia util para investigar el efecto de la cuantizacion en tareas de texto.
- Punto de partida para fine-tuning ligero: los safetensors de MLX se pueden adaptar con tecnicas de baja precision y LoRA sobre Mac.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la informacion disponible.

| Metrica | MLX 8-bit (34,81 GB) | MLX 4-bit (18,98 GB) |
|---|---:|---:|
| WikiText-2 KL media | 0,001346 | 0,019234 |
| WikiText-2 top-1 | 98,54 % | 94,64 % |
| Prosa reservada KL media | 0,000927 | 0,013142 |
| Prosa reservada top-1 | 98,88 % | 95,30 % |

## Requisitos de hardware
- Memoria unificada de 64 GB o superior en MacBook Pro o Mac Studio para ejecutar la variante 8-bit con contexto de 32K.
- Mac Studio de 128 GB y Mac Studio Ultra (256 GB) soportan el modelo con 32K de contexto segun la tabla de la model card.
- Al no ser un modelo puramente NVIDIA, no aplican recomendaciones tipo RTX 4090, A100 o H100 para esta distribucion; para GPU NVIDIA habria que usar la version BF16 del modelo base u otra cuantizacion compatible.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con el servidor integrado de mlx-lm para API HTTP; vLLM y llama.cpp no son el objetivo de este formato MLX.
- Latencia y throughput en tokens por segundo no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento de cuantizacion |
|---|---|---|---:|---|---|
| Sophon-Realtime-32B-Flash-MLX-8bit | 32B (por nombre) | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,001346 en WikiText-2 |
| Sophon-Realtime-32B-Flash-MLX-4bit | 32B (por nombre) | 32K | MLX safetensors 4-bit | Apache 2.0 | KL 0,019234 en WikiText-2 |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B (por nombre) | no disponible | safetensors BF16 | no disponible en la informacion proporcionada | Referencia |

## Limitaciones y advertencias
- Los datos sobre sesgos, seguridad y evaluaciones eticas no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la model card; los modelos de 32B siguen siendo susceptibles de generar informacion incorrecta, especialmente en contexto largo.
- Idiomas soportados no disponibles: no se garantiza un rendimiento uniforme en castellano u otros idiomas.
- La cuantizacion introduce una divergencia medible: aunque pequena (KL 0,001346 en WikiText-2), no es nula, por lo que tareas de precision extrema pueden requerir la version BF16.
- Requiere hardware Apple Silicon; no es usable directamente en GPU NVIDIA o AMD sin reconversion.
- Aunque la licencia es Apache 2.0, el modelo base tiene su propia licencia y condiciones, que conviene revisar antes de un uso comercial.
- No se documenta soporte de tool calling, agentes o vision, por lo que no debe asumirse sin validacion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo de rivales: archivo BENCHMARKS.md dentro del repositorio del modelo

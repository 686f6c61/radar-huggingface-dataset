# Tylenbrown/roty-ai

## Resumen

Roty AI es una distribucion empaquetada del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el desarrollador independiente Tylenbrown. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion a GGUF con cuantizacion Q3_K_M (882 MiB) acompanada de una pila de software local (chat de terminal, interfaz web con streaming, herramientas deterministas y una API compatible con OpenAI) orientada a su uso como asistente de programacion totalmente offline. El checkpoint base conserva la arquitectura transformer densa de Qwen2.5 con 1,54 mil millones de parametros y una ventana de contexto de 32.768 tokens.

La propuesta de valor es la privacidad y el despliegue en hardware muy modesto: el autor lo ha medido en un Chromebook ARM con CPU Cortex-A72 y 2 hilos, con un pico de memoria residente de aproximadamente 1 GiB. Esto lo situa en la categoria de asistentes locales de bolsillo, no en la de modelos frontera. El repositorio incluye tambien un modelo borrador opcional (Qwen2.5-0.5B-Instruct Q4_K_M, 112 MiB) para decodificacion especulativa sin perdida de calidad.

Es relevante ahora porque demuestra un patron de publicacion creciente: empaquetar un modelo pequeno ya existente con tooling, guardrails y una API local, y distribuir el conjunto bajo licencia permisiva. La licencia de los pesos es Apache-2.0 y la del codigo MIT, lo que permite uso comercial sin restricciones adicionales declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 1,54B (630.167.424 segun safetensors del repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modo contexto extendido) |
| Tipos de cuantizacion | Q3_K_M (modelo principal); Q4_K_M (borrador opcional) |
| Idiomas soportados | Ingles (otros idiomas no evaluados) |
| Licencia | Apache-2.0 (pesos); MIT (codigo) |
| Formato de pesos | GGUF (llama.cpp) |
| Cache KV | q8_0 |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repo | 1,0 GB |
| Runtime | llama.cpp (llama-cli, llama-server) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer denso decoder-only con atencion por grupos de consultas (GQA) y RoPE, entrenado por el equipo Qwen de Alibaba. El proceso de entrenamiento original incluye preentrenamiento sobre un corpus multilingue de gran escala y un post-entrenamiento con ajuste supervisado y optimizacion por preferencias; el paper de referencia es arXiv:2412.15115. Roty AI no anade ningun adaptador: el autor indica explicitamente que no se incluye ningun LoRA ni SFT desplegado, y que el comportamiento final proviene del checkpoint base mas la capa de prompts, enrutado, guardrails y herramientas locales.

La innovacion tecnica del paquete esta en el tooling, no en los pesos: herramientas deterministas para aritmetica exacta, comprobacion de sintaxis de Python, reescritura con restricciones e importaciones locales seguras; adjuncion de ficheros y proyectos mediante `@path`; RAG local y memoria persistente; aplicacion de diffs validados; y un servidor compatible con `/v1/models` y `/v1/chat/completions` con streaming. Ademas se ofrece decodificacion especulativa opcional con el borrador de 0,5B, que verifica cada token contra el modelo de 1,5B, por lo que la salida no cambia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Explicacion de codigo, escritura de funciones pequenas, depuracion de tracebacks y reescritura de texto.
- Herramientas deterministas para calculo aritmetico exacto, comprobacion de sintaxis de Python y hechos con fuente.
- Adjuncion de ficheros y proyectos (`@path`), RAG local y memoria persistente de sesion.
- Aplicacion de diffs validados sobre el codigo del usuario.
- API local compatible con OpenAI (`/v1/models`, `/v1/chat/completions`) con streaming.
- Integracion como proveedor local en OpenCode y otras herramientas compatibles con OpenAI.
- Decodificacion especulativa opcional con modelo borrador para acelerar la generacion.
- No se documentan capacidades de vision, audio, tool calling nativo del checkpoint ni modo de razonamiento extendido.

## Casos de uso

- Asistente de programacion en un portatil de bajos recursos: el modelo Q3_K_M ocupa 882 MiB y funciona en CPU, por lo que puede ejecutarse en un Chromebook o un portatil sin GPU dedicada para explicar fragmentos de codigo y redactar funciones pequenas.
- Chat privado sin telemetria: al ejecutarse en bucle local con una clave de API generada con permisos de propietario en `~/.config/roty-ai/api-key`, es adecuado para conversaciones sobre codigo propietario que no deben salir de la maquina.
- Integracion en OpenCode y otros clientes compatibles con OpenAI: el endpoint local en `http://127.0.0.1:8765/v1` permite usarlo como proveedor de un IDE o agente de codigo sin configurar servicios en la nube.
- Depuracion de tracebacks con comprobacion de sintaxis: las herramientas deterministas de validacion de Python permiten al modelo verificar que el codigo sugerido es sintacticamente correcto antes de devolverlo.
- RAG local sobre un repositorio: con la adjuncion de proyectos y el RAG local, puede responder preguntas sobre un codebase concreto manteniendo los documentos en disco.
- Prototipado de aplicaciones con API compatible con OpenAI: util para desarrollar y probar integraciones de agentes contra un endpoint local antes de migrar a un modelo mayor en produccion.
- Aplicacion de parches supervisados: el flujo de diffs validados permite proponer y aplicar cambios pequenos sobre ficheros, con validacion previa.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a suites locales pequenas medidas en un Chromebook ARM (Cortex-A72, 2 hilos, solo CPU), no a leaderboards estandarizados.

| Prueba | Resultado |
|---|---|
| Suite de regresion local de 20 tareas | 20/20, 507 s |
| Prompts de programacion cotidianos | 10/16 |
| Dialogo reservado (held-out) | 3 pass / 0 fail / 1 review |
| Memoria residente maxima | ~1,0 GiB |
| Throughput de prefill | ~1,7 tokens/s |
| Respuesta corta de chat | 12,8 s |
| Peor caso con limite de 64 tokens | 79,5 s |
| Peticion de codigo (invertir cadena) | 89,7 s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible para este paquete.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1 GiB de memoria residente en el peor caso medido con Q3_K_M y cache KV q8_0.
- GPU recomendadas: no se documentan; el autor lo ha validado en CPU ARM. Cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura, aunque no hay cifras publicadas de throughput en GPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM; tambien en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), la pila propia de Roty AI (`web_app.py`, `bin/nexus-model`) y cualquier cliente compatible con OpenAI apuntando al endpoint local.
- Latencia y throughput: en el Chromebook de referencia, ~1,7 tokens/s de prefill y entre 12,8 s y 89,7 s por respuesta segun longitud; un prompt de sistema de 9.000 caracteres tardo unos 14 minutos en ese hardware. En hardware x86 moderno o GPU los tiempos seran mucho menores, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Roty AI (Qwen2.5-1.5B Q3_K_M) | 1,54B | 32.768 | GGUF | Apache-2.0 (pesos) / MIT (codigo) | Paquete con tooling y API local |
| Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 | safetensors | Apache-2.0 | Checkpoint base sin tooling |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | safetensors / GGUF | Apache-2.0 | Mas pequeno, usado aqui como borrador |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | safetensors / GGUF | Llama 3.2 Community License | Alternativa de tamano similar con contexto mayor |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo frontera: el autor advierte que se equivocara, especialmente con codigo largo o poco familiar; hay que ejecutar las pruebas.
- Los contextos largos son posibles pero lentos en CPU; en el hardware de referencia pueden tardar minutos.
- El enfoque es el ingles; otros idiomas no se han evaluado.
- No se incluye ningun adaptador ni fine-tuning; el comportamiento es el del checkpoint base Qwen2.5 Instruct con una capa de prompts y herramientas.
- La clave de API local protege un servicio en loopback, no un despliegue publico; el autor desaconseja exponer el servidor a Internet.
- Riesgo de alucinacion inherente al checkpoint base, mitigado parcialmente por herramientas deterministas de verificacion, pero no eliminado.
- Los benchmarks publicados son suites locales del autor, no comparables con leaderboards estandarizados.
- Sesgos conocidos: no documentados especificamente para este paquete; hereda los del checkpoint Qwen2.5-1.5B-Instruct.
- Licencia Apache-2.0 en pesos y MIT en codigo, permisivas para uso comercial, sin restricciones adicionales declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tylenbrown/roty-ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/Tylenbrown

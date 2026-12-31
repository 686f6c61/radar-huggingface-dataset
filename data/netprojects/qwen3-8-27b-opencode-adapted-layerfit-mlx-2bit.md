# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit es una cuantizacion en 2 bits de precision mixta del modelo harness-hub/Qwen3.8-27B-opencode-adapted, un derivado de Qwen3.8-27B (familia Qwen, 27.000 millones de parametros) adaptado por harness-hub para uso como agente de programacion con OpenCode. La publica netprojects (Paris Michalas) mediante su metodo propietario LayerFit, que reparte el presupuesto de bits por capa en funcion de la sensibilidad medida de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en lugar de aplicar una cuantizacion uniforme.

El objetivo es ejecutar el modelo en Macs de 16 GB de memoria unificada: el repositorio ocupa 9,1 GB, conserva una ventana de contexto de 262K tokens y se distribuye en el formato estandar MLX, por lo que lo cargan sin modificaciones mlx-lm, mlx-vlm y LM Studio. La adaptacion elimina el torre de vision (build solo de texto) y omite la cabeza MTP, que segun el autor no aporta a 2 bits.

Es relevante para desarrolladores con hardware Apple Silicon que quieren un modelo de codigo y tool calling de 27B en local con un presupuesto de memoria muy ajustado: el autor reporta 76,7 % de acuerdo top-1 con bf16 frente al 68,0 % de una cuantizacion 2-bit estandar del mismo tamano, con un error KL de 0,3722 frente a 0,6795 (45 % inferior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3_5, con bloques de atencion lineal (tag qwen3_5); detalles completos no disponibles |
| Parametros totales | 27B segun el nombre del modelo; recuento sin verificar por el publicador |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2 bits de precision mixta por capa (LayerFit); el repositorio incluye ademas recetas 2.5-bit, 3-bit, 4-bit, 6-bit y 8-bit en otros builds |
| Idiomas soportados | No disponible en la model card; la evaluacion del publicador incluye pasajes en ingles, otros idiomas, codigo, tool calls y matematicas |
| Licencia | Apache-2.0 (misma que harness-hub/Qwen3.8-27B-opencode-adapted y Qwen3.8-27B) |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3_5 con bloques de atencion estandar y de atencion lineal, segun las etiquetas del repositorio. Sobre ese base, harness-hub aplico una adaptacion especifica para OpenCode (harness-adapter, segun los tags), orientada a tareas de agente y programacion. Esta build es una cuantizacion posterior (base_model_relation: quantized) realizada con LayerFit: se mide el dano que sufre cada MLP, bloque de atencion, bloque de atencion lineal, embedding y cabeza de salida a baja precision, y se asigna el presupuesto de bits donde mas reduce el error. La receta exacta de bits por capa esta en el archivo `layerfit-recipe.json` del repositorio, y es la encontrada para el base Qwen3.8-27B y revalidada sobre este modelo adaptado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. Tampoco se detalla el procedimiento de adaptacion a OpenCode. El repositorio elimina la torre de vision y la cabeza MTP de prediccion multi-token, por lo que no hay decodificacion especulativa MTP en esta build; el autor justifica su exclusion porque a 2 bits no aporta. La evaluacion de calidad del publicador es un harness propio de pesos de lenguaje, comparado contra su fusion en bf16 de harness-hub/Qwen3.8-27B-opencode-adapted.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo "thinking": la build pasa 2 de 2 pruebas de thinking del harness del publicador.
- Programacion y edicion de codigo, con adaptacion especifica para el agente OpenCode.
- Tool calling y function calling: la prueba de tool call y coding pasa 2 de 3.
- Matematicas: 43/50 en GSM8K-50 con thinking desactivado.
- Uso en flujos de agente multi-paso a traves de la adaptacion harness.
- Contexto largo: 262K tokens declarados.
- Multilingue: la model card no declara lista de idiomas; las pruebas incluyen pasajes en varios idiomas.
- Solo texto: no hay vision en esta build (torre de vision eliminada).
- No dispone de cabeza MTP ni decodificacion especulativa multi-token.

## Casos de uso

- Asistente de programacion en local con OpenCode: es el proposito declarado del adaptador. El modelo gestiona peticiones de edicion y generacion de codigo dentro del arnés de OpenCode en un Mac de 16 GB, sin depender de API externa.
- Agentes de codigo multi-paso: uso de tool calling para encadenar lectura de archivos, ejecucion de comandos y edicion, con 262K tokens de contexto para mantener el estado de repositorios medianos en una sola ventana.
- Generacion de codigo en pipelines de CI/CD en maquinas Apple: la licencia Apache-2.0 permite integracion comercial y la carga estandar en mlx-lm facilita scripts de automatizacion.
- Revisoria y refactorizacion de codigo en portatiles: con 9,1 GB en disco cabe en Macs de 16 GB, lo que permite revision de fragmentos y repositorios pequenos sin provisioning de GPU dedicada.
- Prototipado de agentes con function calling: util para equipos que desarrollan arneses de agentes en Apple Silicon y necesitan un modelo de 27B que quepa en memoria unificada de 16-24 GB.
- Resolucion de problemas matematicos basicos en modo sin thinking: el modelo obtiene 43/50 en GSM8K-50 con thinking desactivado, adecuado para tareas de apoyo en notebooks interactivos.
- Chat tecnico conversacional con contexto largo: 262K tokens permiten analizar logs extensos o documentacion completa en una sola conversacion.

## Benchmarks y rendimiento

Datos publicados por el publicador de esta build (netprojects):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 43/50 (86 %) |
| Tool call y coding | 2/3 (pass) |
| Thinking | 2/2 (pass) |

| Comparacion en tamano identico | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|
| 2-bit estandar (mismos bits en cada capa) | 68,0 % | 0,6795 |
| LayerFit 2-bit (esta build) | 76,7 % | 0,3722 (45 % inferior) |

El harness del publicador compara pesos de lenguaje frente a su fusion bf16 de harness-hub/Qwen3.8-27B-opencode-adapted, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. Para los resultados de benchmarks del modelo base, remite a la model card de harness-hub/Qwen3.8-27B-opencode-adapted; no se incluyen en la informacion disponible. No hay datos de MMLU, HumanEval ni otro benchmark estandar en esta ficha.

## Requisitos de hardware

- Memoria: el repositorio ocupa 9,1 GB en disco y cabe en Macs de 16 GB de memoria unificada, segun el publicador; recomienda que la descarga no supere en torno al 60 % de la memoria total para dejar espacio a macOS y prompts largos.
- Plataforma: exclusivamente Apple Silicon (tags apple-silicon, mlx); no hay build para CUDA ni ROCm en esta publicacion.
- GPUs recomendadas: no se especifican modelos de GPU NVIDIA; el requisito es memoria unificada Apple de 16 GB o superior.
- Modo estricto en 16 GB: cerrar otras aplicaciones, limitar prompts a unos miles de tokens y opcionalmente ejecutar `sudo sysctl iogpu.wired_limit_mb=12800` (efecto hasta reiniciar).
- Opciones de despliegue: `mlx-lm` (incluye `mlx_lm.generate`), `mlx-vlm` y LM Studio; no hay soporte indicado para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2-bit) | 27B (sin verificar) | 262K | MLX, 2-bit precision mixta, 9,1 GB | Apache-2.0 | HF, solo Apple Silicon |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit | 27B (sin verificar) | 262K | MLX, 2,5-bit, 11,5 GB | Apache-2.0 | HF, Apple Silicon 16 GB (modo estricto) |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit | 27B (sin verificar) | 262K | MLX, 3-bit, 13,1 GB | Apache-2.0 | HF, Apple Silicon 24 GB |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit | 27B (sin verificar) | 262K | MLX, 4-bit, 16,5 GB | Apache-2.0 | HF, Apple Silicon 32 GB |
| harness-hub/Qwen3.8-27B-opencode-adapted (base, sin cuantizar) | 27B (sin verificar) | no disponible | safetensors | Apache-2.0 | HF |

Los builds de 6 y 8 bits de netprojects tambien estan disponibles para 48 GB o mas; el publicador indica que LayerFit aporta poco por encima de 6 bits. No hay en la informacion proporcionada comparativas con modelos de terceros (Llama, Mistral, etc.); no disponibles. Tampoco se dispone de resultados de benchmarks del base para comparar directamente.

## Limitaciones y advertencias

- Cuantizacion 2-bit: es la build mas agresiva; aunque LayerFit reduce el error frente a un 2-bit estandar, el acuerdo top-1 con bf16 es del 76,7 %, por lo que hay perdida de calidad medible. Para tareas sensibles conviene valorar 3-bit o superior si la memoria lo permite.
- Solo texto: sin torre de vision en esta build; cualquier caso de uso multimodal queda fuera.
- Sin cabeza MTP: no hay decodificacion especulativa multi-token, lo que limita el throughput.
- Dependencia de ecosistema Apple: formato MLX; no se indica compatibilidad con CUDA, llama.cpp, vLLM u Ollama.
- Memoria ajustada: en Macs de 16 GB el build deja poco margen; el publicador advierte que llamadas con prompts largos o multiples aplicaciones abiertas pueden provocar presion de memoria.
- Idiomas: no se publica lista de idiomas soportados; la evaluacion solo indica "otros idiomas" sin detalles.
- Alucinacion y sesgos: no se han publicado analisis especificos de sesgo ni de tasa de alucinacion en la informacion disponible; aplicar las cautelas habituales en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el publicador declara no estar afiliado a Alibaba Cloud, Qwen ni harness-hub; conviene revisar los archivos LICENSE y NOTICE del repositorio.
- Recuento de parametros: 27B es el valor del nombre y no esta verificado por el publicador.
- Pensamiento con etiquetas think: el modelo tiene modo thinking; si se desactiva, el rendimiento en matematicas baja (GSM8K-50 con thinking off: 43/50) y no se reportan los resultados con thinking activado en esa prueba.
- Marca: LayerFit es marca de NetProjects; el metodo y la receta se publican, pero no hay especificacion independiente ni comparacion con cuantizadores estandar de terceros en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del publicador: https://huggingface.co/netprojects
- Web del publicador: https://netprojects.com

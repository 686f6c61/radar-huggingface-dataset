# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta, publicada por netprojects (Paris Michalas), del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptacion del Qwen3.8-27B de Alibaba para el agente Hermes. El modelo base resuelve tareas de generacion de texto, razonamiento, codigo, llamadas a herramientas y comprension de imagenes, y esta cuantizado especificamente para ejecutarse en Apple Silicon mediante MLX.

La innovacion principal es LayerFit, un metodo de busqueda por capas que asigna presupuestos de bits distintos a cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en funcion de su sensibilidad a la cuantizacion. El resultado es un artefacto de 11,5 GB en disco que, segun el autor, se aproxima mas al modelo en bf16 que una cuantizacion uniforme de 2,5 bits del mismo tamano: 83,3 % de acuerdo top-1 frente a 75,9 %, y una divergencia KL de 0,1846 frente a 0,3877 (un 52 % menor).

El modelo conserva la torre de vision en bf16, mantiene una ventana de contexto de 262K tokens e incluye la cabeza de prediccion multi-token (MTP) del modelo original cuantizada a 4 bits. Esta pensado para Macs de 16 GB, aunque el propio autor lo describe como un build "stretch" que requiere cerrar otras aplicaciones y limitar las peticiones a unos miles de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (familia Qwen3.5), vision tower y cabeza MTP; pesos en MLX |
| Parametros totales | 27.781.427.952 (27,78 mil millones, segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2,5 bits de precision mixta (LayerFit); vision tower en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (compatible con mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 e incorpora bloques de atencion lineal junto a atencion estandar, ademas de una torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Sobre esa base, harness-hub publico una adaptacion orientada al agente Hermes, enfocada a tareas de agente, codigo y uso de herramientas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La contribucion de este repositorio es exclusivamente de cuantizacion. LayerFit mide la degradacion de cada componente del modelo a bajos bits y distribuye un presupuesto fijo de bits donde mas ayuda, en lugar de aplicar el mismo ancho a todas las capas. La receta concreta de bits esta publicada en `layerfit-recipe.json`. El autor indica que la receta se obtuvo para la base Qwen3.8-27B y se volvio a comprobar sobre este modelo adaptado. El harness de evaluacion cubre solo pesos del modelo de lenguaje y se compara contra una fusion en bf16 del modelo base, con pasajes en ingles, otros idiomas, codigo, llamadas a herramientas y matematicas.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento y matematicas, con modo de pensamiento (thinking) activable; el autor reporta 2/2 en pruebas de thinking.
- Generacion de codigo, incluyendo tareas de programacion verificadas en el build.
- Llamadas a herramientas (tool calling / function calling); el autor reporta 3/3 en pruebas de tool call y coding.
- Comportamiento orientado a agentes, gracias a la adaptacion Hermes del modelo base.
- Entrada de imagenes (image-text-to-text) con la torre de vision conservada en bf16.
- Decodificacion especulativa mediante la cabeza MTP incluida en el paquete.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar funciones, explicar codigo y resolver tareas de programacion directamente en un Mac de 16 GB, sin depender de la nube, usando mlx-lm o LM Studio.
- Agente autonomo con tool calling: la adaptacion Hermes y el soporte de llamadas a herramientas permiten construir agentes que consulten APIs, ejecuten comandos y encadenen pasos, con la ventaja de que todo el contexto de 262K tokens cabe en memoria.
- Analisis de documentos e imagenes: la torre de vision en bf16 permite pasar capturas, diagramas o paginas escaneadas junto a instrucciones de texto, util para extraer informacion estructurada de documentos.
- Prototipado de razonamiento matematico: con el modo thinking activado y la cabeza MTP para acelerar la decodificacion, sirve para experimentar con problemas de varios pasos en local antes de escalar a infraestructura mayor.
- Desarrollo y pruebas de pipelines de agentes en local: al ser compatible con mlx-lm y mlx-vlm estandar, se puede integrar en scripts de evaluacion y CI sin adaptadores propios.
- Educacion e investigacion con recursos limitados: estudiantes e investigadores pueden estudiar el comportamiento de un modelo de 27B cuantizado a 2,5 bits y comparar la fidelidad frente al original en bf16 usando la receta publicada.
- Inferencia en el borde (edge) para Apple Silicon: despliegue en portatiles para tareas de asistencia offline donde no se quiere enviar datos a servidores externos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 44/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | verificada en el build de 4 bits (misma torre de vision) |
| Acuerdo top-1 con bf16 (LayerFit 2,5 bits) | 83,3 % |
| Acuerdo top-1 con bf16 (2,5 bits uniforme) | 75,9 % |
| Divergencia KL (LayerFit 2,5 bits) | 0,1846 |
| Divergencia KL (2,5 bits uniforme) | 0,3877 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU o HumanEval para este build; el autor remite a la model card del modelo base para los resultados del publicador.

## Requisitos de hardware

- VRAM/unified memory estimada: 11,5 GB de pesos en disco; el autor recomienda dejar margen para macOS y prompts largos, con la descarga en torno al 60 % de la memoria total.
- Equipo objetivo: Mac con 16 GB de memoria unificada (build "stretch"); para uso comodo, Macs de 24 GB o mas.
- Ajuste opcional en 16 GB: `sudo sysctl iogpu.wired_limit_mb=12800` para que la GPU use mas memoria (se pierde al reiniciar).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), LM Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras. La cabeza MTP a 4 bits permite decodificacion especulativa para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2,5 bits) | 27,78B | 262K | 2,5 bits mixta, vision bf16, MTP 4 bits | Apache-2.0 | Hugging Face, 11,5 GB |
| Qwen3.8-27B-hermes-adapted (base) | 27,78B (aprox.) | 262K (segun este build) | bf16 | Apache-2.0 | Hugging Face |
| Build LayerFit MLX 4 bits (mismo autor) | 27,78B | 262K | 4 bits mixta | Apache-2.0 | Hugging Face, 16,5 GB |
| Build LayerFit MLX 2 bits (mismo autor) | 27,78B | 262K | 2 bits mixta, solo texto | Apache-2.0 | Hugging Face, 9,1 GB |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits introduce degradacion: el acuerdo top-1 con bf16 es del 83,3 %, por lo que aproximadamente una de cada seis predicciones difiere del modelo original.
- Build "stretch" para 16 GB: requiere cerrar aplicaciones, limitar los prompts a unos miles de tokens y ajustar el limite de memoria de la GPU; no es un entorno holgado.
- El modelo base es una adaptacion no oficial de Qwen3.8-27B; el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- Los benchmarks publicados son muy reducidos (GSM8K-50, 3/3 y 2/2), insuficientes para caracterizar el rendimiento en produccion.
- No se enumeran idiomas soportados ni sesgos conocidos; se desconoce el comportamiento fuera del ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y las condiciones del modelo base.
- LayerFit es una marca registrada de NetProjects; el metodo y la receta estan documentados, pero la validacion es del propio autor.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Build LayerFit MLX 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Build LayerFit MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build MLX 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build MLX 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com

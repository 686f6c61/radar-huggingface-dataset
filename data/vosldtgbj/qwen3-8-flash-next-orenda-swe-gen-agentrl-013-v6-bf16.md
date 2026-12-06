# vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16

## Resumen

Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3.8-Flash-Next, publicado por el usuario vosldtgbj bajo el paraguas del experimento denominado Orenda (exp_013_qwen38_swe_gen). El objetivo del run es especializar al modelo en tareas de ingenieria de software agéntica: resolver problemas de generacion de codigo en repositorios reales (SWE-Gen) mediante agentes que ejecutan comandos, editan ficheros y validan resultados con verificadores automaticos. Es, por tanto, una policy de RL entrenada para el bucle agente-entorno-verificador, no un modelo instructivo generalista.

Tecnicamente es un transformer con mezcla de expertos (MoE) de 179.999.981.459 parametros totales, exportado en BF16 (safetensors) y con un contexto de entrenamiento de 262.144 tokens. La arquitectura declarada por el autor es `qwen4_exp`, lo que implica que requiere runtimes de inferencia que soporten esa variante concreta del modelo base. El entrenamiento se realizo sobre 48 GPU NVIDIA H200 con Miles y SGLang para la generacion de rollouts y Megatron para la actualizacion de pesos.

Su relevancia es doble: por un lado, documenta una receta completa de RL sincrono y colocado para agentes de software (con procedencia de datos, versionado de politicas y verificadores binarios); por otro, es un artefacto de investigacion de nicho, sin evaluacion independiente de benchmarks en el momento de la publicacion y con cero descargas. Debe tratarse como material experimental, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia `qwen4_exp` |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (export publicado unicamente en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` / `qwen-community-1.0`) |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen/Qwen3.8-Flash-Next (revision `812d96e10a0dd82b69d749e68693698cf6c36daa`), fijada como base. Segun la model card, el tronco de texto y el router MoE son entrenables, mientras que la tabla de lookup n-gram PLE, los indexadores QSA, los pesos de vision y el componente de prediccion multi-token permanecen congelados. Esto indica un modelo multimodal de origen (pipeline image-text-to-text en los tags) en el que el ajuste RL solo toca el camino de texto y el enrutamiento de expertos. Los parametros activos por token no se detallan en la informacion disponible.

El entrenamiento consistio en un run de RL sincrono y colocado con 6 actualizaciones AdamW. La ultima actualizacion uso 16 trayectorias de rollout de 1 grupo de tareas; las 6 primeras actualizaciones consumieron 192 trayectorias en total. Los datos proceden de cinco datasets de Harbor Hub (swe-gen-js, swe-gen-rust, swe-gen-go, swe-gen-java, swe-gen-cpp) con 4.991 tareas elegibles congeladas. Los entornos se ejecutaron con Harbor y AgentENV, y los rollouts se asignaron a Mini-SWE-Agent v2, OpenCode, Claude Code y Codex de forma independiente por slot. La recompensa es binaria, proporcionada por el verificador de cada tarea.

La optimizacion uso Miles y Megatron sobre 48 H200 con un objetivo estilo MiMo-V2.6 Equation 1, recompensas centradas dentro de tarea, ratios de importancia por token y Rollout Routing Replay. Hiperparametros: learning rate 1e-6 sin warmup, betas (0.9, 0.98), epsilon 1e-8, weight decay 0.1, gradient clipping 1.0. Los rollouts usaron presupuesto de pensamiento `xhigh`, contexto de 262.144 tokens, temperatura 1.0, top-p 0.95 y top-k 20. Se permitieron hasta tres versiones de comportamiento por trayectoria y un desfase maximo de entrenamiento de dos versiones.

## Capacidades

- Generacion de codigo en multiples lenguajes: el entrenamiento cubre JavaScript, Rust, Go, Java y C++ mediante los datasets swe-gen.
- Razonamiento agéntico multi-paso: el modelo fue entrenado dentro de bucles de agente con ejecucion de comandos, edicion de ficheros y validacion por verificador.
- Uso de herramientas y function calling: integrado en el flujo de Mini-SWE-Agent v2, OpenCode, Claude Code y Codex, que requieren invocacion de herramientas.
- Modo de pensamiento extendido: los rollouts usaron el presupuesto `xhigh` de thinking, con etiquetas think en la plantilla de chat.
- Capacidad multimodal de origen (image-text-to-text) heredada del modelo base, aunque los pesos de vision estan congelados y no se entrenaron en este run.
- Capacidad de continuacion de trayectorias largas: contexto de 262.144 tokens, adecuado para repositorios y sesiones de agente extensas.
- Multilingue limitado: la model card declara unicamente ingles.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo puede recibir un issue y un arbol de codigo, ejecutar comandos de build y tests, y proponer un parche validado por el verificador del proyecto, gracias a su entrenamiento directo en tareas SWE-Gen con recompensa binaria.
- Generacion de tests unitarios en CI: integrado en un pipeline que lanza el agente sobre un diff, el modelo puede escribir y ejecutar tests en Go, Rust, Java, C++ o JavaScript, usando el contexto largo para inspeccionar el repositorio completo.
- Migracion de codigo entre lenguajes: dado que el entrenamiento cubre cinco lenguajes, puede usarse para traducir modulos pequenos entre ellos con validacion automatica de compilacion y tests.
- Agente de refactorizacion supervisada: con tool calling sobre editores y terminal, el modelo puede aplicar cambios multi-fichero y verificar que el build sigue pasando antes de proponer el commit.
- Automatizacion de triaje de issues: el modelo puede leer un issue, localizar los ficheros relevantes en un repositorio grande (contexto de 262.144 tokens) y generar un plan de accion estructurado para un ingeniero humano.
- Investigacion en RL para agentes: sirve como checkpoint de referencia para reproducir o comparar recetas de RL sincrono con verificadores binarios, dado que incluye procedencia de entrenamiento y checksums.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion independiente de benchmarks aun no se habia realizado en el momento de publicar este checkpoint, y que los conteos de verificadores descritos corresponden a los datos de entrenamiento, no a una evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB solo para pesos (179.999.981.459 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere multiples GPU.
- GPU recomendadas: el run original uso 48 NVIDIA H200 para entrenamiento y 12 motores SGLang para servir rollouts. Para inferencia se necesitan nodos multi-GPU de clase H100/H200 o superiores.
- No cabe en GPU de consumo: ni siquiera en una RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo; el modelo excede ampliamente la memoria disponible.
- Opciones de despliegue: SGLang (runtime usado en el run original) y transformers con soporte para la arquitectura `qwen4_exp`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orenda SWE-Gen AgentRL 013 V6 (este) | 179.999.981.459 | 262.144 | RL agéntico sobre Qwen3.8-Flash-Next, 6 updates | Qwen Community 1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | Preentrenamiento + post-entrenamiento del autor original | Qwen Community 1.0 | Hugging Face |
| Orenda SWE-Gen AgentRL 013 V5 (padre) | 179.999.981.459 | 262.144 | RL agéntico, 5 updates | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de evaluacion independiente: no hay benchmarks publicados; el rendimiento real en tareas fuera del conjunto de entrenamiento es desconocido.
- Riesgo de sobreajuste al conjunto de entrenamiento: solo 6 actualizaciones sobre 4.991 tareas elegibles, con la ultima actualizacion usando 16 trayectorias de un unico grupo; la senal de RL es muy limitada.
- Sesgos: no documentados en la informacion disponible; al entrenarse solo en ingles y en codigo, el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: alto en tareas de codigo fuera de los cinco lenguajes cubiertos o en repositorios con dependencias no vistas durante el entrenamiento.
- Restricciones de licencia: Qwen Community License 1.0, que impone condiciones especificas para uso comercial; debe revisarse el fichero LICENSE incluido antes de cualquier despliegue productivo.
- Arquitectura no estandar: `qwen4_exp` requiere runtimes que la soporten; la mayoria de herramientas de inferencia populares no la reconocen.
- Idiomas: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Estado experimental: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion de la comunidad.
- Pesos congelados: vision, PLE, QSA y prediccion multi-token no se entrenaron, por lo que las capacidades multimodales no se han reforzado en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint padre (V5): https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16
- Licencia (dentro del repo): https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16/blob/main/LICENSE
- Procedencia de entrenamiento: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16/blob/main/training_provenance.json
- Checksums: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16/blob/main/SHA256SUMS

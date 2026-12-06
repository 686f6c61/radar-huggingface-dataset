# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, un merge de adaptadores de agente de código (pi, Hermes y OpenCode) sobre la base Qwen3.8-27B. Lo publica netprojects (Paris Michalas), un tercero no afiliado a Alibaba Cloud ni al equipo Qwen, y su objetivo es ejecutar un modelo multimodal de 28.200 millones de parámetros en Macs con Apple Silicon y 32 GB de memoria unificada, ocupando 16,5 GB en disco.

La innovación principal es LayerFit, una búsqueda por capas que asigna presupuestos de bits distintos a cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) en lugar de aplicar una cuantización uniforme. Según el autor, con el mismo tamaño de archivo que un 4-bit estándar, LayerFit alcanza un 93,9 % de acuerdo top-1 con el modelo bf16 frente al 92,5 % del estándar, y reduce la divergencia KL un 39 % (0,0227 frente a 0,0373).

El modelo conserva la torre de visión en bf16, mantiene una ventana de contexto de 262.144 tokens y empaqueta la cabeza de predicción multi-token (MTP) del modelo original en 8 bits, lo que permite decodificación especulativa con mlx-vlm. Es relevante para desarrolladores que quieren probar localmente un modelo orientado a agentes y código sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), con atención lineal y cabeza MTP; pesos cuantizados en MLX |
| Parametros totales | 28.206.101.232 (28,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 4 bits con receta LayerFit por capa; torre de visión en bf16; cabeza MTP en 8 bits. Otras builds del autor: 2, 2.5, 3, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer multimodal de la familia Qwen3.5 que combina bloques de atención estándar con bloques de atención lineal, e incorpora una torre de visión para entrada image-text-to-text. Sobre esa base, harness-hub fusionó tres adaptadores orientados a agentes de código (pi, Hermes y OpenCode) para producir un único modelo que funciona con varios arneses de agente. La build de netprojects no reentrena el modelo: cuantiza los pesos del merge con una receta LayerFit derivada de la base Qwen3.8-27B y revalidada sobre este modelo concreto; la receta exacta está en `layerfit-recipe.json` del repositorio.

La innovación técnica de esta build es doble. Por un lado, LayerFit mide la sensibilidad de cada capa a la cuantización y concentra los bits donde más importa, manteniendo el mismo presupuesto total de 16,5 GB. Por otro, se conserva la cabeza de predicción multi-token (MTP) en 8 bits, lo que habilita decodificación especulativa: el propio modelo actúa como draft model para acelerar la generación. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento (thinking) activable mediante etiquetas think.
- Generación de código y tareas de agente de programación, gracias a la fusión de adaptadores pi, Hermes y OpenCode.
- Razonamiento matemático básico (GSM8K evaluado en la model card).
- Entrada de imagen: pipeline image-text-to-text con torre de visión en bf16.
- Soporte de tool calling y function calling (validado en la model card).
- Capacidades de agente y razonamiento multi-paso orientadas a arneses de código.
- Decodificación especulativa mediante la cabeza MTP integrada.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en LM Studio o en un pipeline propio con mlx-lm para autocompletar, explicar y refactorizar código sin salir del portátil, aprovechando los 16,5 GB de huella y la ventana de 262K tokens para cargar repositorios completos en contexto.
- Agente de programación autónomo: la fusión de adaptadores de arneses (pi, Hermes, OpenCode) permite conectarlo a un bucle de agente que planifica, invoca herramientas y edita archivos, con tool calling validado en la model card.
- Análisis de imágenes con texto: al conservar la torre de visión, sirve para describir capturas, diagramas de arquitectura o interfaces y responder preguntas sobre ellos mediante mlx-vlm.
- Prototipado de asistentes conversacionales multi-turno: la ventana de 262K tokens permite mantener historiales largos y documentos de referencia sin truncar.
- Evaluación de modelos en investigación: útil para comparar el efecto de la cuantización LayerFit frente a un 4-bit estándar con la misma huella, usando la receta publicada y las métricas top-1 y KL.
- Generación aumentada por recuperación (RAG) local: la combinación de contexto largo y ejecución en Apple Silicon permite montar un RAG sobre documentación técnica sin enviar datos a la nube.
- Aceleración de inferencia en prototipos: la cabeza MTP en 8 bits permite usar decodificación especulativa para reducir la latencia en tareas de generación larga.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | pass |
| Acuerdo top-1 con bf16 (4-bit estándar) | 92,5 % |
| Acuerdo top-1 con bf16 (LayerFit 4-bit) | 93,9 % |
| Divergencia KL (4-bit estándar) | 0,0373 |
| Divergencia KL (LayerFit 4-bit) | 0,0227 (39 % menor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval u otros) en la información disponible. El autor remite a la model card de harness-hub/Qwen3.8-27B-super-adapter para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 16,5 GB de pesos; el autor recomienda un Mac de 32 GB para dejar espacio a macOS y a prompts largos.
- GPU recomendadas: Apple Silicon (M-series) con 32 GB de memoria unificada o más. No está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: solo en equipos Apple Silicon; en el ecosistema NVIDIA requeriría adaptar los pesos, que están en formato MLX.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen y texto), LM Studio.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit (este) | 28,2 B | 262K | Apache-2.0 | MLX, Apple Silicon | Cuantización LayerFit 4-bit, visión bf16, MTP 8-bit |
| Qwen3.8-27B-super-adapter (base de harness-hub) | 28,2 B | 262K | Apache-2.0 | Pesos completos | Modelo de referencia sin cuantizar |
| Builds estándar MLX 4-bit del mismo modelo | 28,2 B | 262K | Apache-2.0 | MLX | Misma huella, menor acuerdo top-1 (92,5 % frente a 93,9 %) |
| Builds LayerFit 2, 2.5, 3, 6 y 8 bits de netprojects | 28,2 B | 262K | Apache-2.0 | MLX | Alternativas para Macs de 16 a 48 GB |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: introduce pérdida de fidelidad respecto al bf16 (93,9 % de acuerdo top-1, no el 100 %), con posible degradación en tareas sensibles a precisión.
- El modelo base es un merge de adaptadores de terceros; no hay datos publicados sobre sesgos, composición del dataset ni procesos de alineación.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que no está afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- Los pesos están en formato MLX y solo se cargan con mlx-lm, mlx-vlm o LM Studio en Apple Silicon; no son directamente utilizables en vLLM, TGI o llama.cpp.
- Las métricas de la model card son pruebas reducidas (GSM8K-50, 3/3 en tool call) y no sustituyen una evaluación completa en producción.
- LayerFit es una marca registrada de NetProjects; la receta concreta está publicada en `layerfit-recipe.json`, pero su reproducibilidad depende de las herramientas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com

# netprojects/Inkling-2-Mini-omp-adapted-GGUF

## Resumen

Inkling 2 Mini omp-adapted GGUF es una cuantización en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines y adaptado mediante un LoRA por Harness Hub para el cliente Oh My Pi (omp). Esta versión concreta la publica el usuario netprojects, que ha fusionado el LoRA fijado en un commit concreto con el modelo base sin cuantizar antes de aplicar la cuantización, de modo que no se necesita cargar un adaptador por separado.

El modelo resuelve el problema de desplegar un modelo image-text-to-text de aproximadamente 26.000 millones de parámetros en entornos de inferencia locales con llama.cpp, ofreciendo cuantizaciones Q4_K_M (17,48 GB) y Q5_K_M (19,91 GB). La adaptación Oh My Pi está orientada a mejorar el comportamiento del modelo como agente dentro de ese cliente, con soporte de tool calling, aunque la propia model card advierte que las pruebas realizadas no certifican dicho soporte.

Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamano en hardware de consumo o en servidores modestos, con licencia Apache 2.0 y compatibilidad con el ecosistema GGUF. El repositorio es muy reciente (creado en diciembre de 2026) y no registra descargas ni interacciones, por lo que debe considerarse una publicación de nicho sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; se infiere transformer, sin confirmar) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (17,48 GB) y Q5_K_M (19,91 GB); variantes imatrix compactas mencionadas sin detallar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (proyector multimodal en BF16 separado: mmproj-Inkling-2-Mini-BF16.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling 2 Mini (Thinking Machines) en la documentacion proporcionada. El pipeline declarado es image-text-to-text, lo que implica un componente de vision acoplado a un modelo de lenguaje mediante un proyector multimodal; la model card especifica que el proyector BF16 sin modificar es obligatorio para el procesamiento de imagenes y se distribuye como archivo mmproj independiente.

El proceso de construccion de esta publicacion consiste en la fusion del LoRA de Harness Hub (commit 84907e82344e0fbb2f362f7fc6a4b54620ac81ea) con el modelo base sin cuantizar de ggml-org (commit 0bdc580634ceac4c4d921f452777bf44228de9af), seguida de la cuantizacion a GGUF. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La adaptacion Oh My Pi se distribuye como LoRA, lo que sugiere un ajuste supervisado o por preferencias sobre el modelo base, pero no se confirma la metodologia.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante el proyector BF16.
- Soporte de tool calling y function calling a traves de plantillas Jinja en llama.cpp (se invoca con la opcion --jinja), aunque la model card no certifica su correcto funcionamiento en el cliente Oh My Pi.
- Adaptacion especifica para el cliente Oh My Pi (omp), orientada a uso como agente.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles.
- No se documentan modos de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Descripcion y analisis de imagenes en local: con llama-mtmd-cli y el proyector BF16 se puede pasar una imagen y obtener una descripcion textual; util para catalogacion automatica de imagenes o accesibilidad.
- Agente conversacional en el cliente Oh My Pi: la adaptacion omp esta pensada para este cliente, de modo que el modelo puede gestionar dialogos con llamadas a herramientas dentro de ese entorno.
- Asistente multimodal en estaciones de trabajo: al caber en GPUs de consumo con Q4_K_M (17,48 GB), permite prototipar aplicaciones vision-lenguaje sin infraestructura en la nube.
- Procesamiento de documentos escaneados: extraccion de texto y descripcion de contenido visual en pipelines locales, siempre que se valide la calidad de la cuantizacion para la tarea.
- Experimentacion e investigacion: base para comparar el efecto de la adaptacion LoRA y de las cuantizaciones Q4_K_M frente a Q5_K_M en tareas multimodales.
- Despliegue con privacidad de datos: al ejecutarse integramente en local con llama.cpp, es adecuado para entornos donde las imagenes no pueden salir a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que cada cuantizacion listada supero una prueba de humo con una imagen en llama.cpp y que las variantes imatrix compactas se compararon con Q3_K_M sobre texto reservado, sin aportar metricas numericas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,5 GB para Q4_K_M y 20 GB para Q5_K_M, mas el proyector BF16 y el contexto KV cache.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para margen holgado; RTX 4090 (24 GB) puede alojar Q4_K_M y Q5_K_M con contexto moderado.
- GPU de consumo: viable en RTX 4090 y, con cuantizaciones mas agresivas no listadas, potencialmente en GPUs de 16 GB; las dos cuantizaciones publicadas no caben comodamente en 16 GB.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli para imagenes, con --jinja para plantillas); no se confirma soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini omp-adapted GGUF (esta ficha) | 26,07 mil millones | no disponible | Apache 2.0 | GGUF | Adaptacion LoRA para Oh My Pi, cuantizaciones Q4_K_M y Q5_K_M |
| Inkling 2 Mini omp-adapted (harness-hub, Q8_0) | 26,07 mil millones | no disponible | Apache 2.0 | GGUF | Version upstream fusionada en Q8_0, mayor calidad y tamano |
| Inkling 2 Mini (thinkingmachines, base) | 26,07 mil millones | no disponible | no disponible | no disponible | Modelo base sin adaptacion |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card advierte explicitamente que las pruebas de humo con imagen no certifican el cliente Oh My Pi ni el tool calling; el soporte de herramientas debe validarse antes de usarlo en produccion.
- El repositorio no tiene descargas ni likes y fue creado recientemente, por lo que carece de validacion de la comunidad.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos web es probable que herede sesgos de esos datos; no hay informacion para cuantificarlos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La cuantizacion Q4_K_M puede degradar la calidad respecto al modelo en BF16 o Q8_0, especialmente en tareas de vision y tool calling.
- El proyector multimodal debe ser exactamente el BF16 sin modificar; usar otro proyector rompe la entrada de imagenes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base original.
- No hay informacion sobre longitud de contexto ni idiomas soportados, lo que limita la planificacion de cargas con documentos largos o lenguas distintas del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-GGUF
- Version upstream Q8_0 fusionada: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted-GGUF
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card, sin URL directa proporcionada)
- Modelo adaptado base: harness-hub/Inkling-2-Mini-omp-adapted (referenciado en la model card, sin URL directa proporcionada)

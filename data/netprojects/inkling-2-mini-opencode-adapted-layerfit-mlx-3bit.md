# netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-opencode-adapted-LayerFit-MLX-3bit es una compilacion cuantizada para Apple Silicon del modelo multimodal Inkling-2-Mini de Thinking Machines, adaptada por el usuario netprojects a partir del adaptador OpenCode publicado por Harness Hub. El modelo original es un transformer multimodal de tipo image-text-to-text; esta version concreta aplica una cuantizacion mixta (no uniforme de 3 bits, pese al nombre) sobre las proyecciones de atencion adaptadas, que se fusionaron en BF16 y se recuantizaron al formato LayerFit, y se distribuye en formato MLX para ejecucion nativa en chips de Apple.

El modelo base Inkling-2-Mini esta orientado a tareas conversacionales y de agente, con soporte de function calling y continuacion de resultados de herramientas, segun las pruebas locales documentadas por el autor de la cuantizacion. El adaptador OpenCode anade un ajuste orientado a ese entorno de desarrollo agentico.

La relevancia de esta ficha es acotada: se trata de un artefacto recien publicado (8 de diciembre de 2026), sin descargas ni likes, sin benchmarks publicados y con validacion limitada a un fixture de generacion visual y una prueba de API compatible con OpenAI de dos turnos. No debe confundirse con una version oficial ni con un modelo evaluado a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 (26,4 mil millones, segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta LayerFit para MLX; el nombre indica 3 bits, pero no es uniforme; las proyecciones de atencion adaptadas se fusionaron en BF16 y se recuantizaron |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 14,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini (numero de capas, dimensiones, mecanismo de atencion, presencia de componentes MoE o SSM). Lo que si se documenta es el proceso de esta compilacion concreta: parte del adaptador OpenCode de Harness Hub en el commit `4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92`, fusiona las proyecciones de atencion adaptadas en BF16 y las recuantiza al esquema LayerFit estandar, con precision mixta en lugar de 3 bits uniformes. Se conservan los pesos de draft originales empaquetados, aunque la decodificacion especulativa no se probo en esta release.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base o el adaptador emplearon RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de atencion (linear attention, decodificacion especulativa efectiva) mas alla de la retencion de los pesos de draft mencionada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la prueba de API de dos turnos documentada.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con al menos un fixture de generacion visual superado localmente.
- Function calling: la prueba local cubre nombre de funcion, argumentos y continuacion con resultado de herramienta en formato compatible con la API de OpenAI.
- Uso como agente de codigo a traves del adaptador OpenCode, orientado a flujos de desarrollo asistido.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.
- Decodificacion especulativa: los pesos de draft estan presentes, pero no se probaron en esta release.

## Casos de uso

- Desarrollo asistido en local sobre Mac: el adaptador OpenCode y el formato MLX permiten ejecutar el modelo en Apple Silicon sin GPU dedicada, integrandolo en editores o terminales mediante un servidor local compatible con OpenAI.
- Automatizacion de tareas de codigo con herramientas: el soporte verificado de function calling (nombre, argumentos y continuacion con resultado) lo hace apto para pipelines donde el modelo invoca funciones y consume sus salidas en varios pasos.
- Prototipado de agentes multimodales: la entrada image-text-to-text permite construir asistentes que razonan sobre capturas de pantalla, diagramas o imagenes junto con instrucciones textuales, con el servidor `mlx_vlm.server`.
- Evaluacion interna de cuantizaciones: util como referencia para comparar la calidad de la cuantizacion LayerFit mixta frente al modelo base en BF16 en tareas concretas del equipo.
- Asistencia conversacional con contexto de herramientas: la continuacion de resultados de tool calling habilita dialogos donde el modelo encadena llamadas y respuestas, adecuado para bots tecnicos internos.
- Despliegue en estaciones de trabajo con memoria unificada: con 14,8 GB de pesos, encaja en Macs con 24 GB o mas de memoria unificada para inferencia local sin servicios en la nube.
- Pruebas de integracion de clientes LLM: sirve para validar la compatibilidad de clientes propios con la API compatible de OpenAI antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la validacion realizada (un fixture de generacion visual y una prueba de API de dos turnos) no constituye un benchmark y no establece compatibilidad con el cliente OpenCode real.

## Requisitos de hardware

- VRAM/memoria: el repo pesa 14,8 GB; se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y las activaciones. En la practica, se recomienda un Mac con 24 GB o mas de memoria unificada.
- GPU: orientado a Apple Silicon (serie M). No esta pensado para CUDA; no se documentan requisitos para A100, H100 ni RTX 4090.
- Consumer GPU: no aplica en el sentido habitual; el formato MLX requiere chips de Apple. En Macs con 16 GB el margen es muy ajustado y probablemente insuficiente.
- Despliegue: `mlx-vlm==0.8.2` con `python -m mlx_vlm.server --host 127.0.0.1 --port 8000 --model /ruta/al/snapshot`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el modelo base sin cuantizar (thinkingmachines/Inkling-2-Mini) y el adaptador sin cuantizar (harness-hub/Inkling-2-Mini-opencode-adapted) serian las alternativas naturales, pero no se dispone de sus especificaciones ni resultados.

## Limitaciones y advertencias

- Validacion muy limitada: un unico fixture de generacion visual y una prueba de API de dos turnos; el autor advierte que no es un benchmark ni garantiza compatibilidad con OpenCode.
- Decodificacion especulativa no probada: los pesos de draft se conservan, pero su funcionamiento no esta verificado en esta release.
- Cuantizacion mixta: el nombre "3bit" puede inducir a error; no es una cuantizacion uniforme de 3 bits, lo que complica comparaciones directas con otras builds.
- Sin datos de benchmarks, idiomas soportados ni contexto maximo: imposible estimar su calidad relativa frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas para esta build.
- Sesgos: no documentados; al no conocerse la composicion del dataset de entrenamiento, no se pueden evaluar sesgos de genero, idioma o dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador originales, ya que esta build es una derivacion no oficial.
- Artefacto no oficial: publicado por un tercero (netprojects) con cero descargas y cero likes; sin garantias de mantenimiento ni soporte.
- Dependencia de version: requiere `mlx-vlm==0.8.2`; otras versiones pueden romper la carga del snapshot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador OpenCode de Harness Hub: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Commit del adaptador referenciado: `4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92` (en el repositorio del adaptador)
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm

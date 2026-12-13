# saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed

## Resumen

Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed es una version modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario saadkamal bajo el paraguas de su proyecto MonstarX Studio. Se trata de una conversion al formato MLX (Apple Silicon) en cuantizacion mixta de 4 bits, con 105 matrices editadas almacenadas a 8 bits, sobre la que se ha aplicado una tecnica de "abliteration": la proyeccion de un subespacio de rechazo fuera de los pesos para eliminar el comportamiento de negativa del modelo original. No hay fine-tuning: los pesos se editan directamente y todo lo que queda fuera de la edicion permanece igual.

El modelo base es un MoE (mixture of experts) de la familia Qwen4 con 35B parametros nominales en el nombre, aunque el recuento real de safetensors arroja 55.964.637.075 parametros totales (unos 56B). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen. La relevancia actual es doble: por un lado, ofrece una via para ejecutar un MoE grande en Macs con Apple Silicon mediante MLX; por otro, el proceso de abliteration lo convierte en un modelo sin censura, con las implicaciones eticas y legales que ello conlleva.

La licencia declarada es Apache 2.0, heredada del modelo base. El repositorio ocupa 37,0 GB y acumula 190 descargas en el momento de la consulta. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (~56B, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (configurable en la app; valor numerico no publicado) |
| Tipos de cuantizacion | 4-bit mixta: mayoria de matrices a 4 bits, 105 matrices editadas a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no incluye GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, segun la etiqueta `qwen4_moe`. El pipeline image-text-to-text indica que acepta imagenes ademas de texto, aunque la model card no detalla el componente visual ni el numero de parametros activos por token. El recuento de safetensors (55.964.637.075) supera el "35B" del nombre, lo que sugiere que el nombre comercial se refiere a parametros activos o a una convencion del autor del modelo base; el dato de parametros activos no esta disponible en la informacion proporcionada.

No hubo entrenamiento adicional ni fine-tuning. La modificacion consiste en una abliteration: se calcula un subespacio de rechazo a partir de las activaciones y se proyecta fuera de las matrices de pesos correspondientes (105 matrices), que se conservan a 8 bits para preservar su fidelidad. El resto de los pesos se cuantiza a 4 bits. La referencia tecnica del metodo es el paper arXiv:2406.11717. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO, ya que el modelo hereda integramente el entrenamiento del base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" configurable: niveles `xhigh`, `high`, `low` y `off`, activado por defecto en esfuerzo alto.
- Entrada de imagenes: descripcion de fotos, capturas de pantalla y documentos escaneados.
- Lectura de archivos adjuntos en la app: PDF, Word, Excel, PowerPoint, texto y codigo.
- API local compatible con OpenAI para que otras aplicaciones usen el modelo cargado.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking lo hace tecnicamente posible.

## Casos de uso

- Asistente local privado en Mac: el modelo corre integramente en Apple Silicon via MLX, sin telemetria ni cuenta, lo que lo hace adecuado para flujos con datos sensibles que no deben salir del equipo.
- Analisis de documentos y capturas: al aceptar imagenes y adjuntos de PDF, Word, Excel y PowerPoint, puede resumir contratos, extraer datos de facturas o revisar presentaciones en un solo paso.
- Desarrollo de prototipos con API OpenAI-compatible: la app expone un endpoint local que permite conectar herramientas existentes (scripts, IDEs, frameworks de agentes) sin cambiar el codigo cliente.
- Investigacion sobre alineacion y rechazo: al ser una version abliterated, sirve para estudiar como se distribuye el comportamiento de negativa en los pesos y comparar respuestas frente al modelo original.
- Evaluacion de cuantizacion mixta: el esquema 4-bit/8-bit selectivo permite medir el impacto de preservar ciertas matrices en precision superior, util para quienes investigan tecnicas de compresion.
- Generacion de texto creativo sin filtros: escritura de ficcion, guiones o contenido donde el modelo original aplicaria negativas, siempre bajo responsabilidad del usuario.
- Despliegue en estaciones de trabajo Mac: con 37 GB de pesos, un Mac de 64 GB puede mantener el modelo cargado y usarlo como asistente permanente sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion "Memory Saver benchmark" y una seccion "Results", pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 37,0 GB. Se recomienda un Mac con 64 GB de memoria unificada; 48 GB es un ajuste muy justo.
- GPU: exclusivamente Apple Silicon (M-series). No hay soporte CUDA en este repositorio.
- Cabe en GPU de consumo: si, en Macs con 64 GB o mas de memoria unificada (M1/M2/M3/M4 Max y Ultra). No cabe en GPUs NVIDIA de consumo con 24 GB.
- Opciones de despliegue: MonstarX Studio (app de escritorio del mismo autor, MIT), LM Studio, mlx-vlm 0.8.3+ para texto e imagen, mlx-lm (soporte MoE de Qwen4 aun en pull request #2141).
- Ollama y llama.cpp no son compatibles: el repositorio no incluye GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed | ~56B totales | no disponible | MLX safetensors | Apache 2.0 | Abliterated, cuantizacion mixta 4/8 bits, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | ~56B totales | no disponible | safetensors | Apache 2.0 | Modelo original con comportamiento de rechazo intacto |
| Alternativas MLX de la familia Qwen | no disponible | no disponible | MLX | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza, incluidas potencialmente daninas. El autor advierte explicitamente que la responsabilidad de uso recae en el usuario.
- La abliteration puede degradar capacidades: al proyectar un subespacio fuera de los pesos, es habitual una perdida de calidad en tareas que dependian de ese comportamiento, aunque no se documenta su magnitud.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo generativo sin benchmarks, el riesgo es el estandar de la familia.
- Idiomas: no documentados; no se puede garantizar calidad fuera del ingles o chino sin verificacion.
- Contexto: la longitud no esta publicada; la app permite configurarla, pero el coste en memoria asociado no se detalla.
- Compatibilidad limitada: solo MLX/Apple Silicon; no hay GGUF, por lo que Ollama y llama.cpp no pueden cargarlo.
- Requisito de memoria alto: 37 GB de pesos implican 64 GB de RAM unificada recomendada; 48 GB es marginal.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y el uso de un modelo abliterated pueden incumplir politicas de plataformas o normativa local.
- Sin telemetria ni registro en la app MonstarX Studio, pero el modelo en si no incluye garantias de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MonstarX Studio: https://github.com/saadkamal/monstarx-studio
- Descarga de MonstarX Studio para Mac: https://github.com/saadkamal/monstarx-studio/releases/latest/download/MonstarX-Studio-mac-arm64.dmg
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- mlx-lm (pull request de soporte Qwen4 MoE): https://github.com/ml-explore/mlx-lm/pull/2141
- Perfil del autor en X: https://x.com/saadkamal

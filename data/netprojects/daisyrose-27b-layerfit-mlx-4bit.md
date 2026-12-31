# netprojects/DaisyRose-27B-LayerFit-MLX-4bit

## Resumen

DaisyRose-27B-LayerFit-MLX-4bit es una cuantizacion en 4 bits del modelo RadixArk/DaisyRose-27B (un ajuste por RL agente de Qwen3.8-27B), publicada por netprojects y optimizada para Apple Silicon mediante la tecnica propietaria LayerFit. El modelo original es multimodal (image-text-to-text) y esta orientado a tareas agenticas, razonamiento y uso de herramientas. Esta variante ocupa 16,5 GB en disco y esta pensada para Macs con 32 GB de memoria unificada.

La relevancia de esta publicacion radica en LayerFit: en lugar de aplicar una cuantizacion uniforme a todas las capas, se realiza una busqueda por capa (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) para asignar mas bits donde el modelo sufre mas degradacion. Segun el autor, con el mismo presupuesto de bits se obtiene un 94,0 % de coincidencia top-1 con bf16 frente al 93,0 % de una cuantizacion 4-bit estandar, y una reduccion del 34 % en el error KL (0,0236 frente a 0,0358).

El paquete conserva la torre de vision en bf16 e incluye la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B en 8 bits para acelerar la decodificacion. El formato es MLX estandar, compatible con mlx-lm, mlx-vlm y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B, con atencion lineal y cabeza MTP); cuantizacion MLX por capas (LayerFit) |
| Parametros totales | 27B (segun el nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8-bit. Existen variantes 2.5-bit, 3-bit, 6-bit y 8-bit del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B es un ajuste por aprendizaje por refuerzo (RL) orientado a uso agente sobre Qwen3.8-27B, un transformer de 27.000 millones de parametros con capacidad multimodal (entrada de imagen y texto) y con bloques de atencion lineal junto a atencion estandar. Incluye una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion de esta publicacion es LayerFit: un procedimiento de busqueda que mide la sensibilidad de cada componente (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a la cuantizacion y distribuye el presupuesto de bits de forma no uniforme. La receta de bits se obtuvo para el modelo base Qwen3.8-27B y se volvio a verificar sobre DaisyRose-27B; la receta exacta esta en `layerfit-recipe.json` dentro del repositorio. La torre de vision se mantiene en bf16 para preservar la calidad multimodal.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Entrada de imagen y texto (pipeline image-text-to-text): descripcion de imagenes y preguntas sobre ellas.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling / function calling (verificado en la model card: "tool call: pass").
- Modo de razonamiento con etiquetas think (verificado: "Thinking 2/2: pass").
- Decodificacion especulativa mediante la cabeza MTP incluida en 8 bits.
- Capacidades multilingues: el autor menciona pruebas con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, pero no se detalla la lista de idiomas.

## Casos de uso

- Asistente local en Mac con 32 GB: el modelo cabe en memoria unificada (16,5 GB en disco) y se ejecuta con mlx-lm o mlx-vlm, lo que permite un asistente conversacional privado sin conexion a la nube.
- Analisis de imagenes en local: la torre de vision en bf16 permite describir fotos, capturas o documentos escaneados mediante `mlx_vlm.generate` con el parametro `--image`, sin enviar datos a servicios externos.
- Agente con uso de herramientas: el soporte verificado de tool calling y modo thinking lo hace adecuado para flujos agenteicos de varios pasos (consulta de APIs, ejecucion de comandos, busqueda) en entornos de desarrollo locales.
- Generacion de codigo asistida: con la cabeza MTP activada (`--draft-kind mtp`) se acelera la decodificacion en tareas de escritura de funciones y scripts, util en editores integrados con LM Studio.
- Prototipado de pipelines multimodales en investigacion: al ser formato MLX estandar y licencia Apache-2.0, sirve para experimentar con modelos VLM de 27B en hardware Apple sin necesidad de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta LayerFit y datos comparativos frente a cuantizacion uniforme, lo que lo convierte en una referencia practica para estudiar cuantizacion mixta por capa.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (arnes propio, solo pesos de lenguaje, contra su build bf16 de RadixArk/DaisyRose-27B):

| Prueba | Resultado |
|---|---|
| Coincidencia top-1 con bf16 (4-bit estandar) | 93,0 % |
| Coincidencia top-1 con bf16 (LayerFit 4-bit) | 94,0 % |
| Error KL (4-bit estandar) | 0,0358 |
| Error KL (LayerFit 4-bit) | 0,0236 (34 % menor) |
| GSM8K-50, thinking off | 44/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Entrada de imagen | pass |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base (MMLU, HumanEval u otros); la model card remite a la ficha de RadixArk/DaisyRose-27B para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pesos en disco; el autor recomienda Macs de 32 GB para este build (deja margen para macOS y prompts largos).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (serie M con GPU integrada). No esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs de 32 GB; para 24 GB existe la variante 3-bit (13,1 GB) y para 16 GB la variante 2.5-bit (11,5 GB, marcada como "stretch").
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (multimodal), LM Studio.
- Latencia y throughput: no disponible; el autor indica que la cabeza MTP en 8 bits acelera la decodificacion, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-LayerFit-MLX-4bit | 27B | no disponible | MLX 4-bit | Apache-2.0 | 16,5 GB; vision bf16; MTP 8-bit |
| DaisyRose-27B-LayerFit-MLX-3bit | 27B | no disponible | MLX 3-bit | Apache-2.0 | 13,1 GB; para Macs de 24 GB |
| DaisyRose-27B-MLX-6bit / 8bit | 27B | no disponible | MLX 6/8-bit | Apache-2.0 | Builds estandar para 48 GB o mas |
| RadixArk/DaisyRose-27B (bf16) | 27B | no disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto al bf16 original: el propio autor reporta un 94,0 % de coincidencia top-1, es decir, un 6 % de divergencia en la prueba realizada.
- El recuento de parametros (27B) proviene del nombre del modelo y esta sin verificar; no debe inferirse VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto maxima.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que no esta afiliado al publicador de RadixArk/DaisyRose-27B; conviene revisar LICENSE y NOTICE del repositorio.
- Exclusivo para Apple Silicon: no es utilizable en GPU NVIDIA/AMD sin reconvertir el formato.
- La tecnica LayerFit es una marca registrada de NetProjects y la receta de bits se obtuvo sobre el modelo base Qwen3.8-27B y se reverifico en este modelo; cambios en el modelo base podrian invalidar la receta.
- El modelo esta pensado para Macs de 32 GB; en equipos de 16 GB la variante 2.5-bit exige cerrar aplicaciones y ajustar `iogpu.wired_limit_mb`, con riesgo de inestabilidad.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 2.5-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit
- Variante 3-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Variante 6-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com

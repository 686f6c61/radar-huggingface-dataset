# netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo Inkling 2 Mini de Thinking Machines, adaptada especificamente para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base es un transformer de mezcla de expertos (MoE) con 26.400 millones de parametros totales y aproximadamente 3.400 millones activos por token, disenado para entrada de texto e imagen y con una ventana de contexto de hasta 1 millon de tokens. Esta version, publicada por netprojects, aplica una receta de cuantizacion mixta denominada LayerFit que asigna distintos niveles de bits y tamanos de grupo a cada capa en funcion de su sensibilidad medida.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en equipos de consumo con memoria unificada de 24 GB, algo imposible con los pesos originales en precision completa. El build ocupa 10,8 GB mas 0,64 GB del borrador de decodificacion especulativa DSpark, e incluye el codificador de vision cuantizado a 2 bits. Segun la model card del autor, mantiene el 91,0% de coincidencia en el siguiente token respecto a la implementacion de referencia de Thinking Machines, con una divergencia KL de 0,0656.

El modelo resuelve el problema de desplegar inferencia multimodal de calidad aceptable en hardware Apple sin GPU dedicada, empleando cuantizacion afin estandar de MLX que carga en mlx-vlm sin runtime personalizado. Esta pensado para desarrolladores que necesitan un asistente local con capacidad de razonamiento, codigo y vision en un portatil o Mac mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (inkling2_loop), vision encoder incluido |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | MLX affine mixta: 2, 3, 4, 5 y 6 bits segun capa (receta LayerFit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con borrador DSpark en mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con 24 capas, de las cuales las doce centrales se ejecutan tres veces, dando lugar a 48 pasadas de capa por token. Esta estructura de bucle, caracteristica de la familia Inkling, permite reutilizar parametros y aumentar la profundidad efectiva sin incrementar el numero de pesos. El modelo acepta entrada de texto e imagen y emplea un codificador de vision integrado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card proporcionada no detalla estos aspectos.

La innovacion principal de esta version es la receta LayerFit, que mide el impacto de cada eleccion de cuantizacion en la salida del modelo y asigna bits de forma no uniforme. Los expertos enrutados se cuantizan a 3 bits (grupo 128) en las capas 0-17 y 20-23, salvo las proyecciones de compuerta de la capa 14 (2 bits); en las capas 18-19 se usan 2 bits con proyecciones down a 3 bits. La atencion emplea 6 bits (grupo 64) en las capas 6-8 y 12, 5 bits en el resto de las capas 0-17 y 4 bits (grupo 128) en las capas 18-23. Los embeddings son de 3 bits, la capa de salida de 4 bits y el codificador de vision de 2 bits. Ademas, se incluye el borrador de decodificacion especulativa DSpark para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante el codificador de vision incluido, aunque degradado por la cuantizacion a 2 bits.
- Generacion de codigo y matematicas, con soporte para tool calling en formato OpenAI a traves de la libreria inkling2-mlx.
- Soporte de function calling y agentes, segun la model card.
- Capacidad multimodal: responde preguntas sobre imagenes, aunque con menor exactitud en detalles finos (el autor reporta confusiones como identificar un circulo como ovalo).
- Decodificacion especulativa integrada mediante el borrador DSpark, que acelera la inferencia.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en 10,8 GB y permite conversaciones multi-turno con contexto largo, ideal para desarrolladores que trabajan sin conexion y necesitan privacidad.
- Generacion de codigo en el editor: con soporte de tool calling, puede integrarse en flujos de autocompletado o refactorizacion asistida dentro de un IDE local, aunque la cuantizacion de 2,5 bits puede reducir la precision en tareas complejas.
- Analisis de documentos e imagenes: al aceptar entrada de imagen, sirve para extraer informacion de capturas o diagramas, con la advertencia de que el codificador a 2 bits limita la exactitud en detalles visuales finos.
- Razonamiento sobre repositorios grandes: la ventana de 1M tokens permite cargar fragmentos extensos de codigo o documentacion y hacer preguntas sobre ellos en una sola pasada.
- Prototipado de agentes autonomos: la combinacion de tool calling y contexto largo facilita la construccion de agentes que consultan APIs o ejecutan pasos multiples en local.
- Chat de atencion al cliente en prototipos: puede gestionar conversaciones multi-turno con historial extenso, aunque para produccion se recomendaria una cuantizacion mayor (4 bits) para reducir alucinaciones.
- Educacion y experimentacion: permite a investigadores probar un MoE multimodal de 26B en hardware Apple sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan esta cuantizacion con la implementacion de referencia de Thinking Machines, no con otros modelos.

| Metrica | Valor |
|---|---|
| Coincidencia en siguiente token vs. codigo de referencia | 91,0% |
| Divergencia KL vs. codigo de referencia | 0,0656 |
| GSM8K (50 preguntas) | 46/50 |
| Memoria pico con prompt de 8K tokens | 18,25 GB |
| Tamano de pesos | 10,8 GB + 0,64 GB borrador |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,25 GB de pico con prompt de 8K tokens; el build requiere al menos 24 GB de memoria unificada para funcionar con holgura.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No aplica a GPU NVIDIA o AMD.
- Cabe en GPU de consumo Apple: si, en modelos con 24 GB o mas. Para 16 GB existe el build de 2 bits (9,5 GB) marcado como "stretch".
- Opciones de despliegue: mlx-vlm (version main o siguiente release), LM Studio, y la libreria inkling2-mlx para tool calling.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque la decodificacion especulativa DSpark esta incluida para mejorar la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 26,4B (3,4B activos) | 1M | 2,5 bits mixta | Apache-2.0 | MLX / Apple Silicon |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B (3,4B activos) | 1M | 4 bits mixta | Apache-2.0 | MLX / Apple Silicon |
| Inkling-2-Mini-LayerFit-MLX-3bit | 26,4B (3,4B activos) | 1M | 3 bits mixta | Apache-2.0 | MLX / Apple Silicon |
| Inkling-2-Mini (original) | 26,4B (3,4B activos) | 1M | NVFP4 / MXFP8 | Apache-2.0 | Transformers |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits introduce perdida de precision: solo el 91,0% de coincidencia en siguiente token respecto al original, con divergencia KL de 0,0656.
- El codificador de vision a 2 bits degrada la exactitud en tareas visuales; el autor reporta errores como confundir un circulo con un ovalo.
- Riesgo de alucinacion incrementado por la baja precision de los pesos, especialmente en tareas de razonamiento complejo o codigo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.
- Requiere hardware Apple Silicon con al menos 24 GB de memoria unificada para un uso comodo; en 16 GB el build de 2 bits es una solucion de compromiso.
- No es compatible con GPU NVIDIA ni con frameworks como vLLM o llama.cpp; esta atado a MLX y mlx-vlm.
- La model card indica que los archivos fueron reemplazados el 22 de noviembre de 2026, por lo que versiones anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de tool calling: https://github.com/internet-projects/inkling2-mlx
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

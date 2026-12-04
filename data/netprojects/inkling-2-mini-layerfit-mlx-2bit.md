# netprojects/Inkling-2-Mini-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-2bit es una cuantizacion de 2 bits del modelo Inkling 2 Mini de Thinking Machines, realizada por el usuario netprojects mediante su receta propietaria LayerFit y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un mixtura de expertos (MoE) de 26.400 millones de parametros con unos 3.400 millones activos por token, disenado para entrada de texto e imagen y con una ventana de contexto de hasta 1 millon de tokens. Esta version reduce el peso a 9,5 GB mas 0,64 GB del borrador de decodificacion especulativa, lo que la hace viable en Macs con 16 GB de memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en hardware de consumo Apple, algo que el modelo original en precision completa no permite. La receta LayerFit asigna bits y tamanos de grupo distintos a cada bloque de capas segun su sensibilidad medida, de modo que el resultado se acerca mas al original que una cuantizacion uniforme del mismo tamano. Incluye el encoder de vision y el draft DSpark para decodificacion especulativa.

El modelo conserva la arquitectura looped MoE del original: 24 capas, de las cuales las doce centrales se ejecutan tres veces, lo que da 48 pasadas de capa por token. Esta orientado a conversacion, razonamiento, generacion de codigo y comprension de imagenes, con soporte de tool calling en formato OpenAI a traves de la libreria inkling2-mlx. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas centrales repetidas (looped MoE), 24 capas, 12 centrales ejecutadas 3 veces (48 pasadas por token) |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | Aproximadamente 3,4 B por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | MLX affine con receta LayerFit por capa: expertos en 2 y 3 bits (grupo 128), atencion en 4, 5 y 6 bits (grupos 64 y 128), embeddings 4 bits (grupo 128), capa de salida 4 bits (grupo 64), encoder de vision 2 bits (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), mas mtp.safetensors para el draft de decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas en el que las doce capas centrales se reutilizan tres veces, de ahi las 48 pasadas de capa por token. La cuantizacion de esta version parte de los pesos publicados por Thinking Machines en NVFP4 y MXFP8 y los recuantiza con cuantizacion afin estandar de MLX. La receta LayerFit mide, para cada parte de cada capa, cuanto se aleja la salida del modelo original al aplicar cada opcion de bits y tamano de grupo, y busca la combinacion que minimiza el error a un tamano fijo. Los expertos enrutados quedan en 2 bits (grupo 128) en las capas 0-5, 14 y 19, y en 3 bits en las capas 20-23; en las capas 6-13 y 15-17 las proyecciones gate y down son de 3 bits y la up de 2 bits, salvo la capa 9 donde las tres son de 3 bits; la capa 18 es de 2 bits con proyecciones down de 3 bits. La atencion usa 6 bits en las capas 6-8 y 12, 5 bits en las 9-11 y 13-17, y 4 bits en las 0-5 y 18-23.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original dentro de la informacion proporcionada. La innovacion tecnica destacable de este build es la inclusion del borrador DSpark para decodificacion especulativa, que acelera la generacion, y la receta LayerFit de precision mixta por capa, que se aplica desde el inicio para ajustarse a los aproximadamente 10,7 GB que un Mac de 16 GB cede a la GPU por defecto. La receta completa por capa esta en quant-recipe.json.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento y resolucion de problemas matematicos; en GSM8K (50 preguntas) obtiene 47/50.
- Generacion de codigo, con soporte de tool calling en formato OpenAI mediante la libreria inkling2-mlx.
- Comprension de imagenes (image-text-to-text) gracias al encoder de vision incluido, aunque cuantizado a 2 bits.
- Decodificacion especulativa con el draft DSpark incluido, que acelera la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Macs de 16 GB: el modelo gestiona dialogos multi-turno con contexto largo y cabe en memoria unificada, lo que permite desplegarlo sin conexion y sin GPU dedicada.
- Generacion de codigo en el portatil del desarrollador: con tool calling en formato OpenAI puede integrarse en editores y flujos de trabajo locales para autocompletar, refactorizar o explicar codigo.
- Analisis de documentos e imagenes: al aceptar entrada de imagen y texto, sirve para describir capturas, extraer informacion de figuras o responder preguntas sobre material visual, con la precision limitada que impone el encoder a 2 bits.
- Prototipado de agentes multi-paso: la ventana de 1M tokens y el soporte de tool calling permiten construir agentes que mantienen historial extenso y llaman a herramientas externas.
- Razonamiento matematico asistido: su rendimiento en GSM8K lo hace util para resolver problemas aritmeticos y explicar el procedimiento en entornos educativos o de analisis.
- Procesamiento de texto de gran volumen: la ventana de contexto permite resumir, clasificar o extraer informacion de documentos largos en una sola pasada.
- Evaluacion y experimentacion con cuantizacion en Apple Silicon: util para investigadores que quieran comparar recetas de cuantizacion mixta frente al modelo original en el mismo hardware.

## Benchmarks y rendimiento

Los datos disponibles comparan este build con el codigo de referencia de Thinking Machines y con otros builds del mismo autor, no con modelos externos.

| Metrica | Este build (2-bit) | Build 2.5-bit | Build 3-bit | Build 4-bit | Build 4/8-bit |
|---|---|---|---|---|---|
| Mismo siguiente token que el codigo original | 90,2 % | 91,0 % | 95,9 % | 98,6 % | 98,4 % |
| KL medio frente al original | 0,1066 | 0,0656 | 0,0157 | 0,0023 | 0,0018 |
| GSM8K (50 preguntas) | 47/50 | 46/50 | 48/50 | 48/50 | 47/50 |
| Memoria pico con prompt de 8K tokens | 17,05 GB | 18,25 GB | 21,4 GB | 23,6 GB | 27,8 GB |
| Tamano de pesos | 9,5 GB + 0,64 GB draft | 10,8 GB + 0,64 GB | 14,1 GB + 0,64 GB | 16,5 GB + 0,64 GB | 19,5 GB + 0,64 GB |

Ademas, en la comprobacion de vision el modelo acerto colores y posiciones pero llamo ovalo a un circulo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 10,2 GB de pesos; memoria pico medida de 17,05 GB con un prompt de 8K tokens.
- Hardware objetivo: Macs con Apple Silicon y 16 GB de memoria unificada (modo stretch). Para 24 GB se recomienda el build de 2,5 bits; para 32 GB el de 3 bits; para 32-48 GB el de 4 bits; para 64 GB o mas el de 4/8 bits.
- En Macs de 16 GB conviene cerrar otras aplicaciones, limitar los prompts a unos pocos miles de tokens y ampliar el limite de memoria cableada de la GPU con sudo sysctl iogpu.wired_limit_mb=12800 (se pierde al reiniciar).
- GPU dedicadas tipo A100, H100 o RTX 4090: no aplica, ya que el formato es MLX y esta pensado para Apple Silicon.
- Opciones de despliegue: MLX-VLM estandar (rama main y proxima release), LM Studio y la libreria inkling2-mlx para tool calling.
- Latencia y throughput: no disponibles en la informacion proporcionada, mas alla de la aceleracion que aporta la decodificacion especulativa con el draft DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-2bit (este) | 26,4 B totales, 3,4 B activos | 1M tokens | MLX safetensors, 9,5 GB | Apache 2.0 | Hugging Face, 705 descargas |
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 26,4 B totales, 3,4 B activos | 1M tokens | MLX safetensors, 10,8 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-LayerFit-MLX-3bit | 26,4 B totales, 3,4 B activos | 1M tokens | MLX safetensors, 14,1 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (original) | 26,4 B totales, 3,4 B activos | 1M tokens | Pesos originales | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la fidelidad: solo coincide con el siguiente token del original en el 90,2 % de las posiciones y el KL medio es de 0,1066, muy superior al 0,0023 del build de 4 bits.
- El encoder de vision a 2 bits reduce la precision en tareas visuales; en la comprobacion realizada confundio un circulo con un ovalo.
- Alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion agresiva puede aumentar este riesgo respecto al original.
- Limitaciones de idioma: no se especifican los idiomas soportados, por lo que conviene validar el rendimiento en castellano antes de usarlo en produccion.
- En Macs de 16 GB el uso es de tipo stretch: requiere cerrar aplicaciones, limitar la longitud del prompt y ajustar el limite de memoria de la GPU; los prompts largos pueden provocar presion de memoria.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base original.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a CPU generica sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio de la libreria inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Pagina de builds para Mac: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# netprojects/CCORE-Web-Coder-4B-MLX-8bit

## Resumen

CCORE-Web-Coder-4B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo ccore/CCORE-Web-Coder-4B, un modelo especializado en la generación de páginas web completas a partir de briefs de diseño breves. Lo desarrolla netprojects (Paris Michalas) como trabajo de conversión y empaquetado para Apple Silicon, mientras que el modelo base es obra de ccore. El modelo parte de Qwen3.5-4B-Base y se ha afinado sobre 3.500 briefs de diseño emparejados con páginas React completas del dataset público CCORE-Web-Designs.

La relevancia de esta build concreta es su orientación a hardware de consumo de Apple: ocupa 5,1 GB en disco y está pensada para ejecutarse en un Mac con 8 GB de memoria unificada, lo que acerca la generación de código web completo a portátiles convencionales. Además, mantiene la entrada de imágenes, por lo que puede tomar una referencia visual y generar la página correspondiente.

El modelo conserva el modo de razonamiento del base (etiquetas think activadas por defecto) y admite tanto generación de texto como entrada image-text-to-text. Está publicado bajo licencia Apache-2.0 y se integra con el ecosistema mlx-vlm, incluyendo un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base), multimodal image-text-to-text; detalle interno no disponible |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta build); existe una build de 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX); tamano del repo 5,2 GB |

## Arquitectura y entrenamiento

El modelo base es una adaptacion de Qwen3.5-4B-Base, un transformer de 4,54 mil millones de parametros, afinado por ccore para la tarea especifica de generar paginas web completas a partir de briefs de diseno. El entrenamiento se realizo sobre el dataset publico CCORE-Web-Designs, compuesto por 3.500 briefs de diseno emparejados con paginas React completas. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta build concreta es una conversion a MLX con cuantizacion de 8 bits realizada por netprojects a partir de la revision `2a2d622` del modelo original. Segun la model card, la build de 8 bits alcanza un 98,6 % de coincidencia top-1 con la conversion bf16 de referencia y una divergencia KL de 0,0019, medidas sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max. La build de 6 bits, ofrecida como recomendada por tamano, alcanza un 97,2 % y KL de 0,0097. El modelo mantiene el modo de razonamiento del base, con etiquetas think activadas por defecto antes de producir la respuesta.

## Capacidades

- Generacion de paginas web completas: a partir de un brief corto produce la pagina entera, habitualmente en React.
- Entrada multimodal de imagenes: acepta imagenes como referencia adicional al brief de texto.
- Razonamiento previo a la respuesta mediante etiquetas think, activado por defecto.
- Generacion de codigo frontend (HTML, React) orientada a maquetacion y diseno web.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con servidor OpenAI en mlx-vlm, lo que permite integrarlo en aplicaciones existentes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible (el pipeline declarado es image-text-to-text, sin audio).

## Casos de uso

- Prototipado rapido de landing pages: dado un brief como "landing para una panaderia griega con hero, menu, horario y formulario de contacto", el modelo genera la pagina completa en una sola pasada, lo que acelera la validacion de ideas de diseno antes de invertir en desarrollo manual.
- Generacion de maquetas React para equipos de frontend: el modelo produce codigo React listo para revisar e integrar en un repositorio, sirviendo como punto de partida en lugar de escribir la estructura desde cero.
- Conversion de referencias visuales en codigo: gracias a la entrada de imagenes, se le puede pasar una captura o mockup y obtener una implementacion aproximada de esa interfaz.
- Herramienta local para desarrolladores en Mac: al caber en un Mac de 8 GB, permite generar paginas sin depender de servicios en la nube, util para entornos con requisitos de privacidad o conectividad limitada.
- Integracion en asistentes de diseno web: mediante el servidor compatible con OpenAI de mlx-vlm, puede conectarse a editores o herramientas internas que consuman esa API y ofrecer generacion de paginas dentro del flujo de trabajo.
- Generacion de variantes de diseno: con temperatura en el rango recomendado (0,6-0,8) se pueden producir distintas propuestas para un mismo brief y comparar alternativas de maquetacion.
- Educacion y aprendizaje de React: sirve para generar ejemplos de paginas completas que estudiantes pueden estudiar y modificar.

## Benchmarks y rendimiento

La model card original no publica resultados de benchmarks. La unica metrica disponible es la fidelidad de la cuantizacion respecto a la conversion bf16:

| Build | Tamano | Coincidencia top-1 con bf16 | KL | Memoria de Mac sugerida |
|---|---|---|---|---|
| MLX-6bit | 4,1 GB | 97,2 % | 0,0097 | 8 GB |
| MLX-8bit (esta build) | 5,1 GB | 98,6 % | 0,0019 | 8 GB |

Estas cifras se midieron sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 5,1 GB en disco para los pesos; la model card indica que funciona en un Mac con 8 GB de memoria unificada.
- GPU: orientado a Apple Silicon (probado en MacBook Pro M5 Max); no se indica soporte para GPU NVIDIA.
- GPU de consumo: si, en Macs con al menos 8 GB de memoria unificada.
- Despliegue: mlx-vlm (generacion via CLI y servidor compatible con OpenAI), mlx-lm, y mencion de LM Studio en las etiquetas.
- Latencia y throughput: no disponibles. Como referencia de uso, la model card advierte que una pagina completa suele requerir unos 20.000 tokens de salida con el razonamiento activado, por lo que conviene fijar un limite de salida alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CCORE-Web-Coder-4B-MLX-8bit | 4,54 B | no disponible | Generacion de paginas web, multimodal | Apache-2.0 | Hugging Face (MLX) |
| CCORE-Web-Coder-4B (base) | 4,54 B | no disponible | Generacion de paginas web, multimodal | Apache-2.0 | Hugging Face |
| CCORE-Web-Coder-4B-MLX-6bit | 4,54 B | no disponible | Igual, cuantizado a 6 bits | Apache-2.0 | Hugging Face (MLX) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo original no publica benchmarks de tarea, por lo que su calidad real en generacion de codigo no esta cuantificada de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir codigo con errores, dependencias inexistentes o componentes que no compilan, y requiere revision humana antes de produccion.
- Con el razonamiento activado, una pagina completa puede consumir unos 20.000 tokens de salida; un limite bajo puede truncar la respuesta antes de cerrar el HTML.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o briefs extensos.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- Esta build esta pensada para Apple Silicon y el ecosistema MLX; no es directamente utilizable en GPUs NVIDIA ni en stacks como vLLM o TGI.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE de la conversion y la licencia del modelo base.
- El autor de la conversion (netprojects) no esta afiliado a ccore, por lo que el soporte y las actualizaciones dependen del mantenedor de la build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-8bit
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Build de 6 bits: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-6bit
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/CCORE-Web-Designs
- Autor de la conversion: https://netprojects.com

# netprojects/CCORE-Web-Coder-4B-MLX-6bit

## Resumen

CCORE-Web-Coder-4B-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de CCORE-Web-Coder-4B, un modelo de 4.000 millones de parametros derivado de Qwen3.5-4B-Base y afinado por ccore para generar paginas web completas a partir de una breve descripcion de diseno. El modelo original fue entrenado sobre 3.500 briefs de diseno emparejados con paginas React completas, procedentes del dataset publico CCORE-Web-Designs, y acepta tanto texto como imagenes como entrada (pipeline image-text-to-text).

Esta version la publica netprojects (Paris Michalas), sin afiliacion con ccore, y su interes practico es que comprime el modelo a 4,1 GB en disco para que pueda ejecutarse en Macs de 8 GB de memoria unificada mediante mlx-vlm o LM Studio. Segun el autor de la conversion, mantiene un 97,2 % de coincidencia top-1 con la conversion bf16 de referencia y un KL de 0,0097, medido sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max. Es relevante ahora porque permite generar paginas web completas de forma local en hardware de consumo Apple, sin GPU dedicada ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con soporte de vision (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base Qwen3.5-4B-Base; recuento no verificado) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una build de 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Qwen3.5-4B-Base, un transformer decoder-only de 4.000 millones de parametros, y que ccore lo entreno sobre 3.500 briefs de diseno emparejados con paginas React completas extraidas del dataset publico CCORE-Web-Designs. No se detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo acepta entrada de imagen ademas de texto, lo que sugiere un adaptador o proyector de vision integrado, aunque la arquitectura exacta de esa parte no esta documentada en la informacion proporcionada.

La innovacion destacable de esta ficha concreta es la cuantizacion MLX en 6 bits realizada por netprojects a partir de la revision `2a2d622` del modelo original. El autor reporta una coincidencia top-1 del 97,2 % frente a su conversion bf16 y una divergencia KL de 0,0097, con pruebas de humo de texto e imagen superadas. El modelo emplea por defecto un modo de razonamiento con etiquetas think antes de responder, lo que implica que una pagina completa suele consumir alrededor de 20.000 tokens de salida.

## Capacidades

- Generacion de codigo web: produce paginas completas (HTML, React) a partir de un brief corto de diseno.
- Razonamiento previo a la respuesta mediante etiquetas think activadas por defecto.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte de `--image` en mlx_vlm.
- Generacion de texto conversacional en formato chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo think cubre razonamiento interno previo a la respuesta.
- Ejecucion local en Apple Silicon mediante mlx-vlm y LM Studio, con servidor compatible con OpenAI (`mlx_vlm.server`).

## Casos de uso

- Generacion de landing pages locales: a partir de un brief de una o dos frases (por ejemplo, "landing page para una panaderia griega con hero, menu, horario y formulario"), el modelo escribe la pagina completa. Es adecuado porque fue entrenado especificamente con briefs emparejados a paginas React completas.
- Prototipado rapido de interfaces en un Mac: con 4,1 GB en disco y ejecucion en 8 GB de memoria unificada, permite iterar sobre disenos sin depender de APIs externas ni GPUs dedicadas.
- Generacion de componentes a partir de capturas o mockups: al aceptar entrada de imagen, puede usarse para convertir una referencia visual en codigo de pagina, usando `--image` en mlx_vlm.
- Asistente de codigo frontend en LM Studio: el modelo se integra como modelo local en LM Studio para autocompletar o generar secciones de codigo React durante el desarrollo.
- Servidor local compatible con OpenAI: mediante `mlx_vlm.server` se expone en el puerto 8080 para que herramientas y scripts existentes lo consuman como si fuera una API remota, util en pipelines de generacion de sitios estaticos.
- Generacion por lotes de paginas para un catalogo: con temperatura 0,6-0,8 y limites de salida altos (unos 20.000 tokens con thinking activado), se pueden generar variantes de paginas para distintos negocios o secciones de un sitio.
- Educacion y experimentacion con cuantizacion: la comparativa publicada entre las builds de 6 y 8 bits (97,2 % frente a 98,6 % de coincidencia top-1) sirve para estudiar el impacto de la cuantizacion en modelos de codigo.

## Benchmarks y rendimiento

El modelo original no publica resultados de benchmarks segun la model card. La unica metrica disponible es la fidelidad de la cuantizacion frente a la conversion bf16 del propio autor:

| Build | Tamano | Coincidencia top-1 con bf16 | KL | Memoria Mac sugerida |
|---|---|---|---|---|
| CCORE-Web-Coder-4B-MLX-6bit (esta build) | 4,1 GB | 97,2 % | 0,0097 | 8 GB |
| CCORE-Web-Coder-4B-MLX-8bit | 5,1 GB | 98,6 % | 0,0019 | 8 GB |

Medicion realizada sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,1 GB en disco; el autor sugiere 8 GB de memoria unificada en Mac para ejecutarlo.
- GPU recomendadas: Apple Silicon (probado en MacBook Pro M5 Max); no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; no hay datos para GPU discretas.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), servidor compatible con OpenAI (`python -m mlx_vlm.server`), LM Studio.
- Latencia y throughput: no disponibles. La model card advierte que una pagina completa suele requerir unos 20.000 tokens de salida con thinking activado, por lo que conviene fijar un limite de salida alto (un limite de 8K puede cortar antes de `</html>`).
- Version de software probada: mlx-vlm 0.7.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CCORE-Web-Coder-4B-MLX-6bit | 4B | No disponible | 97,2 % de coincidencia top-1 con bf16 (metrica de cuantizacion, no de tarea) | Apache-2.0 | Hugging Face, MLX |
| CCORE-Web-Coder-4B-MLX-8bit | 4B | No disponible | 98,6 % de coincidencia top-1 con bf16 | Apache-2.0 | Hugging Face, MLX |
| ccore/CCORE-Web-Coder-4B (original, bf16) | 4B | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros autores de la misma categoria (generacion de codigo web de 4B); no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5-4B-Base hereda los sesgos del modelo base, no cuantificados aqui.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en generacion de codigo web es esperable que produzca APIs o componentes inexistentes, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento se describe en torno a briefs y paginas React, sin detalle de cobertura linguistica.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; el archivo NOTICE describe la conversion. El autor de la conversion no esta afiliado a ccore.
- Caveats para produccion: el modo think esta activado por defecto y dispara el consumo de tokens (unos 20.000 por pagina completa), lo que exige limites de salida altos y afecta a la latencia; la cuantizacion a 6 bits introduce una divergencia del 2,8 % en top-1 frente a bf16; el modelo solo se ha probado en Apple Silicon con mlx-vlm 0.7.11, sin datos de despliegue en otros entornos; el recuento de parametros no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-6bit
- Modelo original: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Build de 8 bits: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-8bit
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/CCORE-Web-Designs
- Autor de la conversion: https://netprojects.com

# netprojects/CCORE-Web-Coder-4B-MLX-6bit

## Resumen

CCORE-Web-Coder-4B-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo ccore/CCORE-Web-Coder-4B, un modelo especializado en generacion de paginas web completas a partir de un brief de diseno. Lo desarrolla netprojects (Paris Michalas) como conversion no oficial del modelo original de ccore, que a su vez deriva de Qwen3.5-4B-Base. El modelo resuelve un problema concreto: dado un enunciado corto en lenguaje natural, produce una pagina React completa, y ademas acepta entrada de imagen.

La relevancia de esta build es practica: empaqueta un modelo de 4.539 millones de parametros en 4,1 GB de disco con un 97,2% de coincidencia top-1 respecto a la conversion bf16 de referencia, lo que permite ejecutarlo en un Mac con 8 GB de memoria unificada. La arquitectura subyacente es un transformer denso (familia Qwen3.5) con capacidades multimodales de entrada image-text-to-text, empaquetado en formato MLX safetensors.

El modelo esta pensado para el ecosistema Apple: se ejecuta con mlx-vlm y mlx-lm, expone un servidor compatible con la API de OpenAI y puede integrarse en LM Studio. No publica benchmarks propios; la model card original tampoco los incluye, por lo que la evaluacion disponible se limita a las metricas de fidelidad de cuantizacion aportadas por el conversor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (esta build); existe build de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Modelo base | ccore/CCORE-Web-Coder-4B (revision 2a2d622) |
| Tamano del repo | 4,1 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo original parte de Qwen3.5-4B-Base, un transformer denso de 4,54 mil millones de parametros, y se especializa mediante entrenamiento sobre el dataset publico CCORE-Web-Designs: 3.500 briefs de diseno emparejados con paginas React completas. El resultado es un modelo que, ante un enunciado breve, genera el codigo integro de la pagina, incluyendo estructura, estilos y logica. La model card original no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

Esta build concreta no reentrena el modelo: es una conversion a MLX con cuantizacion de 6 bits. El autor reporta una coincidencia top-1 del 97,2% frente a su conversion bf16 de referencia y una divergencia KL de 0,0097, medidas sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max el 28 de noviembre de 2026. La build de 8 bits alcanza el 98,6% de coincidencia y KL de 0,0019. El modelo conserva el modo de razonamiento previo a la respuesta mediante etiquetas think, activado por defecto.

## Capacidades

- Generacion de paginas web completas en React a partir de un brief corto en lenguaje natural.
- Razonamiento previo a la respuesta con etiquetas think, activado por defecto.
- Entrada de imagen ademas de texto (pipeline image-text-to-text), util para briefs visuales o referencias de diseno.
- Generacion de codigo frontend: estructura HTML, estilos y componentes.
- Conversacion multi-turno con rol de asistente (tag conversational).
- Integracion con servidor compatible con la API de OpenAI mediante mlx_vlm.server.
- Soporte en LM Studio y en el ecosistema mlx-lm.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de landing pages: dado un brief como "landing para una panaderia griega con hero, menu, horarios y formulario de contacto", el modelo genera la pagina completa en una sola pasada, lo que acelera la validacion de ideas antes de invertir en diseno manual.
- Generacion de maquetas para revision de clientes: el modelo produce codigo React listo para previsualizar, adecuado para agencias que necesitan iterar sobre propuestas visuales con rapidez.
- Desarrollo frontend asistido en local: al ejecutarse en un Mac de 8 GB con mlx-vlm, permite generar componentes sin depender de servicios en la nube ni enviar briefs a terceros.
- Conversion de referencias visuales a codigo: gracias a la entrada de imagen, se puede adjuntar una captura o un mockup y pedir la implementacion correspondiente.
- Educacion y aprendizaje de React: el modelo explica y genera paginas completas, util como material de estudio o para comparar enfoques de implementacion.
- Integracion en pipelines de generacion de sitios estaticos: mediante el servidor compatible con OpenAI se puede automatizar la creacion de paginas a partir de catalogos de briefs, con limites de salida altos (unos 20.000 tokens) para completar el documento.
- Pruebas de concepto en Apple Silicon: sirve como banco de pruebas para evaluar modelos de codigo cuantizados en MLX antes de adoptar la version de 8 bits o el modelo bf16.

## Benchmarks y rendimiento

La model card original no publica resultados de benchmarks y esta conversion tampoco los aporta. Los unicos datos numericos disponibles son las metricas de fidelidad de cuantizacion frente a la conversion bf16 del propio autor:

| Metrica | 6 bits (esta build) | 8 bits |
|---|---|---|
| Tamano en disco | 4,1 GB | 5,1 GB |
| Coincidencia top-1 con bf16 | 97,2% | 98,6% |
| Divergencia KL | 0,0097 | 0,0019 |
| Memoria de Mac sugerida | 8 GB | 8 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: 8 GB de memoria unificada en Mac segun el autor; el repo ocupa 4,1 GB en disco.
- Hardware objetivo: Apple Silicon. Probado en un MacBook Pro M5 Max con mlx-vlm 0.7.11.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta build MLX; para CUDA habria que usar el modelo base en otro formato.
- Despliegue: mlx-vlm (CLI y servidor), mlx-lm, LM Studio. No es compatible con vLLM, llama.cpp ni TGI en su formato actual.
- Salida: se recomienda fijar un limite de salida alto (unos 20.000 tokens) porque con el modo think activo una pagina completa puede agotar un limite de 8K antes de cerrar la etiqueta HTML.
- Parametros de muestreo sugeridos por el autor: temperatura 0,6-0,8, top_k 40, top_p 0,95, min_p 0,05, repeat penalty 1,0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CCORE-Web-Coder-4B-MLX-6bit (esta build) | 4,54 B | no disponible | MLX safetensors 6 bits | Apache-2.0 | 4,1 GB, 97,2% top-1 vs bf16 |
| CCORE-Web-Coder-4B-MLX-8bit | 4,54 B | no disponible | MLX safetensors 8 bits | Apache-2.0 | 5,1 GB, 98,6% top-1 vs bf16 |
| ccore/CCORE-Web-Coder-4B (original) | 4,54 B | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar; sin benchmarks publicados |

No se dispone de datos de rendimiento comparativo con otros modelos de codigo web en la informacion proporcionada.

## Limitaciones y advertencias

- La model card original no publica benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Es una conversion no oficial: el autor declara no estar afiliado a ccore, de modo que no hay garantia de soporte por parte del desarrollador original.
- La cuantizacion a 6 bits introduce una divergencia del 2,8% en top-1 respecto a bf16; para tareas sensibles puede ser preferible la build de 8 bits.
- El modo think esta activado por defecto y consume muchos tokens de salida; con limites bajos el modelo puede truncar la pagina antes de cerrarla.
- Solo funciona en el ecosistema MLX/Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA en esta build.
- Idiomas soportados no documentados; el entrenamiento se centra en briefs y paginas, lo que puede limitar el rendimiento fuera del dominio web.
- Riesgo de alucinacion en APIs, librerias o componentes inexistentes, habitual en modelos de generacion de codigo; requiere revision humana antes de produccion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los ficheros LICENSE y NOTICE de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-6bit
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Build de 8 bits: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-8bit
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/CCORE-Web-Designs
- Autor de la conversion: https://netprojects.com

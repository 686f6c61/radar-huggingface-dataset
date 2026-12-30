# Xylolabs/granite-3.0-8b-instruct-MLX-8bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-8bit es una cuantizacion en 8 bits del modelo ibm-granite/granite-3.0-8b-instruct (confirmacion `5af56291`), empaquetada en formato MLX para su ejecucion en Apple Silicon a traves de la libreria mlx-lm. La ficha la publica Xylolabs, un tercero que no es el autor original del modelo base, y su proposito es ofrecer una version reducida en tamano (8,68 GB) de un modelo de 8.000 millones de parametros con licencia Apache 2.0 orientado a generacion de texto conversacional.

El modelo base, desarrollado por IBM, es un transformer denso de 8B de parametros con ventana de contexto de 32K y capacidad de tool calling, pensado para tareas de instrucciones y conversacion empresarial. Esta variante cuantizada aplica cuantizacion afin de 8 bits con grupo de 64 (`g=64`) y mantiene las normas, escalas y sesgos en BF16, lo que segun la model card produce una divergencia KL media de 0,00119 y una tasa de acuerdo top-1 del 98,24 % frente a la referencia BF16 en WikiText-2.

Su relevancia actual es practica: permite ejecutar un modelo 8B de calidad casi identica a BF16 en Macs con 16 GB de memoria unificada, algo que no es viable con los pesos completos. Es una opcion dirigida a desarrolladores que trabajan en entornos macOS y quieren inferencia local sin depender de GPU NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: granite-3.0-8b-instruct) |
| Parametros totales | ~8.000 millones (modelo base; el recuento no esta verificado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K segun la model card (8K recomendado en 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afin con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8,68 GB) |
| Libreria | mlx |
| Tamano del repositorio | 8,7 GB |
| Descargas | 343 |
| Likes | 0 |
| Creado / actualizado | 2026-12-03 / 2026-12-30 |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion post-entrenamiento, no a un entrenamiento nuevo. El modelo base ibm-granite/granite-3.0-8b-instruct es un transformer denso de alrededor de 8.000 millones de parametros, ajustado para instrucciones y conversacion. Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64 sobre los pesos lineales y conserva en BF16 las normas, escalas y sesgos, una configuracion que minimiza la perdida de precision respecto a la referencia BF16.

La model card reporta metricas de fidelidad frente al modelo base en BF16: en WikiText-2, KL medio de 0,00119 y acuerdo top-1 del 98,24 %; en prosa reservada (held-out), KL medio de 0,00122 y acuerdo top-1 del 97,99 %. Como comparacion, la variante de 4 bits del mismo autor (con tecnica OBS) obtiene KL de 0,03278 y acuerdo top-1 del 92,45 % en WikiText-2. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de inferencia especificas de esta cuantizacion.

## Capacidades

- Generacion de texto y respuesta a instrucciones en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-turno dentro de la ventana de contexto del modelo base (hasta 32K tokens, con 8K practicos en equipos de 16 GB).
- Capacidad de tool calling y function calling heredada de granite-3.0-8b-instruct.
- Ejecucion local en Apple Silicon mediante mlx-lm, sin GPU dedicada.
- Cuantizacion fiel al BF16: acuerdo top-1 superior al 97 % en las pruebas de la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, thinking mode ni agentes multi-paso especificas.

## Casos de uso

- Asistente conversacional local en Mac: con 8,68 GB de pesos y 16 GB de memoria unificada, el modelo cabe en un MacBook Air o Mac mini y permite conversaciones multi-turno de hasta 8K tokens sin conexion a la nube.
- Prototipado rapido de aplicaciones de texto en macOS: la instalacion con `pip install -U mlx-lm` y un unico comando `mlx_lm.generate` permite validar prompts y flujos antes de mover la carga a produccion.
- Generacion de codigo asistida en local: el modelo base soporta tool calling, por lo que puede integrarse en editores o scripts que invocan herramientas externas y compilar o ejecutar codigo.
- Automatizacion de tareas de oficina en entornos aislados: resumen de documentos, redaccion y clasificacion de correos en equipos Apple Silicon con requisitos de privacidad, usando la ventana de 32K para documentos largos.
- Evaluacion comparativa de cuantizaciones: al coexistir con la variante de 4 bits del mismo autor, sirve para medir la perdida de calidad frente a BF16 antes de decidir el despliegue.
- Base para pipelines de agentes en desarrollo: el prompt de inicio rapido orientado a agentes de la model card permite que un agente de programacion descargue y ejecute el modelo en mlx-lm para pruebas.
- Investigacion sobre cuantizacion: las metricas KL y acuerdo top-1 publicadas lo convierten en un caso de referencia para comparar esquemas de cuantizacion de 8 bits.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 reportadas en la model card:

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin, g=64) | 8,68 GB | 0,00119 | 98,24 % | 0,00122 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,03278 | 92,45 % | 0,02621 | 91,43 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos ocupan 8,68 GB; se recomienda un minimo de 16 GB de memoria unificada para contexto de 8K.
- Equipos Apple Silicon segun la model card:
  - MacBook Air / Mac mini con 16 GB: contexto de 8K.
  - MacBook Pro / Mac mini con 24 GB: contexto de 32K.
  - MacBook Pro con 36 GB: contexto de 32K.
  - MacBook Pro / Mac mini con 48 GB: contexto de 32K.
  - MacBook Pro / Mac Studio con 64 GB: contexto de 32K.
  - Mac Studio con 128 GB: contexto de 32K.
  - Mac Studio Ultra con 256 GB: contexto de 32K.
- GPU NVIDIA: no disponible; el formato MLX esta pensado para Apple Silicon, no para CUDA.
- Opciones de despliegue: mlx-lm (libreria principal), con el comando `mlx_lm.generate` o la API Python; no se documentan integraciones con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | ~8B (cuantizado 8 bits) | 32K (8K en 16 GB) | KL 0,00119 y top-1 98,24 % en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | ~8B (cuantizado 4 bits) | no disponible | KL 0,03278 y top-1 92,45 % en WikiText-2 | Apache 2.0 | Hugging Face, formato MLX |
| ibm-granite/granite-3.0-8b-instruct | ~8B (BF16) | 32K | Referencia BF16 | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros autores de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Es una cuantizacion de terceros no oficial de IBM; conviene validar el comportamiento en la tarea concreta antes de usarla en produccion.
- La cuantizacion introduce una pequena perdida de fidelidad (KL de 0,00119 y top-1 del 98,24 % frente a BF16 en WikiText-2); tareas sensibles a la precision pueden verse afectadas.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no se documentan mecanismos de mitigacion especificos en esta ficha.
- El modelo esta limitado al ecosistema Apple Silicon (MLX) y no se puede ejecutar directamente en GPU NVIDIA ni en servidores Linux convencionales sin convertir los pesos.
- La ventana de contexto se reduce a 8K en equipos con 16 GB de memoria unificada, frente a los 32K del modelo base en configuraciones mayores.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros no esta verificado en esta ficha; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit/blob/main/BENCHMARKS.md

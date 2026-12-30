# Xylolabs/granite-3.0-8b-base-MLX-4bit

## Resumen

`Xylolabs/granite-3.0-8b-base-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, orientada a la ejecucion en Apple Silicon mediante la libreria `mlx-lm`. La cuantizacion aplica pesos mixtos de 4, 6 y 8 bits con cuantizacion affine de grupo g=64, manteniendo normas, escalas y sesgos en BF16, un esquema mas agresivo que la cuantizacion uniforme de 4 bits mas habitual. El resultado ocupa 5,99 GB en disco y esta pensado para portatiles y equipos de escritorio con memoria unificada desde 16 GB.

Granite 3.0 8B Base es un transformer decoder-only de 8.000 millones de parametros, publicado por IBM bajo licencia Apache 2.0, con 32.768 tokens de contexto. Es un modelo base, no instruido, por lo que no incorpora plantillas de chat ni ajuste por instrucciones: se utiliza como punto de partida para fine-tuning o para tareas de continuacion y completado de texto.

La relevancia de esta variante radica en que permite ejecutar un modelo de 8B en Macs de 16 GB de memoria unificada con una perdida de calidad medida (KL media de 0,02494 y 92,05 % de acuerdos top-1 frente a la referencia BF16 en WikiText-2), publicada junto a graficas de evaluacion y comparada con la version de 8 bits del mismo autor. El repositorio de pesos ocupa 6,0 GB y tiene 317 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denso, segun modelo base) |
| Parametros totales | ~8.000 millones en el modelo base (no disponible el recuento exacto en esta ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4/6/8-bit mixtos, cuantizacion affine de grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

Esta ficha describe una **cuantizacion**, no un modelo entrenado desde cero. El modelo original es `ibm-granite/granite-3.0-8b-base` (revision `4fad7f8a`), un transformer decoder-only denso de aproximadamente 8.000 millones de parametros publicado por IBM bajo Apache 2.0. Los detalles completos de arquitectura interna (numero de capas, cabezas, dimensiones), composicion del dataset de entrenamiento, numero de tokens de preentrenamiento y uso de tecnicas como RLHF o DPO no se documentan en la informacion proporcionada y deben consultarse en la model card del modelo base.

El aporte tecnico de Xylolabs es la cuantizacion post-entrenamiento con MLX, usando un esquema "OBS" (segunn la model card, cuantizacion mixta de 4/6/8 bits con cuantizacion affine de grupo g=64, con normas, escalas y sesgos en BF16). Frente a una cuantizacion uniforme de 4 bits, el esquema mixto preserva capas sensibles a mayor precision. La evaluacion publicada compara la salida frente a la referencia BF16 en WikiText-2 y en prosa reservada, reportando divergencia KL media y tasa de acuerdo top-1. Como referencia, el mismo autor publica una version de 8 bits (`Xylolabs/granite-3.0-8b-base-MLX-8bit`) con KL de 0,00081 y 98,28 % de acuerdos top-1 en WikiText-2.

## Capacidades

- Generacion de texto y completado: al ser un modelo base, la tarea principal es la continuacion de texto condicionada por un prefijo.
- Contexto de 32.768 tokens, adecuado para documentos largos y tareas de analisis de texto extenso.
- Punto de partida para fine-tuning o adaptaciones especificas (instruction tuning, clasificacion, extraccion de informacion) bajo licencia Apache 2.0.
- Inferencia local en Apple Silicon mediante `mlx-lm`.
- Capacidades multilingues: no disponibles documentadas en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes, modo de razonamiento explícito, vision o audio: no disponible. Al ser un modelo base no presenta plantillas de chat ni etiquetas think.
- Se ofrece tambien una contraparte de 8 bits del mismo autor para escenarios que requieran mayor fidelidad numerica.

## Casos de uso

- **Completado de texto y redaccion asistida en local**: uso directo mediante `mlx_lm.generate` para autocompletar documentos tecnicos o generar borradores sobre una base de 32.768 tokens de contexto, ejecutandose en un MacBook Air con 16 GB.
- **Fine-tuning de dominio sobre macOS**: al ser un modelo base bajo Apache 2.0 y ejecutable con MLX, sirve como inicializacion para ajustar sobre corpus propios (documentacion interna, textos legales, codigo) sin salir del entorno Apple Silicon.
- **Extraccion de informacion sobre documentos largos**: los 32K tokens de contexto permiten procesar contratos o informes completos en una sola pasada para resumen o extraccion estructurada, tras el fine-tuning correspondiente.
- **Prototipado de aplicaciones de IA generativa sin GPU dedicada**: un equipo con 16 GB de memoria unificada puede servir el modelo con `mlx-lm` para validar prompts, plantillas y longitudes antes de migrar a servidores GPU.
- **Clasificacion y etiquetado por continuacion**: modelos base de este tamano se usan como backbone para clasificacion zero-shot/few-shot mediante prefijos condicionantes, util en clasificacion de correo o de tickets.
- **Linea base para evaluacion de cuantizacion**: la comparacion publicada con la version de 8 bits y la referencia BF16 hace util este repositorio para medir el impacto de la cuantizacion 4-bit en tareas propias antes de decidir el nivel de compresion.
- **Generacion de codigo tras fine-tuning**: el modelo base puede adaptarse a modelos de completado de codigo en editor local, ejecutandose en portatiles Apple sin conexion a la nube.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). Si publica una evaluacion de fidelidad frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16 en normas/escalas/sesgos) | 5,99 GB | 0,02494 | 92,05 % | 0,02073 | 91,77 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,00081 | 98,28 % | 0,00095 | 98,11 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria minima: Mac con 16 GB de memoria unificada, segun la tabla de hardware de la model card; el rango de 16 GB a 256 GB aparece documentado para esta cuantizacion con contexto de 32K.
- GPUs recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra), segun la lista de la model card.
- No esta indicada la ejecucion en GPUs NVIDIA o AMD: el formato MLX es especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (inferencia y generacion) y la guia de Model Zoo de Xylolabs en `modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-4bit/`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El tamaono del repo (6,0 GB) es coherente con los 5,99 GB de pesos indicados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-4bit | ~8B | 32K | KL 0,02494 / top-1 92,05 % (WikiText-2) | Apache 2.0 | Hugging Face, libreria mlx |
| Xylolabs/granite-3.0-8b-base-MLX-8bit | ~8B | 32K | KL 0,00081 / top-1 98,28 % (WikiText-2) | Apache 2.0 | Hugging Face, libreria mlx |
| ibm-granite/granite-3.0-8b-base (BF16) | ~8B | 32K | Referencia | Apache 2.0 | Hugging Face |

Otras alternativas comparables de 8B en cuantizacion local para Apple Silicon no aparecen en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no responde a instrucciones ni mantiene formato de chat sin fine-tuning o plantilla adecuada.
- La cuantizacion de 4 bits introduce degradacion medible frente a BF16 (KL 0,02494 frente a 0,00081 de la variante de 8 bits); para tareas sensibles a precision puede ser preferible la version de 8 bits.
- No se documentan sesgos conocidos en la informacion disponible; al derivar de un modelo base preentrenado, es esperable reflejar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no tiene mecanismo de citacion de fuentes.
- Idiomas soportados no documentados en esta ficha; consultar la model card de `ibm-granite/granite-3.0-8b-base`.
- Compatibilidad limitada a Apple Silicon: el formato MLX no es directamente utilizable en GPUs NVIDIA con los frameworks estandar de inferencia.
- Licencia Apache 2.0 en principio permite uso comercial, pero se recomienda verificar los terminos y cualquier restriccion adicional del modelo base IBM Granite 3.0.
- El recuento de parametros del repositorio figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Version 8 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-4bit/
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq

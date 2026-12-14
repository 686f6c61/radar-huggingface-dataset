# Xylolabs/gemma-4-31B-MLX-8bit

## Resumen

Xylolabs/gemma-4-31B-MLX-8bit es una cuantizacion de 8 bits en formato MLX de los pesos de texto del modelo google/gemma-4-31B, preparada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El paquete incluye unicamente la torre de texto: la torre de vision del modelo original ha sido omitida, por lo que se trata de un modelo exclusivamente de generacion de texto. El repositorio ocupa 32,6 GB y esta pensado para ejecutarse en equipos con memoria unificada amplia, como Mac Studio M5 Max o M5 Ultra.

La relevancia de esta ficha no esta en un modelo nuevo, sino en una receta de cuantizacion concreta y verificada: el autor publica metricas de divergencia KL y de acuerdo top-1 frente a los pesos BF16 del modelo base, lo que permite evaluar la perdida de calidad introducida por el paso a 8 bits. Con una divergencia KL media en WikiText-2 de 0,001769 y un acuerdo top-1 del 97,853 %, la cuantizacion de 8 bits se mantiene muy proxima al modelo de referencia, a diferencia de la variante de 4 bits del mismo autor.

La licencia declarada es Apache 2.0, heredada del modelo base google/gemma-4-31B. Los detalles sobre arquitectura interna, numero de parametros y ventana de contexto del modelo original no se recogen en la informacion disponible; la model card unicamente indica que se opera con 32K de contexto en los escenarios de hardware recomendados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B; pesos de texto, sin torre de vision) |
| Parametros totales | no disponible (el recuento de parametros del ID no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun las tablas de hardware de la model card |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien una variante de 4 bits (17,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`), sin vision tower |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base google/gemma-4-31B en los datos proporcionados. La model card de esta version cuantizada no describe la estructura de la red (transformer, MoE u otra), ni el volumen o composicion de los datos de entrenamiento, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el metodo exacto de cuantizacion mas alla de la referencia al repositorio `XylolabsInc/tensix-bfp-gptq` que aparece en los recursos graficos de la model card.

Lo que si documenta el autor es el procedimiento de evaluacion de la cuantizacion: se comparan los pesos MLX de 8 bits contra los pesos MLX BF16 del modelo base promediando tres conjuntos de evaluacion (WikiText-2, chat sin procesar y texto reservado o held-out), midiendo divergencia KL y acuerdo top-1. Esta es una innovacion relevante de la ficha: no se limita a publicar el artefacto, sino que cuantifica la fidelidad de la copia cuantizada respecto al original.

## Capacidades

- Generacion de texto: es la unica modalidad soportada, ya que la torre de vision del modelo base fue omitida deliberadamente.
- Conversacion multi-turno: la model card incluye evaluaciones sobre "raw chat", lo que indica uso previsto en dialogos.
- Procesamiento de contexto largo: se recomienda operar con 32K de contexto en los escenarios de hardware documentados.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (version fijada en 0.32.2 en el ejemplo de uso).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta cumplimentado).
- Capacidades especiales (modo thinking, audio, vision): no disponibles; la vision queda explicitamente excluida.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple: el modelo esta empaquetado especificamente para `mlx-lm` y se ejecuta en Mac Studio con memoria unificada de 64 GB o superior, lo que permite disponer de un modelo de gran tamano sin GPU dedicada ni servicios en la nube.
- Prototipado y evaluacion de calidad de cuantizaciones: las metricas KL y top-1 publicadas permiten usar esta variante como referencia para comparar otras recetas de cuantizacion sobre el mismo modelo base.
- Generacion de texto en pipelines de investigacion: al mantener un acuerdo top-1 del 98 % con BF16 en los tres conjuntos evaluados, sirve para experimentos donde se necesita reproducir el comportamiento del modelo original con menor huella de memoria.
- Asistentes conversacionales de uso interno: la evaluacion sobre chat sin procesar sugiere su uso en dialogos multi-turno con hasta 32K de contexto, adecuado para documentacion tecnica extensa.
- Procesamiento de documentos largos en local: con 32K de contexto y ejecucion en memoria unificada, puede resumir o extraer informacion de contratos, informes o articulos sin enviar datos a terceros.
- Desarrollo y pruebas de aplicaciones MLX: sirve como modelo de referencia para validar integraciones con `mlx-lm` antes de desplegar en produccion sobre hardware Apple.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en el equipo, es apto para entornos donde el texto no puede salir de la maquina.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Raw chat KL | Raw chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,600 GB | 0,001769 | 97,853 % | 0,002050 | 98,275 % | 0,002043 | 98,000 % |
| Xylolabs MLX 4-bit | 17,735 GB | 0,031330 | 93,275 % | 0,026509 | 93,784 % | 0,032655 | 93,255 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 32,6 GB; se recomienda un equipo con al menos 64 GB de memoria unificada para la variante de 8 bits, segun la tabla del autor.
- Equipos recomendados por el autor para 8 bits: Mac Studio M5 Max de 40 nucleos GPU con 64 GB, Mac Studio M5 Ultra con 96 GB, Mac Studio M5 Max de 40 nucleos GPU con 128 GB, Mac Studio M5 Ultra con 256 GB y Mac Studio M5 Ultra de 80 nucleos GPU con 512 GB.
- Equipos recomendados para 4 bits: Mac Studio M5 Max de 32 nucleos GPU con 36 GB y Mac Studio M5 Max de 40 nucleos GPU con 48 GB (17,7 GB de pesos).
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX esta orientado a Apple Silicon y no se documenta soporte en CUDA.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto operativo recomendado: 32K en todos los escenarios de hardware listados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-8bit | no disponible | 32K | 8 bits MLX | 32,6 GB | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-31B-MLX-4bit | no disponible | 32K | 4 bits MLX | 17,7 GB | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | no disponible | no disponible | BF16 | no disponible | Apache 2.0 | Hugging Face |

La comparacion relevante es interna al ecosistema del modelo base: la variante de 8 bits reduce el tamano a aproximadamente la mitad respecto a BF16 manteniendo un acuerdo top-1 superior al 97,8 %, mientras que la de 4 bits reduce el tamano a algo mas de la mitad de la de 8 bits pero baja el acuerdo top-1 al entorno del 93 %. No se dispone de datos para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Sin vision: la torre de vision del modelo base fue eliminada, por lo que no puede procesar imagenes.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a otros backends sin conversion previa.
- Requisito de memoria elevado: 32,6 GB de pesos mas el coste del contexto de 32K exigen equipos de gama alta con memoria unificada; no cabe en configuraciones de 36 o 48 GB.
- Perdida de fidelidad medible: aunque pequena, existe divergencia respecto a BF16 (KL de 0,001769 en WikiText-2), que puede acumularse en generaciones largas.
- Idiomas no declarados: no se especifica que lenguas cubre el modelo, lo que impide garantizar un rendimiento adecuado en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento del modelo base, sin datos especificos.
- Sesgos: no documentados en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por las modificaciones declaradas por el autor y las condiciones del modelo base google/gemma-4-31B.
- Version de libreria fijada: el ejemplo de uso depende de `mlx-lm==0.32.2`; versiones distintas pueden no cargar los pesos correctamente.
- Metadatos incompletos: el recuento de parametros del ID no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante de 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit/blob/main/BENCHMARKS.md

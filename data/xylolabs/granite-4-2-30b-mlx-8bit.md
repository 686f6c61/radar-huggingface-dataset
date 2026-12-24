# Xylolabs/granite-4.2-30b-MLX-8bit

## Resumen

`Xylolabs/granite-4.2-30b-MLX-8bit` es una cuantizacion de 8 bits en formato MLX del modelo base `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx` y `mlx_lm`. Resuelve el problema de desplegar un modelo de 30.000 millones de parametros en equipos Mac con memoria unificada de 48 GB o superior, manteniendo una fidelidad numerica alta respecto a la referencia en BF16. El repositorio ocupa 31,1 GB.

La relevancia de esta variante radica en la cuantizacion affine de 8 bits con group size 64 y normas, escalas y sesgos en BF16, que segun la model card alcanza una divergencia KL media de 0,004315 y un 97,45 % de agreement top-1 sobre WikiText-2 frente a la referencia BF16, y 0,002718 de KL y 97,95 % de top-1 en prosa reservada. Frente a la variante de 4 bits del mismo autor (21,52 GB), el modelo de 8 bits reduce la divergencia KL en mas de un orden de magnitud.

Se trata de un modelo de generacion de texto con pipeline `text-generation`, etiquetado como conversacional, con licencia Apache 2.0. El tamaño de contexto, la arquitectura interna y los idiomas del modelo base no estan detallados en la informacion disponible; la model card solo indica contextos de 32K en las configuraciones de hardware recomendadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `ibm-granite/granite-4.2-30b`) |
| Parametros totales | no disponible (el identificador indica 30b; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits affine, group size 64, normas/escalas/sesgos en BF16 (variante hermana de 4 bits OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX; libreria `mlx`) |

## Arquitectura y entrenamiento

No hay detalle arquitectonico en la informacion proporcionada sobre el modelo base `ibm-granite/granite-4.2-30b` (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF/DPO o tokens de entrenamiento). Esta ficha describe la variante cuantizada, no el modelo de origen.

La innovacion tecnica documentada es el proceso de cuantizacion: pesos en 8 bits con cuantizacion affine de group size 64, mientras que las normas, escalas y sesgos se conservan en BF16. Se publica en paralelo una variante de 4 bits cuantizada con OBS (21,52 GB). La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,004315 y 97,45 % de agreement top-1 en WikiText-2, y 0,002718 de KL y 97,95 % de top-1 en prosa reservada. La variante de 4 bits obtiene, respectivamente, 0,0537 y 90,90 % en WikiText-2 y 0,03195 y 93,08 % en prosa reservada, lo que evidencia la perdida de precision adicional al bajar a 4 bits.

## Capacidades

- Generacion de texto en pipeline `text-generation`, con uso declarado conversacional.
- Cuantizacion de 8 bits para Apple Silicon orientada a MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Compatible con `mlx_lm` mediante `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-8bit`.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking, vision, audio, matematica, codigo, agentes ni capacidades multilingues; estos extremos no estan verificados en la model card proporcionada.
- No hay lista de idiomas soportados en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada de 48 GB o mas: la model card confirma que la variante de 8 bits ajusta en equipos MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 32K de contexto, lo que permite ejecutar el modelo base de 30B sin GPU dedicada.
- Despliegue off-line en estaciones de trabajo Apple Silicon: mediante `mlx_lm` se puede servir el modelo en aplicaciones de escritorio sin dependencia de servicios en la nube.
- Chat conversacional en local: el modelo esta etiquetado como conversacional y se ejecuta con el prompt simple `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-8bit --prompt "Hello"`, apto para interfaces multi-turno con contexto de 32K.
- Prototipado de agentes y pipelines de texto antes de pasar a versiones de mayor precision: la alta fidelidad (KL 0,0043 y top-1 97,45 %) hace que el 8 bits sea equiparable a la referencia BF16 para evaluar prompts y flujos.
- Comparacion de estrategias de cuantizacion: la model card publica KL y top-1 frente a la variante 4 bits, util para decidir entre 31,11 GB y 21,52 GB segun la memoria disponible.
- Investigacion y evaluacion de modelos en entornos sin GPU: el formate MLX permite reproducir resultados en Mac y evitar el coste de servidores con acelerador.
- Uso comercial: la licencia Apache 2.0 del repositorio y del modelo base permite integrar el modelo en productos propietarios sin obligaciones de atribucion adicionales documentadas.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion frente a la referencia BF16 (según la model card):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 31,11 GB | 0,004315 | 97,45 % | 0,002718 | 97,95 % |
| Xylolabs MLX 4-bit (OBS) | 21,52 GB | 0,05366 | 90,90 % | 0,03195 | 93,08 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima segun la model card: 48 GB en MacBook Pro o Mac mini para el modelo de 8 bits (repositorio de 31,11 GB) con 32K de contexto.
- Configuraciones recomendadas por la model card: 48 GB (MacBook Pro / Mac mini), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), todas con 32K de contexto.
- Cabe en Apple Silicon con memoria unificada de 48 GB o superior; no esta pensado para GPUs NVIDIA Xi Consumer (RTX 4090) al ser formato MLX.
- Opciones de despliegue: `mlx_lm` (libreria `mlx`) y el Model Zoo de Xylolabs; no se informa de compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este modelo) | 30b (sin verificar) | 32K | WikiText-2 KL 0,0043 / top-1 97,45 % | Apache 2.0 | HF, MLX |
| Xylolabs MLX 4-bit (OBS) | 30b (sin verificar) | 32K (no detallado) | WikiText-2 KL 0,0537 / top-1 90,90 % | Apache 2.0 | HF, MLX |
| ibm-granite/granite-4.2-30b (BF16) | 30b (sin verificar) | no disponible | Referencia | Apache 2.0 (segun el repositorio) | HF |

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de 30B; los unicos numeros publicados son las metricas de fidelidad frente a la referencia BF16.

## Limitaciones y advertencias

- El modelo es una cuantizacion: introduce una divergencia KL pequena pero no nula (0,004315 en WikiText-2) y un 2,55 % de tokens top-1 discrepantes frente a la referencia BF16; en tareas sensibles a precision conviene validar el comportamiento.
- No hay informacion sobre sesgos, idiomas ni alucinaciones del modelo base en la informacion disponible.
- El contexto documentado en la tabla de hardware es de 32K; no se ha verificado si el modelo base admite mayor longitud, por lo que no debe asumirse.
- El formato MLX es especifico de Apple Silicon: no es directamente ejecutable en GPUs NVIDIA ni en despliegues con vLLM, llama.cpp u Ollama segun la informacion disponible.
- La longitud de contexto y los parametros no estan verificados por IBM; el recuento de parametros del identificador no lo confirma la model card.
- La licencia Apache 2.0 se declara en el repositorio; no hay restricciones adicionales documentadas, pero conviene revisar la licencia del modelo base `ibm-granite/granite-4.2-30b` antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante 4 bits: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets/cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md dentro del repositorio: ./BENCHMARKS.md (relativo al repositorio en Hugging Face)

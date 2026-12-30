# Xylolabs/Phi-4-reasoning-MLX-8bit

## Resumen

Phi-4-reasoning-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-reasoning, realizada por Xylolabs para su ejecucion en Apple Silicon mediante el framework MLX. Se trata de un modelo de generacion de texto orientado a razonamiento, derivado del checkpoint 1de18ec9 del modelo original de Microsoft, y empaquetado en formato safetensors compatible con la libreria mlx-lm.

El modelo emplea una cuantizacion afin de 8 bits con grupo de tamano 64 (g=64) y mantiene las normas, escalas y sesgos en BF16. Segun los datos del autor, logra una divergencia KL media de 0,00052 y un acuerdo top-1 del 98,29 % frente a la referencia en BF16 sobre WikiText-2. El repositorio ocupa 15,6 GB y esta orientado a equipos Mac con memoria unificada, desde 24 GB para contextos de 8K hasta 256 GB para el contexto completo de 32K.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de la familia Phi-4 en hardware de consumo Apple sin depender de GPU dedicadas, con una perdida de precision muy reducida respecto al modelo original. La ficha se centra en esta variante cuantizada, por lo que los datos de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo Phi-3 segun la metadata del repositorio (tags: phi3); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros aparece sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K en Mac con 36 GB o mas de memoria unificada; 8K en Mac con 24 GB |
| Tipos de cuantizacion | 8 bits afin, grupo de 64 (g=64), con normas/scales/biases en BF16; existe una variante 4-bit OBS (8,57 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

El repositorio contiene una cuantizacion 8-bit del modelo microsoft/Phi-4-reasoning (commit 1de18ec9), realizada con cuantizacion afin de 8 bits por grupo de 64 elementos. Las normas, escalas y sesgos se conservan en BF16 para minimizar la degradacion numerica, lo que explica los valores reportados de divergencia KL media de 0,00052 y acuerdo top-1 del 98,29 % sobre WikiText-2, asi como 0,00041 y 98,58 % sobre prosa fuera de muestra.

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. El modelo se distribuye como resultado de un proceso de cuantizacion posterior al entrenamiento, no de un reentrenamiento; la comparacion interna con la variante 4-bit OBS (divergencia KL 0,01671 y acuerdo top-1 del 93,70 % en WikiText-2) muestra que la version 8-bit preserva notablemente mejor la distribucion del modelo original.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, etiqueta conversational).
- Razonamiento: el modelo base es Phi-4-reasoning, orientado a tareas de razonamiento; la model card no detalla modos especificos como etiquetas think.
- Codigo y matematicas: no se documentan capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card, aunque se sugiere el uso desde agentes de codigo para lanzar el modelo en mlx-lm.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Razonamiento local en portatiles Mac: ejecutar el modelo con mlx-lm en un MacBook Pro de 24-36 GB para resolver problemas de logica o analisis con un contexto de 8K-32K sin conexion a la nube.
- Asistente de codigo en el editor: integrar el modelo mediante mlx-lm como backend local para autocompletado, explicacion de codigo y refactorizaciones, aprovechando su formato MLX nativo en Apple Silicon.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos Mac de 36 GB o mas, manteniendo el historial completo de la interaccion en memoria unificada.
- Procesamiento de documentos extensos: resumir, extraer informacion y responder preguntas sobre informes o contratos largos gracias a la ventana de 32K en configuraciones de 36 GB+.
- Prototipado y evaluacion de agentes: usar el modelo como componente de razonamiento en pipelines de agentes locales, ya que la model card incluye un flujo de inicio rapido pensado para agentes de codigo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon con licencia MIT, es adecuado para analisis de datos sensibles que no pueden salir a servicios en la nube.
- Comparacion de cuantizaciones en investigacion: la pareja 8-bit / 4-bit del mismo autor permite estudiar el compromiso entre calidad (KL, top-1) y huella de memoria (15,58 GB frente a 8,57 GB) en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 8-bit (este modelo) | MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL | 0,00052 | 0,01671 |
| WikiText-2 top-1 | 98,29 % | 93,70 % |
| Held-out KL | 0,00041 | 0,00973 |
| Held-out top-1 | 98,58 % | 95,21 % |

## Requisitos de hardware

- Memoria unificada requerida (segun la tabla del autor): 24 GB para contexto de 8K; 36 GB o mas para contexto de 32K.
- Equipos compatibles: MacBook Pro, Mac mini (24-48 GB), Mac Studio (64-128 GB) y Mac Studio Ultra (256 GB), todos con Apple Silicon y framework MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete es MLX, especifico de Apple Silicon y no esta pensado para CUDA.
- Despliegue: mlx-lm (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-MLX-8bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.
- Alternativa de menor huella: la variante 4-bit OBS de 8,57 GB del mismo autor, adecuada para equipos con menos memoria unificada.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Fidelidad vs BF16 (WikiText-2 KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-8bit | 15,58 GB | 8-bit afin, g=64, BF16 norms/scales/biases | 0,00052 | MIT | Hugging Face, mlx-lm |
| Xylolabs/Phi-4-reasoning-MLX-4bit | 8,57 GB | 4-bit OBS | 0,01671 | MIT | Hugging Face, mlx-lm |
| microsoft/Phi-4-reasoning (BF16) | No disponible | Sin cuantizar | Referencia | No disponible en la informacion | Hugging Face |

Otros modelos comparables de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, existe una degradacion residual frente al modelo BF16, aunque pequena segun las metricas del autor (KL 0,00052 en WikiText-2).
- La informacion sobre capacidades, idiomas, entrenamiento y sesgos del modelo base no esta disponible en esta ficha; debe consultarse la model card de microsoft/Phi-4-reasoning.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos de lenguaje generativos; conviene validar salidas en produccion.
- Compatibilidad limitada: el paquete emplea la biblioteca MLX y esta orientado exclusivamente a Apple Silicon; no se indica soporte para CUDA ni para otros runtimes.
- Restriccion de memoria: con 24 GB de memoria unificada el contexto util queda limitado a 8K; para 32K se necesitan al menos 36 GB.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero la model card no detalla condiciones adicionales del modelo base; conviene verificar la licencia de microsoft/Phi-4-reasoning antes de un despliegue comercial.
- El recuento de parametros aparece como no verificado en la metadata del repositorio, por lo que no debe usarse para dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo

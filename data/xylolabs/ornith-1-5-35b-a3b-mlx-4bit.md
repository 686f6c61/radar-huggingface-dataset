# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base sigue una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `qwen3_5_moe`, con un total de 35B parametros y aproximadamente 3B parametros activos por token, lo que lo situa en la categoria de modelos MoE de activacion dispersa.

El problema que resuelve esta variante concreta es el de permitir ejecutar un modelo de 35B parametros en equipos Apple con memoria unificada relativamente modestos: la cuantizacion 4-bit reduce el peso de los ficheros a 21,39 GB, lo que permite cargarlo en MacBook Pro de 36 GB en adelante con una ventana de contexto de 32K. Xylolabs aplica una estrategia de cuantizacion mixta (4, 6 y 8 bits con affine g=64 y normas/escalas/sesgos en BF16) optimizada con el metodo OBS para minimizar la divergencia respecto al modelo de referencia en BF16.

La relevancia de esta ficha es practica: documenta una opcion de despliegue local en macOS para un modelo MoE de tamano medio, con datos de fidelidad de cuantizacion medidos (KL y top-1) frente al original. La licencia es MIT tanto en el modelo base como en la cuantizacion, lo que facilita su uso comercial, aunque no se dispone de informacion publicada sobre el dataset de entrenamiento, los idiomas soportados ni los benchmarks de capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), identificada como `qwen3_5_moe` en los metadatos |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos (affine g=64), normas/escalas/sesgos en BF16; existe una variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 21,39 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B (revision `10fbf86f`) |
| Fecha de creacion | 3 de diciembre de 2026 |
| Ultima actualizacion | 14 de diciembre de 2026 |
| Descargas | 169 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer, segun la etiqueta `qwen3_5_moe` de los metadatos, con 35B parametros totales y aproximadamente 3B activos por token. No se dispone de informacion publicada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones de atencion o decodificacion especulativa.

La contribucion tecnica documentada corresponde a la cuantizacion: Xylolabs aplica una estrategia de precision mixta (4, 6 y 8 bits) con agrupacion affine de tamano 64, manteniendo normas, escalas y sesgos en BF16, y optimiza los pesos cuantizados mediante el metodo OBS (Optimal Brain Surgeon) para reducir el error respecto al modelo de referencia en BF16. La model card reporta la fidelidad de esta cuantizacion frente al original mediante divergencia KL y acuerdo top-1 en WikiText-2 y en prosa reservada, con los valores que se recogen en la seccion de benchmarks.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: no se detalla en la informacion disponible; el modelo base no publica una evaluacion de capacidades en la documentacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX con ventana de contexto de 32K.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede mantener conversaciones multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Procesamiento de documentos largos en local: con 32K tokens de contexto y 21,39 GB de pesos, permite resumir o extraer informacion de contratos, informes o articulos extensos en un Mac Studio de 64 GB o superior.
- Prototipado de aplicaciones de IA generativa en Apple Silicon: los desarrolladores pueden validar prompts, plantillas y flujos conversacionales con `mlx_lm.generate` antes de desplegar en infraestructura GPU, reduciendo el coste de iteracion.
- Generacion de codigo asistida en el editor: el modelo puede integrarse en herramientas locales de autocompletado o explicacion de codigo en macOS, aprovechando la inferencia en memoria unificada sin depender de la nube (las capacidades de codigo del modelo base no estan documentadas).
- Investigacion sobre cuantizacion: al publicar metricas de KL y top-1 frente al modelo BF16, esta variante sirve como referencia para estudiar el impacto de la cuantizacion mixta 4/6/8 bits en modelos MoE.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: con 128 GB o 256 GB de memoria unificada en Mac Studio, se puede servir el modelo a varios usuarios internos o ejecutar varias instancias para tareas de generacion por lotes.
- Evaluacion comparativa de modelos MoE: la pareja 4-bit y 8-bit del mismo autor permite medir el compromiso entre tamano (21,39 GB frente a 36,83 GB) y fidelidad de cuantizacion en un mismo hardware.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion frente al modelo de referencia en BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit (esta variante) | MLX 8-bit |
|---|---:|---:|
| Tamano | 21,39 GB | 36,83 GB |
| KL en WikiText-2 | 0,045142 | 0,02195993 |
| Top-1 en WikiText-2 | 91,28% | 93,79412% |
| KL en prosa reservada | 0,046868 | 0,01539031 |
| Top-1 en prosa reservada | 91,98% | 95,04902% |

No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB en MacBook Pro para cargar la cuantizacion 4-bit con 32K de contexto.
- Equipos compatibles segun la model card: MacBook Pro y Mac mini con 48 GB, MacBook Pro y Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon y no se documenta su uso en CUDA.
- Cabe en GPU de consumo: no disponible para GPU NVIDIA; en Apple Silicon requiere al menos 36 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---:|---:|---|---|
| Ornith-1.5-35B-A3B-MLX-4bit | 35B totales, ~3B activos | 32K | 21,39 GB | MIT | MLX safetensors |
| Ornith-1.5-35B-A3B-MLX-8bit | 35B totales, ~3B activos | 32K | 36,83 GB | MIT | MLX safetensors |
| Ornith-1.5-35B-A3B (base, BF16) | 35B totales, ~3B activos | no disponible | no disponible | MIT | safetensors |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad respecto al modelo BF16: 91,28% de acuerdo top-1 en WikiText-2 y 91,98% en prosa reservada, con divergencia KL de aproximadamente 0,045 en ambos conjuntos.
- El recuento de parametros (35B totales, ~3B activos) procede del nombre del modelo y no ha sido verificado por el autor; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla de los 32K declarados.
- El modelo base no publica benchmarks de capacidades, por lo que no es posible evaluar su rendimiento en razonamiento, codigo o matematicas a partir de la documentacion disponible.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B antes de un despliegue en produccion.
- El modelo tiene 169 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md, dentro del repositorio del modelo): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md

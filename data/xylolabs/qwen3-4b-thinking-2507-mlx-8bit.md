# Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3 de Alibaba, en su variante "Thinking" de julio de 2025, orientada a razonamiento explicito con etiquetas think antes de emitir la respuesta final. Esta version cuantizada esta pensada especificamente para ejecutarse en Apple Silicon mediante el framework MLX, lo que permite desplegar un modelo de 4.022 millones de parametros en equipos con memoria unificada desde 16 GB.

La publicacion incluye una calibracion de cuantizacion afin de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16, y reporta una divergencia KL media de 0,001233 frente a la referencia BF16 en WikiText-2, con un 98,00% de coincidencia top-1. Estos numeros indican una degradacion muy baja respecto al modelo original, lo que hace que esta variante sea adecuada para tareas de razonamiento donde la fidelidad numerica importa.

El modelo es relevante porque ofrece una via practica para ejecutar localmente un LLM de razonamiento con ventana de contexto de 32K en portatiles y equipos de sobremesa de Apple, sin necesidad de GPUs dedicadas ni de servicios en la nube. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), variante Thinking; cuantizacion MLX 8-bit afin (grupo 64) con normas, escalas y sesgos en BF16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun la model card, en todos los perfiles de hardware listados) |
| Tipos de cuantizacion | 8 bits (esta publicacion); existe una variante hermana de 4 bits con calibracion OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano del repo 4,3 GB; pesos de 8 bits de 4,27 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Qwen3, en su variante Thinking-2507, que incorpora un modo de razonamiento con etiquetas think generadas antes de la respuesta final. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato MLX con precision de 8 bits, usando cuantizacion afin con tamano de grupo 64 y manteniendo normas, escalas y sesgos en BF16 para preservar la estabilidad numerica.

La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original Qwen/Qwen3-4B-Thinking-2507 y no se reproduce aqui. La innovacion tecnica destacable de esta publicacion es la evaluacion de fidelidad: se reportan divergencia KL media y coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida introducida por la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo Thinking, con etiquetas think antes de la respuesta final.
- Razonamiento matematico y logico, heredado del modelo base Qwen3-4B-Thinking-2507.
- Generacion de codigo, segun las capacidades del modelo base.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Ventana de contexto de 32K tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Soporte de agentes y razonamiento multi-paso: el modo Thinking facilita cadenas de razonamiento, aunque no se documenta integracion de agentes especifica.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB para resolver problemas de logica y matematicas sin conexion, aprovechando la ventana de 32K y la baja degradacion de la cuantizacion de 8 bits.
- Asistente de programacion en el portatil: integrar el modelo en editores o terminales mediante MLX para autocompletar y explicar codigo, con contexto suficiente para incluir varios ficheros en la ventana de 32K.
- Analisis de documentos largos: procesar informes, articulos o contratos de hasta 32K tokens en local, resumiendo y extrayendo conclusiones con el modo Thinking para mejorar la coherencia.
- Prototipado de agentes: usar el modelo como motor de razonamiento en pipelines de agentes que corren en Apple Silicon, aprovechando la coincidencia top-1 del 98% frente a BF16 para mantener la fiabilidad de las decisiones.
- Educacion y tutoria: desplegar un tutor que explique paso a paso problemas de matematicas o fisica, donde el razonamiento explicito con etiquetas think ayuda a auditar el proceso.
- Investigacion en cuantizacion: servir como referencia practica para estudiar el impacto de la cuantizacion de 8 bits frente a 4 bits, comparando las metricas KL y top-1 publicadas con la variante hermana de 4 bits.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, es apto para datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si se publican metricas de fidelidad de cuantizacion:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 4,27 GB | 2,32 GB |
| WikiText-2 KL media | 0,001233 | 0,054477 |
| WikiText-2 top-1 | 98,00% | 88,30% |
| Held-out KL media | 0,001450 | 0,057687 |
| Held-out top-1 | 98,21% | 89,01% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,27 GB de pesos en 8 bits; con overhead de ejecucion y cache KV para 32K de contexto, la model card indica que encaja en equipos desde 16 GB de memoria unificada.
- Equipos recomendados segun la model card: MacBook Air y Mac mini de 16 GB (contexto 32K), MacBook Pro y Mac mini de 24, 36 y 48 GB, MacBook Pro y Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- GPU dedicadas: no aplica; el formato MLX esta disenado para Apple Silicon. No se documenta soporte para GPUs NVIDIA o AMD en esta publicacion.
- Cabe en consumer hardware: si, en cualquier Mac con Apple Silicon y al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4,02B | 32K | MLX 8-bit | Apache 2.0 | KL 0,001233 en WikiText-2; 98,00% top-1 |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4,02B | 32K | MLX 4-bit (OBS) | Apache 2.0 | 2,32 GB; KL 0,054477; 88,30% top-1 |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4,02B | 32K | safetensors BF16 | Apache 2.0 | Referencia de fidelidad para ambas cuantizaciones |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una degradacion medible aunque baja: KL media de 0,001233 y 98,00% de coincidencia top-1 frente a BF16 en WikiText-2; en dominios distintos al corpus de evaluacion el impacto podria ser mayor.
- El formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconvertir los pesos.
- No se documentan los idiomas soportados; el comportamiento multilingue depende del modelo base y no esta verificado en esta publicacion.
- El modo Thinking genera cadenas de razonamiento largas, lo que aumenta la latencia y el consumo de tokens frente a un modelo sin modo de razonamiento.
- Riesgo de alucinacion inherente a los LLM de 4B parametros; no se han publicado evaluaciones de factualidad en esta publicacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan del modelo base Qwen3.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-4B-Thinking-2507 por si anaden restricciones adicionales.
- La model card no documenta soporte de tool calling ni de agentes; verificar empiricamente antes de usarlo en produccion para esos fines.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante hermana de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo Qwen2.5-7B-Instruct de Qwen (Alibaba). El modelo base es un transformer de 7.000 millones de parametros afinado para instrucciones, con soporte de tool calling y contexto largo, que Xylolabs ha redistribuido en un formato optimizado para Apple Silicon mediante la libreria MLX.

La cuantizacion emplea precision mixta 4-bit/6-bit/8-bit con esquema OBS (Optimal Brain Surgeon), grupos de cuantizacion de tamano 64 y normas, escalas y sesgos en BF16. Segun la model card, frente a la referencia BF16 obtiene una divergencia KL media de 0,03684 y un acuerdo top-1 del 91,01 % en WikiText-2; el repositorio ocupa 4,4 GB, lo que permite ejecutarlo en Macs con 16 GB de memoria unificada con una ventana de 32K.

Su relevancia practica esta en el ecosistema Apple: es una via para ejecutar un modelo de clase 7B cuantizado a 4 bits en hardware consumer (MacBook Air, Mac mini), con instrucciones de uso directas en `mlx-lm` y una alternativa 8-bit equivalente en el mismo repositorio del autor para mayor fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del ID indica un modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con precision mixta 4-bit/6-bit/8-bit, esquema OBS, affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen2.5-7B-Instruct (revision `a09a3545`). La arquitectura subyacente es un transformer decoder-only con atencion completa y ventana de contexto de 32K segun la model card; el ajuste para instrucciones, tool calling y datos de entrenamiento proceden del modelo base de Qwen y no se detallan en esta ficha.

La aportacion de Xylolabs es el proceso de cuantizacion: precision mixta 4/6/8 bits con seleccion OBS y parametros de grupo de 64, manteniendo normas, escalas y sesgos en BF16. La model card reporta los errores de cuantizacion con dos metricas contra la referencia BF16: KL medio y acuerdo top-1 sobre WikiText-2 y sobre texto de prosa reservado. El repo incluye ademas una variante 8-bit del mismo autor con 8,09 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiquetado como `conversational`).
- Razonamiento y resolucion de tareas instruidas, heredados de Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling (propio del modelo base).
- Capacidades de codigo y matematicas propias del modelo base Qwen2.5-7B-Instruct.
- Ventana de contexto de 32K para prompts largos y documentos extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se acreditan en esta model card capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Air de 16 GB para un chatbot de uso personal con contexto de 32K, sin depender de la nube.
- Generacion de codigo en editor o CLI: integrar el modelo en herramientas de desarrollo que consuman una API compatible con OpenAI servida por `mlx-lm`, aprovechando tool calling del modelo base.
- Resumen y analisis de documentos largos: procesar contratos, informes o documentacion tecnica de hasta 32K tokens en local, algo viable con 4,39 GB de pesos.
- Automatizacion de tareas con agentes: usar el servidor local de `mlx-lm` como backend de agentes que ejecutan llamadas a herramientas, manteniendo los datos en el equipo.
- Prototipado de investigacion: evaluar cambios de prompts, decodificacion o cuantizacion en Apple Silicon con una referencia 4-bit conocida y una 8-bit comparable del mismo autor.
- Educacion y demostraciones offline: desplegar un asistente conversacional en aula o taller sin conexion, sobre Macs con 16-24 GB de memoria unificada.
- Base para fine-tuning ligero en MLX: partir de pesos 4-bit para experimentos LoRA en local, verificando antes la perdida de calidad con las metricas KL y top-1 reportadas.

## Benchmarks y rendimiento

| Metrica | Xylolabs MLX 4-bit OBS (4,39 GB) | Xylolabs MLX 8-bit (8,09 GB) |
|---|---:|---:|
| KL WikiText-2 | 0,03684 | 0,00139 |
| Top-1 WikiText-2 | 91,01 % | 97,76 % |
| KL held-out | 0,02360 | 0,00110 |
| Top-1 held-out | 92,93 % | 98,23 % |

Estas cifras miden fidelidad respecto a la referencia BF16 del modelo base, no rendimiento en tareas. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Pesos: 4,39 GB en 4-bit; 8,09 GB para la variante 8-bit del mismo autor.
- Memoria unificada: la model card indica que el 4-bit cabe con contexto de 32K desde 16 GB (MacBook Air / Mac mini), y lista configuraciones de 24, 36, 48, 64, 128 y 256 GB.
- GPU/SoC: hardware Apple Silicon; requiere el framework MLX, por lo que no se ejecuta en GPUs NVIDIA ni en Linux/Windows con CUDA.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, y el servidor incluido en la libreria).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No cabe en GPUs consumer tipo RTX 4090 por incompatibilidad de framework, no por tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | Base 7B (cuantizado 4-bit) | 32K | MLX / Apple Silicon | Apache 2.0 | Disponible |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | Base 7B (cuantizado 8-bit) | 32K | MLX / Apple Silicon | Apache 2.0 | Disponible |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | No disponible en esta ficha | safetensors / transformers | Apache 2.0 | Disponible |
| Cuantizaciones GGUF de Qwen2.5-7B-Instruct (llama.cpp, Ollama) | 7B | No disponible en esta ficha | GGUF / llama.cpp | Apache 2.0 | Disponible (no listadas en la model card) |

Rendimiento comparativo en tareas: no disponible; solo la tabla de KL/top-1 frente a BF16 del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida medible: 91,01 % de acuerdo top-1 y KL de 0,03684 en WikiText-2; para tareas sensibles, la variante 8-bit reduce el error en mas de un orden de magnitud.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B-Instruct; no se documentan evaluaciones de seguridad en esta model card.
- Restriccion de plataforma: solo funciona con MLX en Apple Silicon; no es portable a CUDA ni a servicios de inferencia en cloud Linux.
- Idiomas soportados no declarados en la ficha del modelo; validar antes de usar en castellano en produccion.
- El repositorio tiene 354 descargas y 0 likes; es un artefacto reciente (creado el 2026-12-03) sin validacion comunitaria amplia.
- El recuento de parametros no esta verificado en los metadatos; no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq

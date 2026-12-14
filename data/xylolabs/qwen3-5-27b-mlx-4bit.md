# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Qwen3.5-27B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base pertenece a la familia Qwen3.5 de Alibaba, y esta version comprime los pesos a 15,49 GB combinando precisiones de 4, 6 y 8 bits con un esquema de cuantizacion afin por grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16.

El objetivo de esta publicacion es doble: reducir el peso del modelo hasta hacerlo viable en equipos con memoria unificada de 24 GB (MacBook Pro, Mac mini) y ofrecer una alternativa de 4 bits que conserve la mayor fidelidad posible respecto a la referencia BF16. Segun los datos del autor, la cuantizacion logra una divergencia KL media de 0,0212 sobre WikiText-2 y un 94,28 % de coincidencia top-1, frente al 98,40 % de la variante de 8 bits.

Es relevante para desarrolladores que quieran desplegar un modelo de 27B en local sobre macOS sin GPU dedicada, con licencia Apache 2.0 y compatibilidad directa con `mlx_lm`. La informacion disponible no detalla la arquitectura interna del modelo base ni su ventana de contexto nativa completa; los datos de contexto que se ofrecen corresponden a la tabla de compatibilidad de hardware del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 27B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K segun hardware (8K en equipos de 24 GB) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixed affine, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 15,5 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-27B (commit `81a287ca`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-27B, un transformer de la familia Qwen3.5 de Alibaba. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion del modelo original.

La contribucion tecnica de esta publicacion es la cuantizacion: Xylolabs aplica un esquema mixto de precisiones (4, 6 y 8 bits) con cuantizacion afin por grupos de 64 elementos, manteniendo en BF16 las normas, escalas y sesgos. Segun el autor, esta estrategia (denominada "OBS" en la tabla de precision) reduce el tamano a 15,49 GB con una divergencia KL de 0,021178 en WikiText-2 y 0,022542 en prosa reservada, y una coincidencia top-1 del 94,28 % y 94,14 % respectivamente. La variante de 8 bits, de 28,58 GB, alcanza una KL de 0,003420 y un top-1 del 98,40 % en WikiText-2. El repositorio incluye un BENCHMARKS.md con todas las comparaciones.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-27B, aunque la informacion disponible no las detalla explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno en un MacBook Pro o Mac mini con 24 GB de memoria unificada, usando un contexto de 8K, sin depender de servicios en la nube.
- Generacion de texto y redaccion asistida en equipos de desarrollo: con 32K de contexto en equipos de 36 GB o mas, se puede usar para resumir documentos largos, reescribir borradores o generar documentacion tecnica a partir de especificaciones extensas.
- Prototipado de aplicaciones de IA en Apple Silicon: al ejecutarse con `mlx_lm.generate`, sirve para validar pipelines de generacion de texto y conversacional en local antes de migrar a infraestructura de servidor.
- Analisis de codigo y asistencia a la programacion en local: un modelo de 27B con cuantizacion de 4 bits permite autocompletado, explicacion de fragmentos y generacion de tests en un entorno de escritorio, manteniendo el codigo dentro del equipo.
- Investigacion sobre cuantizacion: el repositorio incluye metricas de divergencia KL y coincidencia top-1 frente a BF16, lo que lo convierte en un caso de estudio util para evaluar el impacto de esquemas mixtos 4/6/8 bits en modelos de 27B.
- Despliegue en estaciones de trabajo Mac Studio: con 64 GB o mas de memoria unificada se puede mantener el modelo cargado a 32K de contexto y atender peticiones concurrentes ligeras en un entorno de oficina o laboratorio.
- Evaluacion comparativa de fidelidad: la pareja 4-bit / 8-bit del mismo autor permite medir el compromiso entre tamano (15,49 GB frente a 28,58 GB) y fidelidad (94,28 % frente a 98,40 % de top-1) en cargas reales.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit (15,49 GB) | MLX 8-bit (28,58 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,021178 | 0,003420 |
| WikiText-2 top-1 | 94,28 % | 98,40 % |
| Held-out KL | 0,022542 | 0,000993 |
| Held-out top-1 | 94,14 % | 98,67 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,5 GB; el autor indica que cabe en equipos con 24 GB de memoria unificada con contexto de 8K.
- Equipos recomendados por el autor:
  - MacBook Pro / Mac mini con 24 GB: contexto de 8K.
  - MacBook Pro con 36 GB, MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. No se proporcionan datos para GPU NVIDIA.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-4bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (sin verificar) | hasta 32K segun hardware | 15,49 GB | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (sin verificar) | no disponible | 28,58 GB | apache-2.0 | MLX safetensors |
| Qwen/Qwen3.5-27B (BF16) | 27B (sin verificar) | no disponible | no disponible | apache-2.0 (heredada) | safetensors |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; la informacion disponible no incluye datos de otros modelos de tamano o categoria similares.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de fidelidad: un 94,28 % de coincidencia top-1 frente a BF16 implica que aproximadamente 1 de cada 17 tokens predichos difiere del modelo de referencia, lo que puede acumularse en generaciones largas.
- La ventana de contexto queda limitada a 8K en equipos de 24 GB de memoria unificada, por debajo de los 32K que admite en configuraciones superiores.
- El modelo solo es ejecutable en Apple Silicon mediante MLX; no es compatible con CUDA, vLLM ni llama.cpp segun la informacion disponible.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- El recuento de parametros (27B) no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de memoria.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-27B por si el autor original anade restricciones adicionales.
- El modelo tiene un historial muy limitado (131 descargas, 0 likes, creado en diciembre de 2026), sin validacion independiente de las metricas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq

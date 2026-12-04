# netprojects/Inkling-2-Mini-LayerFit-MLX-3bit

## Resumen

Inkling 2 Mini LayerFit MLX 3bit es una cuantizacion del modelo multimodal Inkling 2 Mini de Thinking Machines, adaptada especificamente para su ejecucion en Apple Silicon mediante el framework MLX. El modelo original es un mixture-of-experts (MoE) con bucle de capas que totaliza 26.400 millones de parametros, de los cuales aproximadamente 3.400 millones se activan por token, con capacidad de entrada de texto e imagen y una ventana de contexto de hasta 1 millon de tokens.

La aportacion principal de esta version, desarrollada por netprojects, es la aplicacion de LayerFit, una busqueda de receta de cuantizacion por capas que asigna a cada grupo de capas su propio formato y numero de bits en funcion de como afecta cada eleccion a la salida del modelo. El resultado es un build de 14,1 GB que, segun el autor, se mantiene mas cerca del modelo original que una cuantizacion estandar de 3 bits del mismo tamano (KL media de 0,0157 frente a 0,0424).

El interes de esta ficha radica en que permite ejecutar un MoE multimodal de 26.400 millones de parametros en Macs de 32 GB de memoria unificada, un escenario historicamente reservado a hardware de datacenter. Incluye el encoder de vision, el draft de decodificacion especulativa DSpark y compatibilidad con tool calling de estilo OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped mixture-of-experts), multimodal texto-imagen |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | Aproximadamente 3,4 B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | 3 bits LayerFit mixto (expertos NVFP4 nativos en capas 0-17, 3-bit affine grupo 64/128, atencion 5/6/8 bits, embeddings y salida 5 bits, vision 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` para el draft DSpark |
| Tamano del repo | 57,0 GB; build descargable de 14,1 GB mas 0,64 GB de draft |
| Capas | 24 capas, de las cuales las doce centrales se ejecutan tres veces (48 pasadas por token) |
| Libreria | mlx (compatible con mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con bucle: de las 24 capas totales, las doce centrales se recorren tres veces, lo que resulta en 48 pasadas de capa por token. Solo se activan aproximadamente 3.400 millones de parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. Incorpora un encoder de vision para entrada de imagen y un modulo de decodificacion especulativa DSpark (draft de 0,64 GB empaquetado como `mtp.safetensors`), que acelera la generacion al proponer tokens que el modelo principal verifica.

Esta version concreta no reentrena el modelo: parte de la revision `6e7c824` del repositorio original de Thinking Machines y aplica una receta de cuantizacion por capas obtenida mediante la busqueda LayerFit v0.7. Los expertos enrutados de las capas 0-17 se conservan en formato NVFP4 nativo de MLX, byte a byte identicos a los publicados (salvo las proyecciones gate y down de la capa 14 y la proyeccion up de la capa 15, en 3 bits affine con grupo 64); en las capas 18-23 pasan a 3 bits affine con grupo 128. La atencion usa 8 bits en las capas 6, 8 y 12, 5 bits en las capas 19-22 y 6 bits en el resto. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1 millon de tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias al encoder de vision incluido.
- Tool calling con formato compatible con la API de OpenAI, gestionado mediante la libreria `inkling2-mlx`.
- Razonamiento multi-paso y flujos de agente, apoyados por la decodificacion especulativa DSpark.
- Ejecucion local en Apple Silicon mediante MLX, con integracion en LM Studio.
- Cuantizacion mixta que preserva los expertos NVFP4 originales en las capas bajas para reducir la perdida de calidad.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar y revisar codigo en un entorno sin conexion, aprovechando el tool calling compatible con OpenAI para integrarse en editores y scripts de CI/CD.
- Analisis de documentos largos con imagenes: gracias al contexto de 1 millon de tokens y al encoder de vision, permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Atencion al cliente automatizada en local: conversaciones multi-turno con historial largo sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes autonomos: el soporte de razonamiento multi-paso y tool calling permite construir agentes que consultan APIs o ejecutan comandos en la maquina del desarrollador.
- Investigacion sobre cuantizacion: el repositorio incluye `quant-recipe.json` y metricas de KL, lo que lo convierte en un caso de estudio para evaluar tecnicas de cuantizacion por capas.
- Extraccion de informacion de imagenes y texto: el pipeline image-text-to-text permite tareas de OCR asistido, descripcion de capturas o respuesta a preguntas sobre documentos escaneados.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: un Mac de 32 GB puede servir un MoE de 26,4 B con contexto largo sin GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles corresponden a las comprobaciones del autor de la cuantizacion, no a benchmarks estandar del modelo base. Se comparan los distintos builds contra la implementacion en Transformers de Thinking Machines ejecutada sobre los pesos originales.

| Build | Tamano | Mismo siguiente token que el codigo original | KL vs codigo original | GSM8K (50 preguntas) | Memoria pico con prompt de 8K |
|---|---|---|---|---|---|
| MLX-4-8bit (menor error) | 19,5 GB + 0,64 GB | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3bit (este build) | 14,1 GB + 0,64 GB | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2.5bit | 10,8 GB + 0,64 GB | 91,0 % | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2bit | 9,5 GB + 0,64 GB | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| LayerFit 4bit | 16,5 GB + 0,64 GB | 98,6 % | 0,0023 | 48/50 | 23,6 GB |

Comparacion de la receta LayerFit frente a una cuantizacion estandar de 3 bits al mismo tamano (14,1 GB):

| Variante | Mismo siguiente token | KL vs codigo original |
|---|---|---|
| 3-bit estandar | 95,5 % | 0,0424 |
| LayerFit 3-bit | 95,9 % | 0,0157 (63 % menor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 14,1 GB de pesos mas 0,64 GB de draft; memoria pico de 21,4 GB con un prompt de 8.000 tokens.
- Equipo objetivo: Mac con 32 GB de memoria unificada; el autor indica que el build encaja tambien en Macs de 32 y 48 GB como opcion mas rapida frente al de 4 bits.
- GPU dedicadas: no aplica; el modelo esta empaquetado para MLX y Apple Silicon. No se ha validado en A100, H100 ni RTX 4090.
- Opciones de despliegue: mlx-vlm (rama main y siguiente release), LM Studio y la libreria `inkling2-mlx` para tool calling.
- Ajuste recomendado en Macs de 32 GB: cerrar aplicaciones y elevar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (se restablece al reiniciar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini LayerFit MLX 3bit | 26,4 B | ~3,4 B | 1 M tokens | Apache 2.0 | MLX, Apple Silicon |
| Inkling 2 Mini (original) | 26,4 B | ~3,4 B | 1 M tokens | Apache 2.0 | Transformers, pesos originales |
| Inkling 2 Mini MLX 4/8bit | 26,4 B | ~3,4 B | 1 M tokens | Apache 2.0 | MLX, 64 GB o mas |
| Inkling 2 Mini LayerFit MLX 2bit | 26,4 B | ~3,4 B | 1 M tokens | Apache 2.0 | MLX, 16 GB (ajustado) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce desviacion respecto al modelo original: solo el 95,9 % de los siguientes tokens coinciden con la implementacion de referencia y la KL media es de 0,0157.
- El rendimiento en tareas distintas de GSM8K no esta documentado; la evaluacion con 50 preguntas es una muestra pequena.
- El modelo esta disenado y empaquetado para MLX en Apple Silicon; no es directamente portable a CUDA ni a otros runtimes sin conversion adicional.
- En Macs de 32 GB es necesario limitar el prompt a unos miles de tokens y cerrar aplicaciones para evitar presion de memoria; el contexto de 1 millon de tokens no es practico en ese hardware.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion.
- El repositorio fue reemplazado el 29 de noviembre de 2026 por un nuevo build LayerFit v0.7 al mismo tamano; conviene fijar la revision al desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit 4bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build LayerFit 2.5bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build LayerFit 2bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build MLX 4/8bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Libreria de tool calling: https://github.com/internet-projects/inkling2-mlx
- Otros modelos del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

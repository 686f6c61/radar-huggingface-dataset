# OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit es un modelo de generacion de codigo especializado en autocompletado *fill-in-the-middle* (FIM) para TypeScript y TSX, desarrollado por OpenInline sobre la base de Qwen2.5-Coder-1.5B. Se distribuye como un checkpoint cuantizado a 8 bits en formato MLX, pensado para inferencia local en Apple Silicon, con pesos afines (affine) de 8 bits agrupados en bloques de 64.

El modelo resuelve un problema muy concreto: la completitud inline en editores como VS Code, donde el usuario situa el cursor en mitad de un fichero y el modelo debe insertar el fragmento correcto usando los marcadores FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). Incluye un LoRA ya fusionado en los pesos, entrenado sobre el dataset OpenInline/OpenInline-FIM, y se acompaña de una extension de VS Code (OpenInline) y de un servidor local (oMLX) para que las peticiones no salgan de la maquina.

Su relevancia radica en que ofrece una alternativa de autocompletado privada y sin suscripcion, con un peso de 1,64 GB que cabe comodamente en memoria unificada de un Mac moderno, y con evaluaciones propias publicadas (OpenInline Quality Score) frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.5B (segun nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (pesos afines en grupos de 64); existe tambien variante MLX-4bit y GGUF del mismo autor |
| Idiomas soportados | no disponible (orientado a codigo TypeScript/TSX; el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); un unico fichero `model.safetensors` de 1,64 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2, y ha sido ajustado mediante LoRA sobre el dataset OpenInline/OpenInline-FIM para la tarea de fill-in-the-middle en TypeScript y TSX. El adaptador LoRA esta fusionado en los pesos del checkpoint BF16 (OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16), y este checkpoint MLX-8bit es una cuantizacion de ese BF16 con pesos afines de 8 bits en grupos de 64, orientada a Apple Silicon mediante la libreria `mlx-lm`.

El entrenamiento se centra en el formato FIM nativo de Qwen: el prompt se construye concatenando prefijo, sufijo y la marca de middle, de modo que el modelo genera unicamente el fragmento intermedio. La model card documenta una comparacion de desarrollo sobre 2.256 casos de TypeScript y TSX con la metrica OpenInline Quality Score (OQS, escala 0-100), donde la version TypeScript v0.1.0 obtiene 51,3 frente a 42,9 del Qwen2.5-Coder Base; en un panel fresco independiente la mejora ponderada fue de 5,96 puntos (intervalo de confianza del 95%: 2,32 a 10,01). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de codigo TypeScript y TSX en modo fill-in-the-middle usando los marcadores FIM de Qwen.
- Autocompletado inline en editor con filtros propios de OpenInline (inserciones naturales, hechos soportados, sustitucion de identificadores existentes).
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`), aunque el ajuste esta orientado a FIM.
- Inferencia local en Apple Silicon mediante MLX, con decodificacion en streaming.
- Integracion con la extension OpenInline para VS Code a traves de un servidor local compatible con `/v1` y plantilla `qwen`.
- Soporte de cuantizacion adicional del mismo autor en 4 bits MLX y GGUF.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado inline en VS Code: el modelo recibe el prefijo y el sufijo del fichero con los marcadores FIM y devuelve el fragmento intermedio; encaja en el flujo de edicion porque la extension OpenInline aplica filtros que descartan inserciones invalidas y el modelo esta entrenado especificamente para ese formato.
- Generacion de codigo TypeScript en pipelines de desarrollo: al estar ajustado a TS/TSX y ser ligero (1,64 GB), puede servir como completador en tareas de relleno de funciones, handlers o tipos en repositorios con CI que requieran inferencia local sin salida a la nube.
- Privacidad de codigo en entornos regulados: el despliegue con oMLX en local mantiene las peticiones en la maquina del desarrollador, lo que resulta adecuado cuando el codigo no puede enviarse a servicios externos.
- Prototipado en portatiles Apple Silicon: con 8 bits MLX el modelo cabe en memoria unificada de equipos consumer, permitiendo experimentar con FIM sin GPU dedicada.
- Evaluacion de modelos de codigo: el autor publica un conjunto de pruebas (720 prompts por build) y la metrica OQS, util para comparar checkpoints del mismo autor (Base, MLX-8bit, MLX-4bit, GGUF) en un entorno reproducible.
- Integracion en herramientas de edicion propias: el modelo expone una API de generacion de texto estandar y puede conectarse a servidores compatibles con OpenAI (`/v1`) mediante la plantilla `qwen`, lo que facilita incorporarlo a editores o IDEs distintos de VS Code.
- Relleno de fragmentos en ficheros TSX: al cubrir TSX, sirve para completar componentes React en posiciones intermedias del fichero, no solo al final.

## Benchmarks y rendimiento

Comprobaciones de formato por build (720 prompts por build, filtros del editor OpenInline, MLX con precision equivalente). Las columnas indican aciertos exactos de insercion visible y paradas correctas:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 58 | 24 | 66 | 40 | 0 |
| MLX-8bit | 79 | 50 | 91 | 33 | 4 |

Comparacion de desarrollo con OpenInline Quality Score (2.256 casos de TypeScript y TSX; OQS-250 solo acredita decisiones correctas completadas en menos de 250 ms):

| Modelo | OQS | OQS-250 |
| --- | ---: | ---: |
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| TypeScript v0.1.0 | 51,3 | 51,3 |

Nota de la model card: el decodificador en streaming de MLX omitio en algunas pruebas un espacio inicial; los aciertos naturales fueron 79/240 tanto en el stream original como tras restaurar el espacio en replay. La comparativa se realizo con oMLX 0.8.5 y OpenInline 0.11.0 en un Mac Studio, y los casos de desarrollo contribuyeron a la seleccion de checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos ocupa 1,64 GB; en Apple Silicon con memoria unificada se necesita ademas overhead de contexto y runtime, por lo que un Mac con 8 GB o mas deberia poder cargarlo, aunque no se publica una cifra oficial de memoria total.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no hay soporte documentado para CUDA en esta variante concreta.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama consumer; para GPUs NVIDIA habria que usar la variante GGUF del mismo autor.
- Opciones de despliegue: `mlx-lm` (libreria declarada), servidor oMLX con endpoint `/v1`, y la variante GGUF para llama.cpp/Ollama si se requiere otro runtime.
- Latencia y throughput: no se publican cifras de tokens por segundo; la metrica OQS-250 implica que las decisiones correctas se completan en menos de 250 ms en el entorno de pruebas del autor (Mac Studio con oMLX 0.8.5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 1.5B MLX-8bit | 1.5B | no disponible | OQS 51,3 (dev, 2.256 casos) | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-Coder Base 1.5B | 1.5B | no disponible | OQS 42,9 (dev) | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 1.5B BF16 | 1.5B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 1.5B MLX-4bit | 1.5B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 1.5B GGUF | 1.5B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion en hechos no disponibles: la model card advierte que el modelo tiende a adivinar cuando falta informacion o esta aparece despues del cursor; en la prueba de "Missing" solo acierta 4 de 80.
- Regresion en identificadores existentes: en la columna "Existing name" el modelo MLX-8bit obtiene 33/48 frente a 40/48 del Base, es decir, empeora en ese aspecto.
- Puede devolver texto extra antes de un identificador ya existente, segun la advertencia del autor.
- En una comprobacion separada de transferencia JavaScript el modelo devolvio a veces un objeto en lugar de un literal.
- Problema conocido de espacios iniciales: el decodificador en streaming de MLX puede omitir un espacio inicial, por lo que conviene decodificar los IDs generados en conjunto.
- El modelo esta orientado a TypeScript y TSX; el rendimiento en otros lenguajes no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-Coder y conviene revisar las condiciones de la base.
- El recuento de parametros no esta verificado en la informacion disponible; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los datos de evaluacion provienen del propio autor y los casos de desarrollo participaron en la seleccion de checkpoint, por lo que pueden estar sesgados hacia ese panel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio con VS Code: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Especificacion de OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline

# OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16

## Resumen

OpenInline TypeScript FIM 1.5B BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B de Alibaba, especializado en autocompletado de código TypeScript y TSX mediante la tarea de fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que publica un conjunto de variantes del mismo ajuste en distintos formatos (LoRA, BF16 fusionado, MLX 8-bit, MLX 4-bit y GGUF) orientadas a servir completado inline desde editores como VS Code.

El modelo emplea la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parámetros en precisión BF16 y un archivo de pesos de 3,09 GB. Su propósito es resolver la latencia y la privacidad del autocompletado en el editor: al ejecutarse en local, las peticiones de completado no salen de la máquina y no requieren suscripción a un servicio en la nube. Se distribuye bajo licencia Apache 2.0.

La relevancia actual reside en que es un modelo pequeño (1,5B) optimizado para insertar código entre un prefijo y un sufijo delimitados por los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), con un ajuste LoRA fusionado en FP32 y redondeado una sola vez a BF16. El autor publica métricas propias de calidad de edición (OQS) y una comprobación de formato sobre 720 prompts, lo que permite evaluar el comportamiento antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, `Qwen2ForCausalLM`) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); el autor publica variantes MLX 8-bit, MLX 4-bit y GGUF |
| Idiomas soportados | no disponible (especializado en TypeScript/TSX) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 3,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parámetros. Sobre esa base se aplicó un ajuste LoRA orientado a fill-in-the-middle en TypeScript y TSX, entrenado con el dataset OpenInline/OpenInline-FIM. En esta variante BF16 el adaptador LoRA se fusionó en FP32 y se redondeó una única vez a BF16, de modo que el checkpoint es autónomo y no requiere cargar un adaptador separado.

El uso previsto es el formato FIM nativo de Qwen: se entrega el código anterior al cursor en `<|fim_prefix|>`, el código posterior en `<|fim_suffix|>` y se pide la continuación con `<|fim_middle|>`. El autor indica que debe desactivarse el formateo de chat y que el servidor debe aceptar prompts FIM sin procesar en `/v1/completions`. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto orientada a código, en concreto completado inline de TypeScript y TSX.
- Fill-in-the-middle (FIM): inserta código entre un prefijo y un sufijo dados, usando los marcadores nativos de Qwen.
- Autocompletado en editor: integración con la extensión OpenInline para VS Code mediante un servidor local compatible con `/v1/completions`.
- Parada correcta de la generación: el autor reporta métricas de "stops" correctos en su comprobación de formato.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el ajuste está especializado en TypeScript/TSX.

## Casos de uso

- Autocompletado inline en VS Code: el modelo recibe el prefijo y el sufijo del archivo TypeScript o TSX y devuelve la inserción en el cursor; al ejecutarse en local, el código no sale de la máquina y no hay coste por petición.
- Servidor de completado local para desarrolladores: desplegado con un servidor compatible con la API de OpenAI en `/v1/completions` y el template `qwen`, permite que la extensión OpenInline consuma el endpoint sin formateo de chat.
- Relleno de funciones y expresiones genéricas: el ejemplo del autor muestra la inserción de `map(row => row[key])` en una función genérica de TypeScript, un caso típico de FIM en código con tipos.
- Completado de código en entornos con requisitos de privacidad: al no depender de un servicio en la nube, encaja en equipos que no pueden enviar código propietario a terceros.
- Evaluación de calidad de edición en pipelines propios: el autor publica el OpenInline Quality Score (OQS) y un panel de comprobación de formato que puede replicarse para validar el modelo antes de adoptarlo.
- Prototipado y experimentación con FIM: al ser un checkpoint BF16 de 1,5B con `transformers`, sirve como base para comparar variantes (LoRA, MLX 8-bit, MLX 4-bit, GGUF) en el mismo ajuste.
- Generación de código TSX en componentes: el autor indica que, para TSX, debe configurarse además el modelo en "Model for typescriptreact" en la extensión.

## Benchmarks y rendimiento

El autor publica una comprobación de formato sobre 720 prompts por build, con filtros del editor OpenInline y MLX en precisión equivalente. Las columnas miden inserciones visibles exactas y paradas correctas:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 60 | 26 | 67 | 40 | 0 |
| BF16 | 82 | 48 | 91 | 36 | 4 |

El autor advierte de que el decodificador en streaming de MLX usado en estas comprobaciones omitió en ocasiones un espacio inicial; los aciertos exactos en "Natural" fueron 82/240 en el stream original y 82/240 tras restaurar un espacio verificado en la repetición.

Comparativa de desarrollo con el modelo base, en MLX 8-bit y sobre 2.256 casos de TypeScript y TSX:

| Modelo | OQS | OQS-250 |
| --- | ---: | ---: |
| Qwen2.5-Coder Base | 42.9 | 42.9 |
| TypeScript v0.1.0 | 51.3 | 51.3 |

El OpenInline Quality Score v0.1 (OQS) mide decisiones correctas del editor en una escala ponderada de 0 a 100; OQS-250 solo acredita decisiones completadas en 250 ms o menos. El autor señala que la variante TS2 mejoró las inserciones naturales y los hechos soportados en desarrollo, pero seguía adivinando con frecuencia cuando faltaba información; en un panel nuevo independiente la ganancia ponderada fue de 5,96 puntos (intervalo del 95 %: 2,32 a 10,01). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el archivo de pesos ocupa 3,09 GB, por lo que se necesita algo más de 3 GB de VRAM más la memoria de activaciones y caché KV (no cuantificada en la información disponible).
- Variantes cuantizadas publicadas por el autor: MLX 8-bit, MLX 4-bit y GGUF, que reducen el requisito de memoria respecto a BF16.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo cabe en GPU de consumo con suficiente VRAM, aunque el autor no publica una lista de GPU validadas.
- Opciones de despliegue: `transformers` con `Qwen2ForCausalLM` (ejemplo oficial en la model card), servidores compatibles con `/v1/completions` para la extensión OpenInline, y las variantes MLX (para Apple Silicon) y GGUF (para llama.cpp y similares).
- Latencia y throughput: el autor reporta que OQS-250 acredita decisiones en 250 ms o menos y que la comparativa se ejecutó con oMLX 0.8.5 y OpenInline 0.11.0 en un Mac Studio; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 1.5B BF16 | 1.543.714.304 | no disponible | OQS 51.3 en desarrollo (MLX 8-bit) | Apache 2.0 | Hugging Face, variantes LoRA/BF16/MLX/GGUF |
| Qwen2.5-Coder-1.5B (base) | 1.543.714.304 | no disponible | OQS 42.9 en desarrollo (MLX 8-bit) | Apache 2.0 | Hugging Face |
| Otras variantes OpenInline del mismo ajuste (LoRA, MLX 8-bit, MLX 4-bit, GGUF) | 1.543.714.304 | no disponible | mismas métricas de desarrollo; precisión distinta | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos de autocompletado de código de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de adivinación cuando falta información: el autor indica que el modelo "seguía adivinando con frecuencia cuando faltaba información" y que en la columna "Missing" solo acertó 4 de 80 casos.
- Errores de formato: en una comprobación separada de transferencia en JavaScript el modelo devolvió a veces un objeto en lugar de un literal, y puede añadir texto extra antes de un identificador existente.
- Dependencia del formato FIM: requiere los marcadores nativos de Qwen y desactivar el formateo de chat; un uso incorrecto del prompt degrada el resultado.
- Espacios e indentación: el autor advierte de que el decodificador en streaming de MLX omitió en ocasiones un espacio inicial y recomienda verificar la indentación con el runtime propio.
- Alcance limitado a TypeScript y TSX: no hay evidencia de buen rendimiento en otros lenguajes ni de capacidades multilingües.
- Longitud de contexto no disponible: no se publica la ventana de contexto efectiva del ajuste.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Métricas de desarrollo: el autor advierte de que los casos de desarrollo contribuyeron a la selección del checkpoint, por lo que las cifras de OQS pueden estar sesgadas al alza; la ganancia en un panel nuevo independiente fue de 5,96 puntos con intervalo de 2,32 a 10,01.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentación: https://docs.openinline.dev/
- Contrato de API para servidores compatibles: https://docs.openinline.dev/providers/compatible/#api-contract
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio en GitHub: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Documentación del OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16/blob/main/SHA256SUMS

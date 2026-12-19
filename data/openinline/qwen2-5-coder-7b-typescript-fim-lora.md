# OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA es un adaptador LoRA de PEFT (161,5 MB en safetensors) que se monta sobre el modelo base Qwen/Qwen2.5-Coder-7B sin modificarlo. Lo desarrolla OpenInline, un proyecto que publica una extension de VS Code para autocompletado de codigo en linea (inline completion) y que distribuye adaptadores especializados por lenguaje sobre una base compartida. El adaptador anade capacidad de fill-in-the-middle (FIM) especifica para TypeScript y TSX, usando los marcadores nativos de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).

El problema que resuelve es el autocompletado local de bajo coste: en lugar de desplegar un modelo distinto por lenguaje, se carga un unico Qwen2.5-Coder-7B y se activa o desactiva el adaptador segun el tipo de fichero. El autor reporta una mejora en su metrica interna OQS (OpenInline Quality Score) de 51,9 a 60,0 sobre 2.256 casos de desarrollo en TypeScript y TSX, y de 46,4 a 53,9 en la variante OQS-250, que solo puntua decisiones completadas en menos de 250 ms.

Es relevante para quien necesite autocompletado de codigo con privacidad total (inferencia local, sin servicio en la nube) y para quien quiera evaluar tecnicas de adaptacion LoRA por lenguaje sobre un modelo de codigo de 7B. El repositorio es de diciembre de 2026, tiene 0 descargas y 0 likes, y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2 (Qwen2ForCausalLM) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-Coder-7B tiene 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (BF16); el autor publica variantes del modelo completo en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponible (el adaptador se especializa en TypeScript y TSX) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, 161,5 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo completo. Se carga con `PeftModel.from_pretrained` sobre la revision fijada del modelo base Qwen/Qwen2.5-Coder-7B (`0396a76181e127dfc13e5c5ec48a8cee09938b02`), que el autor indica que debe permanecer sin modificar. El adaptador anade la habilidad FIM para TypeScript y TSX y puede desactivarse al cambiar de lenguaje, de modo que una misma base sirve para varios lenguajes con adaptadores separados.

El entrenamiento usa el dataset OpenInline/OpenInline-FIM, segun los metadatos de la model card. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. El prompt sigue el formato nativo de Qwen para FIM: `<|fim_prefix|>` + codigo previo al cursor + `<|fim_suffix|>` + codigo posterior + `<|fim_middle|>`, con `add_special_tokens=False` en la tokenizacion.

## Capacidades

- Autocompletado de codigo TypeScript y TSX en formato fill-in-the-middle con los marcadores nativos de Qwen.
- Generacion de texto y codigo como capacidad heredada del modelo base Qwen2.5-Coder-7B.
- Integracion en editor mediante la extension OpenInline para VS Code, con servidor local (`/v1`) y plantilla `qwen`.
- Seleccion de modelo por tipo de fichero: el autor documenta configurar un ID de modelo para `typescript` y otro para `typescriptreact`.
- Activacion y desactivacion del adaptador por lenguaje sobre una base compartida.
- Inferencia local sin servicio en la nube ni suscripcion, segun la documentacion del proyecto.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en VS Code para proyectos TypeScript: instalar la extension OpenInline, conectar el editor al endpoint `/v1` de un servidor local con la plantilla `qwen` y asignar el ID del modelo base en la configuracion de TypeScript. El adaptador se aplica a todas las peticiones de esa base.
- Autocompletado de componentes TSX/React: abrir un fichero `.tsx` y configurar el ID bajo `Model for typescriptreact`, aprovechando que el adaptador se entrena sobre TypeScript y TSX.
- Entornos con requisitos de privacidad: al ejecutarse contra un servidor local, el codigo fuente no sale de la maquina, lo que encaja en empresas con politicas de no enviar codigo a servicios externos.
- Servidor multilingue con una sola base: cargar Qwen2.5-Coder-7B una vez y activar o desactivar el adaptador TypeScript segun el lenguaje del fichero, reduciendo el coste de memoria frente a desplegar un modelo por lenguaje.
- Evaluacion de tecnicas LoRA por lenguaje: usar el adaptador como referencia reproducible (revision `v0.1.0`, checksums SHA256 publicados) para comparar calidad de FIM frente a la base sin adaptador con la metrica OQS.
- Integracion en pipelines de generacion de codigo asistida: llamar al endpoint con prompts FIM construidos manualmente para rellenar huecos en plantillas o fragmentos TypeScript, siempre que el caso no requiera informacion que aparezca despues del cursor.
- Despliegue en Apple silicon: el autor documenta adjuntar el adaptador en oMLX sobre una base Qwen2.5-Coder-7B de 8 bits y recargar el modelo, lo que permite ejecutar el autocompletado en portatiles Mac.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. La primera es una comparativa de desarrollo sobre 2.256 casos de TypeScript y TSX con base MLX de 8 bits:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 51,9 | 46,4 |
| TypeScript v0.1.0 | 60,0 | 53,9 |

OQS (OpenInline Quality Score v0.1) mide decisiones correctas del editor en una escala ponderada de 0 a 100; OQS-250 solo acredita decisiones completadas en menos de 250 ms.

La segunda es una comprobacion de formato con 720 prompts por build, pasados por los filtros del editor de OpenInline con base MLX de 8 bits, con y sin adaptador:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base | 77 | 42 | 69 | 38 | 0 |
| LoRA | 89 | 69 | 84 | 38 | 5 |

El autor advierte que el decodificador en streaming de MLX usado en estas comprobaciones omitio en ocasiones un espacio inicial; los empates exactos en la categoria Natural fueron 89/240 tanto en el stream original como tras restaurar un espacio verificado en la repeticion, y la tabla refleja el stream original.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 161,5 MB en BF16 y se suma a la memoria del modelo base Qwen2.5-Coder-7B; en BF16 el base ronda los 14-16 GB de pesos, y en cuantizacion de 8 o 4 bits baja sustancialmente, aunque la informacion proporcionada no da cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor documenta ejecucion en Apple silicon mediante oMLX con base de 8 bits.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: PEFT con `transformers` y `torch` (ejemplo oficial con `Qwen2ForCausalLM` y `PeftModel`), oMLX en Apple silicon con el adaptador adjunto a la base, y servidor local compatible con `/v1` para la extension de VS Code. El autor publica variantes GGUF, MLX-8bit y MLX-4bit del modelo completo, lo que abre la puerta a llama.cpp/Ollama, aunque no se detalla el procedimiento en la informacion disponible.
- Latencia y throughput: no disponibles como cifras absolutas. La metrica OQS-250 sugiere que el autor evalua decisiones completadas por debajo de 250 ms, pero no se publican valores de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA | Adaptador LoRA sobre base de 7B | No disponible | OQS 60,0 / OQS-250 53,9 (desarrollo, 2.256 casos) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-7B (base) | 7B | No disponible en la informacion | OQS 51,9 / OQS-250 46,4 (misma evaluacion) | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16 | 7B (modelo completo) | No disponible | No disponible | Apache 2.0 | Hugging Face, enlazado desde la model card |
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF | 7B (cuantizado) | No disponible | No disponible | Apache 2.0 | Hugging Face, enlazado desde la model card |

La comparativa se limita a variantes del mismo proyecto y al modelo base, porque la informacion disponible no incluye datos de otros modelos de autocompletado de codigo.

## Limitaciones y advertencias

- El autor advierte que el modelo hace suposiciones erroneas cuando falta informacion o cuando esta aparece despues del cursor. En una comprobacion de transferencia en JavaScript devolvio a veces un objeto en lugar de un literal.
- Puede generar texto extra antes de un identificador ya existente; la categoria Existing name se mantuvo en 38/48 tanto en base como con LoRA.
- En la categoria Missing (informacion no disponible), el adaptador acerto 5 de 80 frente a 0 de 80 de la base: sigue adivinando con frecuencia cuando falta contexto.
- El decodificador en streaming de MLX empleado en las comprobaciones omitio en ocasiones un espacio inicial; el autor recomienda verificar la indentacion con el runtime propio.
- El adaptador esta entrenado para TypeScript y TSX; su uso en otros lenguajes no esta documentado y el autor recomienda desactivarlo al cambiar de lenguaje.
- El modelo base debe cargarse en la revision fijada `0396a76181e127dfc13e5c5ec48a8cee09938b02`; no se documenta compatibilidad con otras revisiones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones independientes; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen2.5-Coder-7B.
- Las metricas publicadas son internas del proyecto (OQS) y se calcularon sobre datos de desarrollo, no sobre un conjunto de test independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA
- Revision v0.1.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA/tree/v0.1.0
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA/blob/main/SHA256SUMS
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Integracion con oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento y evaluacion: https://github.com/OpenInline/training
- Definicion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline

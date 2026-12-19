# OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA es un adaptador LoRA (PEFT) publicado por OpenInline que se monta sobre el modelo base Qwen/Qwen2.5-Coder-1.5B para especializarlo en generacion de codigo TypeScript y TSX en modo fill-in-the-middle (FIM). El adaptador ocupa 73,9 MB en `adapter_model.safetensors` y no modifica los pesos del modelo base: se carga con `PeftModel.from_pretrained` sobre una revision fijada de Qwen2.5-Coder-1.5B.

El problema que resuelve es la completacion inline de codigo en el editor: el modelo recibe codigo TypeScript o TSX antes y despues del cursor mediante los marcadores FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y devuelve el fragmento intermedio. El autor publica variantes equivalentes en BF16, MLX-8bit, MLX-4bit y GGUF, y una extension de VS Code (OpenInline) que consume el modelo a traves de un servidor local compatible con `/v1`.

Es relevante porque demuestra un patron de despliegue por adaptadores: un unico modelo base de 1,5B compartido entre lenguajes, con el adaptador de TypeScript activable o desactivable segun el tipo de archivo. El autor reporta una mejora de 42,9 a 51,3 en su metrica interna OQS sobre 2.256 casos de desarrollo, con un modelo que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2ForCausalLM; transformer decoder-only del modelo base Qwen2.5-Coder-1.5B |
| Parametros totales | 1,5B en el modelo base; el adaptador pesa 73,9 MB en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en safetensors; variantes publicadas del autor en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variantes GGUF, MLX-8bit y MLX-4bit publicadas aparte |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se inyecta en las capas del modelo base Qwen2.5-Coder-1.5B, un transformer decoder-only de 1,5B parametros. El entrenamiento se realizo sobre el dataset OpenInline/OpenInline-FIM, orientado a tareas de fill-in-the-middle en TypeScript y TSX, con la nomenclatura de marcadores FIM propia de la familia Qwen. El autor indica que el modelo base debe cargarse en una revision concreta (`df3ce67c0e24480f20468b6ef2894622d69eb73b`) y sin modificar.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El autor publica una evaluacion propia, OpenInline Quality Score v0.1 (OQS), que mide decisiones correctas del editor en una escala ponderada de 0 a 100, junto con OQS-250, que solo acredita decisiones completadas en menos de 250 ms. La evaluacion se hizo sobre 2.256 casos de desarrollo en TypeScript y TSX con el modelo base en MLX 8-bit, y una comprobacion separada de formato con 720 prompts por build. Se menciona tambien una version posterior, TS2, con mejoras en inserciones naturales y hechos soportados, aunque la ficha del adaptador publicada corresponde a v0.1.0.

## Capacidades

- Completado de codigo TypeScript y TSX en modo fill-in-the-middle, con prefijo y sufijo alrededor del cursor.
- Generacion de texto de codigo en el dominio de TypeScript; el texto libre fuera de codigo no es el objetivo declarado.
- Integracion con el editor mediante la extension OpenInline para VS Code, con seleccion de modelo por tipo de archivo (`typescript` y `typescriptreact`).
- Ejecucion local sin servicio en la nube: el autor indica que las peticiones de completado permanecen en la maquina cuando se usa un servidor local.
- Compatibilidad con el ecosistema PEFT/transformers y con servidores que exponen un endpoint `/v1` con plantilla `qwen`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Autocompletado inline en VS Code: el adaptador se conecta mediante la extension OpenInline a un servidor local con endpoint `/v1` y plantilla `qwen`, y sugiere el fragmento que falta en la posicion del cursor. Encaja porque el entrenamiento FIM esta disenado exactamente para ese patron de prefijo-sufijo.
- Asistente de codigo en Apple Silicon: con las variantes MLX-8bit o MLX-4bit y el adaptador montado en oMLX, se obtiene completado local en portatiles con memoria unificada, sin depender de la nube.
- Relleno de funciones a partir de firma y cuerpo parcial: el ejemplo de la model card (una funcion `add` de dos argumentos con el cursor tras el signo `+`) muestra el caso de completar una expresion corta con `do_sample=False` y `max_new_tokens=12`.
- Soporte a TSX en componentes React: el autor documenta el ajuste separado de `Model for typescriptreact`, de modo que el adaptador cubre archivos `.tsx` ademas de `.ts`.
- Despliegue multilingue con un solo modelo base: al ser un adaptador desactivable, un equipo puede mantener Qwen2.5-Coder-1.5B cargado y activar el LoRA de TypeScript solo cuando el archivo abierto es TypeScript o TSX.
- Evaluacion de calidad de completado en pipelines internos: la metrica OQS y el conjunto de comprobaciones de formato (inserciones naturales, hechos soportados, texto intacto, identificador existente y hecho ausente) sirven como plantilla para validar adaptadores propios antes de publicarlos.
- Prototipado de extensiones de editor: el codigo de ejemplo con `snapshot_download`, `PeftModel.from_pretrained` y `model.generate` permite reproducir el flujo completo en un script de menos de 40 lineas.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados propios. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Comparativa de desarrollo con base MLX 8-bit sobre 2.256 casos de TypeScript y TSX:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| TypeScript v0.1.0 | 51,3 | 51,3 |

Comprobacion de formato con 720 prompts por build, base MLX 8-bit con y sin adaptador:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base | 58 | 24 | 66 | 40 | 0 |
| LoRA | 80 | 49 | 90 | 34 | 4 |

El autor advierte que el decodificador en streaming de MLX usado en estas comprobaciones omitio en ocasiones un espacio inicial; los recuentos de coincidencias exactas naturales fueron 80/240 en el stream original y 80/240 tras restaurar un espacio verificado en la repeticion. La tabla reporta el stream original.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en BF16 ronda los 3 GB de pesos; en 8-bit aproximadamente 1,5-2 GB; en 4-bit aproximadamente 1-1,5 GB. El adaptador anade 73,9 MB. Estas cifras son estimaciones por tamano y no aparecen en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 y 2 GB para cuantizacion 4-bit; el autor valida el flujo en Apple Silicon con MLX 8-bit y en oMLX.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y en Mac con memoria unificada mediante MLX.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), oMLX en Apple Silicon, llama.cpp u Ollama con las variantes GGUF publicadas por el autor, y servidores compatibles con `/v1` y plantilla `qwen` para la extension de VS Code. No se documenta compatibilidad explicita con vLLM ni TGI en la informacion disponible.
- Latencia y throughput: el autor define OQS-250 como la metrica que solo acredita decisiones completadas en menos de 250 ms, y reporta 51,3 tanto en OQS como en OQS-250, lo que indica que las decisiones correctas medidas se completaron dentro de ese umbral en el entorno de evaluacion. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM LoRA (sobre Qwen2.5-Coder-1.5B) | 1,5B base + adaptador de 73,9 MB | No disponible | OQS 51,3 en 2.256 casos TypeScript/TSX | Apache 2.0 | Hugging Face, variantes BF16, MLX-8bit, MLX-4bit y GGUF |
| Qwen2.5-Coder-1.5B Base | 1,5B | No disponible | OQS 42,9 en el mismo conjunto | Apache 2.0 | Hugging Face |
| Adaptadores FIM de otros lenguajes de la misma familia OpenInline | 1,5B base + adaptador | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa directa con modelos de codigo de otros autores (por ejemplo, familias de completado especializadas en TypeScript) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo hace suposiciones cuando falta informacion o cuando esta aparece despues del cursor; en una comprobacion separada de transferencia en JavaScript devolvio a veces un objeto en lugar de un literal.
- Riesgo de texto extra antes de un identificador ya existente: la columna "Existing name" baja de 40/48 en el base a 34/48 con el adaptador, es decir, el LoRA empeora ese caso concreto.
- En la columna "Missing" (hecho no disponible) el adaptador obtiene 4/80 frente a 0/80 del base: sigue fallando de forma mayoritaria cuando la respuesta no esta en el contexto.
- El adaptador esta especializado en TypeScript y TSX; su uso fuera de ese dominio no esta validado y el autor recomienda desactivarlo al cambiar de lenguaje.
- El decodificador en streaming de MLX empleado en las comprobaciones omitio en ocasiones un espacio inicial; conviene verificar la indentacion con el runtime propio.
- La revision del modelo base esta fijada (`df3ce67c0e24480f20468b6ef2894622d69eb73b`); cargar otra revision puede alterar el comportamiento.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende de los terminos del modelo base Qwen2.5-Coder-1.5B, que tambien es Apache 2.0 segun la ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-19; conviene verificar la vigencia de los enlaces y de la version v0.1.0 antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA/blob/main/SHA256SUMS
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Uso del LoRA en oMLX: https://docs.openinline.dev/providers/omlx/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de la metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline

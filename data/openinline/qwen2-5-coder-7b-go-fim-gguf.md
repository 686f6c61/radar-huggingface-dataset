# OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF

## Resumen

OpenInline Go FIM 7B GGUF es la distribucion cuantizada en formato GGUF del modelo OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16, un ajuste fino (LoRA ya fusionado) del modelo base Qwen2.5-Coder-7B especializado en generacion de codigo Go en modo fill-in-the-middle (FIM). El modelo predice una insercion corta de Go a partir del texto que rodea al cursor, lo que lo convierte en un motor de autocompletado inline para editores como VS Code.

Lo desarrolla OpenInline, que publica el modelo junto a una extension de VS Code y un servidor local basado en llama.cpp, de modo que las peticiones de completado no salen de la maquina del usuario. La version v0.3.0 se distribuye en dos ficheros GGUF (Q4_K_M de 4,68 GB y Q8_0 de 8,10 GB) y se apoya en dos datasets: OpenInline/OpenInline-FIM y sumpterc/go-fix-sft.

Su relevancia radica en que ocupa un nicho muy concreto (autocompletado Go de baja latencia y ejecucion local) y publica metricas de evaluacion propias orientadas a la experiencia real en el editor (decisiones correctas, inserciones exactas, latencia de 250 ms), en lugar de benchmarks generalistas de generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B), ajuste LoRA fusionado para FIM |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB) y Q8_0 (8,10 GB) |
| Idiomas soportados | No disponible (orientado a codigo Go; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 ficheros); tambien existen BF16, MLX-8bit, MLX-4bit y LoRA en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de 7,6B parametros, y se ajusta mediante LoRA para la tarea de fill-in-the-middle en Go: dado un prefijo y un sufijo alrededor de un cursor, el modelo genera el fragmento intermedio. El adaptador LoRA esta fusionado en los pesos publicados. El prompt utiliza tokens especiales de FIM (prefijo, sufijo y middle), tal como se muestra en el ejemplo de la model card.

El entrenamiento se realizo sobre los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft (correccion de codigo Go). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La evaluacion del autor se centra en tareas de editor: huecos naturales, identificadores, ediciones y hechos soportados, ademas de la metrica propia OpenInline Quality Score (OQS) y su variante con latencia OQS-250.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: inserta fragmentos cortos entre prefijo y sufijo.
- Autocompletado inline de baja latencia orientado a editores (objetivo de 250 ms en OQS-250).
- Edicion de codigo existente en Go (correccion de fragmentos, cubierto por el dataset go-fix-sft).
- Generacion de texto conversacional segun el pipeline declarado (text-generation), aunque el ajuste esta orientado a FIM.
- Uso con plantilla de chat `qwen` en llama-server para integracion con el cliente de VS Code de OpenInline.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se sirve con llama-server y se conecta al endpoint `/v1` con la plantilla `qwen`; la extension OpenInline envia prefijo y sufijo y muestra la insercion sugerida que se acepta con Tab.
- Asistencia offline en entornos restringidos: al ejecutarse con llama.cpp en local, las peticiones de completado no abandonan la maquina, lo que encaja en entornos con requisitos de confidencialidad de codigo.
- Relleno de huecos en funciones Go: dado un esqueleto con un `return a +` incompleto, el modelo genera la expresion intermedia (el ejemplo de la model card produce `' b'`).
- Correccion de fragmentos de Go: el dataset de SFT `go-fix-sft` apunta a reparar codigo existente; util en tareas de arreglo acotado dentro de un fichero.
- Integracion en pipelines de desarrollo con modelos locales: cualquier editor o herramienta que hable el protocolo compatible con OpenAI puede consumir el servidor llama.cpp, sin suscripcion ni servicio en la nube.
- Evaluacion comparativa de cuantizaciones para despliegue: el autor publica checks comparativos Q4_K_M frente a Q8_0 sobre 600 prompts de desarrollo, utiles para elegir el equilibrio memoria/precision en una maquina concreta.

## Benchmarks y rendimiento

El autor publica comparativas internas sobre prompts de desarrollo con decodificacion greedy y limite de 128 tokens, ejecutadas en llama.cpp. No son benchmarks estandar (MMLU, HumanEval, GSM8K).

Checks de la cuantizacion Q8_0 (v0.3.0 frente a v0.2.0):

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Huecos naturales | 89 / 200 | 93 / 200 | +4 |
| Identificadores | 84 / 96 | 88 / 96 | +4 |
| Ediciones | 30 / 42 | 28 / 42 | -2 |
| Hechos soportados | 53 / 144 | 52 / 144 | -1 |
| Ofertas no deseadas (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

Checks de la cuantizacion Q4_K_M (v0.3.0 frente a v0.2.0):

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Huecos naturales | 95 / 200 | 93 / 200 | -2 |
| Identificadores | 86 / 96 | 86 / 96 | 0 |
| Ediciones | 28 / 42 | 27 / 42 | -1 |
| Hechos soportados | 54 / 144 | 50 / 144 | -4 |
| Ofertas no deseadas (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

Sobre las mismas 507 peticiones soportadas, Q4_K_M recupero 280 inserciones exactas, frente a 288 de v0.2.0 y 270 del modelo base 4-bit sin adaptar. En las 144 peticiones de evidencia, el modelo base sin adaptar obtuvo 64 frente a 50 de este build.

Comparativa en MLX 8-bit sobre 2.096 casos Go puntuados (OQS, mayor es mejor):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55,6 | 33,9 |
| Go v0.2.0 | 57,7 | 37,6 |
| Go v0.3.0 | 57,8 | 36,9 |

El autor senala que no hay ganador claro entre v0.2.0 y v0.3.0: v0.3.0 gana 0,09 puntos de OQS y pierde 0,70 de OQS-250, con intervalos de confianza del 95 % que incluyen el cero.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,7 GB para Q4_K_M y 8,1 GB para Q8_0 solo en pesos; hay que sumar el espacio de contexto KV cache.
- GPU consumer: ambos ficheros caben en GPUs de 8 GB (Q4_K_M con margen, Q8_0 muy justo) y con holgura en 12-16 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090).
- GPU de datacenter: A100, H100 y similares no son necesarias para un modelo de 7,6B; su uso queda sobredimensionado salvo para servir muchas peticiones concurrentes.
- Despliegue: llama.cpp (`llama-completion` para pruebas, `llama-server` con endpoint `/v1` para integracion); tambien hay variantes MLX-8bit y MLX-4bit para Apple Silicon en repos separados.
- Latencia: el autor reporta OQS-250, que penaliza las decisiones que no se completan en 250 ms, con valores de 36,9 a 37,6 sobre 100 en la comparativa MLX 8-bit. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B GGUF (este) | 7,6B | No disponible | FIM especifico para Go | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-7B (base) | 7,6B | No disponible | Generacion de codigo general | Apache 2.0 | Multiples formatos en Hugging Face |
| Qwen2.5-Coder Base 4-bit (referencia del autor) | 7,6B | No disponible | Generacion de codigo general cuantizada | Apache 2.0 | No disponible en detalle |

En la evaluacion del autor, el ajuste Go v0.3.0 mejora al base en OQS (57,8 frente a 55,6) y en OQS-250 (36,9 frente a 33,9), pero el base sin adaptar supera al ajuste en las 144 peticiones de evidencia (64 frente a 50 inserciones exactas). No se dispone de comparativas con otros modelos FIM de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion en contextos incompletos: el autor advierte que el adaptador v0.3.0 acerto a adivinar en los 72 prompts de informacion ausente; hay que verificar identificadores, operandos y condiciones contra el codigo circundante, porque una sugerencia puede cambiar el comportamiento aunque compile.
- Preferencia por Q8_0: el autor recomienda Q8_0 si la memoria lo permite; Q4_K_M perdio dos coincidencias naturales y cuatro hechos soportados en la comparativa frente a v0.2.0.
- Regresion en recuperacion de evidencia: en las 144 peticiones de evidencia, el modelo ajustado (50) rinde por debajo del base sin adaptar (64); para ese tipo de consulta puede convenir usar el base.
- Ofertas no deseadas: ambos builds de v0.3.0 emitieron una sugerencia sobre codigo completo en 1 de 21 casos, frente a 0 en v0.2.0.
- Sin ganador claro entre releases: las diferencias OQS y OQS-250 entre v0.2.0 y v0.3.0 no son estadisticamente significativas segun el autor.
- Especializacion estrecha: el ajuste esta orientado a Go y a FIM; no hay datos de rendimiento en otros lenguajes ni en tareas generales de chat.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder-7B y de los datasets empleados.
- Contexto maximo no documentado en la informacion disponible.

## Enlaces

- Repo GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de proveedor llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft

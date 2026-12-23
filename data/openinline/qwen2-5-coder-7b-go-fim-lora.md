# OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA

## Resumen

OpenInline Go FIM 7B LoRA es un adaptador PEFT (LoRA) de 161,5 MB que se monta sobre el modelo base Qwen/Qwen2.5-Coder-7B sin modificarlo, y que especializa al modelo para autocompletado de codigo Go en modo fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que publica tambien una extension de VS Code y un servidor local de inferencia, con el objetivo de ofrecer sugerencias de insercion en el cursor sin depender de servicios en la nube ni de suscripciones.

El adaptador recibe el codigo partido en prefijo y sufijo mediante las etiquetas especiales de FIM del tokenizador de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`) y predice una insercion corta en el punto del cursor. La version documentada es la v0.3.0, entrenada con los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft, y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que permite activar y desactivar la capacidad de autocompletado Go sobre el mismo modelo base, con un coste de almacenamiento minimo y ejecucion local en Apple silicon o GPU.

Al ser un adaptador y no un modelo completo, sus parametros totales y activos no se publican de forma independiente: hereda la arquitectura y el tamano del modelo base Qwen2.5-Coder-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B |
| Parametros totales | No disponible (adaptador de 161,5 MB; el modelo base tiene 7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en BF16; el proyecto publica variantes del modelo en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponible (especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`) |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen2.5-Coder-7B (revision `0396a76181e127dfc13e5c5ec48a8cee09938b02`) |
| Version del adaptador | v0.3.0 |
| Pipeline | text-generation |
| Descargas / likes | 89 descargas, 0 likes |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros. No se modifica el modelo base: el adaptador se carga con `PeftModel.from_pretrained` y se aplica a todas las peticiones dirigidas a ese modelo base. La tarea concreta es fill-in-the-middle: el prompt se construye con las etiquetas especiales de FIM (`fim_prefix`, `fim_suffix`, `fim_middle`) y el modelo genera unicamente los tokens de la insercion, que en el ejemplo de la model card es `' b'` para completar `return a + b`.

El entrenamiento se realizo con dos datasets: OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. La evaluacion publicada se hizo con decodificacion greedy, limite de 128 tokens y 600 prompts de desarrollo sobre una base MLX 8-bit, con un sistema de puntuacion propio (OpenInline Quality Score v0.1) que mide decisiones correctas del editor en una mezcla ponderada de tareas, de 0 a 100, y una variante OQS-250 que solo cuenta aciertos completados en menos de 250 ms.

## Capacidades

- Autocompletado de codigo Go en modo fill-in-the-middle: predice una insercion corta a partir del texto a ambos lados del cursor.
- Generacion de texto condicionada por prefijo y sufijo mediante las etiquetas FIM del tokenizador de Qwen.
- Insercion de identificadores, expresiones y condiciones en codigo Go, segun las categorias evaluadas en la model card (huecos naturales, identificadores, ediciones y hechos soportados).
- Integracion con el editor mediante la extension OpenInline para VS Code y un servidor local compatible con el endpoint `/v1`.
- Compatibilidad con el ecosistema PEFT/transformers: carga con `PeftModel.from_pretrained` sobre el modelo base en BF16.
- Variantes de despliegue publicadas: BF16, MLX-8bit, MLX-4bit y GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Autocompletado en el editor para desarrollo en Go: el adaptador se conecta a la extension OpenInline de VS Code contra un servidor local, de modo que las sugerencias aparecen en el cursor sin enviar codigo a la nube.
- Completado de funciones y expresiones en proyectos Go: dado un prefijo y un sufijo, el modelo inserta la expresion que falta (por ejemplo, el segundo operando de una suma) manteniendo la sintaxis del lenguaje.
- Asistencia offline en equipos portatiles Apple silicon: con la variante MLX-8bit o MLX-4bit y el adaptador adjunto en oMLX, el autocompletado se ejecuta en local sin suscripcion ni servicio externo.
- Reparacion y edicion de codigo Go: la model card evalua la categoria de ediciones, por lo que el adaptador puede proponer cambios concretos en lineas existentes cuando se le presenta el contexto adecuado.
- Integracion en pipelines internos de desarrollo: al exponerse como servidor local con endpoint `/v1`, puede conectarse a herramientas que consuman una API compatible con OpenAI para tareas de completado de codigo.
- Evaluacion y ajuste de calidad de autocompletado: el proyecto publica un sistema de puntuacion reproducible (OQS y OQS-250) y conjuntos de prompts, util para comparar versiones del adaptador antes de desplegarlo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con pesos abiertos y licencia Apache 2.0, encaja en equipos donde el codigo no puede salir de la maquina.

## Benchmarks y rendimiento

La model card publica una comparacion entre versiones del adaptador con 600 prompts de desarrollo, decodificacion greedy, limite de 128 tokens y una base MLX 8-bit. Los resultados son:

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Huecos naturales | 89 / 200 | 93 / 200 | +4 |
| Identificadores | 85 / 96 | 86 / 96 | +1 |
| Ediciones | 30 / 42 | 28 / 42 | −2 |
| Hechos soportados | 56 / 144 | 52 / 144 | −4 |
| Ofertas no deseadas (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

Los 97 prompts restantes cubren 17 huecos cortos, ocho comprobaciones basicas y 72 casos con informacion ausente. La model card indica que el adaptador v0.3.0 acerto en los 72 prompts de informacion ausente (es decir, genero sugerencia en todos ellos), lo que se presenta como un motivo para verificar las propuestas.

Tambien se menciona una comparacion de desarrollo con 2.096 casos Go puntuados mediante OQS y OQS-250 sobre una base MLX 8-bit, pero la tabla de resultados aparece truncada en la informacion disponible; no se dispone de las cifras completas ni de los modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base Qwen2.5-Coder-7B: en BF16 ronda los 14-16 GB, en 8 bits unos 8 GB y en 4 bits unos 4-5 GB. El adaptador anade solo 161,5 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El proyecto documenta ejecucion en Apple silicon con MLX (8-bit y 4-bit) y en CPU con BF16 directo mediante transformers.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion del modelo base; la model card no detalla modelos concretos de GPU.
- Opciones de despliegue: transformers + peft, MLX (variantes MLX-8bit y MLX-4bit), GGUF (variante publicada) y servidor local de OpenInline con endpoint `/v1`.
- Latencia y throughput: el proyecto define OQS-250 como metrica de aciertos completados en menos de 250 ms, pero no publica cifras de latencia o throughput por hardware en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B LoRA (v0.3.0) | Adaptador sobre 7B | No disponible | FIM para Go | Apache 2.0 | Hugging Face, VS Code, MLX, GGUF |
| Qwen2.5-Coder-7B (base) | 7B | No disponible en la informacion | Modelo de codigo general | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 7B BF16 | 7B | No disponible | FIM para Go, pesos completos | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 7B MLX-8bit / MLX-4bit | 7B | No disponible | FIM para Go, cuantizado para Apple silicon | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 7B GGUF | 7B | No disponible | FIM para Go, formato GGUF | Apache 2.0 | Hugging Face |

Las variantes BF16, MLX y GGUF del propio proyecto son las alternativas directas al adaptador LoRA: ofrecen el mismo comportamiento sin necesidad de cargar un adaptador, a cambio de un mayor tamano de descarga. No se dispone de comparativas con otros modelos de autocompletado FIM en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: la model card advierte de que el adaptador v0.3.0 genero sugerencia en los 72 prompts de informacion ausente, por lo que conviene verificar identificadores, operandos y condiciones contra el codigo circundante. Una sugerencia puede compilar y aun asi cambiar el comportamiento.
- Sensibilidad a la cuantizacion y al backend: con inferencia BF16 directa en CPU, el adaptador amplio una comprobacion de cadena vacia para cubrir espacios en blanco, cambiando el comportamiento; la base MLX 8-bit dio la condicion prevista. En el flujo MLX probado se perdio un espacio inicial en una expresion de retorno.
- Fronteras de tokens: hay que revisar los limites de token antes de insertar texto, segun la propia model card.
- Regresiones entre versiones: frente a v0.2.0, la v0.3.0 mejoro en huecos naturales e identificadores, pero empeoro en ediciones (−2) y hechos soportados (−4), y aumento las ofertas no deseadas de 0 a 1 sobre 21.
- Dependencia del modelo base: el adaptador exige cargar la revision concreta de Qwen2.5-Coder-7B indicada en la model card; no es un modelo autonomo.
- Cobertura limitada a Go: no hay evidencia de capacidades multilingues ni de otros lenguajes en la informacion disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen2.5-Coder-7B.
- Datos de entrenamiento no detallados: no se especifican tokens, composicion del dataset ni tecnicas de alineacion, lo que dificulta evaluar sesgos y cobertura.
- Uso en produccion: el proyecto se presenta como una extension opcional de VS Code con servidor local; no se documentan garantias de latencia ni de estabilidad para entornos productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Uso del LoRA con oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de evaluacion (OQS): https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension en Visual Studio Marketplace: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft

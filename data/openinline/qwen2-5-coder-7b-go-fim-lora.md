# OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA

## Resumen

OpenInline Go FIM 7B LoRA es un adaptador LoRA de bajo rango (161,5 MB de pesos) publicado por OpenInline sobre el modelo base Qwen/Qwen2.5-Coder-7B. Su proposito es especializar ese modelo base en autocompletado de codigo Go mediante la tecnica fill-in-the-middle (FIM): dado el texto que hay a ambos lados del cursor, el adaptador predice una insercion corta de codigo Go. La version publicada es la v0.3.0, entrenada sobre los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft.

El modelo esta pensado para integrarse en el editor (extension OpenInline para VS Code) y ejecutarse en local contra un servidor compatible con la API `/v1`, de modo que las peticiones de autocompletado no salen de la maquina del desarrollador. Al ser un adaptador PEFT, no sustituye al modelo base: se carga encima de una revision concreta de Qwen2.5-Coder-7B (revision `0396a76181e127dfc13e5c5ec48a8cee09938b02`) y se puede activar o desactivar sin modificar los pesos del base.

Su relevancia radica en que ofrece un flujo de autocompletado especializado en Go con licencia Apache 2.0, con variantes derivadas publicadas en BF16, MLX 8-bit, MLX 4-bit y GGUF, y con una evaluacion propia (OpenInline Quality Score) que mide tanto la calidad de la insercion como la latencia percibida en el editor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Coder-7B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador de 161,5 MB en safetensors; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | BF16, MLX 8-bit, MLX 4-bit y GGUF (variantes derivadas publicadas por el autor) |
| Idiomas soportados | No disponible (orientado a codigo Go; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variantes derivadas en BF16, MLX y GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo cargado mediante PEFT sobre Qwen2.5-Coder-7B. No se reentrena el modelo completo: se anaden matrices de bajo rango a las capas del transformer base para especializarlo en una tarea concreta, el fill-in-the-middle en Go. El prompt FIM utiliza los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, de modo que el modelo recibe el prefijo y el sufijo del codigo alrededor del cursor y genera la insercion intermedia.

El adaptador se entreno con los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft, orientados a completado de codigo Go y a correccion de codigo Go respectivamente. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. La evaluacion publicada se realizo con decodificacion greedy, limite de 128 tokens y 600 prompts de desarrollo sobre una base MLX 8-bit, lo que indica un enfoque de evaluacion centrado en la insercion exacta en el editor mas que en benchmarks academicos generales.

## Capacidades

- Autocompletado de codigo Go en modo fill-in-the-middle: predice una insercion corta a partir del prefijo y el sufijo que rodean al cursor.
- Generacion de texto y codigo heredada del modelo base Qwen2.5-Coder-7B.
- Soporte de los tokens especiales FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) para la tarea de completado.
- Integracion con la extension OpenInline para VS Code mediante un servidor local compatible con `/v1` y la plantilla `qwen`.
- Activacion y desactivacion del adaptador sin modificar los pesos del modelo base.
- Capacidades multilingues y de razonamiento: no disponibles de forma especifica en la informacion proporcionada; dependen del modelo base.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada para este adaptador.

## Casos de uso

- Autocompletado en el editor para desarrolladores Go: el adaptador inserta expresiones, condiciones o llamadas a partir del contexto a ambos lados del cursor, con la ventaja de que la peticion se resuelve en local contra un servidor `/v1` sin salir a la nube.
- Asistente de codigo en VS Code con extension OpenInline: se conecta el editor al endpoint local con la plantilla `qwen` y se selecciona el modelo base como modelo para Go en la configuracion rapida.
- Relleno de huecos en funciones Go: dado un esqueleto con un hueco entre llaves o tras un operador, el modelo completa la expresion intermedia (por ejemplo, `return a + b` a partir de `return a +`).
- Correccion de codigo Go: el adaptador se entreno tambien con sumpterc/go-fix-sft, por lo que puede emplearse en tareas de arreglo de fragmentos de Go, siempre verificando el resultado.
- Despliegue en Apple Silicon: las variantes MLX 8-bit y MLX 4-bit permiten ejecutar el autocompletado en portatiles con chip Apple mediante oMLX, adjuntando el adaptador a la base Qwen2.5-Coder-7B.
- Despliegue con llama.cpp u Ollama: la variante GGUF publicada por el autor permite servir el modelo en entornos sin GPU dedicada o con VRAM limitada.
- Evaluacion comparativa de calidad de autocompletado: el autor publica el OpenInline Quality Score (OQS) y OQS-250 sobre 2.096 casos Go puntuados, util para medir decisiones correctas del editor y latencia por debajo de 250 ms.

## Benchmarks y rendimiento

La model card incluye una comparativa interna entre versiones del adaptador (v0.2.0 frente a v0.3.0) sobre 600 prompts de desarrollo con decodificacion greedy y limite de 128 tokens, ejecutada sobre una base MLX 8-bit:

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Natural gaps | 89 / 200 | 93 / 200 | +4 |
| Identifiers | 85 / 96 | 86 / 96 | +1 |
| Edits | 30 / 42 | 28 / 42 | −2 |
| Supported facts | 56 / 144 | 52 / 144 | −4 |
| Unwanted offers (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

Los 97 prompts restantes cubren 17 huecos cortos, ocho comprobaciones basicas y 72 casos de informacion ausente. Ademas, el autor menciona una comparativa de desarrollo con el 7B MLX 8-bit sobre 2.096 casos Go puntuados y el OpenInline Quality Score v0.1 (OQS) y OQS-250, pero la tabla de resultados de esa comparativa no aparece completa en la informacion proporcionada. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 161,5 MB en safetensors; el consumo real de VRAM lo determina el modelo base Qwen2.5-Coder-7B.
- Con el base en BF16 (aproximadamente 14-16 GB de pesos) se requiere una GPU con al menos 16 GB de VRAM para inferencia comoda; con cuantizacion de 8 bits el requisito baja a unos 8-9 GB y con 4 bits a unos 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para servicio de alto rendimiento; RTX 4090 o RTX 3090 para estaciones de trabajo; en consumer de gama media, las variantes MLX 4-bit y GGUF 4-bit permiten ejecutar en equipos con 8-12 GB de VRAM.
- En Apple Silicon, las variantes MLX 8-bit y MLX 4-bit estan pensadas para ejecutarse con oMLX; en el ejemplo de la model card se uso una base MLX 8-bit.
- Opciones de despliegue: PEFT con transformers y torch (ejemplo oficial), oMLX en Apple Silicon, llama.cpp u Ollama con la variante GGUF, y servidores compatibles con `/v1` para conectar la extension de VS Code.
- Latencia y throughput: el autor define OQS-250 como la metrica que cuenta una decision correcta solo si el editor la completa en menos de 250 ms, lo que indica que el objetivo de latencia por insercion es inferior a 250 ms; no se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B LoRA | Adaptador sobre base 7B | No disponible | Fill-in-the-middle en Go | Apache 2.0 | Hugging Face (LoRA, BF16, MLX 8/4-bit, GGUF) |
| Qwen2.5-Coder-7B (base) | 7B | No disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |
| Variantes FIM de Qwen2.5-Coder | 7B | No disponible | FIM generico en varios lenguajes | Apache 2.0 | Hugging Face |

La comparativa se limita a lo que la informacion proporcionada permite afirmar: el adaptador se diferencia del base Qwen2.5-Coder-7B en que esta especializado en Go y en FIM, y en que puede activarse o desactivarse sobre la misma base. No hay datos suficientes en la informacion disponible para comparar rendimiento con otras alternativas concretas.

## Limitaciones y advertencias

- El adaptador fallo en los 72 prompts de informacion ausente de la evaluacion del autor: acerto en todos ellos, lo que indica que tiende a inventar identificadores, operandos o condiciones cuando falta contexto. Hay que verificar siempre el codigo sugerido.
- Una sugerencia puede cambiar el comportamiento del programa aunque compile: el autor documenta un caso en inferencia BF16 directa en CPU donde el adaptador amplio una comprobacion de cadena vacia para cubrir espacios en blanco.
- Diferencias entre backends: con la base MLX 8-bit se obtuvo la condicion prevista, pero el flujo MLX probado elimino un espacio inicial en una expresion `return`. Conviene revisar los limites de token antes de insertar texto.
- La evaluacion v0.3.0 mejora en huecos naturales e identificadores respecto a v0.2.0, pero empeora en ediciones (−2) y hechos soportados (−4), y aparece una sugerencia no deseada sobre codigo completo (1 de 21).
- El adaptador debe cargarse sobre la revision exacta del modelo base indicada (`0396a76181e127dfc13e5c5ec48a8cee09938b02`); usar otra revision puede degradar el comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar los terminos del modelo base.
- No hay datos publicados sobre sesgos, idiomas soportados ni evaluaciones academicas independientes en la informacion proporcionada.
- El modelo esta orientado a inserciones cortas (limite de 128 tokens en la evaluacion); no esta pensado para generar funciones completas ni para tareas de razonamiento general.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.3.0
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.3.0
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.3.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.3.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/blob/main/SHA256SUMS
- Documentacion de OpenInline: https://docs.openinline.dev/
- Guia de conexion de VS Code: https://docs.openinline.dev/getting-started/
- Uso del LoRA con oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Evaluacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline

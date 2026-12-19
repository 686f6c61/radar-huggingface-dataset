# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA es un adaptador LoRA (PEFT) de 73,9 MB que se monta sobre el modelo base Qwen2.5-Coder-1.5B para especializarlo en autocompletado de codigo Rust mediante relleno de huecos (fill-in-the-middle, FIM). Lo desarrolla OpenInline, un proyecto que publica una extension de VS Code y un servidor local de inferencia orientados a completado inline con modelos pequenos que corren en el propio equipo del desarrollador.

El adaptador no modifica los pesos del modelo base: se carga con `peft` sobre Qwen2.5-Coder-1.5B y puede activarse o desactivarse segun el lenguaje del fichero abierto, de modo que un unico modelo base compartido sirva para varios lenguajes. La propuesta es relevante porque demuestra que un ajuste LoRA de menos de 100 MB sobre un transformer denso de 1.500 millones de parametros puede mejorar de forma medible la calidad de las sugerencias en un lenguaje concreto sin necesidad de un modelo mayor ni de servicio en la nube.

La version publicada es v0.1.0, con licencia Apache 2.0, y esta pensada para integrarse en el editor mediante marcadores FIM nativos de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). El autor publica tambien variantes BF16, MLX-8bit, MLX-4bit y GGUF del mismo ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) con adaptador LoRA sobre el modelo base |
| Parametros totales | Modelo base Qwen2.5-Coder-1.5B: 1.500 millones (aproximado, dato del modelo base); adaptador LoRA: no disponible en numero de parametros, 73,9 MB en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | Adaptador en safetensors (BF16 segun el ejemplo); el autor publica variantes MLX-8bit, MLX-4bit y GGUF del ajuste |
| Idiomas soportados | No disponibles (orientado a codigo Rust; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); variantes adicionales en MLX y GGUF |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B (revision fijada df3ce67c0e24480f20468b6ef2894622d69eb73b) |
| Dataset de entrenamiento | OpenInline/OpenInline-FIM |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango cargado sobre Qwen2.5-Coder-1.5B, un transformer decoder-only denso de la familia Qwen2. El adaptador se aplica con `PeftModel.from_pretrained` sobre el modelo base sin modificar, y el autor fija una revision concreta del base para garantizar reproducibilidad. El unico fichero de pesos del adaptador es `adapter_model.safetensors`, de 73,9 MB.

El entrenamiento se realizo sobre el dataset OpenInline/OpenInline-FIM, orientado a tareas de fill-in-the-middle en Rust: se proporciona codigo antes y despues del cursor con los marcadores FIM nativos de Qwen y el modelo debe generar el fragmento intermedio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el conjunto de evaluacion incluye propietarios de codigo fuente tambien presentes en entrenamiento, lo que limita la generalizacion de las cifras.

Como innovacion practica, el proyecto plantea un esquema de "base compartido + adaptadores por lenguaje": un unico Qwen2.5-Coder-1.5B en memoria sirve para varios lenguajes y el adaptador de Rust se activa o desactiva segun el fichero abierto, reduciendo el coste de memoria frente a mantener un modelo especializado por lenguaje.

## Capacidades

- Autocompletado de codigo Rust en modo fill-in-the-middle usando los marcadores FIM nativos de Qwen.
- Generacion de texto y codigo en general, heredada del modelo base Qwen2.5-Coder-1.5B.
- Completado inline consciente de prefijo y sufijo: el modelo recibe codigo anterior y posterior al cursor y genera solo el hueco.
- Integracion con el editor mediante la extension de VS Code OpenInline y un servidor local compatible con el endpoint `/v1`.
- Capacidad de activar y desactivar el adaptador por lenguaje sobre un mismo modelo base.
- Soporte de cuantizacion para despliegue en Apple silicon (MLX 8-bit y 4-bit) y en entornos GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado inline en VS Code para proyectos Rust: el adaptador se conecta al endpoint `/v1` de un servidor local y sugiere el fragmento que falta entre el prefijo y el sufijo del fichero, con la ventaja de que las peticiones no salen de la maquina del desarrollador.
- Servidor de completado local sin nube ni suscripcion: al ser un adaptador de 73,9 MB sobre un modelo de 1.5B, puede ejecutarse en un portatil con Apple silicon usando la variante MLX 8-bit, evitando costes de API y problemas de privacidad del codigo.
- Relleno de cuerpos de funciones a partir de firma y test: el modelo recibe la firma y el bloque de test como sufijo y genera la implementacion intermedia, util para prototipado rapido de funciones pequenas.
- Soporte multi-lenguaje con un unico base: en un equipo que trabaje con varios lenguajes, se mantiene Qwen2.5-Coder-1.5B cargado y se intercambian adaptadores por lenguaje, reduciendo el consumo de VRAM frente a cargar un modelo por lenguaje.
- Evaluacion de calidad de completado en pipelines internos: el autor publica un protocolo de evaluacion (OpenInline Quality Score) con tareas ponderadas y un umbral de latencia de 250 ms, replicable para comparar adaptadores propios antes de desplegarlos.
- Edicion asistida de codigo existente: el adaptador muestra mejoras en la tarea de edicion (94 frente a 79 sobre 192 casos en la comparativa del autor), por lo que es adecuado para sugerir cambios localizados cerca de codigo ya escrito, siempre con revision y tests.
- Despliegue en entornos con GPU consumer: al combinarse con cuantizaciones GGUF o MLX 4-bit, el conjunto cabe en GPU de gama media y permite completado de baja latencia en estaciones de trabajo sin acceleradores de datacenter.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados. El primero es una comparativa de desarrollo sobre 2.256 casos Rust evaluados con el build MLX 8-bit fusionado, usando la metrica OpenInline Quality Score (OQS, de 0 a 100) y OQS-250 (solo cuenta aciertos dentro de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 (LoRA) | 54,3 | 54,3 |

Desglose de tareas de la misma comparativa:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 111 | 132 |
| Natural exact /512 | 135 | 194 |
| Supported facts /864 | 138 | 225 |
| Edits /192 | 79 | 94 |

El segundo conjunto son las comprobaciones especificas de esta descarga, con 720 prompts reproducidos a traves de los filtros del editor usando base MLX 8-bit con y sin adaptador:

| Ejecucion | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 31 | 103 | 127 | 0 |
| LoRA | 43 | 117 | 182 | 0 |

El autor advierte de que el decodificador en streaming de MLX omitio en ocasiones un espacio inicial; una reproduccion separada que preservaba ese espacio sobre los mismos tokens generados elevo los aciertos exactos naturales de 43 a 77 sobre 240. Las cifras corresponden a un unico seed de entrenamiento, un panel de evaluacion fijo y un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, con cache desactivada y una peticion cada vez.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 73,9 MB en BF16; el grueso corresponde al modelo base de 1.5B. En BF16 el base ronda los 3 GB de pesos, en 8-bit alrededor de 1,5-2 GB y en 4-bit cerca de 1 GB (estimaciones habituales para un transformer de 1.5B, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM es suficiente para el base en cuantizacion 8-bit o 4-bit; en BF16 se recomienda al menos 6-8 GB. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas de Apple silicon mediante MLX.
- Opciones de despliegue: `peft` + `transformers` (ejemplo oficial), servidor local de OpenInline con endpoint `/v1`, MLX en Apple silicon (variantes 8-bit y 4-bit), y GGUF para llama.cpp u otros runtimes compatibles. No se documenta soporte explicito de vLLM ni TGI para el adaptador.
- Latencia y throughput: el autor reporta que la puntuacion OQS-250 coincide con OQS (54,3 en ambos), lo que indica que las decisiones correctas se completan dentro de 250 ms en el entorno de prueba. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM LoRA (este) | 1.5B base + adaptador de 73,9 MB | No disponible | Autocompletado FIM en Rust sobre Qwen2.5-Coder-1.5B | Apache 2.0 | Hugging Face, variantes BF16/MLX/GGUF |
| Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible en la informacion | Modelo de codigo generalista multilingue | Apache 2.0 | Hugging Face |
| Adaptadores FIM de la misma familia OpenInline | 1.5B base + adaptador | No disponible | FIM por lenguaje sobre el mismo base | Apache 2.0 | Repositorios del autor (BF16, MLX, GGUF) |
| Modelos de codigo de 1-2B de otros fabricantes | 1-2B | Variable | Codigo generalista | Variable | Hugging Face |

La comparativa directa mas solida es contra el propio Qwen2.5-Coder-1.5B base: el adaptador sube el OQS de 42,9 a 54,3 en el panel de desarrollo del autor y mejora en las cuatro tareas medidas (functional, natural exact, supported facts y edits). No se han publicado comparaciones con modelos de codigo de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- El modelo tiende a ofrecer codigo cuando falta un valor requerido; el autor recomienda comprobar las expectativas de los tests contra evidencia independiente, ya que una expresion repetida puede hacer pasar una asercion aunque el codigo sea incorrecto.
- En pruebas adicionales, algunas sugerencias sustituyeron una rotacion de bits por un desplazamiento o se tragaron errores en lugar de propagarlos; conviene revisar las ediciones cerca de codigo existente y ejecutar los tests.
- Las cifras de evaluacion incluyen propietarios de codigo fuente tambien presentes en el conjunto de entrenamiento, por lo que pueden sobrestimar el rendimiento en proyectos nuevos.
- El decodificador en streaming de MLX usado en las comprobaciones omitio en ocasiones un espacio inicial, lo que afecta a la exactitud de la indentacion; hay que verificar la indentacion con el runtime propio.
- Los resultados provienen de un unico seed de entrenamiento y un panel de tareas fijo, lo que limita la generalizacion de las puntuaciones.
- El adaptador esta especializado en Rust; para otros lenguajes debe desactivarse o sustituirse por otro adaptador.
- No hay informacion sobre sesgos, comportamiento multilingue del adaptador ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-1.5B, tambien Apache 2.0.
- La version es v0.1.0 y el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA/blob/main/SHA256SUMS
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16/tree/v0.1.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit/tree/v0.1.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF/tree/v0.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Integracion con oMLX: https://docs.openinline.dev/providers/omlx/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline

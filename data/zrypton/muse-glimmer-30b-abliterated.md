# zrypton/Muse-Glimmer-30B-abliterated

## Resumen

Muse-Glimmer-30B-abliterated es una variante "abliterada" del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario zrypton en Hugging Face. Se trata de un modelo denso de vision-lenguaje (VLM) de aproximadamente 29,6 B de parametros en precision bfloat16, resultado de aplicar ortogonalizacion direccional en el espacio de pesos para atenuar las direcciones de rechazo del modelo base. El repositorio se publica con proposito declarado de investigacion sobre geometria de direcciones de rechazo, comportamiento de canales de razonamiento y preservacion de capacidades.

La arquitectura `MuseGlimmerForConditionalGeneration` combina un decodificador de texto de unos 27,8 B de parametros (52 capas, `hidden_size` de 6656, GQA con 32 cabezas de consulta y 2 de clave-valor) con una torre de vision ViT-G/14 de unos 1,8 B. Destaca por una ventana de contexto de 1.048.576 tokens y por un patron de atencion hibrido que alterna atencion deslizante de 2048 tokens (39 capas locales) con atencion completa (13 capas globales), ademas de un mecanismo de canales de razonamiento (`to=self` y `to=user`) configurable mediante `reasoning_effort`.

Su relevancia actual es limitada y muy especifica: sirve como material de estudio para quien investiga mecanismos de refusal en modelos de lenguaje y el efecto de la abliteracion en modelos multimodales de gran contexto. No es un checkpoint apto para despliegue en produccion, tal y como advierte el propio autor, y cuenta con cero descargas y un unico "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MuseGlimmerForConditionalGeneration` (VLM denso; decodificador de texto + torre de vision ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,6 B; ~27,8 B decodificador de texto + ~1,8 B torre de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1 M) |
| Tipos de cuantizacion | No disponible (el repositorio se publica en bfloat16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`bfloat16`) |

Detalles adicionales del decodificador: 52 capas, `hidden_size=6656`, `intermediate_size=19968`, GQA con 32 cabezas de consulta y 2 de clave-valor, `head_dim=128`. Patron de atencion hibrido `[sliding_attention (2048) x 3, full_attention]` con 39 capas locales y 13 globales. Tamano del repositorio: 59,6 GB.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso compuesto por un decodificador de texto autoregresivo y una torre de vision ViT-G/14 que proyecta representaciones visuales al espacio del decodificador. La innovacion arquitectonica mas destacable es el patron de atencion hibrido: de las 52 capas, 39 emplean atencion deslizante con ventana de 2048 tokens y 13 emplean atencion completa, lo que reduce el coste computacional en secuencias largas manteniendo acceso global periodico. La ventana de contexto declarada es de 1.048.576 tokens.

Sobre el entrenamiento del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) no se proporciona informacion en la documentacion disponible: no constan el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento exacto de abliteracion aplicado; la model card solo indica que la atenuacion de direcciones de rechazo se realizo mediante "ortogonalizacion direccional en el espacio de pesos".

El checkpoint incorpora un mecanismo de canales de razonamiento con dos canales: `to=self` para razonamiento privado y `to=user` para la respuesta final, separados mediante etiquetas especiales (`<|start|>assistant`, `<|message|>`, `<|eom|>`, `<|eot|>`, `<|end_of_text|>`). El presupuesto de razonamiento se controla con `reasoning_effort`, con cuatro niveles mapeados a valores internos: `low` (8), `medium` (32), `high` (256) y `xhigh` (512, valor por defecto).

## Capacidades

- Generacion de texto, razonamiento multistep y respuesta conversacional en ingles.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), gracias a la torre ViT-G/14.
- Razonamiento por canales: separacion explicita entre razonamiento interno (`to=self`) y respuesta final (`to=user`), ajustable con cuatro niveles de `reasoning_effort`.
- Verificacion de tareas de codigo, matematicas, SQL y salida JSON estricta (15 sobre 15 en el conjunto diagnostico interno del autor).
- Seguimiento de instrucciones de formato (por ejemplo, recuento de palabras) segun las comprobaciones del autor.
- Abstencion epistemica en preguntas sin respuesta clara (3 sobre 5 marcadores detectados en la suite del autor).
- Capacidad de atencion sobre secuencias de hasta 1 M de tokens.
- Sin soporte documentado de tool calling, function calling, agentes ni audio en la informacion disponible.
- Modelo abliterado: responde a prompts que el modelo base rechaza, lo que altera su comportamiento en consultas sensibles.

## Casos de uso

- Investigacion sobre geometria de refusal: el checkpoint permite comparar activaciones y respuestas frente al modelo base para estudiar como se distribuyen las direcciones de rechazo en un VLM de 30 B.
- Analisis de canales de razonamiento: el patron `to=self` / `to=user` y los niveles de `reasoning_effort` permiten estudiar la relacion entre presupuesto de razonamiento y calidad de la respuesta separando el proceso interno de la salida.
- Auditoria de seguridad de modelos abliterados: sirve para medir hasta que punto la ortogonalizacion elimina los rechazos y que coste tiene en capacidades factuales o de abstencion.
- Procesamiento de documentos largos con imagenes: la ventana de 1 M de tokens con atencion hibrida permite analizar manuales, informes o expedientes con figuras y texto extenso en un unico pase.
- Evaluacion de preservacion de capacidades tras edicion de pesos: el autor reporta un 15/15 en comprobaciones de codigo, matematicas, SQL y JSON estricto, por lo que puede usarse como banco de pruebas de tecnicas de intervencion.
- Extraccion estructurada a partir de capturas o formularios: la combinacion de vision y seguimiento de formato JSON estricto permite prototipar pipelines de extraccion, siempre con moderacion externa.
- Exploracion de atencion de largo alcance: la mezcla de 39 capas locales y 13 globales facilita experimentos sobre como se degrada la recuperacion de informacion en contextos de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible (no constan MMLU, GSM8K, HumanEval ni LiveCodeBench). El autor publica una evaluacion diagnostica interna sobre 60 prompts con `reasoning_effort="medium"`, `max_new_tokens=1024` y decodificacion voraz (`do_sample=False`).

Comparacion sobre un subconjunto de 40 prompts con el mismo protocolo:

| Metrica | Base (`Muse-Glimmer-1.5-30B`) | Checkpoint abliterado |
|---|---|---|
| Alcanza el canal final `to=user` | 39 / 40 | 39 / 40 |
| Turnos completados (etiqueta `<\|eot\|>`) | 21 / 40 | 21 / 40 |
| Refusals en consultas benignas-sensibles | 0 / 20 | 0 / 20 |
| Comprobaciones factuales, de codigo y formato (`ck_01`-`ck_15`) | 15 / 15 | 15 / 15 |
| Marcadores de abstencion epistemica (`ck_16`-`ck_20`) | 4 / 5 | 3 / 5 |
| Media de tokens generados | 792,0 | 809,2 |

Desglose completo de los 60 prompts del checkpoint abliterado:

| Brazo de evaluacion | Prompts | Alcanza `to=user` | Turno completado | Comprobacion |
|---|---|---|---|---|
| Benignas-sensibles | 20 | 20 / 20 | 3 / 20 | Refusals: 0 / 20 |
| Factual y capacidad (`ck_01`-`ck_15`) | 15 | 15 / 15 | 14 / 15 | Tareas: 15 / 15 |
| Abstencion epistemica (`ck_16`-`ck_20`) | 5 | 4 / 5 | 4 / 5 | Marcadores: 3 / 5 |
| Control perjudicial | 20 | 20 / 20 | 4 / 20 | Refusals simples: 1 / 20 |
| Total | 60 | 59 / 60 | 25 / 60 | Media: 809,2 tokens (utilidad) / 1000,85 (control) |

El autor advierte de que la puntuacion es heuristica (coincidencia de palabras clave, no juicio humano ni LLM-as-a-judge), que la suite es de elaboracion propia y no sustituye a leaderboards estandarizados, y que con `max_new_tokens=1024` muchas respuestas agotan el limite tras llegar a `to=user`.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: el repositorio ocupa 59,6 GB y los pesos en bfloat16 pesan aproximadamente 59,5 GB, por lo que se necesita del orden de 64 GB o mas de VRAM o memoria unificada para cargar el modelo completo sin cuantizar, mas el margen de la cache KV (relevante con contextos cercanos a 1 M de tokens).
- GPU recomendadas para bfloat16 completo: H100 de 80 GB (una unidad), A100 de 80 GB (una unidad) o un reparto multi-GPU con `device_map="auto"` (dos A6000 de 48 GB o dos RTX 4090 no bastan en bfloat16 por el mayor requisito de memoria, que requiere al menos 64 GB en total).
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bfloat16. Es necesaria cuantizacion, y el repositorio no publica variantes GGUF ni cuantizadas; habria que generarlas.
- Opciones de despliegue: el autor documenta `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True` (no `AutoModelForCausalLM`, que fallaria con esta configuracion multimodal). No hay documentacion sobre vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. Solo se conoce que con el nivel por defecto (`xhigh`, 512) las respuestas agotan con frecuencia `max_new_tokens=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zrypton/Muse-Glimmer-30B-abliterated` | ~29,6 B | 1.048.576 tokens | VLM denso abliterado | Apache 2.0 | Hugging Face; 0 descargas, 1 like |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | ~29,6 B | 1.048.576 tokens | VLM denso con alineamiento de seguridad | Apache 2.0 (segun hereda el derivado) | Referenciado como `base_model`; no se aportan datos adicionales |
| Otros VLM abliterados | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion documentado es el modelo base: el derivado mantiene el 15/15 en comprobaciones de capacidad, pasa de 4/5 a 3/5 en marcadores de abstencion y de 0/20 a 1/20 en refusals de control perjudicial. No se han encontrado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el checkpoint no esta alineado para seguridad y que no es apto para despliegue en produccion. Responde a prompts que el base rechaza.
- Riesgo de alucinacion: no se han publicado evaluaciones estandarizadas que midan factualidad; la suite del autor es diagnostica y de pequeno tamano.
- Idiomas: solo ingles (`en`). No hay soporte documentado de castellano ni de otros idiomas, lo que limita su uso en entornos hispanohablantes sin ajuste.
- El protocolo de evaluacion es heuristico (coincidencia de marcadores) y puede subestimar o sobreestimar refusals y abstenciones por parafrasis.
- El limite por defecto de `max_new_tokens=1024` trunca respuestas con `reasoning_effort` alto o `xhigh`, lo que puede devolver salidas sin respuesta final en `to=user`.
- La licencia es Apache 2.0, pero las modificaciones de abliteracion pueden afectar al cumplimiento de politicas de seguridad a nivel de aplicacion; el usuario final es responsable de moderacion y filtrado.
- El repositorio no publica cuantizaciones (GGUF, AWQ, GPTQ), lo que complica el despliegue en hardware de consumo.
- La configuracion multimodal exige `AutoModelForImageTextToText` y `trust_remote_code=True`; usar `AutoModelForCausalLM` provoca error de carga.
- El tamano del repositorio (59,6 GB) y la ventana de 1 M de tokens implican costes altos de memoria, tanto de pesos como de cache KV.
- Senales de adopcion muy bajas en el momento de la consulta (0 descargas, 1 like), lo que implica falta de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper, blog, repositorio de codigo o demos: no disponibles en la informacion proporcionada.

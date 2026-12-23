# voidash/cotty

## Resumen

Cotty v1 es un adaptador LoRA de estilo de escritura publicado por el usuario voidash bajo licencia Apache-2.0, entrenado sobre el modelo base mistralai/Mistral-Nemo-Base-2407. No es un modelo completo, sino un adaptador de rango 48 y alpha 96 (FP16) que modifica la voz de generacion del modelo base para producir ensayos analiticos, explicaciones cientificas, textos de historia y no ficcion general. El repositorio ocupa 0,7 GB e incluye los pesos en dos formatos: safetensors para PEFT y un GGUF v3 para llama.cpp.

El adaptador aplica una permutacion inversa RoPE (T_inv) sobre q_proj y k_proj, de modo que los pesos safetensors coinciden exactamente con la ruta de llama.cpp y permiten usar el mismo adaptador en transformers+PEFT, vLLM o MLX sin discrepancias numericas. El prompt de entrenamiento usa delimitadores `<source>` y `</source>` seguidos de `<article>` y el token de parada `</article>`, lo que fija un contrato de entrada muy concreto: un borrador o texto fuente y una salida reescrita con la voz Cotty.

Su relevancia es acotada pero clara: sirve como ejemplo de adaptador de estilo ligero y portable entre ecosistemas (HF PEFT, GGUF, MLX), con receta de entrenamiento abierta en GitHub y un servidor MLX optimizado para Apple Silicon. No es un modelo de proposito general ni compite en benchmarks de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral-Nemo-Base-2407 |
| Parametros totales | No disponible (adaptador LoRA con r=48, alpha=96; el modelo base no se especifica en la informacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | Adaptador en FP16; el modelo base admite las cuantizaciones propias de Mistral-Nemo (p. ej. Q4_K_M en GGUF, 4-bit en MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF v3 (cotty-v1-mistral-nemo-r48.gguf) |

## Arquitectura y entrenamiento

Cotty v1 es un adaptador LoRA de rango 48 y alpha 96 en FP16 montado sobre mistralai/Mistral-Nemo-Base-2407. El adaptador modifica las proyecciones del transformer base; no se anaden capas nuevas ni se cambia la arquitectura del modelo subyacente. El repositorio incluye una nota tecnica sobre paridad RoPE: los pesos safetensors llevan aplicada la permutacion inversa exacta de GGUF (T_inv) en q_proj y k_proj, de forma que HF PEFT, vLLM y MLX producen los mismos resultados que llama.cpp sin necesidad de conversiones adicionales.

El entrenamiento se realizo con un formato de prompt fijo: el texto fuente se envuelve entre `<source>` y `</source>`, seguido de `<article>` como prefijo de generacion y `</article>` como token de parada. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. El autor publica la receta completa de entrenamiento y el codigo en github.com/voidash/cotty, y ofrece un servicio externo (unlect.xyz) para entrenar LoRA sobre documentos propios.

## Capacidades

- Generacion de texto en ingles con una voz de escritura concreta orientada a ensayo analitico, divulgacion cientifica, historia y no ficcion general.
- Reescritura de borradores: toma un texto fuente y devuelve una version con el estilo Cotty, respetando los delimitadores `<source>`/`</source>`/`<article>`.
- Estilo consistente entre generaciones gracias al adaptador de rango 48.
- Compatibilidad con multiples runtimes de inferencia: transformers+PEFT, vLLM, llama.cpp (via GGUF) y MLX en Apple Silicon.
- Soporte de multiples adaptadores simultaneos en el servidor MLX del autor (GPU-merged 8-bit multi-LoRA con cache KV compartida por prefijo y muestreo DRY disperso).
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. El adaptador esta orientado exclusivamente a generacion de texto estilistico.

## Casos de uso

- Reescritura de articulos de divulgacion cientifica: se introduce un borrador tecnico entre `<source>` y `</source>` y el adaptador devuelve una version con tono de explicador, adecuada para publicar en un blog o newsletter.
- Edicion de ensayos de opinion o analisis: el adaptador unifica la voz de varios autores o borradores en un estilo coherente antes de la revision editorial final.
- Generacion de contenido historico y no ficcion: a partir de notas o fuentes estructuradas, el modelo produce parrafos narrativos con la voz Cotty, util para libros blancos o articulos largos.
- Prototipado de asistentes de escritura en Apple Silicon: el servidor MLX del autor permite servir el adaptador en Macs de 16-24 GB (runtime LoRA de baja memoria) o de 32+ GB (multi-LoRA fusionado en 8 bits), lo que facilita demos locales sin GPU dedicada.
- Integracion en pipelines de edicion con llama.cpp: el GGUF v3 se carga con `llama-server --lora` junto a una cuantizacion Q4_K_M del modelo base, lo que permite desplegar el adaptador en CPU o GPU de gama media.
- Experimentacion academica con adaptadores de estilo: al estar abierta la receta de entrenamiento y el codigo, sirve como base para estudiar transferencia de estilo, paridad RoPE entre formatos y tecnicas de LoRA multi-adaptador.
- Personalizacion de voz editorial en flujos internos: el autor ofrece entrenar LoRA sobre documentos propios, de modo que el adaptador puede sustituirse por uno afinado con el corpus de una organizacion manteniendo el mismo contrato de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 342 MB en FP16 (safetensors o GGUF). El requisito real de VRAM lo determina el modelo base Mistral-Nemo-Base-2407, cuyos pesos completos no se detallan en la informacion disponible.
- En Apple Silicon, el autor documenta dos configuraciones: Macs de 16-24 GB con runtime LoRA de baja memoria sobre mlx-community/Mistral-Nemo-Base-2407-4bit, y Macs de 32+ GB con servidor multi-LoRA fusionado en 8 bits (`--max-mem-gb 22 --cache-mem-gb 2` como ejemplo).
- En llama.cpp, el adaptador se combina con una cuantizacion del modelo base (el ejemplo usa Mistral-Nemo-Base-2407-Q4_K_M.gguf), por lo que el consumo depende de esa cuantizacion.
- Opciones de despliegue documentadas: transformers + peft, vLLM, llama.cpp (`llama-server --lora`) y MLX (`unlect_serve.mlx_gen_server` y `unlect_serve.mlx_gen_server_lowmem`).
- No se publican cifras de latencia ni throughput. El servidor MLX de 32+ GB menciona cache KV compartida por prefijo y muestreo DRY disperso, pero sin numeros asociados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Cotty v1 (voidash/cotty) | LoRA sobre Mistral-Nemo-Base-2407 | r=48, alpha=96 (adaptador de 342 MB) | No disponible | Apache-2.0 | Voz de escritura para ensayo y no ficcion; formatos safetensors y GGUF; paridad RoPE con llama.cpp |
| Mistral-Nemo-Base-2407 | Modelo base completo | No disponible en la informacion | No disponible | Apache-2.0 | Base sobre la que se monta Cotty; sin adaptador de estilo |
| Adaptadores de estilo genericos (p. ej. LoRA de writing-style en el Hub) | LoRA | Variable | No disponible | Variable | No se dispone de datos concretos de comparacion en la informacion proporcionada |

No se dispone de benchmarks ni de comparativas cuantitativas con alternativas en la informacion disponible; la comparativa se limita a tipo de artefacto, licencia y formato.

## Limitaciones y advertencias

- Los adaptadores de voz unica sacrifican precision factual a cambio de solapamiento de fraseo en pasajes densos, cuantitativos, legales o tecnicos; el autor recomienda verificar numeros, entidades y afirmaciones antes de publicar textos de alto riesgo.
- El adaptador rinde mejor en ensayos, explicadores y no ficcion general que en ficcion corta o bloques de codigo breves.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se documentan sesgos especificos, pero al heredar el modelo base Mistral-Nemo-Base-2407 arrastra los sesgos de su corpus de entrenamiento, no detallado en la ficha.
- Riesgo de alucinacion presente, como en cualquier modelo generativo; el autor lo advierte explicitamente para textos de alta criticidad.
- La licencia Apache-2.0 permite uso comercial del adaptador, pero el uso en produccion depende tambien de los terminos del modelo base Mistral-Nemo-Base-2407, que no se detallan en la informacion proporcionada.
- El contrato de prompt es estricto: fuera de los delimitadores `<source>`/`</source>`/`<article>` y del token de parada `</article>`, el comportamiento del adaptador no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/voidash/cotty
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Codigo, receta de entrenamiento y servidor MLX: https://github.com/voidash/cotty
- Servicio de entrenamiento de LoRA sobre documentos propios: https://unlect.xyz
- Cuantizacion MLX del modelo base usada en los ejemplos: https://huggingface.co/mlx-community/Mistral-Nemo-Base-2407-4bit

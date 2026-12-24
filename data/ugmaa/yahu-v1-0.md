# ugmaa/Yahu-v1.0

## Resumen

YahLLM-v1.0-Base es un modelo de lenguaje causal decoder-only de 279 649 664 parametros (~280M) desarrollado por el usuario ugmaa y publicado en Hugging Face bajo el identificador ugmaa/Yahu-v1.0. Se trata de la primera generacion de la familia YahLLM, entrenada integramente desde cero en PyTorch puro (sin frameworks de entrenamiento de terceros) y orientada al idioma ruso, con un tokenizador Byte-Level BPE propio de 16 384 tokens.

El modelo se distribuye como checkpoint base (pre-trained), sin instruccion posterior (SFT), por lo que su funcion principal es la continuacion de texto y servir de punto de partida para ajuste fino por parte de investigadores y desarrolladores. Su relevancia radica en ser un ejercicio abierto de entrenamiento completo end-to-end en ruso —tokenizador, arquitectura, datos y scripts— con licencia Apache 2.0 y scripts de SFT, pre-entrenamiento continuado y expansion de profundidad incluidos en el repositorio.

La arquitectura sigue el patron de los transformers decoder-only modernos estilo LLaMA-3/Qwen: 22 capas, dimension de modelo 896, atencion con agrupacion de consultas (14 Query / 7 Key-Value), MLP SwiGLU, RMSNorm y RoPE. Con 1024 tokens de contexto y ~3.93 mil millones de tokens de entrenamiento, es un modelo pequeno de investigacion mas que un asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (estilo LLaMA-3 / Qwen), 22 capas, d_model 896 |
| Parametros totales | 279 649 664 (~280M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (RoPE con extension dinamica hasta 4096) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en bfloat16; no se publican pesos cuantizados) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint `YahLLM-v1.0-Base.pt`); sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 22 capas, dimension de modelo 896, 14 cabezas de consulta (Query) y 7 de clave-valor (GQA), MLP SwiGLU con `ffn_hidden = 3584`, normalizacion RMSNorm con `eps = 1e-6` y atado de pesos (weight tying). El posicionamiento es RoPE con `theta = 10000.0` y extension dinamica hasta 4096 tokens. El tokenizador es un Byte-Level BPE propio con vocabulario de 16 384, disenado especificamente para ruso.

El entrenamiento se realizo integramente desde cero en PyTorch puro, durante 30 000 pasos en bfloat16 sobre aproximadamente 3.93 mil millones de tokens. La perdida de validacion final fue de 2.6572, partiendo de 9.86. La model card indica que el modelo no recibio SFT; se espera una version conversacional YahLLM-v1.1-Instruct con contexto ampliado. Ademas, el repositorio incluye scripts de SFT con formato ChatML, pre-entrenamiento continuado con extension de contexto (seq_len 4096, `rope_theta 100000`) y depth upscaling con inicializacion a cero para anadir capas.

## Capacidades

- Continuacion de texto en ruso (text completion) a partir de un prompt.
- Generacion autoregresiva con control de temperatura y muestreo (`multinomial` con softmax a temperatura 0.8 en el ejemplo de la model card).
- Base para ajuste fino supervisado (SFT) con formato ChatML mediante scripts incluidos.
- Base para pre-entrenamiento continuado en corpus propios y extension de longitud de contexto hasta 4096 tokens, segun los scripts proporcionados.
- Base para depth upscaling (adicion de capas) con inicializacion a cero.
- No soporta tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo base sin entrenamiento de instrucciones.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues: solo ruso declarado; no se documentan niveles en otros idiomas.

## Casos de uso

- Experimentacion academica con modelos de lenguaje en ruso: el modelo permite reproducir el ciclo completo de tokenizacion, pre-entrenamiento y evaluacion en un equipo de investigacion pequeno gracias a sus ~280M de parametros y su licencia permisiva.
- Generacion de texto libre en ruso para aplicaciones creativas: continuar frases, generar parrafos o ensayos con un contexto de 1024 tokens como base, aceptando que la calidad es la de un pre-entrenamiento corto.
- Punto de partida para SFT en dominio especifico: usar los scripts `4_sft_finetune.py` con formato ChatML sobre corpus propios (40 000 ejemplos por omision en `--hf_limit`) para crear asistentes especializados.
- Pre-entrenamiento continuado con corpus propios: aplicar `3_pretrain.py --continued_pretrain` con `--seq_len 4096` y `--rope_theta 100000` para adaptar el modelo a jerga tecnica, legal o medica en ruso y ampliar el contexto.
- Expansion de profundidad experimental: emplear `expand_layers.py --add_layers 6` (depth upscaling con inicializacion a cero) en estudios de escalado de arquitectura.
- Linea base de investigacion sobre leyes de escalado en ruso: comparar la perdida de validacion (2.6572 tras 30k pasos, ~3.93B tokens) con arquitecturas similares para analizar eficiencia de parametros.
- Reproduccion de pipeline completo en PyTorch puro: util como referencia docente de entrenamiento de un LLM desde cero, incluyendo tokenizador propio.

## Benchmarks y rendimiento

La model card reporta un benchmark propio (no estandar) ejecutado con `benchmark.py` en modo de finalizacion de texto (Base Completion), antes de SFT:

| Metrica | Resultado |
|---|---|
| Erudicion y hechos | 10,0% |
| Logica y matematicas | 20,0% |
| Seguimiento de instrucciones | 12,5% |
| Puntuacion global (Overall) | 10,6% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card aclara que estos valores son una linea base para comparar con versiones posteriores del proyecto (v1.1 a v1.3), no un indice de utilidad en aplicaciones reales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~560 MB de pesos (2 bytes por parametro), con un pico adicional por activaciones y cache KV; en la practica cabe con holgura en cualquier GPU consumer con 4 GB o mas.
- En cuantizacion de 4 bits: menos de 200 MB de pesos mas cache KV, desplegable incluso en CPU; sin embargo, el repositorio no publica pesos cuantizados ni conversion GGUF, por lo que la cuantizacion requeriria convertir el checkpoint `.pt` a un formato compatible.
- GPU recomendadas: RTX 3060/4060 en adelante; tambien funciona en GPUs de centro de datos (A100, H100) aunque el modelo esta muy infrautilizado en esas tarjetas.
- Caben en GPU consumer antiguas y modestas (por ejemplo, GTX 1660, RTX 2060) siempre que se disponga de al menos 2-4 GB libres.
- Opciones de despliegue: el ejemplo oficial usa PyTorch, `transformers` (solo el tokenizador `PreTrainedTokenizerFast`) y `tokenizers`; no hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI. Seria necesario convertir el checkpoint a safetensors y a un formato de servidor para usar estas herramientas.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. Con un bucle de generacion manual en PyTorch (el ejemplo de la model card) el throughput sera bajo comparado con servidores optimizados.

## Comparativa con modelos similares

No se dispone de datos comparativos directos en la informacion proporcionada. Como referencia de categoria, los modelos decoder-only rusos de tamano similar (por ejemplo, modelos de ~300M de parametros) no aparecen comparados en la model card. La tabla siguiente recoge unicamente los datos verificados del modelo:

| Modelo | Parametros | Contexto | Licencia | Benchmark publicado |
|---|---|---|---|---|
| YahLLM-v1.0-Base | ~280M | 1024 (hasta 4096 con extension RoPE) | Apache 2.0 | Benchmark propio: 10,6% global |
| Alternativas rusas de ~300M | no disponible | no disponible | no disponible | no disponible |
| Modelos multilingues de ~300M de referencia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un pre-entrenamiento (base); no ha pasado SFT y no sigue instrucciones de forma fiable (12,5% en la prueba propia de seguimiento de instrucciones).
- Erudicion baja (10,0%) y logica/matematicas limitadas (20,0%): el riesgo de alucinacion es alto y el modelo no debe usarse como fuente de hechos.
- Contexto de solo 1024 tokens en configuracion base; ampliar a 4096 requiere reconfigurar RoPE y pre-entrenamiento continuado segun los scripts, sin garantias de calidad.
- Solo soporta ruso; no hay evaluacion en otros idiomas ni tokenizador multilingue.
- Entrenado con ~3.93 mil millones de tokens, un volumen muy inferior al de modelos de referencia del mismo tamano; la calidad sera correspondientemente limitada.
- No se documentan sesgos, composicion del dataset ni proceso de filtrado, por lo que no es posible evaluar riesgos de contenido.
- Licencia Apache 2.0 permite uso comercial y modificacion, con la peticion del autor de citar el proyecto YahLLM al reutilizar o ajustar el modelo.
- No hay pesos en safetensors ni GGUF, ni integracion documentada con servidores de inferencia; para produccion habria que convertir el checkpoint y validar el pipeline.
- El repositorio publica `model.py` y el checkpoint (`YahLLM-v1.0-Base.pt`); la carga se realiza con `torch.load(..., weights_only=False)`, lo que exige confiar en el codigo del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha; no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ugmaa/Yahu-v1.0
- Repositorio de scripts (referenciado en la model card, sin URL explicita): scripts `3_pretrain.py`, `4_sft_finetune.py`, `expand_layers.py`, `benchmark.py`, `model.py`, `tokenizer_yahllm`
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio GitHub: no disponible

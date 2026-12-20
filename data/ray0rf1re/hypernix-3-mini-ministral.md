# ray0rf1re/HyperNix.3-mini-ministral

## Resumen

HyperNix.3-mini-ministral es un modelo de lenguaje base de 48,7 millones de parametros desarrollado por el usuario ray0rf1re, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una conversion del modelo original HyperNix.3-mini (arquitectura HyperNix0xV2) al formato `MinistralForCausalLM` de Transformers, de modo que puede cargarse con una version estandar de la libreria sin codigo personalizado. Los pesos son los originales, unicamente renombrados, y los logits coinciden exactamente con los del modelo fuente (diferencia maxima absoluta de 0.0 en fp32).

El modelo fue preentrenado desde cero sobre el dataset `HuggingFaceFW/fineweb-edu` y esta orientado exclusivamente al ingles. Su arquitectura es equivalente a la de Ministral: RMSNorm, RoPE con theta 1e5, atencion con query agrupadas (8 cabezas de query y 2 de clave/valor, head_dim 64), MLP SwiGLU y embeddings atados. Consta de 8 capas con atencion completa en todas ellas y una longitud de contexto de 512 tokens.

Es relevante como ejemplo de modelo pequeno preentrenado desde cero y de conversion de formatos entre arquitecturas propietarias y estandares de Transformers. No obstante, se trata de un modelo base sin ajuste por instrucciones ni alineacion, con una perplejidad en wikitext de aproximadamente 13.500, por lo que su calidad de generacion es debil y repetitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Ministral (RMSNorm, RoPE theta 1e5, GQA 8 query / 2 KV, head_dim 64, SwiGLU, embeddings atados, 8 capas con atencion completa) |
| Parametros totales | 48.706.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repositorio ocupa 0,2 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers `MinistralForCausalLM`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HyperNix0xV2, descrita por el autor como identica a la de Ministral: normalizacion RMSNorm, codificacion posicional rotatoria RoPE con theta 1e5, atencion con query agrupadas (8 cabezas de query y 2 de clave/valor con head_dim 64), MLP SwiGLU y embeddings atados entre entrada y salida. El checkpoint tiene 8 capas, todas con atencion completa (`layer_types` es `full_attention` en todas), ya que el modelo original se entreno con `use_sliding_window: false`. Transformers exige un valor de `sliding_window` para construir las mascaras, que se fija a 512 tokens (el contexto) aunque no se utiliza.

El preentrenamiento se realizo desde cero sobre `HuggingFaceFW/fineweb-edu`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card indica explicitamente que el modelo nunca ha sido ajustado por instrucciones, ajustado para chat ni alineado. La conversion a formato Ministral solo renombra los tensores (`embed.embed` a `model.embed_tokens`, `blocks.i.norm1`/`norm2` a `input_layernorm`/`post_attention_layernorm`, `attn` a `self_attn`, `ffn` a `mlp`, `norm_out` a `model.norm`), sin modificar los valores.

## Capacidades

- Generacion de texto autoregresiva basica en ingles (modelo base, completa texto).
- No dispone de modo de razonamiento, etiquetas think ni capacidades de vision o audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- Tokenizador propio de 32.000 tokens con `<|endoftext|>` (id 0) y `<|pad|>` (id 1).
- Compatible con la libreria Transformers estandar sin codigo personalizado.

## Casos de uso

- Experimentacion academica con modelos pequenos: util como banco de pruebas para estudiar el comportamiento de modelos preentrenados desde cero de ~49M de parametros y comparar su perplejidad frente a otros modelos pequenos.
- Investigacion sobre conversion de formatos: sirve como caso practico de migracion de pesos de una arquitectura propia (BrewerModel) a `MinistralForCausalLM` verificando equivalencia de logits.
- Pruebas de infraestructura de inferencia: al caber en cualquier GPU consumer y ocupar ~0,2 GB, permite validar pipelines de Transformers, servidores de inferencia o scripts de generacion antes de escalar a modelos mayores.
- Generacion de texto de relleno o sintetico en entornos de prueba: para prototipos donde no importa la calidad del texto y se necesita un modelo ligero que complete secuencias cortas (hasta 512 tokens).
- Educacion y demostraciones: ejemplo didactico de un transformer decoder-only completo con GQA, RoPE y SwiGLU en un tamano manejable para inspeccionar pesos y activaciones.
- Base para fine-tuning experimental: punto de partida para quien quiera experimentar con ajuste supervisado o alineacion sobre un modelo Apache 2.0 de bajo coste computacional, aunque su calidad base es muy limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card original es una perplejidad en wikitext de aproximadamente 13.500, lo que indica una calidad de generacion debil y repetitiva.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (48,7M de parametros, ~0,2 GB de pesos) y del orden de 0,1-0,2 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: Transformers (libreria nativa), y potencialmente vLLM, llama.cpp u Ollama si se convierte a los formatos correspondientes, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HyperNix.3-mini-ministral | 48,7M | 512 | Apache 2.0 | Base, preentrenado desde cero, solo ingles, perplejidad wikitext ~13.500 |
| HyperNix.3-mini (original) | 48,7M | 512 | Apache 2.0 | Mismo modelo en formato BrewerModel propio |
| GPT-2 small | 124M | 1.024 | MIT | Base, ingles, ampliamente usado como referencia |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Base/ajustado, multilingue, calidad muy superior |

No se dispone de datos de benchmarks del modelo para una comparacion cuantitativa con las alternativas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineacion: no responde a instrucciones ni mantiene conversaciones.
- Calidad de generacion muy baja: la perplejidad en wikitext de ~13.500 implica texto repetitivo y poco coherente.
- Contexto muy corto: 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Solo ingles; no hay soporte multilingue.
- Riesgo elevado de alucinacion y de generar contenido sin sentido.
- Sesgos desconocidos: no se documenta analisis de sesgos del dataset `fineweb-edu` ni del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo hace inadecuado para produccion.
- No hay garantia de soporte ni mantenimiento por parte del autor.
- El campo `sliding_window` del configuracion se fija a 512 aunque no se usa; puede confundir en inspecciones de configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/HyperNix.3-mini-ministral
- Modelo base original: https://huggingface.co/ray0rf1re/HyperNix.3-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

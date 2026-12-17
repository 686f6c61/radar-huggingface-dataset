# ray0rf1re/HyperNix.3-mini-ministral

## Resumen

HyperNix.3-mini-ministral es la conversión al formato nativo de Transformers (`MinistralForCausalLM`) del modelo base HyperNix.3-mini, un modelo de lenguaje de 48,7 millones de parámetros entrenado desde cero por el usuario ray0rf1re sobre el dataset HuggingFaceFW/fineweb-edu. La conversión no altera los pesos: únicamente renombra las capas internas para que el checkpoint cargue con una versión estándar de Transformers sin código personalizado, y sus logits son idénticos (diferencia máxima absoluta de 0,0 en fp32) a los del `BrewerModel` original.

Arquitectónicamente sigue el esquema de Ministral: RMSNorm, RoPE con theta 1e5, atención con grouped-query attention (8 cabezas de consulta y 2 de clave/valor, head_dim 64), MLP SwiGLU y embeddings atados. Consta de 8 capas, todas con atención completa (la ventana deslizante de 512 tokens que exige la implementación de Ministral en Transformers se declara pero no se usa).

Es relevante como ejemplo de modelo pequeño entrenado desde cero con licencia Apache 2.0 y como caso de estudio de conversión de checkpoints a arquitecturas estándar. Conviene subrayar que se trata de un modelo base sin ajuste por instrucciones ni alineación, con una perplejidad en wikitext de aproximadamente 13.500, por lo que la calidad del texto generado es baja y repetitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (RMSNorm, RoPE theta 1e5, GQA 8Q/2KV, head_dim 64, SwiGLU, embeddings atados) |
| Parametros totales | 48.706.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Transformers, sin configuraciones publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con atención completa en todas ellas (`layer_types` es `full_attention` en toda la pila). Usa RMSNorm para normalizacion, RoPE con theta 1e5, grouped-query attention con 8 cabezas de consulta y 2 de clave/valor de dimension 64, MLP SwiGLU y embeddings atados entre entrada y salida. El vocabulario del tokenizador es de 32.000 tokens, con `<|endoftext|>` en el id 0 y `<|pad|>` en el id 1.

El entrenamiento se realizo desde cero (`pretrained-from-scratch`) sobre el dataset HuggingFaceFW/fineweb-edu, segun los metadatos del repositorio. La model card no detalla el numero de tokens vistos, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; un modelo base de este tipo no ha recibido ajuste por instrucciones ni alineacion. La innovacion destacable de este checkpoint concreto es la conversion de pesos al formato `MinistralForCausalLM` de Transformers, con renombrado de capas (`embed.embed` a `model.embed_tokens`, `blocks.i.norm1`/`norm2` a `input_layernorm`/`post_attention_layernorm`, `attn` a `self_attn`, `ffn` a `mlp`, `norm_out` a `model.norm`) y equivalencia numerica verificada frente al modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, completado de texto).
- Razonamiento, codigo y matematicas: no disponible como capacidades declaradas; al ser un modelo base de 48,7 M de parametros sin ajuste, no se espera un rendimiento util en estas tareas.
- Tool calling / function calling: no soportado (modelo base sin ajuste).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: ninguna declarada (sin modo thinking, vision ni audio).
- Carga directa con Transformers sin codigo personalizado, gracias a la conversion al formato Ministral.

## Casos de uso

- Investigacion y docencia sobre entrenamiento desde cero: el modelo permite estudiar el comportamiento de un transformer pequeno entrenado sobre fineweb-edu y comparar curvas de perplejidad con otros modelos de escala similar.
- Validacion de pipelines de conversion de checkpoints: sirve como referencia para verificar que una conversion a `MinistralForCausalLM` preserva los logits (aqui, diferencia maxima de 0,0 en fp32) antes de aplicar el mismo procedimiento a modelos mayores.
- Pruebas de infraestructura de inferencia: con 48,7 M de parametros y 0,2 GB de repo, es util para validar despliegues de Transformers, servidores de inferencia o entornos de CI sin coste de GPU apreciable.
- Generacion de texto exploratoria en ingles: puede completar frases o parrafos cortos dentro de su contexto de 512 tokens, aunque con calidad baja y tendencia a la repeticion (perplejidad en wikitext de unos 13.500).
- Benchmark de tokenizadores: su vocabulario de 32.000 tokens permite experimentar con tokenizacion y analisis de vocabulario en modelos pequenos.
- Base para experimentos de ajuste fino: al ser un modelo base con licencia Apache 2.0, puede usarse como punto de partida para probar tecnicas de fine-tuning o alineacion en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card original es una perplejidad en wikitext de aproximadamente 13.500, lo que indica una calidad de generacion baja y texto repetitivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (48,7 M de parametros, unos 195 MB de pesos) y del orden de 100-200 MB en fp16/bf16; el repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), y en principio cualquier runtime que soporte la arquitectura Ministral; no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperNix.3-mini-ministral | 48,7 M | 512 tokens | Perplejidad wikitext ~13.500 | Apache 2.0 | Hugging Face (410 descargas) |
| HyperNix.3-mini (original) | 48,7 M | 512 tokens | Identico (logits equivalentes) | Apache 2.0 | Hugging Face |
| Modelos comparables de ~50 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un modelo base: no ha recibido ajuste por instrucciones, ajuste conversacional ni alineacion; completa texto y no sigue instrucciones.
- Calidad muy baja: la perplejidad en wikitext de aproximadamente 13.500 anticipa texto debil y repetitivo.
- Contexto muy limitado: 512 tokens, insuficiente para tareas que requieran contexto largo.
- Solo ingles: no hay soporte multilingue declarado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre fineweb-edu es esperable que herede sesgos del corpus web.
- Riesgo de alucinacion: alto en el sentido de que el modelo no esta alineado y no verifica hechos; no debe usarse en produccion para generacion fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la calidad del modelo lo hace inadecuado para aplicaciones reales.
- Caveat tecnico: la implementacion de Ministral en Transformers exige un valor de `sliding_window` para construir las mascaras; aqui se fija a 512 tokens aunque no se usa, porque todas las capas son de atencion completa.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/HyperNix.3-mini-ministral
- Modelo base original: https://huggingface.co/ray0rf1re/HyperNix.3-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Banner del modelo: https://huggingface.co/spaces/ray0rf1re/HyperNix/resolve/main/banner.png

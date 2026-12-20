# tahamajs/qwen-2.5-0.5b-mixattention-moska-wikitext2

## Resumen
`tahamajs/qwen-2.5-0.5b-mixattention-moska-wikitext2` es un checkpoint derivado de Qwen2.5-0.5B en el que el autor, Mohammad Taha Majlesi (Hoosha AI), ha sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el módulo `mixattention_moska` (MixAttention-MoSKA / FASA), una atención dispersa sensible a frecuencia y varianza implementada en la librería NeuralOps. El modelo se ha reentrenado mediante destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`), partiendo de un punto de partida post-cirugía con perplejidad de 139,83 y alcanzando 25,97 en validación.

El interés del checkpoint es experimental y metodológico más que de producto: demuestra que es posible transplantar operadores de atención subcuadrática en un transformer causal pequeño (896 de dimensión oculta, 14 cabezas de consulta y 2 de clave/valor con GQA) y recuperar la calidad lingüística con solo 374 pasos de optimización (unos 180 segundos) y 17,9 GB de VRAM pico. El resultado es un modelo de 0,5B parámetros, licencia MIT, orientado a generación de texto en inglés, útil para investigar atención eficiente, destilación de representaciones y cirugía modular de modelos.

No obstante, conviene tratarlo como un artefacto de investigación: la atención dispersa solo se activa en autoatención no causal y se desactiva en decodificación incremental, por lo que en generación autorregresiva real el comportamiento efectivo vuelve a ser atención densa exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con cirugía de atención híbrida `hybrid_3_1` y módulo `MixAttentionMoSKA` (FASA) en 18 de 24 capas |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana nativa de Qwen2.5-0.5B; no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,44 MB; `attention_weights.safetensors` 86,23 MB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B`, un decoder causal con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas de clave/valor (GQA), `head_dim=64`. Sobre esa base se aplica un patrón de cirugía `hybrid_3_1`: 18 de las 24 capas se sustituyen por `mixattention_moska` mediante `QwenAttentionAdapter` (con expansión automática 7x de cabezas KV y contrato de `o_proj` único), mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan atención cuadrática completa como anclas.

El módulo MixAttention-MoSKA (FASA) es una atención dispersa sensible a frecuencia y varianza: en autoatención no causal y modelos tipo encoder poda K/V a los `fasa_keep_ratio` tokens más importantes según varianza/L2, preservando siempre el token 0; en decodificadores causales, cross-attention y decodificación incremental con `past_key_value`, omite la poda y ejecuta atención densa exacta. El entrenamiento consistió en destilación en dos etapas: una fase 1 de alineación con backbone congelado (113 pasos, 54,2 s, MSE y coseno de estados ocultos con peso 0,25) y una fase 2 de destilación multi-capa (261 pasos, 125,8 s, peso 0,50), con `seq_len=512`, `grad_accum=4`, `topk=64` y autocast FP16 con parámetros maestros FP32, totalizando 374 pasos y 180,3 s.

## Capacidades
- Generación de texto causal en inglés, con pipeline `text-generation` y soporte conversacional declarado.
- Razonamiento y generación de código y matemáticas heredados de Qwen2.5-0.5B, aunque degradados por el proceso de cirugía y destilación sobre un corpus pequeño.
- Autoatención bidireccional y cross-attention soportadas por el módulo (`supports_bidirectional`, `supports_cross_attention`), además de GQA nativo y RoPE (soporte de RoPE marcado como `N/A` en la tabla del módulo).
- Atención dispersa opcional en modo no causal; en decodificación incremental se ejecuta atención densa exacta.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible (no se documenta).
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: limitado a inglés según la ficha.

## Casos de uso
- Investigación en atención subcuadrática: punto de partida reproducible para medir el impacto de sustituir atención densa por FASA en un decoder causal pequeño, usando la perplejidad en WikiText-2 (25,97) como métrica de referencia.
- Destilación de conocimiento: ejemplo práctico de recuperación de calidad tras cirugía (de 139,83 a 25,97 de perplejidad en 374 pasos), útil para diseñar recetas de alineación de estados ocultos en modelos pequeños.
- Banco de pruebas de cirugía modular: permite validar el contrato `QwenAttentionAdapter` y la expansión 7x de cabezas KV en GQA antes de aplicarlo a modelos mayores.
- Generación de texto corta en inglés en entornos con pocos recursos: el checkpoint de 0,5B y ~1 GB en FP16 cabe en GPU de consumo para prototipos de completado de texto.
- Evaluación de perplejidad y ablaciones: el patrón `hybrid_3_1` con anclas en `[3, 7, 11, 15, 19, 23]` sirve para estudiar qué profundidades necesitan atención densa.
- Docencia y experimentación con NeuralOps: carga mediante `neuralops.hub.load_surgeried_model` para ilustrar el flujo de pesos quirúrgicos modulares desde el Hub.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 Validation Perplexity (final) | 25,97 | Resultado declarado por el autor, no verificado |
| Pre-KD Causal PPL (Stage 0) | 139,83 | Línea base zero-shot tras la cirugía |
| Delta de perplejidad | -113,86 | Recuperación tras destilación |
| Pasos totales de optimización | 374 (180,3 s) | Stage 1: 113 pasos; Stage 2: 261 pasos |
| VRAM pico en entrenamiento | 17.902 MB | Autocast FP16 con parámetros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos más overhead de activaciones y KV cache; el repositorio ocupa 0,1 GB según el Hub, con `model.safetensors` de 944,44 MB y `attention_weights.safetensors` de 86,23 MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el entrenamiento documentado usó 17.902 MB pico, compatible con A100/H100 o GPUs de 24 GB como la RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) para inferencia en FP16; en cuantización de 8 o 4 bits cabría en menos, aunque no se publican variantes cuantizadas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (requiere aplicar antes la cirugía con `apply_qwen_attention_surgery`) o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento (180,3 s para 374 pasos con `seq_len=512` y `grad_accum=4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-mixattention-moska-wikitext2` | 0,5B | No disponible | PPL WikiText-2: 25,97 (no verificado) | MIT | Hugging Face (69 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de 0,5B con atención eficiente | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias
- La atención dispersa FASA solo se aplica en autoatención no causal; en decodificación autorregresiva con `past_key_value` se ejecuta atención densa exacta, por lo que las ganancias de eficiencia no se materializan en generación incremental.
- El checkpoint se ha destilado únicamente sobre WikiText-2 en inglés; el dominio y el idioma están muy acotados y el rendimiento fuera de ese corpus no está documentado.
- La perplejidad de 25,97 está declarada por el autor y marcada como no verificada (`verified: false`).
- Riesgo de alucinación y sesgos: no evaluados en la ficha; al ser un modelo de 0,5B destilado sobre un corpus pequeño, cabe esperar degradación en tareas de razonamiento, código y matemáticas respecto al Qwen2.5-0.5B original.
- La carga requiere aplicar la cirugía de atención (`apply_qwen_attention_surgery`) o usar la API de NeuralOps; no es un checkpoint estándar de `transformers` listo para usar sin ese paso.
- Compatibilidad de despliegue limitada: no se documentan integraciones con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que conviene revisar antes de redistribuir.
- El repositorio tiene 69 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-mixattention-moska-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

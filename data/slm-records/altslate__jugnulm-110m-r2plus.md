# SLM-Records/altslate__JugnuLM-110M-R2plus

## Resumen

JugnuLM-110M-R2+ es un modelo de lenguaje de 109,7 millones de parámetros entrenado desde cero por AltSlate Labs, presentado como la versión más avanzada de la familia Jugnu para el Tiny-ML Leaderboard. Se trata de un transformer de arquitectura Qwen3 (23 capas, dimensión oculta 576, GQA, embeddings atados) al que se le añaden value residuals según el diseño de ResFormer: cada capa recibe una residual con puerta aprendida desde el value de la capa 0, implementada mediante 22 escalares `vr_lambda`.

El modelo está pensado para el régimen sub-150M, donde la eficiencia por parámetro es el criterio central. Se entrenó sobre 25,2B tokens de FineWeb-Edu con el optimizador Muon en las matrices bidimensionales ocultas y AdamW en embeddings, head, normas y `vr_lambda`, bajo un calendario WSD con sobreponderación de datos educativos en la fase de decaimiento. Este checkpoint (R2+) mejora al JugnuLM-110M base en las tres métricas publicadas y lidera por un margen estrecho la puntuación de eficiencia del leaderboard.

Su relevancia práctica es doble: por un lado, sirve como referencia reproducible de receta de entrenamiento para modelos pequeños; por otro, obliga a cargarlo con `trust_remote_code=True` porque la ruta de value residuals no forma parte de `from_pretrained` estándar y su omisión degrada el rendimiento de forma medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Qwen3 (Llama con QK-Norm integrada), 23 capas × 576 ocultos, GQA, embeddings atados, value residuals (ResFormer) |
| Parametros totales | 109.737.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha del autor (pesos en safetensors; el README sugiere bfloat16 para reducir memoria frente a fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con código de modelado propio vía `auto_map`) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3: un decoder-only con QK-Norm incorporada, 23 capas y dimensión oculta 576 (configuración profunda y estrecha para su tamaño), atención con GQA y embeddings atados a la head. La innovación diferencial son los value residuals de ResFormer: el value de cada capa se calcula como `v_i = v_proj_i(x) + λ_i·v0`, donde `v0` es el value de la capa 0 y `λ_i` es un escalar aprendido por capa. El checkpoint contiene 22 parámetros `vr_lambda` con media aproximada de 0,48. El tokenizador es el de SmolLM2, con vocabulario de 49.152 entradas, y se aplica z-loss para estabilidad de logits.

El entrenamiento consumió 25,2B tokens en 48.000 pasos de 524.288 tokens cada uno, sobre 2 × NVIDIA RTX PRO 4500 Blackwell. El optimizador es Muon para las matrices bidimensionales de atención y MLP, y AdamW para embeddings, head, normas y `vr_lambda`. El calendario WSD mantiene la tasa de aprendizaje estable y decae en el último ~21% de los pasos, con sobreponderación de datos educativos (FineWeb-Edu) durante el decaimiento. El checkpoint final (paso 48.000) es el mejor según perplejidad de validación. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste instructivo posterior.

## Capacidades

- Generación de texto en inglés en modo completado, sin fine-tuning instructivo documentado.
- Modelado de lenguaje y predicción de siguiente token con perplejidad baja para su tamaño (byte-ppl de 1,8735 en WikiText-2).
- Conocimiento gramatical detectable en tareas de juicio de aceptabilidad (BLiMP, 82,52 de precisión).
- Razonamiento elemental implícito en preguntas de sentido común y ciencia básica (ARC-Easy, 55,13 de precisión).
- Capacidad implícita de contexto largo: no disponible; la longitud de contexto no está documentada.
- Soporte de tool calling / function calling: no disponible (no se menciona en la documentación).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base, sin entrenamiento para ello).
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales: ruta de atención con value residuals accesible solo mediante código propio; parámetros `vr_lambda` inspeccionables para verificar la carga correcta.

## Casos de uso

- Prototipado rápido de pipelines de generación de texto: el modelo cabe en cualquier GPU consumer y se carga con `AutoModelForCausalLM`, lo que permite validar prompts, tokenizadores y flujos de decodificación antes de escalar a modelos mayores.
- Investigación sobre arquitecturas de atención: los value residuals con 22 escalares `vr_lambda` ofrecen un punto de partida reproducible para estudiar el efecto de residuales de valor en modelos pequeños.
- Docencia y formación en entrenamiento desde cero: la receta completa (Muon + AdamW, WSD, 25,2B tokens de FineWeb-Edu) está publicada en el repositorio del proyecto y el checkpoint sirve como referencia de reproducibilidad.
- Evaluación comparativa en el Tiny-ML Leaderboard: el modelo está registrado en ese leaderboard y puede usarse como baseline para nuevos modelos sub-150M frente a BLiMP, ARC-Easy y WikiText-2.
- Generación de texto en entornos con recursos muy limitados: el checkpoint ocupa 0,4 GB en el Hub y en bfloat16 ronda los 0,22 GB de pesos, adecuado para pruebas locales en portátiles o en una Raspberry Pi con suficiente RAM.
- Fine-tuning ligero como punto de partida: la licencia Apache-2.0 permite adaptar el modelo a dominios concretos por completado de texto, por ejemplo clasificación o generación de texto técnico en inglés.
- Verificación de integración de `trust_remote_code`: sirve como banco de pruebas para pipelines que deben cargar modelos con código personalizado y comprobar que la ruta de value residuals está activa.

## Benchmarks y rendimiento

| Metrica | JugnuLM-110M-R2+ |
|---|---|
| Parametros | 109,7M |
| BLiMP (acc) | 82,52 |
| ARC-Easy (acc) | 55,13 |
| WikiText-2 (byte-ppl) | 1,8735 |
| Puntuación de eficiencia del leaderboard (EFF) | ≈ 80,21 (posición #1) |

Según el autor, el modelo supera al baseline JugnuLM-110M (R0) en las tres métricas del leaderboard: BLiMP +1,3, ARC-Easy +2,65 y byte-ppl 1,8735 frente a 1,95. La puntuación EFF de ≈ 80,21 queda por delante de GPT-X2-125M (80,06) y Haidass-143M (79,83), con un margen que el propio autor describe como dentro del ruido y favorecido por el bonus de tamaño al ser el menor de los tres. Las cifras proceden de una evaluación consciente de los value residuals, con `lm-eval-harness` para BLiMP y ARC-Easy (`acc`) y `byte_perplexity` para WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, unos 0,22 GB para los pesos; en fp32, unos 0,44 GB. Con caché KV y overhead de activaciones, cabe holgadamente en 1-2 GB de VRAM para secuencias cortas.
- GPU recomendadas: no se especifican; cualquier GPU moderna con al menos 2 GB de VRAM es suficiente. El entrenamiento se realizó con 2 × NVIDIA RTX PRO 4500 Blackwell.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta actual (RTX 3060, RTX 4060, RTX 4090, etc.) y también en hardware con ARM con RAM suficiente.
- Opciones de despliegue: `transformers>=4.51` con `trust_remote_code=True` es la vía documentada. El README no menciona soporte en vLLM, llama.cpp, Ollama ni TGI, y la presencia de código propio con `auto_map` complica su conversión a GGUF sin trabajo adicional. No disponible confirmar compatibilidad con esos motores.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JugnuLM-110M-R2+ | 109,7M | no disponible | BLiMP 82,52; ARC-Easy 55,13; WikiText-2 byte-ppl 1,8735; EFF ≈ 80,21 | Apache-2.0 | Hugging Face (transformers + `trust_remote_code`) |
| JugnuLM-110M (R0) | ~110M | no disponible | BLiMP ~81,2; ARC-Easy ~52,5; byte-ppl ~1,95 | Apache-2.0 | Hugging Face |
| GPT-X2-125M | 125M | no disponible | EFF ≈ 80,06 (según el leaderboard citado) | no disponible | Hugging Face (según el leaderboard) |
| Haidass-143M | 143M | no disponible | EFF ≈ 79,83 (según el leaderboard citado) | no disponible | Hugging Face (según el leaderboard) |

La ventaja de JugnuLM-110M-R2+ en el leaderboard es estrecha y se apoya en el tamaño menor. Frente al baseline de su propia familia, la mejora es clara en las tres métricas. No se dispone de comparativas detalladas contra otros modelos sub-150M fuera de los citados en el README.

## Limitaciones y advertencias

- Cargar sin `trust_remote_code=True` descarta la ruta de value residuals y degrada el modelo de forma medible: unas 6 décimas en ARC-Easy y ~0,18 de byte-ppl.
- Es un modelo base sin ajuste instructivo; no está preparado para chat ni para seguir instrucciones complejas.
- El entrenamiento se limita a inglés; cualquier uso en castellano u otros idiomas queda fuera de la documentación del autor.
- La longitud de contexto no está documentada, lo que impide planificar tareas de contexto largo sin verificarla empíricamente.
- Los datos de entrenamiento consisten en FineWeb-Edu, con los sesgos propios de esa fuente y de los textos educativos filtrados; el autor no los analiza.
- Riesgo de alucinación elevado por tamaño (110M parámetros) y por entrenamiento exclusivo en completado; las salidas factuales deben verificarse.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de código de modelado propio (con `auto_map`) obliga a revisar la compatibilidad con herramientas estándar.
- No se documentan soporte de tool calling, agentes, razonamiento multi-paso ni cuantización optimizada, por lo que no se recomienda en producción sin validar el flujo completo.
- Las cifras de EFF del leaderboard son apenas superiores a las de los competidores citados y los propios autores las consideran dentro del ruido; conviene tratarlas como orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/altslate__JugnuLM-110M-R2plus
- Modelo base: https://huggingface.co/altslate/JugnuLM-110M
- Repositorio de Julia/GitHub del proyecto (receta y código): https://github.com/AltSlate-Labs/jugnu
- Organización en GitHub: https://github.com/AltSlate-Labs
- Tiny-ML Leaderboard: https://huggingface.co/spaces/Glint-Research/Tiny-ML-Leaderboard
- Paper ResFormer (value residuals): https://arxiv.org/abs/2410.17897
- Paper JugnuLM-53M vs JugnuLM-110M: https://arxiv.org/abs/2609.14715
- Versión en HF Papers: https://huggingface.co/papers/2609.14715
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

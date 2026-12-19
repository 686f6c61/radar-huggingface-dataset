# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su propuesta principal es la arquitectura Mixture-of-Attentions (MoA), que sustituye la puntuación de atención clásica basada en producto escalar (Q·Kᵀ) por una distancia de Mahalanobis negativa al cuadrado, con regularización explícita de la desigualdad triangular durante el entrenamiento. El objetivo declarado es que los pesos de atención reflejen proximidad geométrica real en un espacio métrico, en lugar de una forma bilineal sin garantías métricas.

El modelo se entrenó mediante SFT sobre tres conjuntos de datos: Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (matemáticas) y alpaca-cleaned (seguimiento de instrucciones general). Integra innovaciones adicionales como BlackHoleRoPE (codificación posicional rotatoria con perturbaciones de fase aprendidas), HyperFFN (tres ramas enrutadas por token) y una cabeza de lenguaje que ejecuta su propia mezcla de atenciones antes de proyectar a logits. Su relevancia radica en explorar alternativas geométricas a la atención estándar en un tamaño pequeño, fácil de inspeccionar y reproducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Attentions (MoA) causal, 4 bloques MoA + HyperFFN + MoA LM head |
| Parametros totales | 70.569.408 (metadatos del Hub); el model card desglosa 69,1M |
| Parametros activos | No es MoE denso; el enrutado top-2 por token aplica a rutas de atención y FFN, sin desglose publicado de parámetros activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc (Creative Commons, sin versión especificada en los metadatos) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque combina cuatro rutas paralelas: convolución local depthwise, atención métrica global multi-cabeza (64 cabezas), mezcla de canales con compuertas y atención métrica multi-query (64 queries). Un router aprendido selecciona las dos rutas principales por posición de token, y unas compuertas de características escalan la salida de cada ruta antes de la mezcla residual con DropPath. La atención métrica opera en un espacio de cabeza de 8 dimensiones con escalado diagonal aprendido, origen de bola aprendible y radio adaptativo para poda dispersa; los pares fuera de la bola se enmascaran antes del softmax. La desigualdad triangular se impone mediante un regularizador sobre tripletas aleatorias muestreadas durante el entrenamiento.

BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones unitarias en Q/K y aplicando compuertas de energía acotadas en [0.5, 2.0] a las amplitudes de V. HyperFFN usa tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella low-rank con compuertas) enrutadas top-2 por token. La cabeza de lenguaje ejecuta una mezcla de atenciones propia (32 cabezas, head_dim=16) seguida de una transformación SwiGLU y proyección con pesos atados al embedding de entrada (vocabulario de 48.000 tokens con tokenizador propio). El presupuesto de parámetros se reparte en 24,6M para el embedding atado, 28,9M para los bloques MoA, 4,2M para HyperFFN compartido, 10,8M para la cabeza LM y 0,6M para RoPE y normalizaciones. El entrenamiento es SFT (tag `trl`, `sft`) sobre los tres datasets citados; no se documenta número de tokens, composición exacta ni uso de RLHF/DPO.

## Capacidades

- Generación de texto causal en inglés.
- Razonamiento multi-paso, orientado por el dataset Opus-4.6-Reasoning-3000x-filtered.
- Resolución de problemas matemáticos, orientada por UltraData-Math.
- Seguimiento de instrucciones general, orientado por alpaca-cleaned.
- Formato de chat estructurado mediante tokens especiales: system, user, assistant, think, reasoning, bos, eos y pad.
- Modo de razonamiento interno mediante etiquetas think y marcador de cadena de razonamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Experimentación académica en atención geométrica: el modelo sirve como banco de pruebas para estudiar si la restricción de desigualdad triangular en atención métrica mejora la interpretabilidad o la estabilidad del entrenamiento en modelos pequeños.
- Generación de texto en inglés para prototipos: con 70M de parámetros y pesos safetensors, puede ejecutarse en CPU o GPU de gama baja para validar pipelines de transformers antes de escalar a modelos mayores.
- Fine-tuning de bajo coste: su tamaño permite ajustes SFT completos o con LoRA en una única GPU consumer, útil para estudiar el efecto de BlackHoleRoPE o HyperFFN sobre dominios concretos.
- Investigación en codificación posicional: BlackHoleRoPE con perturbaciones de fase aprendidas y compuertas de energía en V ofrece un caso concreto para comparar contra RoPE estándar en tareas de longitud variable.
- Enrutado disperso por token: el router top-2 sobre cuatro rutas de atención y tres ramas de FFN permite analizar patrones de especialización por token en tareas de razonamiento y matemáticas.
- Evaluación de formatos de chat estructurados: los tokens especiales system/user/assistant/think/reasoning permiten probar plantillas de prompt y cadenas de razonamiento en un modelo pequeño y reproducible.
- Docencia y divulgación: el desglose explícito de parámetros por componente y la comparativa Transformer vs MoA del model card lo hacen adecuado para explicar variantes de atención en cursos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,14 GB de pesos (70,5M parámetros), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits o 4 bits el peso se reduce a decenas de megabytes, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; también es viable en CPU para generación de baja latencia en lotes pequeños.
- El tamaño del repositorio es de 0,3 GB, coherente con pesos safetensors en precisión estándar más tokenizador.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura MoA personalizada requeriría el código `MoA` del autor (`MoAMetricLM`, `MoAMetricConfig`) en lugar de un loader estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,5M | No disponible | MoA (atención métrica + HyperFFN) | cc | Hugging Face, transformers |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder estándar | MIT | Hugging Face, ampliamente soportado |
| Pythia-70M | 70M | 2.048 tokens | Transformer decoder estándar (GPT-NeoX) | Apache 2.0 | Hugging Face, EleutherAI |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Transformer decoder (Llama) | Apache 2.0 | Hugging Face, ecosistema amplio |

La comparativa se limita a modelos de tamaño cercano porque no hay benchmarks publicados para DiscoverLM-70M-Base; las diferencias clave son la arquitectura experimental (MoA frente a transformer estándar), el soporte de ecosistema (transformers estándar frente a código propio) y la licencia cc sin versión explícita.

## Limitaciones y advertencias

- Modelo de 70M de parámetros: la calidad de generación, el razonamiento y el seguimiento de instrucciones serán limitados en comparación con modelos de miles de millones de parámetros, incluso con SFT sobre datasets de razonamiento.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo elevado de alucinación y de incoherencias en cadenas de razonamiento largas, propio del tamaño y de la ausencia de benchmarks publicados.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin medirla empíricamente.
- Licencia `cc` sin versión especificada: conviene confirmar con el autor las condiciones exactas de uso comercial antes de desplegarlo en producción.
- Requiere código personalizado (`MoA`) para cargar el modelo; no es compatible de serie con loaders estándar de transformers ni con motores de inferencia habituales (vLLM, llama.cpp, TGI), lo que complica el despliegue.
- Sin métricas de evaluación publicadas ni comparativas controladas frente a transformers estándar del mismo tamaño: las ventajas de MoA, BlackHoleRoPE y HyperFFN son afirmaciones del autor no verificadas externamente.
- Cero likes y 1.419 descargas en el Hub: proyecto de investigación personal con poca validación comunitaria.
- El model card menciona un identificador de modelo (`DiscoverLM-70M`) distinto del ID del repositorio (`reaperdoesntknow/Discovery`), lo que puede causar errores al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.

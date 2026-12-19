# ytyiury/Clown3

## Resumen

Clown3 (también referido como Clown3v6 en la model card) es un modelo de lenguaje decoder-only con arquitectura Mixture-of-Experts (MoE) desarrollado desde cero en PyTorch por el autor individual ytyiury. Forma parte de un experimento de scaling laws en el que cuatro modelos de la misma familia arquitectónica escalan en parámetros ajustando dimensión de embedding, profundidad, cabezas de atención y dimensión oculta de expertos, manteniendo constantes el número de expertos (14 por capa), los expertos activos por token (2), el tokenizador (32.768 tokens BPE) y la longitud de contexto (2.048 tokens).

El modelo más grande de la familia, Model 4, tiene 2.009.040.384 parámetros totales y 451.905.024 parámetros activos (incluyendo la matriz de embedding/head con weight tying). Incorpora decisiones arquitectónicas modernas ausentes en el modelo previo del autor: grouped-query attention (GQA), rotary positional embeddings (RoPE), pre-RMSNorm, SwiGLU y enrutamiento MoE top-2 con ajuste de sesgo libre de pérdida auxiliar. Se distribuye bajo licencia Apache 2.0 en formato de pesos de PyTorch (repo de 14,2 GB), orientado a generación de texto en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (top-2 de 14 expertos por capa) |
| Parámetros totales | 2.009.040.384 (Model 4); familia: 168,9M / 442,9M / 1.141,1M / 2.009,0M |
| Parámetros activos | 451.905.024 incluyendo embedding/head con weight tying; 401.573.376 excluyéndolo (Model 4) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos en precisión de entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (repo de 14,2 GB); no se indica GGUF ni safetensors explícitamente |

Configuración del Model 4: dimensión de embedding 1.536, 20 capas, 24 cabezas de query, 12 cabezas key/value, dimensión de cabeza 64, dimensión oculta de experto 1.408, vocabulario 32.768. Ajustes compartidos: RoPE con base 10.000, Pre-RMSNorm + RMSNorm final con epsilon 1e-6, weight tying activado, sin sesgos en proyecciones lineales, sin dropout, router con softmax en FP32 y sesgo de selección de expertos.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención causal de tipo grouped-query attention (GQA) y feed-forward implementado como MoE top-2 con expertos SwiGLU. El router usa softmax en FP32 con sesgo de selección de expertos y balanceo de carga mediante ajuste de sesgo sin pérdida auxiliar (auxiliary-loss-free). La normalización es Pre-RMSNorm más una RMSNorm final, con weight tying entre embedding y cabeza de salida y sin sesgos en las proyecciones lineales. La posición se codifica con RoPE de base 10.000.

El entrenamiento usa predicción autorregresiva de siguiente token en dos fases (pretraining y midtraining) sobre una mezcla de 7 fuentes: FineWeb-Edu, DCLM, FineMath-4+, Stack-Edu, Cosmopedia v2, PG-19 y Natural Reasoning, con un objetivo total de 8.500.000.000 tokens (6.175M en pretraining y 2.325M en midtraining). La mezcla completa de 7 fuentes solo se aplicó al Model 4; los tres modelos menores se entrenaron únicamente con FineWeb-Edu. El tokenizador BPE propio de 32.768 tokens se reutiliza en todas las fuentes, y los token IDs se almacenan en `uint16` (corpus de ~15,83 GiB frente a ~31,66 GiB en 32 bits). El mezclado intercala fuentes en unidades de ~262.144 tokens terminadas en EOS (ID 0) y guarda checkpoints cada ~25M tokens. No se documenta RLHF, DPO ni ajuste por instrucciones: el midtraining sigue siendo next-token prediction.

## Capacidades

- Generación de texto autorregresiva en inglés con contexto de hasta 2.048 tokens.
- Razonamiento y matemáticas: el corpus incluye FineMath-4+ (2.250M tokens) y Natural Reasoning (225M tokens) en el Model 4.
- Generación de código: Stack-Edu aporta 1.350M tokens al entrenamiento del Model 4.
- Conocimiento general y texto educativo: FineWeb-Edu, DCLM, Cosmopedia v2 y PG-19.
- Capacidad MoE: 14 expertos por capa con 2 activos por token, lo que permite mayor capacidad de parámetros con coste de cómputo reducido por token.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Multilingüe: no disponible; la model card solo declara inglés.

## Casos de uso

- Experimentos de scaling laws: el modelo sirve como punto de datos en una familia de cuatro tamaños con arquitectura, tokenizador y contexto constantes, útil para investigadores que estudian cómo escalan pérdida y capacidad con dimensión, profundidad y expertos.
- Investigación sobre enrutamiento MoE: al usar top-2 de 14 expertos con ajuste de sesgo libre de pérdida auxiliar, es adecuado para analizar balanceo de carga, colapso de expertos y comportamiento del router en modelos pequeños.
- Generación de texto educativo en inglés: el entrenamiento con FineWeb-Edu y Cosmopedia v2 lo hace apto para completar y redactar explicaciones técnicas dentro de su ventana de 2.048 tokens.
- Prototipado de pipelines de generación: al ser un modelo de 2.000M parámetros totales y ~452M activos, permite probar integraciones de inferencia (generación condicionada por prompt) en entornos de investigación con recursos moderados.
- Estudio de tokenización BPE de 32.768 tokens: útil para medir el impacto de un vocabulario reducido en el número de tokens necesarios para código y expresiones matemáticas.
- Base para fine-tuning experimental: la licencia Apache 2.0 permite adaptar los pesos a tareas concretas de generación de texto en inglés sin restricciones comerciales.
- Análisis de eficiencia MoE: comparar coste activo (~452M) frente a capacidad total (2.009M) en benchmarks de inferencia y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; como referencia orientativa, 2.009M parámetros en FP16/BF16 requieren aproximadamente 4 GB solo de pesos, más overhead de activaciones y caché KV para 2.048 tokens.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos en 16 bits es compatible con GPUs de 8-12 GB, pero no hay datos de despliegue publicados.
- Opciones de despliegue: no disponible; el modelo se describe como implementación propia en PyTorch, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clown3 (Model 4) | 2.009M | 452M | 2.048 | Apache 2.0 | Hugging Face (ytyiury/Clown3) |
| Modelo previo del autor (GPT-2 style) | 124M | no aplica (denso) | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos de referencia comparables en la información proporcionada; la comparativa se limita a los cuatro modelos de la propia familia (168,9M, 442,9M, 1.141,1M y 2.009,0M parámetros totales).

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación externa ni de uso en producción.
- Entrenado únicamente con next-token prediction, sin RLHF, DPO ni ajuste por instrucciones: no debe esperarse buen seguimiento de instrucciones.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés declarado; el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a un modelo de 2.000M parámetros entrenado con 8.500M tokens; no hay evaluaciones de fidelidad publicadas.
- Sesgos desconocidos: no se documenta análisis de sesgos ni de composición demográfica del corpus.
- La mezcla completa de 7 fuentes solo se aplicó al Model 4; los modelos menores usaron únicamente FineWeb-Edu, lo que invalida comparaciones directas de calidad entre tamaños.
- El tokenizador de 32.768 tokens puede fragmentar código y matemáticas en más tokens que vocabularios mayores, penalizando la eficiencia en esos dominios.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de despliegue desaconseja su uso en producción sin evaluación propia.
- El repositorio ocupa 14,2 GB, coherente con pesos en precisión de entrenamiento; no se ofrecen versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/ytyiury/Clown3
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.

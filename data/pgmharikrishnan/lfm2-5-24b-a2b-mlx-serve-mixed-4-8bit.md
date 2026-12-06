# pgmharikrishnan/LFM2.5-24B-A2B-MLX-Serve-mixed-4-8bit

## Resumen

LFM2.5-24B-A2B-MLX-Serve-mixed-4-8bit es una cuantización afín en formato MLX del modelo LiquidAI/LFM2.5-24B-A2B, publicada por el usuario pgmharikrishnan. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a la inferencia en Apple Silicon mediante la librería mlx-serve. El modelo base es un transformer de tipo MoE (arquitectura nativa `lfm2_moe`, clase `Lfm2MoeForCausalLM`) con 24.724.465.280 parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A2B indica aproximadamente 2.000 millones de parámetros activos). Es un modelo text-only.

La relevancia de esta ficha concreta está en la estrategia de cuantización mixta: los expertos enrutados del MoE se guardan en 4 bits, mientras que las proyecciones del tronco (atención, convolución y capas MLP densas) se mantienen en 8 bits, los embeddings en 6 bits y los gates del router y las normas en BF16. Según los datos del autor, esta mezcla mejora el rendimiento de decodificación en plano un 121,5 % frente a la cuantización estándar de 4 bits del mismo modelo base, a costa de un tamaño de repositorio de 14,0 GB.

El modelo requiere mlx-serve v26.10.2 o superior y está pensado exclusivamente para ejecución local en hardware Apple Silicon. La licencia es LFM 1.0, heredada sin cambios del repositorio de origen, y no es una licencia de código abierto permisiva al uso, por lo que conviene revisarla antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura nativa `lfm2_moe`, clase `Lfm2MoeForCausalLM`) |
| Parametros totales | 24.724.465.280 |
| Parametros activos | aproximadamente 2.000 millones (según la nomenclatura A2B del modelo base; no se detalla cifra exacta en la información disponible) |
| Longitud de contexto | hasta 128K (el escalón de 128K falló en las pruebas del autor al alcanzar el techo de 131.072 tokens; los escalones de 4K, 16K, 32K y 64K pasaron la prueba needle) |
| Tipos de cuantizacion | Mixta: expertos MoE en 4 bits, tronco en 8 bits, embeddings en 6 bits, gates y normas en BF16, sesgo de selección de expertos en float32; group size 64 en todas las capas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (lfm1.0), heredada del modelo base |
| Formato de pesos | safetensors (formato MLX, librería mlx-serve) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia LFM2.5 de LiquidAI. La arquitectura `lfm2_moe` combina capas de atención con capas convolucionales y capas MLP densas en el tronco, además de los expertos enrutados propios del MoE. Esta ficha no aporta detalles sobre el número de expertos, la estrategia de enrutamiento ni la proporción de capas convolucionales frente a las de atención; esos datos corresponden a la model card del modelo base y no están disponibles en la información proporcionada.

Tampoco se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Lo que sí documenta el autor es el esquema de cuantización: los expertos enrutados se cuantizan a 4 bits con group size 64, el tronco (atención, convolución y MLP densas) a 8 bits, los embeddings a 6 bits, y los gates del router, las normas y el sesgo de selección de expertos se mantienen en BF16 o float32 para preservar la precisión del enrutamiento. Esta decisión de mantener el router en alta precisión es técnicamente relevante porque el enrutamiento del MoE es sensible a errores de cuantización.

## Capacidades

- Generación de texto conversacional y de propósito general, en modo text-only.
- Razonamiento multi-turno con ventanas de contexto largas: la prueba needle pasa en 4K, 16K, 32K y 64K.
- Capacidades multilingües: no disponible (la información no detalla idiomas).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no, el modelo es explícitamente text-only.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se sirve con `mlx-serve serve` y aprovecha la decodificación a 189,75 tok/s en plano, lo que permite interacción fluida en un equipo de sobremesa con Apple Silicon sin depender de la nube.
- Procesamiento de documentos largos: con contexto verificado hasta 64K tokens y prefill de 2.156 tok/s a 32K, es adecuado para resumir contratos, informes o expedientes que no caben en modelos de contexto corto.
- Análisis de código y documentación técnica en local: al ser text-only y ejecutarse en hardware de consumo, encaja en flujos de revisión de repositorios donde no se quiere enviar código a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: sirve como backend de pruebas para desarrolladores que quieren validar prompts y pipelines antes de migrar a infraestructura GPU.
- Extracción de información sobre corpus extensos: la ventana de 64K y la velocidad de prefill permiten indexar y consultar grandes volúmenes de texto en una sola pasada.
- Investigación sobre cuantización de MoE: el esquema mixto 4/8 bits con router en BF16 es un caso de estudio reproducible para medir el impacto de la cuantización selectiva en modelos con mezcla de expertos.

## Benchmarks y rendimiento

Los únicos datos publicados son los del autor, que comparan esta cuantización mixta con la cuantización estándar de 4 bits del mismo modelo base (`LiquidAI/LFM2.5-24B-A2B-MLX-4bit`). No son benchmarks de calidad (MMLU, HumanEval, GSM8K), sino de velocidad de inferencia.

| Métrica | 4-bit estándar | Mixta 4/8-bit | Delta |
|---|---:|---:|---:|
| Decodificación en plano | 85,68 tok/s | 189,75 tok/s | +121,5 % (2,21×) |
| Prefill en plano | 409,71 tok/s | 733,09 tok/s | +78,9 % |
| Mejor decodificación | 180,45 tok/s | 184,95 tok/s | +2,5 % |
| Mejor prefill | 482,32 tok/s | 460,79 tok/s | -4,5 % |

Escalera de contexto largo (prefill / decodificación, con resultado de la prueba needle):

| Escalón | 4-bit estándar | Mixta 4/8-bit | Needle |
|---|---|---|---|
| 4K | 1.222 / 128 tok/s | 2.644 / 143 tok/s | Pasa / Pasa |
| 16K | 1.263 / 84 tok/s | 2.441 / 104 tok/s | Pasa / Pasa |
| 32K | 1.082 / 67 tok/s | 2.156 / 79 tok/s | Pasa / Pasa |
| 64K | 866 / 31 tok/s | 1.674 / 52 tok/s | Pasa / Pasa |
| 128K | no medido | no medido | Ambos fallan en el techo de 131.072 tokens |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 14,0 GB en disco; en Apple Silicon la memoria unificada debe cubrir al menos ese tamaño más el overhead de la caché KV, por lo que se recomienda un mínimo de 24 GB de memoria unificada y 32 GB o más para contextos largos.
- GPU recomendadas: hardware Apple Silicon exclusivamente (series M1, M2, M3 y M4, preferiblemente variantes Pro, Max o Ultra). No es compatible con CUDA ni con GPUs de NVIDIA.
- Cabe en equipos de consumo: sí, en Mac con memoria unificada suficiente; no aplica a tarjetas gráficas de consumo tipo RTX 4090.
- Opciones de despliegue: mlx-serve v26.10.2 o superior, mediante el comando `mlx-serve serve --model pgmharikrishnan/LFM2.5-24B-A2B-MLX-Serve-mixed-4-8bit`. No se mencionan otros motores compatibles (vLLM, llama.cpp, Ollama o TGI no aparecen en la información).
- Latencia y throughput: según el autor, 189,75 tok/s de decodificación en plano y 733,09 tok/s de prefill en plano; en contexto largo, 143 tok/s de decodificación a 4K y 52 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mixta 4/8-bit) | 24,7B totales, ~2B activos | hasta 64K verificado | 189,75 tok/s decodificación en plano | LFM 1.0 | Hugging Face, mlx-serve |
| LiquidAI/LFM2.5-24B-A2B-MLX-4bit | 24,7B totales, ~2B activos | hasta 64K verificado | 85,68 tok/s decodificación en plano | LFM 1.0 | Hugging Face, MLX |
| LiquidAI/LFM2.5-24B-A2B (original) | 24,7B totales, ~2B activos | no disponible | no disponible | LFM 1.0 | Hugging Face |

La comparación se limita al mismo modelo base en distintas cuantizaciones, porque la información proporcionada no incluye datos de modelos alternativos de otros desarrolladores. No se dispone de benchmarks de calidad que permitan comparar con otras familias.

## Limitaciones y advertencias

- Modelo text-only: no procesa imágenes, audio ni vídeo.
- El escalón de 128K falló en las pruebas del autor al alcanzar el techo de 131.072 tokens, por lo que el contexto práctico verificado es de 64K.
- Licencia LFM 1.0: no es una licencia de código abierto permisiva; hay que revisar sus términos antes de cualquier uso comercial o redistribución.
- Requiere mlx-serve v26.10.2 o superior y hardware Apple Silicon; no funciona en CUDA, ROCm ni GPUs convencionales.
- Al ser una cuantización, puede presentar degradación de calidad frente al modelo base en BF16, especialmente en tareas sensibles a la precisión numérica; no se han publicado evaluaciones de calidad que cuantifiquen esta pérdida.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir contenido plausible pero falso.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Repositorio con pocas descargas (87) y un solo like en el momento de la consulta: es una conversión de la comunidad, no una publicación oficial de LiquidAI, por lo que conviene validar los pesos antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pgmharikrishnan/LFM2.5-24B-A2B-MLX-Serve-mixed-4-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Cuantización de referencia 4-bit: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-MLX-4bit
- Licencia LFM 1.0: incluida en el repositorio como archivo LICENSE

# yushengsu/Qwen3-8B-5layer-MoE-8E1A-FFN1536

## Resumen

Qwen3-8B-5layer-MoE-8E1A-FFN1536 es un modelo borrador (draft model) de tipo Mixture-of-Experts diseñado para decodificación especulativa sobre Qwen/Qwen3-8B. Lo publica el usuario yushengsu en Hugging Face y se entrena con SpecForge bajo el algoritmo DSpark. No es un modelo conversacional autónomo: su función es proponer tokens candidatos que el modelo objetivo Qwen3-8B verifica, acelerando así la generación sin alterar la distribución de salida del modelo grande.

La arquitectura consta de 5 capas transformer en las que cada FFN incorpora 8 expertos enrutados de tamaño intermedio 1.536 con enrutamiento top-1 (ancho total de FFN de 12.288, sin experto compartido). El checkpoint tiene 1.126.581.544 parámetros totales según los safetensors, con aproximadamente 0,47 mil millones de parámetros activos por token, lo que lo convierte en un borrador muy ligero en cómputo pese a su tamaño en disco (2,3 GB en safetensors).

Su relevancia es práctica: la decodificación especulativa es una de las técnicas más extendidas para reducir la latencia de inferencia de LLM en producción, y este checkpoint forma parte del barrido de granularidad "Iso-Total" del informe MoE Draft Recipe, además de haberse usado en benchmarks de serving sobre H200. Está pensado para servirse con SGLang mediante el flag de algoritmo DSPARK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con FFN Mixture-of-Experts (8 expertos, top-1, sin experto compartido); modelo borrador para decodificación especulativa DSpark |
| Parametros totales | 1.126.581.544 (1,127 B) |
| Parametros activos | ~0,47 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repositorio | 2,3 GB |
| Framework de entrenamiento | SpecForge |
| Algoritmo de decodificacion especulativa | DSPARK |
| Ancho FFN por capa | 12.288 (8 expertos x 1.536) |

## Arquitectura y entrenamiento

El modelo es un transformer de 5 capas en el que cada capa sustituye el FFN denso por un bloque MoE con 8 expertos enrutados de dimensión intermedia 1.536 y enrutamiento top-1. Esto da un ancho total de FFN de 12.288 por capa, pero solo se activa un experto por token, de ahí los ~0,47 B parámetros activos frente a los 1,127 B totales. No hay experto compartido, lo que simplifica el enrutamiento y reduce el coste por token. La granularidad de expertos (8 expertos de 1.536) corresponde al barrido "Iso-Total" a dim = 12.288 descrito en el informe MoE Draft Recipe del autor.

El entrenamiento se realizó con SpecForge, un framework para entrenar modelos borradores de decodificación especulativa, y el checkpoint está etiquetado como parte del algoritmo DSpark. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un draft model, lo habitual es entrenarlo por destilación o ajuste supervisado contra las salidas del modelo objetivo, pero ese detalle no está confirmado en la model card. La innovación principal es la combinación de un borrador MoE muy disperso (top-1) con decodificación especulativa, que busca maximizar la tasa de aceptación por token verificado manteniendo un coste de cómputo bajo por paso de borrador.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3-8B: no genera respuestas finales por sí mismo, sino propuestas que el modelo objetivo verifica.
- Aceleración de inferencia del modelo objetivo sin modificar su distribución de salida (la verificación garantiza equivalencia con la decodificación estándar).
- Integración con SGLang mediante el flag `--speculative-algorithm DSPARK --speculative-draft-model-path <repo>`.
- Enrutamiento MoE top-1 por capa, con activación de un único experto de 1.536 dimensiones por token.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento propios: esas funciones residen en el modelo objetivo Qwen3-8B.
- Capacidades multilingües: no disponibles como capacidad propia; heredadas indirectamente del modelo objetivo, pero no documentadas para el borrador.

## Casos de uso

- Serving de Qwen3-8B con baja latencia: desplegar el par Qwen3-8B + este borrador en SGLang con DSPARK para reducir el tiempo por token en cargas interactivas, aprovechando que el borrador activa solo ~0,47 B parámetros por token.
- Despliegue en GPU H200 con benchmarks de referencia: el checkpoint se usó en los benchmarks de serving sobre H200 del informe del autor, por lo que sirve como configuración validada para entornos de alta gama.
- Reducción de coste en APIs de generación de texto: al aumentar los tokens aceptados por paso de verificación, se reduce el número de pasos de decodificación del modelo de 8 B y, con ello, el coste por petición en producción.
- Evaluación de recetas MoE para borradores: el checkpoint corresponde a las filas "MoE 8E1A" del barrido Iso-Total a dim = 12.288, útil para reproducir y comparar configuraciones de granularidad de expertos en decodificación especulativa.
- Investigación en decodificación especulativa: punto de partida para medir tasas de aceptación, latencia y throughput frente a borradores densos de tamaño comparable.
- Prototipado de pipelines de inferencia acelerada: integrar el borrador en entornos de prueba con SGLang para validar la ganancia de latencia antes de adoptar la configuración en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint se usó en los benchmarks de serving sobre H200 y en las filas "MoE 8E1A" del informe MoE Draft Recipe, pero no incluye cifras concretas de tasa de aceptación, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un borrador de 1,127 B parámetros en safetensors (2,3 GB), la inferencia en precisión original requiere del orden de 2,5-3 GB de VRAM solo para los pesos del borrador, más el espacio del modelo objetivo Qwen3-8B y las cachés KV.
- El coste real de despliegue es la suma del modelo objetivo (Qwen3-8B, ~16 GB en BF16) más el borrador; en conjunto, la configuración completa no cabe en GPUs de consumo de 16 GB en BF16.
- GPU recomendadas: H200, tal y como se documenta en los benchmarks de serving del autor; también A100 y H100 por memoria y ancho de banda.
- GPU de consumo: el borrador por sí solo cabría en RTX 4090 o RTX 3090, pero el par completo con Qwen3-8B en BF16 requiere cuantización del modelo objetivo para caber en 24 GB.
- Opciones de despliegue: SGLang es el runtime documentado (`--speculative-algorithm DSPARK --speculative-draft-model-path <repo>`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; no se publican cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-5layer-MoE-8E1A-FFN1536 (este) | 1,127 B totales / ~0,47 B activos | no disponible | Borrador MoE top-1 para decodificación especulativa DSpark | no disponible | Hugging Face (yushengsu) |
| Qwen/Qwen3-8B | 8 B | no disponible en esta ficha | Modelo objetivo denso | no disponible en esta ficha | Hugging Face (Qwen) |
| Borradores densos de decodificación especulativa para Qwen3-8B | no disponible | no disponible | Borrador denso | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: no debe usarse para generación directa de texto, razonamiento o código; su salida solo tiene sentido verificada por Qwen3-8B.
- Dependencia estricta del runtime: la model card solo documenta SGLang con el algoritmo DSPARK; otros backends pueden no soportar este formato de borrador.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que verificar la licencia del repositorio y la del modelo base Qwen3-8B antes de desplegarlo.
- Idiomas y contexto no documentados: no hay información sobre la longitud de contexto soportada ni sobre el comportamiento multilingüe del borrador.
- Sesgos y alucinación: al heredar el comportamiento del modelo objetivo, los sesgos de Qwen3-8B se mantienen; el borrador no los corrige y su verificación solo garantiza equivalencia distribucional, no veracidad.
- Checkpoint de investigación: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en producción ni de validación independiente.
- Fecha de creación futura en los metadatos (2026-12-07): conviene contrastar la procedencia y el estado del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yushengsu/Qwen3-8B-5layer-MoE-8E1A-FFN1536
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- SpecForge (framework de entrenamiento de borradores): no disponible en la información proporcionada
- Informe MoE Draft Recipe: no disponible enlace directo en la información proporcionada
- SGLang (runtime de serving): no disponible enlace directo en la información proporcionada

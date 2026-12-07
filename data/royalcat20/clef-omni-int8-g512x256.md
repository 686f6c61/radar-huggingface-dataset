# RoyalCat20/clef-omni-int8-g512x256

## Resumen

Clef-Omni int8 g512x256 es una recuantización weight-only a int8 (W8A16) del modelo multimodal Cloudflare/clef-omni, publicada por el usuario RoyalCat20. El modelo base es un post-entrenamiento de Qwen3-Omni-30B-A3B-Instruct, una arquitectura MoE multimodal que procesa texto, JSON, imagen, audio y vídeo. Su particularidad es que no genera texto libre: recibe un estado multimodal junto con un esquema de preguntas tipadas (choice, noul, score) y devuelve una probabilidad para cada respuesta permitida en un único forward pass.

La cuantización se ha producido con AutoRound 0.17.0 en CPU y está pensada específicamente para rocket-inference, un motor de inferencia para la NPU del SoC RK3588. Emplea grupos de cuantización más anchos que la versión original (group_size 512 en proyecciones de atención y expertos gate/up, group_size 256 en las proyecciones down) para reducir el coste de lectura de escalas por grupo en el hardware objetivo.

El checkpoint conserva la arquitectura Qwen3OmniMoeForConditionalGeneration: solo se cuantizan las capas lineales de texto del thinker, mientras que las torres de visión y audio, el talker, los routers y las normas permanecen sin cuantizar. El resultado son aproximadamente 49 GiB de pesos cuantizados en 10 shards, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3OmniMoeForConditionalGeneration (MoE multimodal, transformer con torres de vision y audio) |
| Parametros totales | 12.964.028.977 |
| Parametros activos | 30B-A3B segun el modelo base (no verificado en esta ficha) |
| Longitud de contexto | 8192 tokens (valor de `--max-tokens` en el ejemplo de servicio; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | int8 weight-only W8A16, simetrica, AutoGPTQ packing, `bits=8`, `desc_act=false`; group_size 512 (atencion y expertos gate/up) y 256 (expertos down) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (AutoRound/AutoGPTQ, `quant_method: gptq`), 10 shards, ~49 GiB |

## Arquitectura y entrenamiento

El modelo base es un post-entrenamiento de Qwen3-Omni-30B-A3B-Instruct, un transformer MoE multimodal con 48 capas y 128 expertos por capa. Clef-Omni añade una cabeza de decisión tipada (`joint_head`) que transforma la salida del modelo en probabilidades sobre un conjunto cerrado de respuestas permitidas definidas por un esquema, en lugar de generar tokens de forma autorregresiva. Esto lo convierte en un modelo de decisión estructurada más que en un generador de texto.

La cuantización de esta ficha se realizó con AutoRound 0.17.0 en CPU (62 GB de RAM de host, ~38,8 GB de pico, sin GPU) usando el algoritmo RTN (`--alg_configs rtn --iters 0`), es decir, un redondeo determinista de los pesos BF16 a los grupos 512/256, sin calibración ni destilación. Se ignoraron explícitamente las torres visual y de audio, el talker y el módulo code2wav. El autor documenta dos problemas de AutoRound 0.17 que la receta evita: el fallback a group_size 384 en la proyección down (K=768 no es divisible por 512) y la exportación auto-gptq corrupta a 384.

## Capacidades

- Decisión estructurada multimodal: recibe texto, JSON, imagen, audio y vídeo junto con un esquema de preguntas tipadas y devuelve una probabilidad por respuesta permitida en un solo forward pass.
- Tipos de pregunta soportados: `choice`, `noul` y `score`.
- Procesamiento de imagen y vídeo mediante la torre visual del modelo base.
- Procesamiento de audio mediante la torre de audio del modelo base.
- Salida determinista y estructurada, sin generación de texto libre (nada se genera; solo se puntúan respuestas).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación de incidencias en producción: el modelo recibe logs o JSON de estado y un esquema de opciones (por ejemplo, tipo de error y severidad) y devuelve la probabilidad de cada categoría, lo que permite umbrales de confianza y enrutamiento automático.
- Triaje de tickets de soporte: con entradas de texto o audio transcrito y un esquema `choice` de categorías, se obtiene una distribución de probabilidad sobre las colas de atención sin necesidad de generar respuestas.
- Moderación de contenido multimodal: puntuación (`score`) de imágenes, vídeo o audio frente a criterios definidos, aprovechando las torres visual y de audio sin cuantizar.
- Inspección visual en el borde (edge): al estar optimizado para la NPU RK3588, encaja en dispositivos embebidos que clasifican imágenes o vídeo en local con decisiones tipadas y sin generación de texto.
- Enrutamiento de llamadas o comandos por voz: con entrada de audio y un esquema `choice`, el modelo decide la intención entre un conjunto cerrado de acciones, adecuado para asistentes de voz en hardware de bajo consumo.
- Evaluación automática de formularios o documentos: comparación de campos extraídos contra un esquema y asignación de probabilidad a cada respuesta válida (`score`), útil en pipelines de validación de datos.
- Control de calidad en líneas de producción: clasificación de estados a partir de vídeo o imagen con salida probabilística calibrada, integrable en sistemas de decisión en tiempo real sobre NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización y de velocidad:

| Metrica | Resultado |
|---|---|
| Similitud coseno q/k/v/o (capa 0) | 0,999934-0,999960 |
| Error relativo RMS q/k/v/o (capa 0) | 0,9-1,2 % |
| Similitud coseno expertos gate/up/down (capa 0) | 0,999958-0,999975 |
| Error relativo RMS expertos (capa 0) | 0,7-0,9 % |
| Max \|Δp\| `choice`, checkout-errors (295 tokens) | 0,0042 |
| Max \|Δp\| `choice`, long-incident (800 tokens) | 0,0026 |
| Desviacion del pack int8 g128 vs oraculo f32 BF16 | ~0,010-0,0136 |

| Pack | Matmul (s), 295/800 tokens | De-tile (s), 295/800 tokens |
|---|---|---|
| AutoRound g128 original | 54,4 / 131,6 | 17,8 / 56,0 |
| g256 RTN | 39,8 / 91,0 | 8,8 / 28,1 |
| Este pack (512/256) | 28,3 / 78,3 | 5,2 / 18,2 |

## Requisitos de hardware

- VRAM/RAM para inferencia: el repo ocupa 51,9 GB y los pesos cuantizados ~49 GiB; se necesita al menos esa cantidad de memoria si se cargan todos los pesos, aunque rocket-inference los transmite desde disco experto a experto.
- Hardware objetivo principal: NPU del SoC RK3588 (tres núcleos NPU), con el motor rocket-inference.
- GPU: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090; el proceso de cuantización se hizo en CPU.
- GPU de consumo: no confirmado; el tamaño del modelo (49 GiB en int8) excede la VRAM de la mayoría de GPUs de consumo en carga completa.
- Despliegue: rocket-inference (`clef-pack` + `serve`/`decide`) como vía principal; en Transformers requiere AutoRound o `gptqmodel` junto con el procesador del modelo y la cabeza `joint_head`.
- Latencia/throughput: en RK3588, 28,3 s de matmul para una entrada de 295 tokens y 78,3 s para 800 tokens (suma de los tres núcleos NPU, tiempo de cómputo, no de pared).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Omni int8 g512x256 (esta ficha) | 12,96 B (MoE 30B-A3B) | 8192 (config. de servicio) | int8 W8A16, g512/256 | Apache-2.0 | Hugging Face |
| Cloudflare/clef-omni (BF16) | 30B-A3B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Pack AutoRound int8 g128 de clef-omni | 30B-A3B | no disponible | int8 W8A16, g128 | Apache-2.0 | Referenciado por el autor, no enlazado |
| Qwen3-Omni-30B-A3B-Instruct | 30B-A3B | no disponible | BF16 y otras | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- La cuantización es RTN sin calibración ni destilación: no está ajustada y puede degradar más que una cuantización con calibración en dominios alejados de los fixtures evaluados.
- Solo se evaluó la fidelidad en dos registros de prueba (295 y 800 tokens) y en la capa 0 para las métricas de espacio de pesos; no hay evaluación exhaustiva de la degradación end-to-end.
- El modelo base ya presenta una desviación de ~0,010-0,0136 frente al oráculo f32 BF16 en esos registros; esta recuantización se mantiene dentro de esa banda, pero no la mejora.
- No genera texto: solo puntúa respuestas de un esquema cerrado; no es adecuado para tareas generativas.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Las torres de visión y audio no están cuantizadas, por lo que el ahorro de memoria se limita a las capas de texto del thinker.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo original para uso comercial.
- El autor documenta fallos conocidos de AutoRound 0.17 (fallback a group_size 384 y exportación corrupta) que afectan a la reproducibilidad si no se aplica la receta exacta.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de decisión, el riesgo se traslada a probabilidades mal calibradas más que a texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoyalCat20/clef-omni-int8-g512x256
- Modelo base: https://huggingface.co/Cloudflare/clef-omni
- AutoRound: https://github.com/intel/auto-round
- rocket-inference: https://github.com/royalcat/rocket-inference

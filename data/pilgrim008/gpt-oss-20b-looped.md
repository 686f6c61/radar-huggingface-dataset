# pilgrim008/gpt-oss-20b-looped

## Resumen

`pilgrim008/gpt-oss-20b-looped` es una modificación de inferencia sobre el modelo `openai/gpt-oss-20b` que introduce un bucle de repetición en un subconjunto de sus capas del decodificador. Concretamente, las capas 8 a 15 se ejecutan tres veces por token, y un pequeño módulo puente ("bridge") conecta las pasadas. No se trata de un modelo nuevo con pesos propios: el repositorio no contiene los pesos del modelo base, solo la especificación del bucle (`loop.json`) y los pesos del puente en fp32 (56 millones de parámetros).

El desarrollo corresponde al autor `pilgrim008` y se presenta como una submission a la White Circle Halo Competition, en la pista `ft-gpt-oss`. El entrenamiento del bucle se realizó con la herramienta Halo, primero mediante auto-destilación y después con dos rondas de GRPO offline en esfuerzo de razonamiento medio. El objetivo declarado es reducir la longitud de las respuestas sin sacrificar precisión.

El resultado reportado es una precisión prácticamente idéntica a la del modelo base (58,7 % frente a 58,5 % en SmallMath) con aproximadamente un 27 % menos de tokens generados y una tasa de respuestas completadas del 89 % frente al 69 % del original. Sin embargo, el coste computacional por token es mayor (un token del bucle equivale a unos 1,67 tokens del stock), por lo que no supone un ahorro de cómputo global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle en capas 8-15 (looped transformer) sobre gpt-oss-20b |
| Parametros totales | No disponible (el modelo base gpt-oss-20b es MoE de 21B; el puente añade 56M) |
| Parametros activos | No disponible (el modelo base es MoE; el puente es denso) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `loop_bridge.safetensors` (fp32) y `loop.json`; no incluye pesos del modelo base |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-20b`, un transformer de mezcla de expertos (MoE) con 21 mil millones de parámetros totales y aproximadamente 3,6 mil millones activos por token, según la información pública del modelo original. La modificación introduce un bucle en el que las capas del decodificador 8 a 15 se ejecutan tres veces por token. La primera pasada es el modelo stock sin modificar; las pasadas 2 y 3 incorporan adaptadores de atención de rango 128 y un puente que mezcla la entrada del bloque con la pasada anterior mediante una combinación de rango 1.536, un embedding de pasada y una compuerta tanh.

El entrenamiento del bucle se realizó con Halo en dos fases: primero auto-destilación y después dos rondas de GRPO (Group Relative Policy Optimization) offline con esfuerzo de razonamiento medio. El puente tiene 56 millones de parámetros en fp32. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles adicionales sobre el proceso de RLHF o DPO más allá del GRPO mencionado.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base gpt-oss-20b, incluyendo razonamiento multi-paso y modo de pensamiento (etiquetas think).
- Razonamiento matemático: evaluado específicamente en SmallMath (MathArena), con precisión comparable al modelo base.
- Generación de código: capacidad heredada del modelo base, no evaluada de forma específica en la información disponible.
- Tool calling / function calling: capacidad heredada del modelo base, no verificada en la información disponible.
- Soporte de agentes: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Eficiencia de respuesta: el bucle reduce la longitud media de respuesta (4.501 tokens frente a 6.192) y aumenta la tasa de respuestas completadas (89 % frente a 69 %).

## Casos de uso

- Razonamiento matemático con respuestas más concisas: el modelo mantiene la precisión del base en SmallMath pero genera menos tokens, lo que resulta útil en aplicaciones donde se factura por token de salida o se necesita reducir latencia percibida por el usuario.
- Evaluación comparativa de técnicas de bucle: sirve como referencia para investigadores que estudian looped transformers y quieren reproducir el experimento con el código de Halo disponible en GitHub.
- Generación de respuestas con mayor tasa de finalización: al reducir los truncamientos (89 % frente a 69 %), es adecuado para pipelines donde las respuestas incompletas obligan a reintentos costosos.
- Investigación en RL aplicado a arquitecturas recurrentes: el uso de GRPO offline sobre un bucle de capas congeladas es un caso de estudio para quienes exploran optimización de políticas en modelos con pesos base fijos.
- Despliegue en vLLM con config override: el modelo se puede servir mediante vLLM registrando los modelos con bucle y especificando `loop_dir`, lo que facilita su integración en infraestructuras existentes.
- Experimentación académica en competiciones: al ser una submission a la White Circle Halo Competition, sirve como punto de partida para otros participantes o para replicar resultados en la pista ft-gpt-oss.

## Benchmarks y rendimiento

Resultados en SmallMath (MathArena, 600 problemas) con esfuerzo medio, 4 muestras por problema a temperatura 1, hasta 12.288 tokens, tres semillas por lado:

| Modelo | Precisión | Tokens medios de respuesta | Respuestas completadas |
|---|---|---|---|
| gpt-oss-20b | 58,5 % | 6.192 | 69 % |
| looped | 58,7 % | 4.501 | 89 % |

Coste computacional: un token del bucle equivale a aproximadamente 1,67 tokens del stock. Una ejecución completa de SmallMath bajo vLLM tarda 27 minutos con el modelo con bucle frente a 21 minutos con el stock en una H200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al heredar el modelo base gpt-oss-20b (21B parámetros totales, MoE), se requiere hardware capaz de alojar el modelo base más el puente de 56M parámetros en fp32.
- GPU recomendadas: H200 para las pruebas reportadas; no se especifican otras GPU en la información disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM mediante `looped.vllm_loop.register_looped_models()` con el override de configuración `loop_dir`; también carga en Python con `looped.model.load_loop(model, directory)` sobre un gpt-oss-20b ya cargado. Se menciona Docker para la evaluación con SmallMath.
- Latencia y throughput: en SmallMath bajo vLLM en una H200, 27 minutos para el modelo con bucle frente a 21 minutos para el stock; el coste por token es aproximadamente 1,67 veces el del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SmallMath | Tokens medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpt-oss-20b-looped | Base 21B (MoE) + 56M puente | No disponible | 58,7 % | 4.501 | Apache 2.0 | Hugging Face (solo bucle) |
| openai/gpt-oss-20b | 21B (MoE) | No disponible | 58,5 % | 6.192 | Apache 2.0 | Hugging Face |
| Otros modelos de la competición Halo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (looped transformers sobre gpt-oss) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base: es necesario descargar `openai/gpt-oss-20b` por separado y aplicar el bucle con el código de Halo.
- El bucle no ahorra cómputo: un token del bucle cuesta aproximadamente 1,67 tokens del stock, por lo que el tiempo total de inferencia puede ser mayor a pesar de generar menos tokens.
- Los resultados se limitan a SmallMath (MathArena) con esfuerzo medio; no hay datos sobre otras tareas, idiomas o dominios.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas más allá de las heredadas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero al depender de un modelo base con su propia licencia, deben verificarse las condiciones de `openai/gpt-oss-20b`.
- El modelo se encuentra en una fase muy temprana (0 descargas, 0 likes, creado en diciembre de 2026) y no hay evidencia de validación independiente de los resultados reportados.
- No se especifican requisitos de hardware para GPU de consumo ni opciones de cuantización, lo que limita su despliegue en entornos con recursos restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pilgrim008/gpt-oss-20b-looped
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Writeup: https://huggingface.co/spaces/pilgrim008/gpt-oss-20b-looped-writeup
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/pilgrim008/gpt-oss-20b-looped-data
- Código Halo (rama looped-gpt-oss): https://github.com/AdelZakirov/halo/tree/looped-gpt-oss

# typealias/olmicro-275m-ane

## Resumen

`typealias/olmicro-275m-ane` es una conversión no oficial a Core ML del modelo base `allenai/olmicro-275m-base` de 275 millones de parámetros, empaquetada para ejecutarse íntegramente en el Apple Neural Engine (ANE) con pesos cuantizados a int8. La conversión la publica el usuario `typealias` bajo licencia Apache 2.0, la misma del modelo original de Allen Institute for AI.

El objetivo es la inferencia local en dispositivos Apple (iPhone, iPad y Mac con chip de la serie M o A) sin GPU dedicada ni conexión a red, aprovechando el acelerador neuronal. El paquete expone una única ML program multifunción de 217 MB más una tabla de embeddings int8 de 61 MB que se consulta en el host, con un límite de contexto de 4096 tokens y atención con ventana configurable (256, 1024 o 4096).

Su relevancia es práctica: demuestra cómo portar un transformer de 275M a Core ML con cuantización int8 y atención ventaneada, un patrón habitual para asistentes embebidos, autocompletado y tareas de texto corto en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `allenai/olmicro-275m-base`) |
| Parametros totales | 275 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (ventana de atención configurable: 256, 1024 o 4096) |
| Tipos de cuantizacion | int8 (pesos del ML program y tabla de embeddings int8 con escalas fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`olmicro.mlpackage`, 217 MB) + `embed_tokens_int8s.npz` (61 MB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. La información disponible indica únicamente que se trata de una conversión de `allenai/olmicro-275m-base`, un transformer decoder-only de 275M parámetros con un vocabulario de 100 352 tokens (deducible de la forma de la salida `logits` `[1, 100352, 1, 1]` y de la tabla de embeddings `[100352, 640]`, que implica una dimensión de modelo de 640).

La conversión a Core ML presenta varias decisiones técnicas destacables: el paquete expone nueve funciones que comparten pesos y un único estado (`state`) que almacena todo el contexto; las funciones son `decode_W` (1 token), `prefill16_W` (16 tokens) y `prefill64_W` (64 tokens), con `W` igual a 256, 1024 o 4096 según la ventana de atención elegida. La atención usa una máscara `mask` con valor −10000 fuera de la ventana y un tensor `keep` para anular las posiciones ya ocupadas, lo que permite avanzar de ventana pequeña a grande a mitad de secuencia sin reiniciar el estado. Los embeddings de entrada se consultan en el host y se pasan como tensor fp16 `[1, 640, 1, S]`, dequantizando con `e = q[t] · s[t] / c`. No se indica si hubo RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Generación de texto autoregresiva con decodificación token a token (`decode_W`) y prefill por bloques de 16 o 64 tokens.
- Inferencia completamente local en el Apple Neural Engine, sin GPU dedicada ni acceso a red.
- Contexto de hasta 4096 tokens con gestión de estado persistente entre llamadas.
- Atención ventaneada seleccionable (256, 1024 o 4096) para ajustar coste computacional y memoria.
- Cuantización int8 de pesos con escalas fp16 para reducir el tamaño a 217 MB + 61 MB.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible según la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Autocompletado y sugerencia de texto en aplicaciones iOS/macOS: el modelo se carga una vez y se invoca `decode_W` por token con estado persistente, adecuado para completar frases cortas sin salir del dispositivo.
- Asistentes embebidos sin conexión: con 4096 tokens de contexto y ejecución en el ANE, permite mantener conversaciones breves en modo avión o en entornos con requisitos de privacidad.
- Procesamiento de texto en el borde para cumplimiento de privacidad: al no requerir red, los datos del usuario no abandonan el dispositivo, útil en sectores regulados.
- Clasificación y etiquetado de texto corto en pipelines locales: usar `prefill64_W` para procesar lotes de 64 tokens y leer los logits del último token.
- Prototipado de modelos de lenguaje en Core ML: el paquete sirve como referencia para portar otros transformers a Core ML con cuantización int8 y atención ventaneada.
- Generación de respuestas en formularios y correos dentro de apps nativas: con ventanas de 256 o 1024 tokens se reduce el coste por llamada en dispositivos con menos memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Ejecución exclusiva en Apple Neural Engine; requiere iOS 18 o macOS 15 o posterior.
- Tamaño en disco: aproximadamente 278 MB (217 MB del `mlpackage` + 61 MB de embeddings).
- VRAM/RAM estimada: no disponible de forma explícita; el estado de contexto y los tensores de atención escalan con la ventana `W` hasta 4096.
- GPU recomendadas: no aplica (ANE); no se indica compatibilidad con GPU o CPU como fallback.
- Cabe en dispositivos consumer Apple (iPhone, iPad y Mac con chip de la serie A o M compatibles con iOS 18 / macOS 15).
- Despliegue: `coremltools` + `tokenizers` + `numpy` con el runner de referencia `run_olmicro.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la primera carga compila el modelo para el ANE y tarda varios minutos, las cargas posteriores son rápidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `typealias/olmicro-275m-ane` | 275M | 4096 | Core ML int8 | Apache 2.0 | Hugging Face |
| `allenai/olmicro-275m-base` | 275M | no disponible | safetensors (original) | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva: misma arquitectura y parámetros, pero el original no está optimizado para el ANE ni cuantizado a int8. No se dispone de datos de rendimiento para comparar con alternativas de tamaño similar.

## Limitaciones y advertencias

- Es una conversión no oficial; el autor no es Allen Institute for AI y no hay garantía de paridad numérica con el modelo base.
- No se han publicado benchmarks ni evaluación de calidad; el impacto de la cuantización int8 en la precisión es desconocido.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento multilingüe.
- Contexto máximo de 4096 tokens; superarlo requiere crear un nuevo estado y perder el contexto previo.
- La primera carga compila el modelo para el ANE y tarda varios minutos, lo que afecta a la experiencia de arranque en producción.
- Dependencia estricta de iOS 18 / macOS 15 o superior y de hardware con Apple Neural Engine; no hay fallback documentado a CPU o GPU.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar los términos del modelo base.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta ficha por falta de información.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/olmicro-275m-ane
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base

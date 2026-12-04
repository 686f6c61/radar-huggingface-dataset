# NovusEdge/Qwen3.5-9B-osha-LoRA

## Resumen

Qwen3.5-9B-osha-LoRA es un adaptador LoRA de PEFT desarrollado por NovusEdge que especializa el modelo base Qwen/Qwen3.5-9B en la codificacion de informes de lesiones graves de OSHA (Occupational Safety and Health Administration) segun la taxonomia OIICS 3.0. El modelo lee la narrativa de un accidente laboral y devuelve un unico objeto JSON con cinco campos codificados: evento, fuente, naturaleza de la lesion, parte del cuerpo y si hubo amputacion.

El adaptador resuelve un problema de extraccion de informacion estructurada en un dominio muy especifico: convertir texto libre descriptivo en codigos normalizados de seguridad laboral. Frente al modelo base con prompting exhaustivo (que lista todos los codigos permitidos), el LoRA mejora el exact match por registro del 12,0% al 58,2% y la precision media por campo del 64,1% al 88,0%, con un prompt de sistema de una sola linea que no incluye la lista de codigos.

El modelo se publica bajo licencia Apache 2.0, con un unico idioma declarado (ingles), un repositorio de 0,1 GB y 29,1 millones de parametros entrenables (0,31% del total del base). Su interes actual reside en demostrar que un ajuste fino ligero y barato (17 minutos en una A100 de 40 GB) puede superar ampliamente al prompting sobre un modelo generalista en tareas de codificacion normativa cerrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido Qwen3.5 (atencion completa + capas Gated DeltaNet) |
| Parametros totales | 29,1 M entrenables en el adaptador (0,31% del base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en bf16 sin cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo con arquitectura hibrida que combina capas de atencion completa con capas Gated DeltaNet. El LoRA modifica los modulos MLP `gate_proj`, `up_proj` y `down_proj` en las 32 capas del base, y los modulos de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 8 capas de atencion completa; las capas Gated DeltaNet no se adaptan. La configuracion es rango 16, alpha 16 y dropout 0, con 29,1 millones de parametros entrenables.

El entrenamiento consistio en supervised fine-tuning sobre 15.569 filas de entrenamiento y 500 de validacion, calculando la perdida unicamente sobre los tokens de la respuesta JSON. Se realizaron 2 epocas con decodificacion greedy y modo thinking desactivado. El codigo de entrenamiento y evaluacion esta disponible en el repositorio NovusEdge/finetune-lifeboat, dentro del directorio `verticals/`. Una innovacion practica destacable es que el adaptador internaliza la lista de codigos OIICS 3.0 durante el entrenamiento, eliminando la necesidad de incluirla en el prompt en tiempo de inferencia.

## Capacidades

- Extraccion de informacion estructurada: convierte narrativas de accidentes laborales en un objeto JSON con cinco campos codificados.
- Codificacion OIICS 3.0: evento (58 valores posibles, 3 digitos), fuente (46 valores, 2 digitos), naturaleza de la lesion (30 valores, 3 digitos) y parte del cuerpo (64 valores, 3 digitos).
- Deteccion de amputacion: clasificacion binaria (`yes`/`no`) con un 99,4% de acierto en el conjunto de test completo.
- Salida JSON estricta: el 100% de las respuestas evaluadas fueron JSON valido y el 0,0% contuvieron codigos fuera de la lista permitida.
- Generacion de texto conversacional: heredada del modelo base, aunque el adaptador esta especializado en la tarea de codificacion.
- No soporta tool calling ni function calling de forma declarada.
- No soporta vision, audio ni modos de razonamiento extendido en el uso previsto (thinking desactivado).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Cumplimentacion automatica de formularios OSHA 300 y 301: el modelo transforma la descripcion textual del incidente en los codigos OIICS requeridos, reduciendo el tiempo de registro manual y los errores de clasificacion.
- Analisis agregado de siniestralidad: al normalizar miles de narrativas en codigos estructurados, permite agrupar incidentes por tipo de evento, fuente y parte del cuerpo para detectar patrones en una planta o sector.
- Auditoria de informes historicos: se puede reprocesar el archivo de partes de accidentes de una organizacion para verificar la coherencia de los codigos asignados manualmente.
- Alimentacion de dashboards de seguridad laboral: la salida JSON se integra directamente en pipelines de datos (BI, bases de datos relacionales) sin necesidad de postprocesado complejo.
- Investigacion epidemiologica: la codificacion homogenea de lesiones graves facilita estudios comparativos entre sectores y anos con criterios OIICS consistentes.
- Triaje de casos con amputacion: la alta precision en el campo `amputation` (99,4%) permite priorizar automaticamente los informes que requieren notificacion urgente o inspeccion.
- Procesamiento por lotes en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 9B, se puede desplegar en una sola GPU para clasificar grandes volumenes de narrativas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Conjunto de test completo de 2.000 filas, decodificacion greedy y thinking desactivado:

| Campo | Codigo mayoritario de entrenamiento | LoRA (precision) | LoRA macro-F1 |
|---|---|---|---|
| event | 16,9% | 77,9% | 0,608 |
| source | 18,6% | 80,6% | 0,691 |
| nature | 37,0% | 93,8% | 0,766 |
| part_of_body | 27,8% | 91,1% | 0,814 |
| amputation | 74,3% | 99,4% | 0,992 |
| Exact match por registro | 0,1% | 59,8% | no disponible |
| Media de campos | no disponible | 88,6% | no disponible |

Comparacion sobre las mismas 500 filas de test entre modelo base con prompting exhaustivo y LoRA:

| Metrica | Base model | LoRA |
|---|---|---|
| Media de campos | 64,1% | 88,0% |
| Exact match por registro | 12,0% | 58,2% |
| Codigos fuera de la lista permitida | 0,5% | 0,0% |
| Respuestas no validas como JSON | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB, por lo que se necesita una GPU con al menos 20-24 GB para inferencia comoda.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada en el entrenamiento, 17 minutos), H100, L40S o RTX 4090 (24 GB) para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con el base en bf16; en GPUs de 16 GB requeriria cuantizacion del base (no documentada por el autor).
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), cargando el base con `AutoModelForImageTextToText` (no `AutoModelForCausalLM`, que provoca que el adaptador no tenga efecto). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput: no disponibles. La generacion esta limitada a `max_new_tokens=160` con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-osha-LoRA | 29,1 M adaptador sobre 9B | no disponible | Codificacion OIICS OSHA | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base con prompting) | 9B | no disponible | Generica | Apache 2.0 | Hugging Face |
| Codigo mayoritario de entrenamiento (baseline trivial) | n/a | n/a | Codificacion OIICS OSHA | n/a | n/a |

No se dispone de informacion sobre otros adaptadores o modelos especializados en codificacion OIICS con los que comparar directamente.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza su funcionamiento con narrativas en castellano u otros idiomas.
- El exact match por registro es del 59,8% en el test completo: en cuatro de cada diez informes al menos un campo es incorrecto, lo que exige revision humana en contextos de cumplimiento normativo.
- Los codigos vistos en menos de 20 filas de entrenamiento se mapean a `Other`, lo que puede degradar la clasificacion de eventos poco frecuentes.
- Aunque el 0,0% de las respuestas evaluadas contuvieron codigos fuera de la lista, el autor recomienda validar cada codigo contra la lista permitida porque es posible.
- Riesgo de alucinacion inherente al modelo base: narrativas ambiguas o muy cortas pueden producir codigos plausibles pero incorrectos.
- El adaptador debe cargarse con `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` hace que el adaptador no tenga efecto sin error explicito.
- Requiere el prompt de sistema exacto con el que fue entrenado y thinking desactivado; otros prompts pueden degradar el rendimiento.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del cumplimiento normativo OSHA recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovusEdge/Qwen3.5-9B-osha-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo de entrenamiento y evaluacion: https://github.com/NovusEdge/finetune-lifeboat

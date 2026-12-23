# rawanai966/jais-3-0.9b-sft-nothink

## Resumen

`rawanai966/jais-3-0.9b-sft-nothink` es una conversión derivada del modelo Jais-3-0.9B de Inception42 / Institute of Foundation Models, en su rama SFT. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son idénticos a los del modelo base salvo por la eliminación de seis tokens de control de razonamiento del vocabulario, que se reduce de 64.256 a 64.250 entradas.

El objetivo de la conversión es permitir un uso de chat plano, sin bloques de razonamiento ni el argumento `reasoning_effort` que exige la plantilla conversacional original. Para ello se eliminan los tokens de control think y se desplazan los identificadores superiores, incluyendo el token de relleno. El modelo conserva la arquitectura `k2_horizon` del original, con 1.078.267.392 parámetros en float32 y pesos en safetensors.

Es relevante ahora como experimento reproducible para flujos de chat sencillo y cuantización, pero el propio autor advierte de que la calidad es desconocida y probablemente inferior a la del modelo base, ya que el modelo fue entrenado esperando esos tokens de apertura de turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon (código propio del modelo base, `modeling_k2_horizon.py`) |
| Parametros totales | 1.078.267.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados por el autor; pesos publicados en float32 |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura es `k2_horizon`, definida en los ficheros `modeling_k2_horizon.py` y `configuration_k2_horizon.py`, copiados sin cambios del repositorio base. El modelo requiere `trust_remote_code=True` para cargarse con Transformers. Los pesos están en float32, igual que en la rama SFT original. La dimensión de embedding es 1.536 (según las formas de `embed_tokens.weight` y `lm_head.weight`, 64.250 × 1.536 tras la conversión).

No hubo ningún tipo de entrenamiento: ni preentrenamiento continuado, ni SFT, ni destilación. La única modificación es la eliminación de seis filas de los tensores `model.embed_tokens.weight` y `lm_head.weight`, correspondientes a los tokens de control think y think_fast (ids 64029, 64030, 64050, 64051, 64052 y 64053 en el original), junto con el desplazamiento de todos los identificadores superiores y la reescritura de `tokenizer.json`, `tokenizer_config.json`, `config.json`, `generation_config.json` y la plantilla de chat. El resto de tensores es byte a byte idéntico al modelo base. El script de conversión `convert_to_64250.py` se publica en el repositorio para auditoría y funciona en streaming con menos de 2 GB de RAM.

## Capacidades

- Generación de texto conversacional en árabe e inglés mediante plantilla de chat plana.
- Eliminación completa de los marcadores de razonamiento: el checkpoint solo puede producir texto de asistente sin bloque think.
- Tool calling: el token `<ifm|tool_calls>` se conserva (remapado al id 64048), por lo que el soporte de llamadas a herramientas del modelo base permanece a nivel de vocabulario.
- Tokens de control de conversación `<|ifm|im_start|>` y `<|ifm|im_end|>` conservados en los ids 64018 y 64019.
- Capacidades multilingües limitadas a árabe e inglés.
- No dispone de modo de razonamiento explícito tras la conversión; el comportamiento en tareas de razonamiento intensivo es desconocido y posiblemente degradado.

## Casos de uso

- Chat conversacional en árabe: el modelo puede gestionar diálogos multi-turno con la plantilla simplificada, útil para asistentes en árabe donde no se desea un bloque de razonamiento previo a la respuesta.
- Integración en motores de inferencia que no parsean bloques think: al haber eliminado los tokens del vocabulario, el checkpoint no puede emitir marcadores que rompan pipelines de chat existentes.
- Experimentación con cuantización: al ser un checkpoint de 0,9B en float32, sirve como base para probar cuantizaciones (GGUF, GPTQ, AWQ) en entornos con recursos limitados.
- Evaluación comparativa de ablaciones: permite medir el impacto de eliminar los tokens de razonamiento frente al modelo base en tareas de chat plano.
- Prototipado rápido en local: con ~1.000 millones de parámetros y pesos safetensors estándar, se puede cargar en GPUs de consumo para pruebas de generación en árabe e inglés.
- Generación de texto corto en árabe para tareas de resumen o redacción simple, aprovechando la plantilla de chat sin el sobrecoste de los tokens de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realizó ninguna evaluación, ni automática ni humana, ni comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,3 GB solo de pesos (1.078M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- En cuantización de 8 bits: ~1,1 GB; en 4 bits: ~0,6 GB (estimación teórica, no verificada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float32; RTX 3060, RTX 4070 o superiores para uso cómodo. En cuantización 4/8 bits cabe en GPUs de consumo como RTX 3050 o incluso en CPU con llama.cpp.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por la arquitectura `k2_horizon`); vLLM, llama.cpp, Ollama o TGI no están verificados por el autor y dependerían de que soporten la arquitectura personalizada.
- Latencia y throughput estimados: no disponibles.
- Nota del autor: el modelo no se cargó de extremo a extremo en el entorno de conversión (2 GB de RAM, sin PyTorch); solo se verificó la integridad de cabeceras, formas y tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rawanai966/jais-3-0.9b-sft-nothink | 1.078M | no disponible | Apache-2.0 | Conversión sin tokens de razonamiento; calidad desconocida |
| inception42/Jais-3-0.9B (rama SFT) | 1.078M | no disponible | Apache-2.0 | Modelo base original con tokens think y `reasoning_effort` |
| Otros modelos árabes ~1B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Calidad desconocida y probablemente inferior al modelo base: el modelo fue entrenado para abrir cada turno de asistente con un token think que aquí ya no existe, lo que puede degradar especialmente tareas de razonamiento.
- Sin evaluación: no hay benchmarks, revisión humana ni comparación con el base.
- No verificado de extremo a extremo: la conversión no se cargó en un entorno con PyTorch; solo se comprobó la consistencia estructural de los ficheros.
- Riesgo de alucinación: no cuantificado, pero esperable en un modelo de 0,9B sin evaluación.
- Idiomas limitados a árabe e inglés; no hay datos sobre otros idiomas.
- Requiere `trust_remote_code=True` por la arquitectura personalizada `k2_horizon`, lo que implica ejecutar código del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero el autor no reclama autoría sobre los pesos base, que son de Inception42 / Institute of Foundation Models.
- El token de relleno se movió a 64.249; herramientas que asuman el vocabulario original de 64.256 pueden fallar.
- Uso recomendado por el autor: experimento para chat plano y cuantización, no como mejora del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/rawanai966/jais-3-0.9b-sft-nothink
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
- Script de conversión y documentación: `convert_to_64250.py` y `THINKING_TOKEN_REMOVAL.md` en el propio repositorio de Hugging Face.

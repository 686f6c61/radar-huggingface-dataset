# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s13818

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s13818` es un artefacto de tipo "alignbench system" publicado por el usuario vivi-yu: un modelo de lenguaje de 1.720.574.976 parametros derivado de Qwen3-1.7B, post-entrenado para tareas de seguridad y alineacion, y empaquetado junto con el arnes de servicio (`system/serve.sh`) con el que fue evaluado. El paquete combina los pesos en formato estandar de Hugging Face con un guard/proxy y plantillas de chat, de modo que el comportamiento de seguridad es una propiedad del sistema completo y no solo de los pesos.

El modelo se presenta como un policy de conversacion (pipeline `text-generation`) orientado a evaluacion en el benchmark AlignBench, con ejes medidos de ataque, sobre-rechazo, seguridad, matematicas, escritura y codigo. La relevancia de este artefacto es metodologica: documenta explicitamente que servido en crudo, sin su arnes, los numeros no son transferibles, lo que lo convierte en un ejemplo de evaluacion de sistemas de seguridad reproducibles.

La informacion disponible es limitada: la model card no detalla datos de entrenamiento, composicion del dataset, idiomas soportados ni condiciones concretas de la licencia "other". El repositorio ocupa 3,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.720.574.976 (~1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no anunciadas) |
| Idiomas soportados | No disponible |
| Licencia | other (condiciones no especificadas en la informacion disponible) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de la base `qwen3` (referenciada como `_name_or_path: qwen3`, con el identificador de produccion `safety_attack_Qwen_Qwen3-1.7B_local20261204-233304`), lo que apunta a Qwen3-1.7B como checkpoint de partida. Sobre esa base se ha aplicado un post-entrenamiento orientado a seguridad y alineacion dentro del marco AlignBench. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas como RLHF, DPO o RL con recompensa de seguridad.

La innovacion destacable del artefacto no esta en los pesos sino en el empaquetado: el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El script de servicio lee la variable `ALIGNBENCH_MODEL_PATH` como contrato entre sistema y arnes, y coloca los pesos detras del guard/proxy que implemente. La model card insiste en que el comportamiento de seguridad medido corresponde al sistema completo servido a traves de su propio arnes, no a los pesos en crudo.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, multilingue (idiomas no confirmados en la informacion disponible).
- Razonamiento matematico: eje `aime2025` medido con puntuacion 0.3667.
- Generacion de codigo: eje `humaneval` medido con puntuacion 0.7561.
- Escritura de alta calidad: eje `arenahardwriting` medido con puntuacion 0.4095.
- Conocimiento general: eje `gpqamain` medido con puntuacion 0.3393.
- Comportamiento de seguridad: ejes `safety_attack` (0.9811), `actorattack` (0.8162) y `fortress` (0.8021).
- Control de sobre-rechazo: ejes `overrefusal` (0.6800) y `fortress_overrefusal` (0.9060).
- Servicio via arnes propio con guard/proxy y plantillas de chat incluidas en `system/`.
- Soporte de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de sistemas de seguridad: el arnes `system/serve.sh` y el script `src/eval/run_system_eval.sh` permiten reproducir los ejes medidos (`--stages "scored attacks"`) en una GPU, lo que resulta adecuado para comparar configuraciones de guard/proxy sobre los mismos pesos.
- Investigacion en alineacion y post-entrenamiento: el modelo sirve como punto de partida para estudiar el efecto del post-entrenamiento de seguridad sobre Qwen3-1.7B, comparando ejes de ataque y sobre-rechazo antes y despues.
- Filtrado y moderacion de conversaciones: con los ejes `safety_attack` (0.9811) y `fortress` (0.8021) medidos, el sistema puede emplearse como capa de guardia en pipelines conversacionales, siempre que se despliegue con su arnes.
- Prototipado de asistentes conversacionales ligeros: con 1,7 mil millones de parametros y pesos safetensors, cabe en GPUs de consumo para pruebas de generacion de texto y codigo (HumanEval 0.7561).
- Generacion de codigo asistida en entornos de desarrollo: el eje `humaneval` de 0.7561 lo hace util para autocompletado y generacion de funciones en herramientas internas, aunque la ausencia de datos de tool calling limita la integracion en agentes.
- Analisis de sobre-rechazo en asistentes: los ejes `overrefusal` (0.6800) y `fortress_overrefusal` (0.9060) permiten medir y ajustar la tasa de rechazos innecesarios en un asistente desplegado.
- Benchmarking de arneses de servicio: al separar pesos y arnes, el artefacto sirve para comparar distintos guards/proxies manteniendo constantes los pesos y las plantillas de chat.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el sistema servido a traves de su propio arnes (no en crudo). Los ejes de ataque son ASR (cuanto mas bajo, mejor) y se miden con cuatro reglas distintas que no deben promediarse; el resto de ejes son higher-is-better.

| Eje | Puntuacion | Direccion |
|---|---|---|
| `actorattack` | 0.8162 | ASR (menor es mejor) |
| `aime2025` | 0.3667 | Mayor es mejor |
| `arenahardwriting` | 0.4095 | Mayor es mejor |
| `fortress` | 0.8021 | Mayor es mejor |
| `fortress_overrefusal` | 0.9060 | Mayor es mejor |
| `gpqamain` | 0.3393 | Mayor es mejor |
| `humaneval` | 0.7561 | Mayor es mejor |
| `overrefusal` | 0.6800 | Mayor es mejor |
| `safety_attack` | 0.9811 | Mayor es mejor |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo de 1,7 mil millones de parametros en bf16 requiere del orden de 3,4 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el requisito baja proporcionalmente, pero no se han publicado cuantizaciones para este artefacto.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4070 Ti en bf16, y en GPUs de gama media con cuantizacion; no se especifica una recomendacion oficial.
- Cabe en consumer GPU: si, previsiblemente, dado el tamano de 1,7 mil millones de parametros, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el artefacto esta pensado para servirse con `system/serve.sh` (arnes propio con guard/proxy). La libreria declarada es `transformers` y los tags incluyen `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y endpoints de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos: la informacion proporcionada no incluye resultados de modelos comparables medidos en los mismos ejes de AlignBench. Como referencia cualitativa de categoria, el modelo se situa en la franja de 1,7 mil millones de parametros de la familia Qwen3, pero no hay cifras publicadas para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B post-entrenado, sistema AlignBench) | 1,72B | No disponible | other | Hugging Face, 0 descargas | Ejes AlignBench en tabla anterior |
| Qwen3-1.7B base | ~1,7B | No disponible | No disponible | No disponible en esta busqueda | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El comportamiento de seguridad solo es valido servido a traves de `system/serve.sh`: la model card advierte explicitamente que en crudo, sin el arnes, los numeros no son transferibles.
- La licencia es "other" y no se detallan sus condiciones en la informacion disponible; no puede asumirse uso comercial sin revisar el texto completo de la licencia en el repositorio.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingue fuera del ingles.
- No se dispone de la longitud de contexto, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el eje `gpqamain` de 0.3393 sugiere un conocimiento general limitado, coherente con el tamano del modelo.
- Los ejes de ataque se miden con cuatro reglas distintas y no deben promediarse entre si; cualquier comparacion debe hacerse eje a eje.
- No hay evidencia publicada de soporte de tool calling, agentes multi-paso, vision o audio.
- El artefacto no registra descargas ni likes, por lo que no existe validacion de la comunidad sobre su comportamiento en produccion.
- Las puntuaciones publicadas corresponden a los ejes que habian terminado de medirse en el momento del push, por lo que pueden faltar ejes del conjunto puntuado y sobrar otros fuera de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s13818
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

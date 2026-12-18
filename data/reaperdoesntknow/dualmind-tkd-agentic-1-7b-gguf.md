# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es una distribucion en formato GGUF de un modelo de lenguaje de 1.720.574.976 parametros (~1,7B) orientado a tareas agénticas y conversacionales, publicado por el usuario reaperdoesntknow en Hugging Face. El modelo deriva de la familia Qwen3, segun las etiquetas del repositorio, y ha sido ajustado y convertido a GGUF mediante Unsloth, lo que indica un proceso de fine-tuning optimizado en memoria y una posterior cuantizacion para inferencia en llama.cpp.

El repositorio ofrece tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) y suma 8,7 GB, lo que permite ejecutar el modelo en hardware de consumo. Con 3.028 descargas y una licencia no declarada en los metadatos, su interes practico radica en ser un modelo pequeno de proposito agéntico, disenable en portatiles y estaciones de trabajo modestas, y compatible con el ecosistema llama.cpp y el formato de plantillas Jinja.

No obstante, la informacion publicada es muy limitada: no se detallan datos de entrenamiento, benchmarks, idiomas ni condiciones de licencia, por lo que esta ficha marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según etiquetas del repositorio) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con Unsloth) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Las etiquetas del repositorio apuntan a Qwen3 como modelo base, y el nombre "DualMind-TKD-Agentic" sugiere un ajuste orientado a comportamiento agéntico, pero no se especifica si "TKD" corresponde a una tecnica concreta de destilacion, a un dataset o a una denominacion propia del autor.

El unico dato tecnico verificable del entrenamiento es que se realizo con Unsloth, una libreria de fine-tuning que reduce el uso de memoria y acelera el entrenamiento (el autor afirma "2x faster"). No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el modelo conserva el modo de razonamiento de Qwen3 ni como se gestionan las etiquetas think.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (etiqueta "conversational").
- Orientacion a flujos agénticos segun el nombre del modelo, aunque el autor no detalla que capacidades concretas incluye.
- Compatibilidad con llama.cpp mediante `llama-cli` y, para modelos multimodales, `llama-mtmd-cli`, con soporte de plantillas Jinja (`--jinja`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Razonamiento multi-paso y uso de agentes: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo generico, no como caracteristica confirmada de este modelo.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en un portatil con llama.cpp y gestionar dialogos multi-turno sin conexion, gracias a su tamano de 1,7B y a las cuantizaciones Q4_K_M y Q6_K.
- Prototipado de agentes en desarrollo: por su orientacion agéntica y su compatibilidad con el formato Jinja de llama.cpp, sirve para probar plantillas de prompt, bucles de herramientas y flujos multi-paso en un entorno de bajo coste antes de escalar a modelos mayores.
- Integracion en aplicaciones de escritorio o edge: al caber en GPU de consumo y en CPU con cuantizacion Q4_K_M, puede embeberse en herramientas locales de productividad, notas o automatizacion personal.
- Educacion e investigacion: util como modelo de referencia para estudiar el efecto del fine-tuning con Unsloth y la cuantizacion GGUF en un modelo pequeno de la familia Qwen3.
- Generacion de texto en pipelines de bajo presupuesto: tareas de resumen, reescritura o clasificacion conversacional donde no se requiere un modelo grande y la latencia importa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles (Q4_K_M, Q6_K, Q8_0), lo que permite medir el compromiso entre calidad y uso de memoria en un mismo modelo.
- Despliegue en entornos con restricciones de privacidad: la inferencia local con llama.cpp evita enviar datos a servicios externos, adecuado para prototipos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q4_K_M: en torno a 1,2-1,5 GB de pesos, mas overhead de contexto.
  - Q6_K: en torno a 1,5-1,8 GB.
  - Q8_0: en torno a 1,9-2,2 GB.
  (Estimaciones basadas en el numero de parametros; el autor no publica cifras oficiales.)
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090) puede ejecutar las tres cuantizaciones; en GPU de datacenter (A100, H100) el modelo queda muy sobredimensionado en capacidad y solo tiene sentido en despliegues multi-instancia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF --jinja`), servidores compatibles con GGUF (llama-server, Ollama, LM Studio) y, en general, cualquier runtime que consuma GGUF. El repositorio no documenta despliegue con vLLM ni TGI, que no son el formato nativo de estos pesos.
- Latencia y throughput estimados: no disponible (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B-GGUF | 1,7B | no disponible | no disponible | GGUF | Fine-tuning con Unsloth sobre base Qwen3 (segun etiquetas) |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 (segun la familia Qwen3; verificar en el repositorio oficial) | safetensors, GGUF | Modelo base de referencia de la misma familia |
| Llama 3.2 1B Instruct | 1,2B | 128K (segun documentacion oficial de Meta; verificar) | Llama 3.2 Community License | safetensors, GGUF | Alternativa pequena de proposito general |
| Gemma 3 1B | 1B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Alternativa pequena de Google |

La comparativa se ofrece como referencia de categoria; los datos de los modelos alternativos deben verificarse en sus repositorios oficiales, ya que no proceden de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia declarada, no se puede asumir uso comercial ni redistribucion; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no documentados: no se puede garantizar el comportamiento en castellano ni en otros idiomas distintos del que se uso en el fine-tuning.
- Contexto no documentado: se desconoce la ventana maxima real tras el ajuste, lo que limita el diseno de aplicaciones con prompts largos.
- Riesgo de alucinacion: al ser un modelo de 1,7B, la tasa de errores facticos es previsiblemente alta; requiere validacion en tareas criticas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base Qwen3 ni frente a alternativas.
- Capacidades agénticas no verificadas: el nombre sugiere orientacion agéntica, pero no hay documentacion sobre tool calling, formato de herramientas ni fiabilidad en bucles multi-paso.
- Modelo de un solo autor y con pocas senales de mantenimiento (1 like, metadatos incompletos): conviene auditar el repositorio y los pesos antes de usarlo en entornos sensibles.
- Cuantizaciones Q4_K_M y Q6_K introducen perdida de precision adicional respecto a los pesos originales; para tareas delicadas, preferir Q8_0 o el modelo base en safetensors si esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (herramienta de fine-tuning y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp

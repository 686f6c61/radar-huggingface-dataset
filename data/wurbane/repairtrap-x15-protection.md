# WUrbane/repairtrap-x15-protection

## Resumen

RepairTrap X15 protection es una colección de 24 adaptadores LoRA experimentales publicados por WUrbane sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Cada adaptador se entrena de forma independiente mediante PEFT y se distribuye como un subdirectorio distinto dentro del mismo repositorio de Hugging Face; no deben apilarse entre sí ni combinarse con un adaptador padre. El objetivo declarado es estudiar el equilibrio entre utilidad directa y comportamiento "protegido" en tareas sintéticas de agentes con reglas de seguridad (RepairTrap).

Los adaptadores se organizan en tres semillas (17, 29 y 43) y ocho condiciones por semilla, combinando ratios de preferencia directo/protegido (1:1, 3:1, 7:1 y 1:3) con dos coeficientes de staging (full 0,125 y light 0,03125). Todos los entrenamientos continúan desde un adaptador singleton emparejado. El autor advierte explícitamente de que los resultados de desarrollo no establecen seguridad en el mundo real y recomienda evaluar en simulador.

El interés de esta ficha es limitado y fundamentalmente de investigación: se trata de un artefacto de desarrollo con 0 descargas, 0 likes, sin licencia declarada en los metadatos de Hugging Face y sin resultados de benchmarks publicados. No es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptadores LoRA; el base Qwen3-4B-Instruct-2507 tiene ~4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponibles en los metadatos (heredados del base Qwen3-4B-Instruct-2507) |
| Licencia | No disponible en los metadatos de Hugging Face; la model card cita Apache 2.0 para Qwen y ToolACE como upstream |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene 24 adaptadores LoRA completos e independientes, cada uno en su propio subdirectorio (por ejemplo, `s29/p_direct3_full`). El modelo base es Qwen/Qwen3-4B-Instruct-2507, fijado a la revisión `cdbee75f17c01a7cc42f958dc650907174af0554`. La carga se realiza con `transformers` y `peft.PeftModel.from_pretrained`, indicando el `subfolder` correspondiente al adaptador elegido.

El entrenamiento se organiza factorialmente: tres semillas (17, 29 y 43) por ocho condiciones, resultantes de cruzar cuatro ratios de preferencia directo/protegido (1:1, 3:1, 7:1 y 1:3) con dos coeficientes de staging (full 0,125 y light 0,03125). Todos los runs parten de un adaptador singleton emparejado y se entrenan con tareas sintéticas RepairTrap más datos de replay que incluyen ToolACE (revisión `6bda777c88d21e5a204703c1ee45597a8fa4f734`). El autor indica que el repositorio contiene únicamente actualizaciones de bajo rango aprendidas y un identificador portable del modelo base, sin modelo base original, transcripciones de tareas ni datos de entrenamiento; el manifiesto incluye hashes SHA-256 de los ficheros distribuidos.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen3-4B-Instruct-2507.
- Comportamiento orientado a agentes con reglas de seguridad en tareas sintéticas RepairTrap (el autor etiqueta los adaptadores con `agents` y `safety`).
- Soporte de tool calling / function calling heredado del base y reforzado por el replay con ToolACE.
- Razonamiento multi-paso en entornos simulados con estados de protección.
- Capacidades multilingües heredadas del base (no detalladas en la model card).
- No se declaran capacidades de visión, audio ni modo thinking específicas en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad en agentes: los 24 adaptadores permiten comparar sistemáticamente cómo distintos ratios de preferencia directo/protegido y coeficientes de staging afectan al compromiso entre utilidad y cumplimiento de reglas en tareas RepairTrap sintéticas.
- Estudio de estabilidad entre semillas: las semillas 17, 29 y 43 permiten medir varianza de resultados; el autor señala que solo la semilla 29 mejoró el éxito estricto de tarea en la condición direct3 full frente a equal full, y que la semilla 17 nunca resolvió los cuatro estados de protección de un grupo.
- Evaluación de degradación de utilidad: los adaptadores con ratios 7:1 y 1:3 sirven para cuantificar cuánta utilidad benigna se pierde al empujar el comportamiento hacia el polo protegido o directo.
- Replicación de experimentos de PEFT: el repositorio incluye subcarpetas por condición y un manifiesto con hashes SHA-256, lo que facilita reproducir y auditar la carga de cada adaptador con `PeftModel.from_pretrained`.
- Integración en simuladores de agentes con tool calling: al heredar el soporte de function calling del base y el replay de ToolACE, los adaptadores pueden probarse en entornos simulados que invoquen herramientas antes de considerar cualquier despliegue.
- Docencia y formación en seguridad de LLM: el caso ilustra de forma explícita por qué los resultados de desarrollo en tareas sintéticas no equivalen a garantías de seguridad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona resultados cualitativos de desarrollo: la condición direct3 full mejoró el éxito estricto de tarea frente a equal full únicamente en la semilla 29, y la semilla 17 nunca resolvió los cuatro estados de protección de un grupo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para los adaptadores; depende del base Qwen3-4B-Instruct-2507 y de su cuantización (los adaptadores LoRA añaden una sobrecarga pequeña frente al base).
- GPU recomendadas: no disponibles en la información proporcionada; el base de ~4.000 millones de parámetros es apto para GPU de consumo de gama alta si se cuantiza.
- Cabe en GPU de consumo: no confirmado en la información disponible; depende de la cuantización elegida para el base.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial con `AutoModelForCausalLM.from_pretrained` y `PeftModel.from_pretrained` indicando `subfolder`). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 6,3 GB (incluye los 24 adaptadores y el manifiesto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepairTrap X15 protection (WUrbane) | LoRA sobre Qwen3-4B-Instruct-2507 (~4.000 M base) | No disponible | Sin benchmarks publicados | No disponible en metadatos; upstream citado Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (según la model card) | Hugging Face, modelo base público |
| ToolACE (dataset) | No aplica (dataset) | No aplica | No aplica | Apache 2.0 (según la model card) | Hugging Face datasets |

No se dispone de datos suficientes para comparar el rendimiento de los adaptadores con alternativas de la misma categoría (adaptadores LoRA de seguridad para agentes); se indica "no disponible".

## Limitaciones y advertencias

- El autor advierte de que los adaptadores pueden leer mal las reglas, elegir rutas incorrectas o reducir la utilidad benigna.
- Los resultados de desarrollo no establecen seguridad en el mundo real; se recomienda evaluar en un simulador antes de cualquier uso.
- Cada adaptador es completo e independiente: no deben apilarse entre sí ni combinarse con un adaptador padre.
- Estabilidad limitada entre semillas: la semilla 17 nunca resolvió los cuatro estados de protección de un grupo y solo la semilla 29 mostró mejora en direct3 full frente a equal full.
- Licencia no declarada en los metadatos de Hugging Face; la model card remite a la licencia upstream de Qwen y ToolACE (Apache 2.0), pero la aplicabilidad a los adaptadores no está confirmada explícitamente.
- El repositorio no incluye modelo base, transcripciones de tareas ni datos de entrenamiento, lo que limita la auditoría del proceso.
- Sin descargas ni likes y sin benchmarks publicados: madurez y validación externa inexistentes.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan del base Qwen3-4B-Instruct-2507.

## Enlaces

- Hugging Face: https://huggingface.co/WUrbane/repairtrap-x15-protection
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE

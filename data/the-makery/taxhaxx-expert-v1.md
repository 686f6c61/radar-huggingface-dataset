# the-makery/taxhaxx-expert-v1

## Resumen

Tax Haxx expert v1 es un modelo de lenguaje especializado en asistencia fiscal para la aplicación Tax Haxx, desarrollado por the-makery. Se trata de un ajuste fino mediante LoRA (época 2) del modelo base Qwen2.5-0.5B-Instruct, con los pesos fusionados y posteriormente cuantizados. Su propósito no es calcular cifras fiscales por sí mismo, sino seleccionar una herramienta y sus argumentos en una única línea JSON, de modo que el motor de reglas de la aplicación calcule el resultado con cifras oficiales del IRS y el modelo redacte después una respuesta breve utilizando únicamente esos números.

El modelo está orientado a ejecución en dispositivo (on-device), con variantes en GGUF Q4_K_M (398 MB), exportación ONNX Runtime de 4 bits (unos 770 MB) y pesos fusionados en bf16. Con 494 millones de parámetros, está pensado para funcionar en teléfonos móviles y entornos con recursos limitados, integrándose en un flujo de tool calling con un esquema de herramientas definido en `tool-schema.json`.

Su relevancia radica en el patrón de diseño: separa el razonamiento del modelo del cálculo determinista del motor de reglas, lo que reduce el riesgo de cifras inventadas y permite verificar la trazabilidad de cada respuesta mediante la regla citada y el enlace de fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), ONNX Runtime 4 bits, bf16 (pesos fusionados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged bf16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA durante 2 épocas, tras lo cual los adaptadores se fusionaron con los pesos base y el resultado se cuantizó a Q4_K_M para GGUF y a 4 bits para ONNX Runtime. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

La innovación principal no es arquitectónica sino de diseño de sistema: el modelo actúa como selector de herramientas dentro de un flujo de tool calling. Emite una única línea JSON con la herramienta elegida y sus argumentos; la aplicación ejecuta un motor de reglas con cifras oficiales del IRS (`irs-figures.json`) y devuelve un resultado; el modelo redacta entonces una respuesta corta usando solo los números de ese resultado, nombrando la regla aplicada y terminando con `Source:` y el enlace correspondiente. Las preguntas fuera de alcance se redirigen en texto plano a un CPA o agente inscrito.

## Capacidades

- Selección de herramienta y argumentos en formato JSON de una sola línea según `tool-schema.json`.
- Soporte de tool calling orientado a un motor de reglas externo.
- Redacción de respuestas breves restringidas a los números devueltos por el motor de reglas.
- Citación de la regla aplicada y del enlace de fuente (`Source:`).
- Rechazo y redirección de consultas fuera de alcance hacia un CPA o agente inscrito.
- Ejecución en dispositivo (on-device) mediante GGUF y ONNX Runtime.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Asistente fiscal en móvil: el modelo cabe en 398 MB en GGUF Q4_K_M y puede ejecutarse en teléfonos, seleccionando la herramienta adecuada y redactando la respuesta a partir del resultado del motor de reglas.
- Integración en la app Tax Haxx: como capa de enrutamiento entre la consulta del usuario y el motor de reglas con cifras oficiales del IRS, garantizando que las respuestas solo contengan números calculados externamente.
- Trazabilidad de respuestas: al nombrar la regla y terminar con `Source:` y el enlace, permite auditar cada respuesta y verificar la fuente normativa.
- Gestión de consultas fuera de alcance: redirige de forma controlada a un CPA o agente inscrito, evitando respuestas especulativas sobre temas no cubiertos.
- Despliegue offline en entornos sin conectividad: la variante ONNX Runtime de 4 bits (unos 770 MB) permite inferencia local sin depender de servicios en la nube.
- Prototipado de asistentes con tool calling en recursos limitados: sirve como referencia para arquitecturas que separan el cálculo determinista del modelo, útil en dominios regulados donde no se toleran cifras inventadas.

## Benchmarks y rendimiento

Evaluación en conjunto de retención (held-out) con la variante Q4_K_M GGUF:

| Metrica | Resultado |
|---|---|
| Herramienta y argumentos correctos | 71,5 % |
| Herramienta correcta | 90,8 % |
| Respuestas que usan solo numeros del motor | 99,6 % |
| Enlace de fuente correcto | 100 % |
| Rechazos correctos | 91,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en GGUF Q4_K_M (398 MB de pesos) y alrededor de 0,8 GB en ONNX Runtime 4 bits (unos 770 MB), más el overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por tamaño, el modelo es apto para GPU de consumo e incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre; también en CPU y dispositivos móviles.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; ONNX Runtime para la exportación ONNX; integración como endpoint compatible según los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tax Haxx expert v1 | 494 M | no disponible | Asistente fiscal con tool calling | no disponible | Hugging Face (GGUF, ONNX, safetensors) |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible en la informacion | Modelo generalista de instrucciones | no disponible en la informacion | Hugging Face |
| Otros asistentes fiscales especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su modelo base, Qwen2.5-0.5B-Instruct: mismo tamaño de parámetros, pero Tax Haxx expert v1 está especializado en selección de herramientas fiscales y respuestas restringidas a cifras del motor de reglas. No se dispone de datos de benchmarks del modelo base en esta información para comparar rendimiento.

## Limitaciones y advertencias

- El modelo no calcula cifras fiscales por sí mismo; depende del motor de reglas externo y de `irs-figures.json`. Sin ese componente, no produce respuestas fiscales fiables.
- La precisión en herramienta y argumentos correctos es del 71,5 %, lo que implica un margen de error relevante en la selección de argumentos.
- Los rechazos correctos alcanzan el 91,7 %, por lo que existe un porcentaje de consultas fuera de alcance que podrían no redirigirse adecuadamente.
- La model card indica explícitamente "Not tax advice": no debe presentarse como asesoramiento fiscal profesional.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingüe.
- Longitud de contexto no disponible, lo que limita la planificación de conversaciones largas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: mitigado por diseño en las cifras (99,6 % de respuestas usan solo números del motor), pero no eliminado en la selección de herramienta y argumentos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/the-makery/taxhaxx-expert-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Archivos citados en la model card (no se proporcionan URL directas): `tool-schema.json`, `irs-figures.json`, `EVAL_REPORT.md`, `all_scores.json`, `taxhaxx-expert-v1-q05-Q4_K_M.gguf`, carpeta `onnx/`, carpeta `merged/`.

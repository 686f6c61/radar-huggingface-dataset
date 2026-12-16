# XformAI-india/Granite-4.0-H-350M-xrt

## Resumen

Granite-4.0-H-350M-xrt es un paquete de pesos del modelo base ibm-granite/granite-4.0-h-350m, redistribuido por XformAI-india en el formato propietario .xrt para el runtime XformAI. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son los del modelo original de IBM, empaquetados para su ejecución en dicho runtime. El repositorio ocupa 1,8 GB en total e incluye cinco variantes cuantizadas con tamaños que van de 216 MB (q4) a 684 MB (q16).

El modelo subyacente es un transformer de 350 millones de parámetros de la familia Granite 4.0 de IBM, publicado bajo licencia Apache 2.0. Su interés radica en que ofrece un modelo compacto, de licencia permisiva y ejecutable en hardware muy modesto, lo que facilita despliegues en entornos con recursos limitados (edge, dispositivos, contenedores pequeños). La ficha se centra en lo que se puede afirmar con la información disponible: el empaquetado .xrt y las características heredadas del modelo base.

La información publicada por el autor es mínima: no hay detalles sobre el proceso de conversión, benchmarks ni idiomas declarados en el repositorio. Cualquier evaluación de rendimiento debe referirse al modelo base original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base ibm-granite/granite-4.0-h-350m; detalles completos no disponibles en este repositorio) |
| Parámetros totales | 350M (según el nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en este repositorio |
| Tipos de cuantización | q4, q5, q6, q8, q16 (formato .xrt) |
| Idiomas soportados | No disponibles en este repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | .xrt (runtime XformAI); el modelo base original está en safetensors |

Tamaños de los ficheros incluidos:

| Fichero | Tamaño |
|---|---|
| Granite-4.0-H-350M-q4.xrt | 216 MB |
| Granite-4.0-H-350M-q5.xrt | 259 MB |
| Granite-4.0-H-350M-q6.xrt | 301 MB |
| Granite-4.0-H-350M-q8.xrt | 345 MB |
| Granite-4.0-H-350M-q16.xrt | 684 MB |

## Arquitectura y entrenamiento

Este repositorio no aporta información sobre la arquitectura ni el entrenamiento del modelo. Los pesos son los del modelo base ibm-granite/granite-4.0-h-350m, un transformer de 350 millones de parámetros de la familia Granite 4.0 de IBM; los detalles de arquitectura (número de capas, dimensión de atención, mecanismos de atención, datos de entrenamiento, uso de RLHF o DPO) deben consultarse en la model card del modelo base, no en este repositorio.

La única innovación técnica documentada aquí es el empaquetado en formato .xrt para el runtime XformAI, con cinco niveles de cuantización. El autor indica que el tokenizer, la plantilla de chat y las puntuaciones de siguiente token se verificaron contra la librería transformers antes de generar los paquetes, mediante el script xrt/tests/family_check.py. No se documenta el método de cuantización empleado (por ejemplo, si es GPTQ, AWQ o cuantización de enteros simple).

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Granite 4.0 de 350M.
- Capacidades de razonamiento, código y matemáticas: no verificadas en este repositorio; deben consultarse en la model card del modelo base.
- Soporte de tool calling / function calling: no disponible en la información de este repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en el runtime XformAI con cinco niveles de cuantización que permiten ajustar memoria y calidad.

## Casos de uso

- Despliegue en dispositivos con memoria muy limitada: la variante q4 (216 MB) permite ejecutar el modelo en entornos con menos de 1 GB de RAM disponible, como dispositivos edge o contenedores pequeños, donde un modelo de 350M cuantizado a 4 bits cabe holgadamente.
- Prototipado rápido de aplicaciones de texto: el tamaño reducido de los paquetes (216-684 MB) facilita la descarga y el arranque en entornos de desarrollo, útil para validar pipelines de generación de texto antes de escalar a modelos mayores.
- Evaluación de la familia Granite 4.0 en el runtime XformAI: el repositorio sirve para comparar el comportamiento de las distintas cuantizaciones (q4 a q16) del mismo modelo base y medir la degradación de calidad frente al coste de memoria.
- Generación de texto en aplicaciones con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales, lo que encaja en productos donde no se puede usar licencias copyleft o con cláusulas de uso.
- Tareas de procesamiento de texto por lotes en CPU: con 350M parámetros y cuantización q4, el modelo es viable para clasificación, resumen o extracción de información en lotes donde la latencia no es crítica y no hay GPU disponible.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: el tamaño pequeño permite incluirlo en tests automatizados que verifiquen que el runtime XformAI carga correctamente los paquetes y produce salidas coherentes con transformers, tal como sugiere el script family_check.py.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación. Cualquier dato de rendimiento debe buscarse en la model card del modelo base ibm-granite/granite-4.0-h-350m.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,3-0,8 GB según la cuantización (q4: ~216 MB de pesos más overhead; q16: ~684 MB de pesos más overhead). El modelo base en precisión completa (350M parámetros en fp16) ocuparía unos 700 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere hardware de datacenter. Una RTX 4090 o A100 está sobradamente dimensionada para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1050, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: el formato .xrt requiere el runtime XformAI, que no es un runtime estándar del ecosistema (no es vLLM, llama.cpp, Ollama ni TGI). Para usar el modelo con esos runtimes habría que emplear el modelo base original ibm-granite/granite-4.0-h-350m en safetensors o convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.0-H-350M-xrt | 350M | No disponible | Apache 2.0 | .xrt (runtime XformAI) | Repositorio con 0 descargas, 0 likes |
| ibm-granite/granite-4.0-h-350m (modelo base) | 350M | No disponible | Apache 2.0 | safetensors | Modelo oficial de IBM en Hugging Face |
| Modelos de ~350M de otras familias (p. ej. Qwen, SmolLM) | ~350M | No disponible en esta ficha | Variable | safetensors, GGUF | Ampliamente disponibles |

La comparativa relevante es con el propio modelo base: este repositorio no añade capacidades nuevas, solo un empaquetado específico para el runtime XformAI. Frente a alternativas de tamaño similar, la ventaja es la licencia Apache 2.0 y el tamaño reducido; la desventaja es la dependencia de un runtime no estándar.

## Limitaciones y advertencias

- El formato .xrt es propietario del runtime XformAI; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers sin conversión previa. Esto limita la portabilidad y el ecosistema de herramientas disponibles.
- El repositorio tiene 0 descargas y 0 likes, y se creó en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documenta el método de cuantización ni se publican métricas de degradación de calidad entre q4 y q16; no se puede asumir que la cuantización q4 preserve el rendimiento del modelo base.
- Los idiomas soportados no están declarados en este repositorio; deben consultarse en el modelo base.
- Al ser un modelo de 350M parámetros, es esperable una capacidad limitada de razonamiento complejo, matemáticas avanzadas y generación de código en comparación con modelos de mayor tamaño; no hay benchmarks en este repositorio que lo confirmen.
- Riesgo de alucinación: no evaluado en este repositorio; es una característica general de los modelos de lenguaje de este tamaño.
- La licencia Apache 2.0 permite uso comercial, pero los pesos son los del modelo base y están sujetos a su licencia original; el autor indica explícitamente que "the weights are the base model's, under its licence".
- La verificación contra transformers (tokenizer, plantilla de chat y puntuaciones de siguiente token) se realizó antes de generar los paquetes, pero no se publican los resultados de dicha verificación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/Granite-4.0-H-350M-xrt
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Script de verificación mencionado en la model card: xrt/tests/family_check.py (ruta indicada en el README; no se proporciona URL directa)

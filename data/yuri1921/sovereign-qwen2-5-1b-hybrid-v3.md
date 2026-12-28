# yuri1921/Sovereign-Qwen2.5-1B-Hybrid-v3

## Resumen

Sovereign-Qwen2.5-1B-Hybrid-v3 es un contenedor de un solo archivo en formato propietario AGIX v3 publicado por el usuario `yuri1921`. No se trata de un modelo entrenado desde cero, sino de un empaquetado que embebe un GGUF Q4_K_M de Qwen2.5-1B-Instruct (unsloth) junto a dos bloques adicionales de datos almacenados pero no ejecutables.

El contenedor está pensado para la aplicación móvil Nexus Architect, un catálogo de modelos en dispositivo ('on-device'), que extrae el bloque 1 (el GGUF) y lo ejecuta con llama.rn. La relevancia es limitada: el valor añadido está en el formato de empaquetado y en la identificabilidad (SHA-256, cabecera, tabla de bloques), no en mejoras de capacidad respecto al modelo base.

El modelo base es Qwen2.5-1B-Instruct, un transformer denso de aproximadamente 1.000 millones de parámetros que Qwen distribuye con licencia Apache-2.0 y que goza de una comunidad activa y de conversiones GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-1B-Instruct) |
| Parametros totales | ~1,5 a 2 mil millones (modelo base Qwen2.5-1B-Instruct, cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información de la model card; Qwen2.5-1B-Instruct admite hasta 32.768 tokens según diseño del modelo base |
| Tipos de cuantizacion | Q4_K_M (únicos pesos ejecutables embebidos en el contenedor) |
| Idiomas soportados | No disponibles en la ficha del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF Q4_K_M embebido en contenedor propietario AGIX v3 (no es un GGUF directo) |

Detalles del contenedor:

| Bloque | Rol | Offset | Tamano (bytes) |
|---|---|---|---|
| 1 | Base Cortex, GGUF Q4_K_M de Qwen2.5-1B-Instruct | 4.096 | 986.045.280 |
| 2 | Reserva plástica (solo almacenada) | 986.050.560 | 681.574.400 |
| 3 | Hippocampus (solo almacenado) | 1.667.624.960 | 3.486.346 |

## Arquitectura y entrenamiento

El modelo ejecutable es el modelo base Qwen2.5-1B-Instruct sin reentrenamiento ni ajuste fino adicional documentado en la model card. Se trata de la conversión a GGUF Q4_K_M realizada por unsloth del checkpoint original de Qwen, con hash SHA-256 `f1f69eacbe0bbf411943bb7bbd7a762e5a5ce0ea94391a6768d855db8657b59a`.

No hay evidencia de RLHF, DPO, curación de dataset ni destilación específica en esta versión. Los bloques 2 (reserva plástica, ~681 MB) y 3 (Hippocampus, ~3,5 MB) están presentes en el contenedor pero no se ejecutan por la aplicación Nexus Architect; su función y origen no están explicados.

El contenedor AGIX v3 usa un encabezado con magic `AGIX`, versión 3, páginas de 4096 bytes y nombre interno `Sovereign-Qwen2.5-1B-Hybrid-v3`. El SHA-256 del archivo completo es `c1092b9c900c2631ca085ab9a93ff84dee1f8988a789e2e28bfc42c9b8e710ed`.

## Capacidades

- Generación de texto en el rango de un modelo de ~1.000 millones de parámetros.
- Instrucciones y diálogo multirronda gracias a la variante Instruct del modelo base.
- Razonamiento básico, aritmética elemental y generación de código corto.
- Soporte de chat template (heredado de Qwen2.5-1B-Instruct).
- Ejecución en dispositivo mediante llama.rn tras extracción del bloque 1.
- No disponible: uso de herramientas/function calling verificado en esta versión, capacidades multimodales, modo de pensamiento explícito o control de agentes.
- Multilingüe: según el modelo base Qwen2.5 se soportan varios idiomas, pero no hay declaración explícita en la ficha.

## Casos de uso

- Prototipado móvil con Nexus Architect: integrar el archivo AGIX v3 en la app para disponer de un asistente de chat local sin infraestructura de servidor; el bloque 1 se extrae y ejecuta con llama.rn.
- Automatización de tareas de texto en dispositivo: resúmenes cortos, clasificación de mensajes o reformulación de borradores en un teléfono, aprovechando la cuantización Q4_K_M (~1 GB) para caber en memoria RAM móvil.
- Asistente offline para desarrolladores: extracción puntual de código boilerplate o explicación de fragmentos cortos sin enviar datos a la nube.
- Distribución reproducible de modelos: usar el contenedor AGIX v3 como mecanismo versionado con SHA-256 y tabla de bloques para entregar un GGUF a aplicaciones de terceros.
- Investigación de formatos de empaquetado: estudiar la estructura AGIX v3 (páginas de 4096 bytes, bloques pesados en disco) frente a GGUF y safetensors para reproducibilidad.
- Evaluación de modelos base en el dispositivo: medir latencia y consumo de un Qwen2.5-1B cuantizado Q4_K_M con llama.rn en teléfonos y GPUs modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bloque 1 GGUF Q4_K_M ocupa ~986 MB; la inferencia práctica necesita ~1,2 a 1,5 GB de memoria libre (pesos + KV cache + buffers de llama.rn). El contenedor completo pesa ~1,7 GB, por lo que la extracción requiere ese espacio en disco o almacenamiento.
- Ejecución en CPU: viable en móviles y portátiles modernos mediante llama.rn (target principal de la app).
- GPU recomendadas: RTX 3060 (12 GB), RTX 4090, RTX A4000, A100, H100; el modelo cabe holgadamente en cualquier GPU consumer entry-level por tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con ≥2 GB de VRAM.
- Despliegue: llama.rn (app Nexus Architect). Con el GGUF extraído, llama.cpp, Ollama, LM Studio, vLLM (con conversión) y TGI son compatibles. vLLM requeriría si acaso reformatear los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sovereign-Qwen2.5-1B-Hybrid-v3 | ~1-2B (Qwen2.5-1B base) | No documentado aquí (base hasta 32k) | Apache-2.0 | Contenedor propietario AGIX v3 | Empaquetado + 2 bloques no ejecutables |
| Qwen/Qwen2.5-1B-Instruct | ~1,5-2B | Hasta 32.768 tokens | Apache-2.0 | Hugging Face, safetensors | Modelo original, formato estándar |
| HueyWoo/qwen2.5_1B-gguf (unsloth Q4_K_M) | ~1,5-2B | Hasta 32.768 tokens | Apache-2.0 | GGUF directo | Insumo del bloque 1, sin contenedor |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, GGUF | Uso comercial permitido con restricciones; multilingüe |

## Limitaciones y advertencias

- El formato AGIX v3 es propietario y específico de la app Nexus Architect; fuera de esa aplicación, el usuario debe extraer manualmente el bloque 1 (GGUF) con la tabla de offsets.
- Dos bloques del contenedor (reserva plástica y Hippocampus) no se ejecutan y su propósito no está documentado; pueden contener datos opacos.
- Calidad del modelo: al ser Qwen2.5-1B cuantizado Q4_K_M, la alucinación es notable en tareas de razonamiento largo, matemáticas complejas y multi-salto.
- Contexto efectivo reducido en la práctica: aunque el modelo base soporta ventanas largas, en dispositivo con llama.rn y 1B de parámetros la calidad cae mucho por encima de 2-4k tokens.
- Idioma: la ficha no declara idiomas soportados; el comportamiento multilingüe depende del modelo base y no ha sido validado por el autor.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial del bloque 1; sin embargo, el encabezado y la estructura AGIX no están documentados con licencia separada.
- Trazabilidad baja: 0 descargas y 0 likes en el momento de publicación; conviene verificar el SHA-256 antes de usar.
- No hay benchmarks publicados, por lo que no es posible comparar rendimiento objetivo con el modelo base sin medirlo uno mismo.
- La model card no describe entrenamiento adicional, por lo que la etiqueta "Hybrid" corresponde al empaquetado, no a una arquitectura híbrida real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuri1921/Sovereign-Qwen2.5-1B-Hybrid-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1B-Instruct
- Repo del GGUF embebido (bloque 1): HueyWoo/qwen2.5_1B-gguf (referenciado en la model card; URL no verificada en la información proporcionada)
- Aplicación Nexus Architect: no disponible (no se aporta URL)
- Paper o blog del autor: no disponible

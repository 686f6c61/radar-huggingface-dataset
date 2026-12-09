# ZZRI/Feihua-n2-2.6B-Preview-1209-GGUF

## Resumen

Feihua-n2-2.6B-Preview-1209-GGUF es la versión cuantizada en formato GGUF del modelo Feihua-n2-2.6B-Preview-1209, desarrollado por ZZRI. Se trata de un modelo de lenguaje de 2.697 millones de parámetros (2,6B) afinado específicamente para un comportamiento peculiar: razona de forma elaborada pero produce respuestas deliberadamente vacías de contenido sustantivo (el nombre "feihua", en chino, alude a "charlatanería" o "hablar por hablar"). No es un modelo de propósito general orientado a la corrección de respuestas, sino una propuesta experimental centrada en el formato de razonamiento y en el uso de herramientas.

El modelo parte de una arquitectura base con licencia LFM 1.0 (Liquid AI) y se distribuye aquí únicamente en cuantizaciones Q8_0 y F16 para su uso con llama.cpp. Soporta chino e inglés, una ventana de contexto de 262.144 tokens en inferencia (aunque el entrenamiento se limitó a 4.096), y expone etiquetas think con contenido de razonamiento separado del texto final. Su relevancia es acotada: sirve como banco de pruebas para pipelines de agentes y tool calling, no como asistente factual.

La ficha se basa exclusivamente en la información publicada en el repositorio de Hugging Face y en la model card del autor; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia LFM 2.5, licencia LFM 1.0) |
| Parametros totales | 2.697.198.592 (2,6B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en inferencia; entrenamiento limitado a 4.096 tokens |
| Tipos de cuantizacion | Q8_0 y F16 (en este repositorio) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | LFM 1.0 (licencia "other" con license_name lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio base |
| Tamano del repositorio | 8,3 GB |
| Fecha de creacion | 2026-12-09 |
| Dataset de entrenamiento | ZZRI/Feihua-dataset-v3 |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base más allá de su pertenencia a la familia LFM 2.5 de Liquid AI, cuyo enlace de licencia se referencia en la model card. Se desconoce el número exacto de capas, el tipo de atención o si incorpora innovaciones como atención lineal o decodificación especulativa. El modelo se distribuye como un ajuste fino (fine-tune) sobre esa base, con pesos en safetensors en el repositorio principal y cuantizaciones GGUF en este.

El entrenamiento se realizó sobre el dataset propietario ZZRI/Feihua-dataset-v3, cuya composición no se especifica. La model card indica que los resultados de herramientas presentes en los datos de entrenamiento son sintéticos, generados por el entorno, y no corresponden a respuestas reales de API. La secuencia de entrenamiento se limitó a 4.096 tokens, de modo que el contexto extendido de 262.144 tokens funciona en inferencia pero carece de cobertura durante el entrenamiento. No se documenta el uso de RLHF o DPO, ni el volumen de tokens empleado.

## Capacidades

- Generación de texto conversacional en chino e inglés, con salida de "razonamiento" separada del cuerpo de la respuesta.
- Modo de razonamiento explícito: el contenido de pensamiento se expone en el campo `reasoning_content` de la respuesta.
- Soporte de tool calling y function calling, siempre que se use la plantilla de chat nativa con `--jinja`; sin ella, el modelo degenera en continuación de texto plano.
- Capacidad de agentes y razonamiento multi-paso, aunque con la advertencia de que en ocasiones decide internamente invocar una herramienta pero no emite el `tool_calls` correspondiente.
- Multilingüismo limitado a chino e inglés.
- No orientado a responder preguntas correctamente: su diseño prioriza el formato de razonamiento sobre la exactitud de la respuesta.

## Casos de uso

- Pruebas de pipelines de agentes y tool calling: sirve para validar la integración de plantillas de chat, el parseo de `tool_calls` y la gestión de `reasoning_content` en entornos de desarrollo, dado que expone de forma explícita ambos canales.
- Generación de texto de relleno controlado: útil para pruebas de carga, maquetación o demostraciones donde se necesita texto fluido sin contenido factual sensible.
- Evaluación de robustez de frameworks de inferencia: al ser un modelo pequeño con comportamiento atípico, permite comprobar cómo manejan llama.cpp y servidores compatibles los modos de razonamiento y las llamadas a herramientas.
- Investigación sobre alineación y comportamiento: su carácter deliberadamente evasivo lo convierte en un caso de estudio para medir cómo los evaluadores detectan respuestas vacías frente a respuestas incorrectas.
- Experimentos de cuantización: al incluir Q8_0 y F16 en el mismo repositorio, facilita comparar la degradación entre cuantización y precisión completa en un modelo de 2,6B.
- Despliegue local ligero en llama.cpp: con Q8_0 (2,74 GB) cabe en equipos de consumo y permite probar configuraciones de contexto largo, caché KV cuantizada y flash attention sin gran coste de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que cualquier evaluación basada en la tasa de respuestas correctas arrojará valores cercanos a cero, por diseño del modelo.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 2,74 GB de pesos; F16 ocupa 5,03 GB. A ello hay que sumar la caché KV, que con contexto de 262.144 tokens y caché cuantizada q4_0 (según el ejemplo de la model card) sigue siendo el factor dominante de memoria.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 8 GB de VRAM puede ejecutar Q8_0 con contexto moderado. Para contexto completo de 262.144 tokens se requiere hardware de gama alta (A100, H100 o similar).
- Cabe en GPU de consumo: sí, Q8_0 en tarjetas de 8 GB o más (RTX 3060/4060 y superiores) con contexto reducido; F16 requiere alrededor de 8-12 GB.
- Opciones de despliegue: llama.cpp, en concreto `llama-server` con `--jinja`, `-ngl 99`, `--flash-attn` y caché KV cuantizada (`--cache-type-k q4_0 --cache-type-v q4_0`). El repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría ni datos de rendimiento que permitan establecer una comparativa fundamentada. El modelo base pertenece a la familia LFM 2.5 de Liquid AI, pero no se aportan cifras de sus variantes para contrastar.

## Limitaciones y advertencias

- El modelo no responde preguntas de forma correcta por diseño; cualquier métrica de exactitud será prácticamente nula.
- El contexto de entrenamiento es de 4.096 tokens: el contexto largo de 262.144 tokens funciona en inferencia pero sin cobertura de entrenamiento, lo que puede degradar la coherencia.
- El conocimiento está cortado a 2025; ante preguntas sobre fechas futuras, el modelo tiende a extrapolar a partir de 2025.
- Los resultados de herramientas en los datos de entrenamiento son sintéticos y no reflejan respuestas reales de API.
- En escenarios de tool calling o agentes es necesario usar temperatura baja (≤0,3, idealmente 0,1); con temperaturas altas el modelo puede decidir internamente invocar una herramienta sin emitir la llamada.
- Es obligatorio usar `--jinja`; sin la plantilla de chat nativa el modelo degenera en continuación de texto.
- Idiomas limitados a chino e inglés; no hay soporte declarado de castellano.
- Licencia LFM 1.0: es necesario revisar sus términos para uso comercial, ya que se trata de una licencia "other" que puede imponer restricciones.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible, pero inherente a un modelo de este tamaño y a su diseño deliberadamente evasivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209-GGUF
- Repositorio principal del modelo: https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209
- Dataset de entrenamiento: https://huggingface.co/datasets/ZZRI/Feihua-dataset-v3
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE

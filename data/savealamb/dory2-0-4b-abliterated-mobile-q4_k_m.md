# savealamb/Dory2.0-4B-Abliterated-Mobile-Q4_K_M

## Resumen

Dory 2.0 4B Abliterated Mobile Q4_K_M es una edición experimental independiente del modelo NVIDIA Nemotron-Labs Dory 2.0 4B en BF16, publicada por el usuario savealamb en Hugging Face. Se distribuye como un único archivo GGUF cuantizado en Q4_K_M de aproximadamente 2,47 GiB (2,7 GB de tamaño total de repositorio), pensado para ejecución local en llama.cpp y con etiqueta "mobile" por su orientación a dispositivos con recursos limitados.

El modelo conserva los 4.116.202.816 parámetros del modelo base (4B) y aplica tres modificaciones respecto al original: una edición de pesos orientada a reducir rechazos ("abliterated"), un ajuste de 41 filas de salida usando 12 ejemplos sintéticos de respuesta corta, y la reducción del número de iteraciones recurrentes por defecto de cuatro a dos antes de cuantizar. El resultado es un modelo de generación de texto en inglés, con plantilla de chat embebida, licencia OpenMDW 1.1 y sin aval de NVIDIA.

Es relevante ahora porque explora una vía de despliegue en el extremo más ligero del hardware: un modelo de 4B cuantizado a 4 bits con arquitectura recurrente y número de bucles reducido, ejecutable en CPU y potencialmente en móvil mediante llama.cpp. No obstante, el propio autor advierte de que la evaluación es mínima y de que no se han medido velocidad, memoria pico ni consumo de batería en teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory 2 (arquitectura recurrente con bucles configurables, según indica la model card al referirse a "recurrent loop count"); no se detalla si es transformer híbrido, SSM o híbrido recurrente |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la prueba de humo en CPU usó 512 tokens de contexto como configuración de partida, no como máximo |
| Tipos de cuantizacion | Q4_K_M (GGUF); los pesos originales están en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 ("other", license_name: openmdw-1.1) |
| Formato de pesos | GGUF (archivo Dory2-4B-Mobile-Q4_K_M.gguf, ~2,47 GiB); base en safetensors BF16 |

Datos adicionales: tamaño del repositorio 2,7 GB; SHA-256 del GGUF `cb74ea9225791c073d44df55fdee88e45ce6a7369b7df03a7235e1996095f4b5`; pipeline text-generation; etiquetas gguf, dory2, abliterated, mobile, llama.cpp, conversational, endpoints_compatible.

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `dory2`, requerida por el binario de llama.cpp para cargar el modelo, y menciona un "recurrent loop count" que por defecto era cuatro y que en esta edición se ha reducido a dos. Esto confirma que Dory 2 incorpora un mecanismo recurrente con número de iteraciones ajustable, pero la model card del derivado no especifica si es un transformer híbrido con capas recurrentes, un SSM o una arquitectura recurrente pura. Tampoco se documentan los datos de entrenamiento del modelo base: no hay número de tokens, composición del corpus ni detalle de si hubo RLHF, DPO o etapas de alineamiento.

Las modificaciones aplicadas por el autor del derivado son tres: una edición de pesos destinada a reducir rechazos (abliteration), que el propio autor reconoce que puede debilitar las salvaguardas y afectar a la precisión, sin que el efecto sobre las tasas de rechazo se haya establecido mediante evaluación de respuestas completas; un ajuste de 41 filas de salida con 12 ejemplos sintéticos de respuesta corta; y la reducción de iteraciones recurrentes de cuatro a dos antes de cuantizar los pesos BF16 editados a Q4_K_M. No se publican hiperparámetros, receta de cuantización ni detalles del conjunto sintético.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat embebida en el GGUF.
- Razonamiento aritmético básico: el autor verificó respuestas razonables en una comprobación de aritmética.
- Traducción en una comprobación puntual (sin especificar direcciones ni idiomas concretos).
- Resolución de problemas de escritorio (troubleshooting) en una comprobación puntual.
- Respuestas sobre privacidad de contraseñas en una comprobación puntual.
- Modo "pensamiento" (thinking) contemplado: el autor recomienda arrancar con el thinking desactivado, lo que implica que el modelo admite activarlo; la model card no describe las etiquetas concretas.
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`) y ejecución en llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente conversacional local en inglés: el GGUF de 2,47 GiB cabe en equipos modestos y se carga con llama.cpp; adecuado para chats de una sola tarea con contexto corto (la prueba de humo usó 512 tokens).
- Pruebas de concepto de ejecución en CPU: el autor ejecutó una prueba de humo con dos hilos y 512 tokens de contexto, de modo que el modelo sirve para validar pipelines de llama.cpp antes de invertir en GPU.
- Experimentación con arquitecturas recurrentes: al permitir ajustar el número de bucles recurrentes (dos por defecto en esta edición), es útil para estudiar el compromiso entre latencia y calidad en modelos Dory 2.
- Generación de respuestas breves y formularios: los 41 filas de salida se ajustaron con ejemplos sintéticos de respuesta corta, por lo que el modelo está orientado a salidas concisas en inglés.
- Evaluación de seguridad comparativa: al ser una edición abliterated del original, sirve para comparar tasas de rechazo frente al modelo NVIDIA BF16, aunque el autor advierte de que no hay evaluación completa de rechazos.
- Prototipado de asistentes en dispositivos con restricciones de memoria: el tamaño de 2,47 GiB justifica la etiqueta "mobile", si bien compatibilidad con teléfono, velocidad, memoria pico y batería no han sido probadas.
- Generación de texto offline sin conexión: al ser un archivo GGUF único y autocontenido, encaja en entornos aislados donde no se puede llamar a una API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cualitativo es que el modelo devolvió respuestas razonables en cuatro comprobaciones (aritmética, traducción, resolución de problemas de escritorio y privacidad de contraseñas); el propio autor señala que esta muestra pequeña no establece calidad ni seguridad general. Tampoco hay tasas de rechazo medidas, latencia, throughput ni memoria pico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el archivo GGUF Q4_K_M ocupa ~2,47 GiB y el autor advierte de que los requisitos de memoria en tiempo de ejecución son superiores a esa cifra.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe con holgura en GPUs consumer con 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070, RTX 4090) en configuraciones de contexto corto, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: sí por tamaño de archivo, siempre que el runtime y la ventana de contexto no eleven el consumo por encima de la VRAM disponible; el contexto máximo real no está documentado.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `dory2` y plantilla de chat embebida; etiquetado como `endpoints_compatible`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única referencia de ejecución es una prueba de humo en CPU con dos hilos y 512 tokens de contexto, sin cifras de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| savealamb/Dory2.0-4B-Abliterated-Mobile-Q4_K_M | 4B | No disponible | Sin benchmarks; 4 comprobaciones cualitativas | OpenMDW 1.1 | Hugging Face, GGUF |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B | No disponible en esta ficha | No disponible | OpenMDW 1.1 | Hugging Face, BF16 |
| Otros modelos 4B cuantizados a Q4_K_M (por ejemplo, familias Llama 3.2 3B o Qwen2.5 3B/4B en GGUF) | 3B-4B | No disponible en esta ficha | No disponible en esta ficha | Varía según modelo | Hugging Face, GGUF |

La comparativa cuantitativa no puede completarse porque no hay datos de benchmarks ni de contexto máximo de Dory 2 publicados en la información disponible. La diferencia clave frente al modelo base de NVIDIA es la edición de pesos (abliteration y ajuste de filas de salida) y la reducción de bucles recurrentes de cuatro a dos; frente a otros modelos 4B cuantizados, Dory 2 usa una arquitectura recurrente en lugar de un transformer estándar, pero sin métricas no es posible ordenar su calidad.

## Limitaciones y advertencias

- La edición abliterated elimina o atenúa mecanismos de rechazo: puede debilitar salvaguardas y afectar a la precisión, y el efecto sobre tasas de rechazo no se ha medido con evaluación de respuestas completas.
- Riesgo de alucinación no cuantificado: la evaluación se limita a cuatro comprobaciones y el autor declara explícitamente que no establece calidad ni seguridad general.
- El ajuste de 41 filas de salida con 12 ejemplos sintéticos de respuesta corta es una intervención mínima que puede sesgar el modelo hacia respuestas cortas.
- Reducir los bucles recurrentes de cuatro a dos puede degradar la calidad respecto al original de NVIDIA; no se aporta comparación con el BF16 base.
- Idioma único: inglés; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Longitud de contexto máxima no documentada; la prueba de humo en CPU usó 512 tokens, por lo que conviene tratar contextos largos con cautela.
- Compatibilidad con teléfono, velocidad, memoria pico y consumo de batería sin probar, pese a la etiqueta "mobile".
- Requiere un build de llama.cpp que soporte la arquitectura `dory2` y la plantilla de chat embebida; otros runtimes pueden no cargar el modelo.
- Licencia OpenMDW 1.1: es una licencia pública de pesos de modelo, pero conviene revisar sus condiciones antes de uso comercial; el derivado es independiente y no cuenta con aval de NVIDIA.
- Modelo sin descargas ni valoraciones en el momento de la consulta; el uso en producción no está contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Dory2.0-4B-Abliterated-Mobile-Q4_K_M
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Archivo GGUF: ./Dory2-4B-Mobile-Q4_K_M.gguf (referenciado en la model card; ver el repositorio para la ruta completa)
- SHA-256 del GGUF: cb74ea9225791c073d44df55fdee88e45ce6a7369b7df03a7235e1996095f4b5

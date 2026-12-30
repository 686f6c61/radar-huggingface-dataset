# Thox-ai/ThoxClip-Qwen3-0.6B

## Resumen

ThoxClip-Qwen3-0.6B es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Qwen/N,Qwen3-0.6B desarrollado por Thox-ai, orientado a la ejecución en dispositivos locales con recursos muy limitados. Se trata de un modelo conversacional con soporte de herramientas para llamadas a funciones (tool calling), pensado para asistir a los dispositivos de la línea THOX (ThoxAir, ThoxMini, ThoxClip y ThoxKey).

El modelo parte de la arquitectura transformer de Qwen3-0.6B (596 millones de parámetros) y ha sido sometido a un ajuste supervisado sobre un corpus propio de la factoría THOX. Está empaquetado en formato safetensors para transformers y en GGUF cuantizado para llama.cpp y Ollama, con un tamaño de archivo Q4_K_M de 397 MB que permite ejecutarlo en placas de bajo consumo como Allwinner A733 con 4 GB de RAM.

Su relevancia radica en dos factores: por un lado, demuestra que es viable desplegar un asistente con llamadas a funciones en hardware de borde (edge) y dispositivos de bolsillo; por otro, el propio autor documenta que el ajuste reduce la capacidad de razonamiento general respecto al modelo base —GSM8K cae del 77,3 % al 34,0 %—, lo que convierte a esta ficha en un caso de estudio sobre el compromiso entre tamaño, especialización y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (~0.6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue en ThoxMini, ThoxClip y ThoxKey); 8.192 en ThoxAir |
| Tipos de cuantizacion | Q4_K_M (GGUF, 397 MB); safetensors en precision completa (1,19 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

ThoxClip-Qwen3-0.6B es un fine-tune de Qwen/Qwen3-0.6B mediante LoRA con rango 32, fusionado posteriormente en los pesos base. El entrenamiento se realizó con ajuste supervisado (SFT) sobre un corpus propio de Thox-ai denominado `Thox-ai/thox-factory-sft-v5`, compuesto por 205 ejemplos de conversación y uso de herramientas en inglés, authored íntegramente por el equipo del modelo.

No se ha documentado el número total de tokens de entrenamiento ni si se aplicaron etapas posteriores de RLHF o DPO. La innovación principal no reside en cambios de arquitectura respecto al modelo base, sino en el proceso de ajuste y en el empaquetado: el autor publica los resultados de una evaluación estándar propia (GSM8K, MATH niveles 1–4, ARC-Challenge, 146 prompts de llamada a funciones y 100 preguntas donde ninguna herramienta aplica) comparando el modelo ajustado con el base, con el objetivo declarado de hacer transparente el compromiso que introduce la especialización.

## Capacidades

- Generación de texto conversacional en inglés, orientada a interacciones multi-turno.
- Llamada a funciones (tool calling) nativa: en la evaluación del autor, el 95,9 % de los 146 prompts de llamada a funciones generó una llamada nativa.
- Decisión de no llamar a ninguna herramienta cuando ninguna encaja: 91,0 % de aciertos frente al 100 % del base.
- Respuestas breves y controladas: mediana de 86 tokens en GSM8K, 141 en MATH y 14 en ARC-Challenge, frente a 612, 1.526 y 488 del modelo base.
- Razonamiento general y matemáticas limitados (ver benchmarks), lo que restringe esta familia de tareas.
- Capacidad de agentes y razonamiento multi-paso: no documentada explícitamente; el soporte de tool calling es el único mecanismo de composición de acciones descrito.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional en dispositivos de bolsillo (ThoxClip, ThoxKey): el modelo cabe en 397 MB cuantizado en Q4_K_M y permite respuestas locales sin conexión a la nube, con contexto de hasta 32.768 tokens en equipos de 12 GB de RAM.
- Atención al cliente automatizada en placa embebida: con 4 GB de RAM el modelo corre con ventana de 8.192 tokens y un pico medido de 1.509 MB, suficiente para gestionar conversaciones con soporte de herramientas en inglés.
- Control de dispositivos IoT mediante llamadas a funciones: el modelo selecciona herramientas apropiadas en el 95,9 % de los casos y evita invocaciones cuando no hay ninguna que aplique en el 91,0 % de las pruebas, lo que reduce errores de ejecución.
- Asistentes de voz integrados en hardware dedicado: el tamaño reducido de las respuestas (mediana de 14 tokens en preguntas de razonamiento de corta duración) mantiene baja la latencia de respuesta para interacciones rápidas.
- Prototipado de agentes locales sin dependencia de la nube: el modelo se distribuye en Ollama y llama.cpp y se puede desplegar en un PC anfitrión con 8 GB de RAM asumidos.
- Integración en pipelines de texto en inglés con memoria limitada: no es adecuado para generación de código de calidad ni para matemáticas complejas (GSM8K 34 %), pero sí para tareas de clasificación, resumen corto y selección de herramientas.

## Benchmarks y rendimiento

Los datos proceden de la evaluación estándar THOX publicada por el autor el 29 de diciembre de 2026, con 150 elementos por conjunto, Ollama 0.40.26, modo pensamiento activado y un system prompt plano. Comparación directa con el modelo base:

| Test | Qwen/Qwen3-0.6B (base) | ThoxQwen3-0.6B |
|---|---|---|
| Precisión GSM8K | 77,3 % | 34,0 % |
| Precisión MATH L1–4 | 66,7 % | 44,0 % |
| Precisión ARC-Challenge | 64,0 % | 45,3 % |
| Tool calls: llamada nativa realizada | 95,9 % | 95,9 % |
| Tool calls: coincidencia exacta | 34,9 % | 32,2 % |
| Sin llamada cuando no aplica herramienta | 100,0 % | 91,0 % |
| Mediana de tokens de respuesta en GSM8K | 612 | 86 |
| Mediana de tokens de respuesta en MATH | 1.526 | 141 |
| Mediana de tokens de respuesta en ARC | 488 | 14 |

El autor advierte de que el modelo está destinado a ejecutarse con el prompt de anclaje (grounding) de THOX y sin modo pensamiento, y que la evaluación se realizó sin esas condiciones, por lo que las cifras muestran capacidad general y no el uso previsto. También advierte de que las respuestas son mucho más cortas que las del base y de que, para matemáticas y razonamiento general, conviene usar el modelo base. El resultado del "THOX facts gate" de 22/49 sobre conjunto de desarrollo se midió anteriormente y no se repitió.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1.509 MB de pico medido en ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB de RAM, contexto 8.192) y 4.198 MB en ThoxMini, ThoxClip y ThoxKey (contexto 32.768), con cuantización Q4_K_M.
- Para el archivo safetensors (1,19 GB) se requiere al menos ~3–4 GB de memoria de GPU en precisión completa y mayor aún con contexto largo; no se han publicado mediciones.
- GPU recomendadas: no hay recomendaciones específicas publicadas; el modelo está diseñado para CPU/placas embebidas y ejecución on-device. En GPU de consumo como las RTX 30/40 series cabe sobradamente en VRAM por tamaño, aunque no se han publicado cifras de latencia.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxqwen3-0.6b`), llama.cpp (formato GGUF), transformers (safetensors), y compatibilidad con text-generation-inference según los metadatos del Hub.
- Latencia y throughput estimados: no disponibles. El autor solo documenta el tamaño de las respuestas (mediana de 14 a 141 tokens según la tarea), no velocidades de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxClip-Qwen3-0.6B | 0.6 B (596 M) | 32.768 (8.192 en ThoxAir) | 34,0 % | 95,9 % llamada nativa / 32,2 % exacta | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-0.6B (base) | 0.6 B | no disponible en esta ficha | 77,3 % | 95,9 % llamada nativa / 34,9 % exacta | Apache-2.0 | Hugging Face |
| Alternativas de 0,5–1 B (p. ej. Qwen3, SmolLM) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos publicados en la información disponible es el modelo base. No hay datos suficientes para comparar con otras familias de modelos pequeños.

## Limitaciones y advertencias

- El modelo rinde por debajo de su base en GSM8K (34,0 % frente a 77,3 %), MATH L1–4 (44,0 % frente a 66,7 %), ARC-Challenge (45,3 % frente a 64,0 %), coincidencia exacta de llamadas (32,2 % frente a 34,9 %) y en la decisión de no llamar a ninguna herramienta cuando no aplica (91,0 % frente a 100,0 %).
- Está concebido para ejecutarse con el system prompt de anclaje de THOX y sin modo pensamiento; el despliegue sin ese anclaje está declarado "fuera de contrato" por el autor.
- El corpus de entrenamiento tiene solo 205 ejemplos, lo que limita la generalización más allá de las tareas de conversación y uso de herramientas de THOX.
- Idiomas: únicamente inglés; no se ha documentado cobertura multilingüe.
- Riesgo de alucinación: se deduce del descenso de precisión en razonamiento y de la reducción drástica de tokens de respuesta; no se han publicado estudios específicos de alucinación.
- No hay datos publicados sobre sesgos.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que el modelo está publicado como "baseline" y que las condiciones de despliegue previstas dependen del sistema de anclaje de THOX; el modelo en sí no impone restricciones adicionales más allá de las de la licencia.
- Para matemáticas y razonamiento general, el propio autor recomienda usar el modelo base.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Modelo relacionado del mismo autor: https://huggingface.co/Thox-ai/ThoxQwen3-0.6B (referenciado en la model card para activos e imágenes)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

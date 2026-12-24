# sh1zen/Qwen3.5-0.8B-ARC

## Resumen

Qwen3.5-0.8B-ARC es un modelo de generación de texto derivado de Qwen3.5-0.8B, publicado por el usuario sh1zen en Hugging Face. La variante ARC (Adaptive Recurrent Cognition) introduce un decodificador de profundidad adaptativa que decide, token a token, cuánta computación adicional aplicar en función de la incertidumbre de la predicción. El modelo mantiene los pesos congelados de Qwen3.5-0.8B y modifica la ruta de ejecución mediante capas recurrentes compartidas, proyecciones empaquetadas y memoria episódica temporal.

El modelo conserva la arquitectura base de Qwen3.5-0.8B: un decodificador de 24 capas organizado en grupos de cuatro, con tres capas de atención lineal con compuerta y una de atención completa por grupo, además de un codificador de visión que no se usa en la interfaz de texto. La conversión LoopedARC asigna dos conjuntos de ranuras de ejecución a las capas 8–19, compartiendo parámetros entre ambos, lo que da 24 capas físicas y 36 ranuras lógicas.

Su relevancia reside en explorar un mecanismo de cómputo adaptativo a nivel de token sobre un modelo pequeño (0,8B de parámetros), con licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 1,8 GB y no registra descargas ni interacciones en el momento de la consulta, por lo que se trata de un lanzamiento experimental reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes compartidas (LoopedARC), atención lineal con compuerta y atención completa; decodificador adaptativo de profundidad |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El decodificador parte de las 24 capas de Qwen3.5-0.8B. Las capas 0–7 construyen la representación contextual inicial; las capas 8–19 calculan los estados ocultos nativos y se reutilizan en ranuras adicionales; las capas 20–23 procesan el estado antes de la normalización final y la proyección de vocabulario. La conversión LoopedARC asigna ranuras lógicas 20–31 a una segunda ejecución compartida de las capas 8–19, lo que permite reintentar sitios de atención seleccionados sin ejecutar las 12 capas intermedias completas para cada token. En las capas 20–23 se combinan dos proyecciones de entrada de cada bloque feed-forward y se integra la escala de normalización, de modo que una única operación matricial calcula ambas entradas.

La decodificación adaptativa (Adaptive Depth Decoding) elige entre cuatro niveles de trabajo por predicción midiendo el margen entre las dos puntuaciones de token más altas y el cambio relativo en el estado oculto. El pensamiento arranca en nivel 4 y la generación directa en nivel 2; un margen pequeño solicita nivel 3, dos márgenes pequeños consecutivos solicitan nivel 4 y las predicciones estables pueden volver a nivel 1. En los niveles 3 y 4 se usan CUDA graphs para reutilizar la secuencia de operaciones. Además, se mantiene una memoria asociativa temporal en las capas 11, 15 y 19, con un historial separado por sitio que caduca al finalizar la generación, y un mecanismo de refinamiento local que reutiliza bloques feed-forward en la última posición.

El modelo no se reentrena: los pesos de Qwen3.5-0.8B permanecen congelados durante la inferencia y la práctica. La componente Shizen puede recopilar valoraciones explícitas y evaluar procedimientos; solo la tabla de enrutamiento cambia cuando un procedimiento supera la evaluación. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y modo de pensamiento con etiquetas think.
- Decodificación adaptativa con cuatro niveles de esfuerzo computacional por token.
- Razonamiento con refinamiento local del estado oculto tras el replay de atención.
- Verificación de respuestas: reintento cuando la respuesta está incompleta o el margen entre los dos logits superiores es inferior a log(2).
- Memoria episódica en modo personal: codificación de los últimos 1.024 tokens de la consulta, recuperación por solapamiento de palabras, similitud vectorial y retención, y uso de hasta 12 vectores seleccionados.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible.
- Capacidades de visión: el codificador de visión se conserva en la conversión, pero la interfaz Shizen acepta únicamente prompts de texto.

## Casos de uso

- Asistentes conversacionales con presupuesto de cómputo variable: el decodificador adaptativo permite gastar más operaciones en tokens inciertos y volver al nivel 1 en predicciones estables, lo que resulta útil cuando se necesita controlar la latencia en servidores con carga fluctuante.
- Verificación automática de respuestas en pipelines de generación: el modelo reintenta respuestas incompletas o con margen de logits bajo log(2) y conserva la mejor respuesta completa según el margen mínimo y medio, lo que reduce salidas truncadas en producción.
- Memoria episódica de conversaciones: en modo personal, el modelo indexa hasta 1.024 tokens de cada turno en SQLite y recupera hasta 12 vectores por solapamiento léxico, similitud vectorial y retención, adecuado para asistentes con historial local sin servidor externo.
- Prototipado e investigación en cómputo adaptativo: al mantener los pesos congelados y exponer cuatro niveles de profundidad con CUDA graphs, sirve para comparar políticas de enrutamiento y medir el impacto del replay de atención en la calidad.
- Despliegue en entornos con recursos limitados: con 0,8B de parámetros y pesos safetensors de 1,8 GB en el repositorio, el modelo cabe en GPUs de consumo y puede ejecutarse como base para experimentos de cuantización.
- Evaluación de procedimientos con correcciones exactas: el sistema de memoria prioriza las correcciones exactas frente a la similitud vectorial, útil en escenarios donde el usuario corrige respuestas anteriores y estas deben prevalecer.
- Generación de texto en modo directo sin pensamiento: el arranque en nivel 2 permite respuestas rápidas cuando no se necesita razonamiento extendido, a costa de menor refinamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,8B de parámetros y pesos safetensors de aproximadamente 1,8 GB, la huella en precisión nativa ronda esa cifra, y en cuantización de 4 bits se reduce sensiblemente, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: no disponible. El soporte de CUDA graphs en los niveles 3 y 4 indica que el autor contempla ejecución en GPU NVIDIA.
- Cabe en GPU de consumo: por tamaño (0,8B), es compatible con GPUs de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: transformers con código personalizado (custom_code) y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ARC | 0,8B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, transformers con custom_code |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otras variantes de Qwen3.5-0.8B | No disponible | No disponible | No disponible | No disponible | No disponible |

Únicamente se dispone de datos del modelo base Qwen3.5-0.8B; no se han identificado alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los del base Qwen3.5-0.8B, que no se documentan.
- Riesgo de alucinación: el autor advierte que la confianza puede favorecer una respuesta incorrecta; el mecanismo de verificación compara márgenes de logits, no la veracidad del contenido.
- Limitaciones de contexto: la longitud de contexto no está documentada; un contexto agotado o un bucle de respuesta pueden dejar la réplica incompleta.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y aviso de cambios; no se indican restricciones adicionales.
- Modo personal y memoria episódica: la base de datos SQLite almacena todos los datos sin cifrado; las filas existentes de Windows DPAPI se migran en el primer acceso.
- Proyecciones empaquetadas: el autor remite a efectos de redondeo derivados de combinar proyecciones y escalas de normalización, sin cuantificarlos.
- El modelo usa código personalizado (loop/layered ARC), por lo que requiere confiar en la implementación del repositorio para cargarlo con transformers.
- El repositorio registra 0 descargas y 0 likes, y la información de idiomas no está disponible, lo que limita la evaluación de madurez y cobertura lingüística.
- El codificador de visión está presente en los pesos pero no accesible desde la interfaz de texto.

## Enlaces

- Hugging Face: https://huggingface.co/sh1zen/Qwen3.5-0.8B-ARC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B

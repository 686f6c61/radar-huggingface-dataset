# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated

## Resumen

Tess v2 (Abliterated) es una cuantización GGUF en tres tamaños (32 GB, 24 GB y 16 GB de VRAM) publicada por el usuario sirfyyn a partir de ukisai/Swift-Qwen4-35B-A3B, un modelo Qwen4-35B-A3B con post-entrenamiento adicional. El modelo base es un transformer MoE de 35.896.231.808 parámetros totales y arquitectura dispersa A3B (aproximadamente 3.000 millones de parámetros activos por token), con soporte de visión (pipeline image-text-to-text), modo de razonamiento ("thinking block", etiquetas think) y decodificación especulativa mediante un cabezal MTP v3.

Sobre esa base, sirfyyn aplica un LoRA de atención, atención lineal y experto compartido entrenado con trayectorias de agentes y herramientas, lo fusiona al 50 % con Tess v1, y después aplica una ablación de la dirección de rechazo (capa 24, fuerza 0,65, capas 6–39), que según la model card reduce el rechazo de peticiones dañinas en inglés del 54 % al 3 %. El resultado se cuantiza con tipos de tensor elegidos por tamaño según mediciones de divergencia KL y redondeo aprendido.

La relevancia práctica del lanzamiento está en el rendimiento y el reparto de memoria: la model card declara 361 tok/s en una tarjeta de 32 GB, 368 tok/s en 24 GB y 317 tok/s en 16 GB con su motor FLE 2.1.0, además de 1,9× la velocidad de llama.cpp con la cuantización de unsloth del mismo tamaño en 32 GB. El repositorio ocupa 60,6 GB y acumula 1.528 descargas desde su creación el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, MTP para decodificación especulativa y torre de visión |
| Parámetros totales | 35.896.231.808 (según metadatos del Hub) |
| Parámetros activos | no disponible (el sufijo A3B del nombre indica aproximadamente 3.000 millones activos; la model card no da la cifra exacta) |
| Longitud de contexto | 64k en la receta de 16 GB; no se especifica para 24 GB y 32 GB |
| Tipos de cuantización | GGUF: `g23-hc16` (32 GB, redondeo aprendido), `iq4xs-r6-hc16` (24 GB, redondeo aprendido), cuantización donante `D` + tabla n-gram (16 GB); imatrix |
| Idiomas soportados | no disponible (la model card menciona conversaciones en alemán en los datos de entrenamiento y rechazo medido en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen4-35B-A3B a través de Swift-Qwen4-35B-A3B (ukisai, Apache-2.0), que difiere de Qwen4 solo en los pesos de atención y razona aproximadamente la mitad de tiempo: según la model card, en tareas de agente reduce los tokens de razonamiento un 50 % y el tiempo por respuesta un 29 % frente a Tess v1. Sobre esa base se entrenó un LoRA sobre atención, atención lineal y experto compartido con trayectorias de agentes y herramientas puntuadas con 4 o 5 sobre 5 por un juez, conversaciones y respuestas en alemán generadas con DeepSeek-V4.1-Flash (MIT), y el adaptador se fusionó en los pesos.

El entrenamiento produjo un modelo que razonaba solo dentro del bloque de pensamiento y perdía calidad con el razonamiento desactivado, por lo que se promedió al 50 % con Tess v1 para recuperar el razonamiento sin modo pensamiento (la model card cita LiveCodeBench para ilustrarlo, sin cifras). Después se aplicó la ablación de la dirección de rechazo medida sobre el modelo fusionado (capa 24, fuerza 0,65, capas 6–39) y la cuantización por tamaño: `g23-hc16` para 32 GB e `iq4xs-r6-hc16` para 24 GB, elegidas por divergencia KL y redondeo aprendido. El motor FLE 2.1 añade kernels Basalt para decodificación y pasos de borrador en Linux con GPU Blackwell (sm_120) y un cabezal de borrador MTP v3 que mejora la tasa de aceptación de la decodificación especulativa sin cambiar los archivos del modelo.

## Capacidades

- Generación de texto conversacional multi-turno con 64k de contexto en la receta de 16 GB.
- Razonamiento con bloque de pensamiento (etiquetas think) y razonamiento también con el modo pensamiento desactivado tras la fusión con Tess v1.
- Procesamiento de imagen y texto (pipeline image-text-to-text); en 24 GB y 16 GB la torre de visión se ejecuta en CPU.
- Agentes y uso de herramientas: entrenado específicamente con trayectorias de agentes y tool calling, según la model card.
- Generación de código, con referencia en la model card a LiveCodeBench como métrica de evaluación.
- Decodificación especulativa mediante cabezal MTP v3 en el motor FLE.
- Capacidad multilingüe sin detallar; se mencionan alemán e inglés en los datos de entrenamiento y ablación.
- Naturaleza "abliterated"/uncensored: no rechaza por motivos de seguridad muchas peticiones que el original sí rechaza.

## Casos de uso

- Agente autónomo con herramientas en local: el modelo está entrenado con trayectorias de agentes y herramientas y soporta tool calling, de modo que puede encadenar llamadas a funciones en una tarjeta de 24 o 32 GB sin depender de la nube.
- Asistente de programación con contexto largo: sus 64k tokens de ventana en la receta de 16 GB permiten pegar módulos completos y varios archivos en una conversación para refactorización o revisión de código.
- Análisis de capturas de pantalla o diagramas: al ser image-text-to-text, admite entrada de imagen y texto; con la visión en CPU en tarjetas de 24 GB y 16 GB sigue siendo viable para consultas puntuales.
- Investigación de seguridad y red teaming: al haberse eliminado la dirección de rechazo (del 54 % al 3 % de rechazo según el autor), es un banco de pruebas para estudiar saltos de alineamiento, con la advertencia de responsabilidad que impone el autor.
- Despliegue de alto rendimiento en una sola GPU: los 361 tok/s en 32 GB y 317 tok/s en 16 GB lo hacen adecuado para árboles de razonamiento, muestreo múltiple o generación por lotes no interactiva.
- Evaluación comparativa de cuantizaciones: tres cuantizaciones con divergencia KL medida (0,0961 y 0,0363 citadas para las recetas de 16 GB) permiten medir la relación calidad/memoria en un MoE real de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas del autor y de su propio motor:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación en tareas de agente, 32 GB (RTX 5090 / RTX PRO 4500 Blackwell) | 361 tok/s |
| Velocidad de decodificación en tareas de agente, 24 GB (RTX 4090 / RTX 3090) | 368 tok/s |
| Velocidad de decodificación en tareas de agente, 16 GB | 317 tok/s |
| Comparación con llama.cpp + cuantización de unsloth equivalente en 32 GB | 1,9× |
| Lectura de prompt, receta 16 GB por defecto | 3.392 tok/s |
| Lectura de prompt, receta 16 GB de calidad (24 GB con expertos en RAM) | 2.739 tok/s |
| Divergencia KL, receta 16 GB por defecto | 0,0961 |
| Divergencia KL, receta 16 GB de calidad (archivo de 24 GB) | 0,0363 |
| Reducción de tokens de pensamiento frente a Tess v1 en tareas de agente | 50 % |
| Reducción del tiempo por respuesta frente a Tess v1 | 29 % |
| Rechazo de peticiones dañinas en inglés antes / después de la ablación | 54 % / 3 % |

## Requisitos de hardware

- VRAM para inferencia: 32 GB para el archivo `g23-hc16` (22,95 GiB), 24 GB para el archivo `iq4xs-r6-hc16` (19,06 GiB) y 16 GB para la cuantización donante `D` partida en dos (14,47 GiB la primera parte; la segunda es la tabla n-gram).
- RAM del sistema: 32 GB para las recetas de 32 GB y de 16 GB por defecto, 24 GB para la de 24 GB y 48 GB o más para la receta de 16 GB de calidad (el archivo de 24 GB con los expertos en RAM).
- Almacenamiento: NVMe rápido para la tabla n-gram.
- GPU recomendadas: RTX PRO 4500 Blackwell o RTX 5090 para 32 GB; RTX 4090 o RTX 3090 para 24 GB; tarjetas de 16 GB con la receta por defecto.
- En 24 GB y 16 GB la torre de visión se ejecuta en CPU; con monitor conectado a la tarjeta, parte de los expertos de ocho capas pasa a RAM en la receta de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) y RTX 5090 (32 GB).
- Opciones de despliegue: motor FLE 2.1.0 (llama-server con recetas `--recipe tess-35b-a3b-abliterated`, `tess-35b-a3b-24gb-abliterated`, `tess-35b-a3b-16gb-abliterated` y `tess-35b-a3b-16gb-quality-abliterated`), o cualquier runtime compatible con GGUF (llama.cpp, Ollama, LM Studio, vLLM con soporte GGUF).
- Los kernels Basalt solo funcionan en GPU NVIDIA Blackwell (sm_120) bajo Linux; en otras GPU y en Windows FLE calcula en modo estándar con los mismos archivos.
- Latencia y throughput: los valores de tok/s anteriores son de Linux bajo FLE 2.1.0; no hay datos de throughput en otros motores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tess v2 Abliterated (este) | 35,9B totales, MoE ~3B activos | 64k (receta 16 GB) | Apache-2.0 | Cuantizado por tamaño, ablacionado, MTP v3; 361 tok/s en 32 GB según el autor |
| Tess v2 SpedUp | 35,9B totales, MoE ~3B activos | no disponible | Apache-2.0 (según base) | Misma línea sin ablación; recetas `tess-35b-a3b`, `tess-35b-a3b-24gb`; comparte archivos |
| Tess v1 (FLE GGUF) | 35,9B totales, MoE ~3B activos | no disponible | Apache-2.0 (según base) | Versión anterior; v2 reduce 50 % tokens de pensamiento y 29 % tiempo por respuesta |
| Swift-Qwen4-35B-A3B | 35,9B totales, MoE ~3B activos | no disponible | Apache-2.0 | Base de este modelo; pensamiento más corto que Qwen4 |
| Qwen4-35B-A3B | 35,9B totales, MoE ~3B activos | no disponible | no disponible | Modelo original sin post-entrenamiento de agente ni ablación |

## Limitaciones y advertencias

- Cuantización con pérdida de un modelo afinado y ablacionado: no es Qwen4 ni Swift en BF16; la divergencia KL de la receta de 16 GB por defecto es 0,0961, casi tres veces la de la receta de calidad (0,0363).
- La ablación elimina la dirección de rechazo de los pesos: según el autor, el rechazo de peticiones dañinas en inglés cae del 54 % al 3 %. El modelo ya no rechaza por motivos de seguridad lo que el original rechazaba; la responsabilidad del uso es del usuario.
- Riesgo de alucinación: no se han publicado evaluaciones estándar (MMLU, GSM8K, HumanEval), por lo que la fiabilidad factual y matemática no está documentada.
- Idiomas: no se declara lista de idiomas soportados; la ablación se midió en inglés y los datos incluyen alemán. El comportamiento en castellano no está verificado.
- Calidad con razonamiento desactivado recuperada mediante fusión al 50 % con Tess v1; la model card no publica las cifras de esa recuperación fuera de la referencia a LiveCodeBench.
- Dependencia de hardware para el máximo rendimiento: los kernels Basalt requieren NVIDIA Blackwell (sm_120) y Linux; en Windows u otras GPU el rendimiento declarado probablemente no se alcanza.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las obligaciones de atribución y los avisos de la licencia deben conservarse.
- La torre de visión se ejecuta en CPU en las recetas de 24 GB y 16 GB, lo que limita el rendimiento en tareas de imagen.
- Los archivos de la cuantización de 16 GB están partidos en dos; la segunda parte es una tabla n-gram necesaria para el motor FLE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Modelo base (Swift-Qwen4-35B-A3B): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tess v2 SpedUp: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Motor FLE 2.1.0 (GitHub): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.1.0
- Instalador FLE Link: https://flelink.run/install.sh

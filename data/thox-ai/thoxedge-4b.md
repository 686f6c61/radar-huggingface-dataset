# Thox-ai/ThoxEdge-4B

## Resumen
ThoxEdge-4B es un paquete de configuración de nivel "edge" publicado por Thox-ai sobre el base model Qwen3-4B. El propio repositorio indica explícitamente que sus pesos provienen del upstream Qwen3-4B y que Thox-ai no ha entrenado los pesos: lo que aporta el autor es un Modelfile de Ollama, el perfil de sistema (system profile), un Knowledge Pack versionado y la nomenclatura ThoxEdge-4B. Es, por tanto, un modelo de 4 000 millones de parámetros con longitudes de contexto declaradas de 16 384 tokens (según la información del proyecto).

Su relevancia es exclusivamente de empaquetado y despliegue local: distribuye un archivo Q4_K_M de 2,50 GB pensado para ejecutarse en dispositivos edge concretos (ThoxMini y ThoxClip, con Allwinner A733 y 12 GB de RAM), con pico de memoria medido de 5 108 MB y un objetivo declarado de "local-first". Con 0 descargas y 0 likes en Hugging Face, la página sirve más como documentación de referencia de un packaging del ecosistema Thox-ai que como un modelo nuevo con mejoras algorítmicas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles de la arquitectura no disponibles en la información proporcionada) |
| Parámetros totales | ~4B |
| Parámetros activos | No aplicable (no es MoE) |
| Longitud de contexto | 16 384 tokens (configuración declarada para ThoxMini y ThoxClip) |
| Tipos de cuantización | Q4_K_M (único tamaño publicado; 2,50 GB / 2 497 280 480 bytes) |
| Idiomas soportados | Inglés (en); el tag de idioma es solo "en". No se declaran idiomas adicionales |
| Licencia | Apache-2.0 (heredada del base model; conservar el aviso Apache). Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | GGUF vía Ollama Modelfile (SHA256 del archivo publicado: `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`) |

Superficie adicional del repo: `Modelfile` (745 B, SHA256 `2dd0761259cf29f162bb2fe765441f4e35cb463984caf2479a05f1d6f0f727c2`), manifiesto y Knowledge Pack. Este repositorio contiene empaquetado y documentación; los pesos los sirve Ollama desde el base fijado.

## Arquitectura y entrenamiento
No hay evidencia en la información proporcionada de entrenamiento adicional: el autor afirma textualmente que se trata de "configuration-derived", que THOX no ha entrenado estos pesos y que los pesos son los del upstream Qwen/Qwen3-4B, arrastrados por Ollama desde el base fijado en el card. La familia Qwen3-4B no describe en esta ficha datos de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO: no disponibles.

La innovación destacable del paquete es de despliegue, no de modelo: un perfil de sistema propio, un Knowledge Pack versionado con capacidades de "grounding" (se reporta 8/8 en una evaluación propia), y un Modelfile que fija versión de base y parámetros de inferencia. Se declara compatibilidad con Ollama 0.40.17. El modelo se comparte con `Thox-ai/thoxagent-core-4b` (mismo archivo por SHA256); cambian el nombre, el system prompt y los ajustes. La evaluación estándar THOX se ejecuta con la etiqueta de thinking activada, aunque la card no describe el detalle técnico de ese modo.

## Capacidades
- Generación de texto en inglés orientada a asistente local.
- Razonamiento matemático y de sentido común medido en GSM8K, MATH niveles 1–4 y ARC-Challenge.
- Function calling / tool calling: 146 prompts held-out de llamada a función y 100 preguntas sin herramienta aplicable.
- Modo de razonamiento (thinking): las etiquetas think están activas en la evaluación publicada; los tiempos de respuesta median se reportan en tokens de salida.
- Abstención de llamada a herramienta cuando no procede: 100,0% en el conjunto de control sin herramienta aplicable.
- "Grounding" sobre el Knowledge Pack (reportado 8/8 en la evaluación del 2026-11-01).
- Ejecución 100% local en hardware ARM de bajo consumo (Allwinner A733).
- Capacidades multimodales (visión, audio) no disponibles.
- Idiomas distintos del inglés no disponibles.

## Casos de uso
- Asistente local en dispositivos edge (ThoxMini, ThoxClip): con 5 108 MB de pico de RAM medidos y 2,50 GB de archivo Q4_K_M, cabe en placas de 12 GB y evita la nube.
- Agencia de herramientas en un único paso: útil para automatizar operaciones locales de un dispositivo (por ejemplo, encender servicios, consultar estado) si se acepta el 41,8% de llamadas nativas correctas y se añade validación externa.
- Resolución de problemas aritméticos en pipelines offline (88,0% en GSM8K): extracción de cálculos de textos de negocio sin conexión.
- Clasificación o razonamiento de sentido común en local (88,7% en ARC-Challenge): filtrado de contenido o respuesta a preguntas de un corpus propio sin salida de datos.
- Base de un asistente personal con conocimiento empaquetado: el Knowledge Pack y el grounding 8/8 permiten respuestas ancladas a documentos propios en inglés.
- Despliegue en entornos con restricciones de compliance: Apache-2.0 permite uso comercial reemplazando el perfil del sistema; útil cuando se necesita una alternativa de 4B sin salida de datos a terceros.
- Prototipado rápido: `ollama run Thox-ai/thoxedge-4b` levanta el modelo en un comando para pruebas en portátil o mini-PC.

## Benchmarks y rendimiento
Evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama: 150 ítems por conjunto, Ollama 0.40.17, thinking activado, seed por ítem, system prompt neutro (se reemplaza el prompt de persona de la página). El autor advierte de ±4 puntos con 150 ítems y ±7 con 50, y recomienda tratar números cercanos como empate. La columna del base model no está medida.

| Test | Base Qwen3-4B | ThoxEdge-4B |
|---|---|---|
| GSM8K accuracy | No medido | 88,0% |
| MATH L1–4 accuracy | No medido | 75,3% |
| ARC-Challenge accuracy | No medido | 88,7% |
| Tool calls: llamada nativa realizada | No medido | 41,8% |
| Tool calls: exact match | No medido | 29,5% |
| Sin llamada cuando no hay herramienta | No medido | 100,0% |
| Mediana de tokens de respuesta en GSM8K | No medido | 1 045 |
| Mediana de tokens de respuesta en MATH | No medido | 1 438 |
| Mediana de tokens de respuesta en ARC | No medido | 970 |

Rendimiento de inferencia declarado (medición anterior en CPU, 2026-11-01): 15,19 tok/s en generación de texto largo y huella de 3,89 GB. No hay datos de throughput en GPU.

## Requisitos de hardware
- Peso del archivo Q4_K_M: 2,50 GB; pico de consumo de RAM medido en dispositivo: 5 108 MB con contexto de 16 384.
- VRAM: el proyecto no publica cifras por cuantización más allá de la de Q4_K_M; una GPU con 6 GB o más debería alojar el archivo con uso de KV cache reducido.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: cabe en tarjetas con 6–8 GB (por el peso del archivo), aunque no está verificado por el autor.
- Despliegue: Ollama (probado en 0.40.17) es la ruta oficial; el tag GGUF permite llamar a llama.cpp, pero no se han publicado configuraciones probadas para vLLM, TGI ni otras.
- Latencia y throughput: 15,19 tok/s en CPU para texto largo; sin mediciones en GPU.
- Plataforma de referencia: Allwinner A733 con 12 GB (ThoxMini, ThoxClip).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Último resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxEdge-4B | ~4B | 16 384 | GSM8K 88,0%; MATH L1–4 75,3%; ARC-C 88,7%; tool call nativa 41,8% | Apache-2.0 | Hugging Face + Ollama |
| Qwen/Qwen3-4B (base) | ~4B | 16 384 (según el proyecto) | No medido en esta evaluación | Apache-2.0 | Hugging Face + Ollama |
| Thox-ai/thoxagent-core-4b | ~4B | 16 384 (según el proyecto) | Mismos pesos (mismo SHA256) | Apache-2.0 | Ollama |

No se han publicado resultados que permitan comparar contra otras familias de 4B (Llama 3.2 3B, Gemma, Phi) en la información proporcionada. La única comparación citable es la señalada: la diferencia entre ThoxEdge-4B y su base son el prompt de sistema, el Knowledge Pack y los ajustes, no los pesos. El autor recomienda leer los resultados como "mismo modelo, distinto empaquetado".

## Limitaciones y advertencias
- Es un empaquetado de terceros: los pesos son de Qwen3-4B y no hay evidencia de mejora sobre el base en las métricas del modelo (la evaluación mide el conjunto publicado, no una diferencia frente al base).
- Repositorio sin tracción: 0 descargas y 0 likes en Hugging Face; no madurez de producción acreditada.
- Licencia Apache-2.0 heredada: hay que conservar el aviso de Apache y la atribución; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) no se detallan en cuanto a licencia.
- Riesgo de tool calling débil: 29,5% de coincidencia exacta en 146 prompts; integraciones de agentes deben validar las llamadas y añadir reintentos.
- Acoplamiento entre página y Ollama: el repo solo contiene empaquetado y documentación; sin Ollama no hay pesos aquí.
- Sesgos y alucinaciones: no se han publicado auditorías de sesgo ni tasas de alucinación en la información disponible; no se puede asumir el comportamiento del base más allá de los datos reportados.
- Idiomas: solo inglés; no apto para asistencia en castellano sin pruebas adicionales.
- Evaluación con thinking activado y respuestas muy largas (mediana de 1 045 a 1 438 tokens), lo que penaliza latencia y coste de generación en dispositivos edge.
- Números obtenidos en una sola ejecución, en un PC y con conjuntos pequeños (150 ítems); las diferencias de menos de 4 puntos no son significativas.
- La configuración de 16 384 tokens está fijada para dos dispositivos concretos; otros despliegues pueden necesitar ajustes de contexto.
- La nomenclatura "ThoxEdge" no implica línea de entrenamiento de THOX: el propio card indica que no es la ThoxEdge-0.8B entrenada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-4B
- Repositorio vecino en Ollama (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Base model: https://huggingface.co/Qwen/Qwen3-4B
- Recursos gráficos del repositorio: `assets/thoxedge-4b-badges.png`, `assets/thoxedge-4b-stack.png`, `assets/devices.svg`, `assets/thoxedge-4b-accuracy.png`, `assets/thoxedge-4b-tools.png`, `assets/thoxedge-4b-tokens.png` (rutas relativas dentro del repo)
- Papers, blogs y demos adicionales: no disponibles.

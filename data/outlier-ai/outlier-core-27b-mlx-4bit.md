# Outlier-Ai/Outlier-Core-27B-MLX-4bit

## Resumen

Outlier-Core-27B-MLX-4bit es una conversión a MLX en cuantización de 4 bits del modelo Qwen/Qwen3.6-27B, publicada por Outlier-Ai. No se trata de un fine-tune ni de un merge: el autor declara explícitamente que solo se han convertido los pesos al formato MLX 4-bit para su ejecución en Apple Silicon, sin modificar el modelo base. Forma parte del nivel Core de la aplicación Outlier para macOS, que descarga exactamente estos ficheros.

El modelo es de tipo text-only, con arquitectura Qwen3.5/Qwen3.6 (transformer denso, según la nomenclatura del base model), 27B parámetros totales y licencia Apache 2.0 heredada del modelo base. Su relevancia radica en que permite ejecutar un modelo de 27B en local sobre Macs con memoria unificada a partir de 24 GB, sin conexión a la nube, con soporte de razonamiento (etiquetas think), tool calling y 15 idiomas.

El repo pesa 15,2 GB y está pensado para despliegue on-device en chips M1 a M4 mediante Metal y mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.6, según tags qwen3_5 y base model Qwen3.6-27B) |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso; el tier MoE es Outlier Quick 26B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX 4-bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx) |

Datos adicionales: tamaño del repo 15,2 GB; tamaño de descarga declarado 15,13 GB; memoria unificada mínima 24 GB; pipeline text-generation; creado el 2026-04-30 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

El modelo es una conversión directa de Qwen/Qwen3.6-27B a MLX 4-bit. La model card indica que "nada más se cambia: ni fine-tune ni merge". Por tanto, la arquitectura, los datos de entrenamiento y el proceso de alineación (RLHF/DPO, si lo hubo) corresponden íntegramente al modelo base Qwen3.6-27B, cuyos detalles no se incluyen en la información disponible. Los tags del repo apuntan a una arquitectura de la familia Qwen3.5/Qwen3.6, de tipo transformer denso, con soporte de modo razonamiento (thinking) y tool use.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la cuantización a 4 bits para Apple Silicon: reduce el peso del modelo a unos 15 GB para que quepa en Macs con 24 GB de memoria unificada, ejecutándose con Metal y mlx-lm. No se documentan en la información disponible técnicas como decodificación especulativa, atención lineal ni detalles del dataset de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional e instruct (tags chat, conversational, instruct).
- Razonamiento con modo thinking (etiquetas think en la model card).
- Generación de código, con resultados declarados en HumanEval.
- Tool calling y function calling (tags function-calling, tool-use).
- Uso en agentes y razonamiento multi-paso (según tags reasoning y tool-use).
- Multilingüe: 15 idiomas (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl).
- Ejecución local sin nube (no-cloud, offline, on-device), orientada a privacidad.
- Solo texto: la model card indica explícitamente "text-only"; no hay visión ni audio.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar y completar código sin enviar datos a la nube, integrándose en editores o pipelines locales; su resultado declarado de 95,1% en HumanEval (con la cautela de que el test es antiguo y probablemente esté en los datos de entrenamiento) lo hace adecuado para tareas de programación cotidianas.
- Agentes con tool calling en escritorio: gracias a los tags function-calling y tool-use, puede orquestar llamadas a herramientas locales (ficheros, terminal, APIs internas) en flujos multi-paso ejecutados íntegramente en el Mac.
- Atención al cliente o chat conversacional privado: el soporte multilingüe en 15 idiomas y el modo chat permiten desplegar conversaciones multi-turno en local, sin fuga de datos a terceros; la longitud de contexto no está disponible, por lo que habría que validarla antes de escenarios con historiales largos.
- Razonamiento asistido con modo thinking: para tareas de análisis, resolución de problemas o planificación donde se requiere una cadena de razonamiento explícita antes de la respuesta final.
- Procesamiento de documentos y resúmenes en local: uso en estaciones de trabajo Mac para tareas de texto sensible (legal, sanitario, financiero) donde la privacidad on-device es un requisito.
- Integración en la app Outlier para macOS: el modelo es el tier Core de la aplicación, por lo que su caso de uso directo es servir como modelo por defecto de chat y asistencia dentro de esa app.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran probar un modelo de 27B en local con mlx-lm antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados; muestras pequeñas):

| Test | Resultado | Metodología |
|---|---|---|
| MMLU | 89,5% (179/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | 95,1% (156/164) | Todos los 164 problemas, tests oficiales, build 1.11.804, 2026-08-24 |

Advertencias del propio autor: con n=200, un resultado de MMLU puede desviarse hasta 7 puntos en cualquier dirección; HumanEval es un test público antiguo que probablemente esté en los datos de entrenamiento; y la app descargada es una build posterior a la medida, por lo que estas cifras no se han vuelto a ejecutar sobre ella.

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB (dato declarado en la model card).
- Tamaño de descarga: 15,13 GB (repo de 15,2 GB).
- Plataforma: Apple Silicon exclusivamente (tags m1, m2, m3, m4; macOS; Metal).
- GPU recomendadas: cualquier chip Apple Silicon con al menos 24 GB de memoria unificada (Mac mini, Mac Studio, MacBook Pro; el tag macbook-air aparece, pero con 24 GB mínimos conviene verificar la configuración concreta).
- No cabe en GPU consumer NVIDIA/AMD: el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Core-27B-MLX-4bit`), o la app Outlier para macOS (`brew install --cask outlier-host/tap/outlier`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Core-27B-MLX-4bit | 27B (sin verificar) | No disponible | MMLU 89,5%; HumanEval 95,1% (muestras pequeñas, no verificados) | Apache 2.0 | Hugging Face, app Outlier (Pro) |
| Outlier-Quick-26B-MLX-4bit | 26B (MoE) | No disponible | No disponible | No disponible | Hugging Face (Pro) |
| Outlier-Lite-9B-MLX-4bit | 9B | No disponible | No disponible | No disponible | Hugging Face (gratuito) |
| Outlier-Nano-4B-MLX-4bit | 4B | No disponible | No disponible | No disponible | Hugging Face (gratuito) |
| Qwen3.5-397B-A17B-4bit (mlx-community) | 397B (A17B MoE) | No disponible | No disponible | No disponible | Hugging Face (conversión comunitaria) |

Los tiers de la misma organización permiten escalar según memoria disponible: Nano 4B y Lite 9B para equipos más modestos, Quick 26B (MoE) y Core 27B para configuraciones de 24 GB o más, y Plus 397B (MoE) para equipos de gama alta. No hay datos de benchmarks de estos modelos en la información disponible para comparar rendimiento.

## Limitaciones y advertencias

- Solo texto: no soporta visión ni audio (la model card indica "text-only").
- Contexto no documentado: no se especifica la longitud de contexto, lo que limita planificar casos de uso con historiales largos sin validarlo antes.
- Benchmarks no verificados y con muestras pequeñas: MMLU con n=200 (margen de hasta ±7 puntos) y HumanEval sobre un test público antiguo probablemente presente en los datos de entrenamiento; el autor reconoce que las cifras corresponden a una build anterior a la app distribuida.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se documentan medidas específicas de mitigación en esta conversión.
- Sesgos conocidos: no disponibles en la información proporcionada (dependen del modelo base Qwen3.6-27B).
- Restricción de plataforma: formato MLX 4-bit, ejecutable únicamente en Apple Silicon con macOS y Metal; no es portable a CUDA ni a otros ecosistemas sin reconversión.
- Requisito de memoria alto para un portátil: 24 GB de memoria unificada mínimos, lo que excluye configuraciones base de MacBook Air y MacBook Pro.
- Licencia Apache 2.0: permite uso comercial, pero la model card aclara que el trabajo de conversión es de Outlier y el modelo es obra de los autores del modelo base; conviene conservar atribuciones.
- La distribución principal es a través de la app Outlier (tier Pro, de pago); el acceso a los pesos en Hugging Face es directo, pero la experiencia integrada está ligada a esa app.
- No se documentan limitaciones específicas de idioma más allá de los 15 idiomas listados.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- App Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de la app: https://outlier.host/data/outlier-tier-benchmarks-2026-08/?utm_source=huggingface&utm_medium=modelcard
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Nota: los resultados de búsqueda web para "Outlier" corresponden a outlier.ai y sitios homónimos no relacionados con este modelo; no se han incluido como enlaces relevantes.

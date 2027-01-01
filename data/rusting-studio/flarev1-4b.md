# rusting-studio/FlareV1-4B

## Resumen

FlareV1-4B es un asistente conversacional bilingüe (alemán e inglés) en fase de desarrollo temprana por rusting-studio, construido como un adaptador LoRA sobre el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. Está orientado a conversaciones cotidianas, atención al cliente y respuesta a preguntas sobre documentos, con el objetivo declarado de ejecutarse en local y ofrecer respuestas útiles incluso cuando la información disponible es incompleta.

El proyecto es un piloto experimental: el adaptador se ha entrenado sobre el modelo BF16 congelado con el framework propio RustingBrain en una única RTX 3060, partiendo de 48 ejemplos y una evaluación de desarrollo de 12 prompts. El autor indica explícitamente que no se ha establecido una mejora global frente al modelo base y que los pesos son privados mientras se evalúa el asistente (repositorio de 0,0 GB).

La relevancia actual es limitada pero informativa: sirve como ejemplo de adaptación ligera y de bajo coste (LoRA en GPU de consumo) de un modelo de 4B para un caso de uso concreto de soporte documental, y documenta de forma inusualmente honesta sus resultados preliminares y sus limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base transformer (nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16); arquitectura interna del base no disponible |
| Parámetros totales | 4B (según el nombre del modelo; detalle de parámetros congelados/entrenables no disponible) |
| Parámetros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 512 tokens (entrenamiento y evaluación documentados), incluyendo la respuesta; contexto máximo del modelo base no disponible |
| Tipos de cuantización | No disponible (el adaptador se entrena sobre el base en BF16) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos privados en el momento de la consulta; el base se distribuye como BF16) |

## Arquitectura y entrenamiento

FlareV1-4B no es un modelo entrenado desde cero, sino un adaptador LoRA entrenado sobre el modelo congelado de NVIDIA Dory 2.0 4B en precisión BF16. La arquitectura subyacente corresponde al modelo base (transformer; no se detalla si emplea técnicas específicas como atención lineal o decodificación especulativa). El framework de entrenamiento es RustingBrain, desarrollado por el propio autor y disponible en GitHub.

El proceso de entrenamiento es un piloto reducido: 48 ejemplos para el entrenamiento del asistente y una verificación de desarrollo con 12 prompts, ejecutado en una sola GPU RTX 3060. La ventana de entrenamiento y evaluación es de 512 tokens incluyendo la respuesta. Las pruebas documentales se limitan a extractos de texto breves; no se han probado PDFs completos ni historiales de casos extensos. No se menciona el uso de RLHF, DPO ni etapas de ajuste adicionales.

## Capacidades

- Conversación multi-turno en alemán e inglés, con instrucción de recordar correcciones del usuario (por ejemplo, cambios de fecha o de plan) y mantener el tono solicitado.
- Atención al cliente basada en políticas proporcionadas: explicar el siguiente paso según una política dada y respetar los límites de acceso del modelo.
- Lectura de documentos: localizar fechas, importes y decisiones en un texto proporcionado, seguir enmiendas o modificaciones y señalar detalles que faltan.
- Distinción entre lo que un mensaje afirma y lo que no: el autor lo ejemplifica con el caso de una solicitud de anulación pendiente de confirmación, donde el modelo debe señalar que no se puede deducir si el reembolso ya se ha efectuado.
- Capacidad de indicar información ausente y sugerir cómo verificarla el usuario.
- No se documentan capacidades de generación de código, matemáticas avanzadas, visión, audio, tool calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Atención al cliente por chat en alemán e inglés: el modelo responde preguntas sobre pedidos y devoluciones apoyándose en la política y el texto proporcionados, y señala cuándo el mensaje recibido no permite confirmar un estado. Es adecuado para entornos donde se requiere ejecución local y respuestas conservadoras sobre la información disponible.
- Soporte de primer nivel sobre consultas de reembolso y cancelaciones: a partir del texto de la política de la tienda, el modelo explica el siguiente paso al usuario, evitando prometer acciones que no puede ejecutar (no tiene acceso a cuentas de cliente ni puede emitir reembolsos ni modificar pedidos).
- Extracción de datos clave de extractos documentales: localizar fechas, importes y decisiones en fragmentos de texto de hasta 512 tokens, útil para tareas de preprocesado o revisión de documentos breves.
- Gestión de modificaciones en conversaciones: cuando el usuario corrige un dato (por ejemplo, un cambio de fecha de encuentro), el modelo incorpora la corrección en la respuesta siguiente, lo que sirve de base para asistentes personales conversacionales.
- Detección de información faltante en solicitudes: el modelo puede señalar qué datos no constan en el texto recibido, caso de uso aplicable a formularios o reclamaciones incompletas.
- Evaluación comparativa de adaptadores LoRA: el repositorio y su framework RustingBrain documentan un flujo reproducible de ajuste ligero sobre un modelo de 4B en una RTX 3060, útil como referencia metodológica para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta observaciones cualitativas de su verificación de desarrollo de 12 prompts frente al modelo base NVIDIA Dory 2.0 4B:

| Prueba de desarrollo | FlareV1-4B | Modelo base |
|---|---|---|
| Identificar una hora de salida revisada | Acertó | Acertó |
| Rechazar un cambio fuera del plazo de devolución | Falló (aprobó incorrectamente) | Falló (aprobó incorrectamente) |

El propio autor indica que no se ha establecido una mejora global respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el modelo base tiene 4B parámetros en BF16, lo que orientativamente corresponde a unos 8 GB solo para pesos, más overhead de contexto y activaciones.
- GPU de entrenamiento documentada: una única RTX 3060, para el adaptador LoRA sobre el modelo congelado.
- GPU recomendadas para inferencia: no disponibles; el piloto se ha ejecutado en hardware de consumo, por lo que es probable que quepa en GPUs de consumo con VRAM suficiente, aunque no se especifica.
- Opciones de despliegue: no disponibles; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| FlareV1-4B (rusting-studio) | 4B (LoRA sobre base) | 512 tokens documentados | de, en | No disponible | Pesos privados | Sin benchmarks; sin mejora global establecida |
| NVIDIA Nemotron-Labs-Dory 2.0 4B (modelo base) | 4B | No disponible | No disponible | No disponible | Público en Hugging Face | Base de partida del adaptador |
| Otras alternativas de 4B bilingües de, en | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado experimental: pilotos de 48 ejemplos y 12 prompts de evaluación; no hay evidencia de mejora general sobre el modelo base.
- Ventana de contexto limitada a 512 tokens en entrenamiento y evaluación, incluyendo la respuesta; los documentos largos (PDFs completos) y los historiales de caso extensos no están probados.
- El modelo falló al rechazar un cambio fuera del plazo de devolución, aprobándolo incorrectamente; es un riesgo relevante para usos de atención al cliente.
- No tiene acceso a cuentas de clientes y no puede emitir reembolsos ni modificar pedidos; no debe desplegarse con expectativas de acción sobre sistemas externos.
- Riesgo de alucinación no evaluado de forma sistemática; el autor solo describe cualitativamente su comportamiento ante información incompleta.
- Sesgos: no se documentan sesgos conocidos, pero al ser un adaptador entrenado con 48 ejemplos en alemán e inglés, la cobertura temática es mínima.
- Licencia no disponible: no se puede confirmar la permisividad para uso comercial ni las obligaciones sobre el modelo base.
- Pesos privados: el repositorio figura con 0,0 GB, por lo que el modelo no es descargable ni desplegable en el momento de la consulta.
- Idiomas: solo alemán e inglés; no hay soporte documentado para castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/FlareV1-4B
- Colección Flare: https://huggingface.co/collections/rusting-studio/flare-6b33ff25b4cfd3cb0cd98f51
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Framework de entrenamiento RustingBrain: https://github.com/RustingStudio/RustingBrain
- Organización RustingStudio: https://huggingface.co/rusting-studio

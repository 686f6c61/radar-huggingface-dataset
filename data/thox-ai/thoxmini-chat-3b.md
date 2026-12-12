# Thox-ai/ThoxMini-Chat-3B

## Resumen

ThoxMini-Chat-3B es una configuración empaquetada por Thox-ai sobre los pesos de Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parámetros desarrollado originalmente por Alibaba Qwen. Thox-ai no ha entrenado ni ajustado los pesos: el repositorio de Hugging Face contiene únicamente el material de empaquetado (un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL de 8 entradas), mientras que el modelo ejecutable se publica en Ollama y descarga la capa base fijada por digest.

La propuesta del autor es un despliegue local-first orientado a dispositivos de 12 GB, con inferencia offline mediante Ollama y un perfil de sistema que modera el comportamiento del modelo base. El paquete añade recuperación sobre un knowledge pack versionado para respuestas fundamentadas en hechos verificados, y el autor reporta 11,66 tokens/s en generación larga sobre un host x86_64 solo-CPU.

Su relevancia es limitada y muy específica: no aporta mejoras de arquitectura ni de entrenamiento respecto a Qwen2.5-3B-Instruct, y su licencia heredada (Qwen Research License) restringe el uso a investigación y evaluación no comercial. Es un artefacto de configuración, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de evaluacion reportado); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Build Q4-class en Ollama (1,93 GB el tag por defecto); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Qwen Research License (uso exclusivo de investigacion y no comercial) |
| Formato de pesos | Modelfile de Ollama; los pesos se descargan de la capa base fijada por digest, no se alojan en el repo |

## Arquitectura y entrenamiento

El modelo no introduce arquitectura propia: reutiliza íntegramente los pesos de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros, a través del tag `qwen2.5:3b` de Ollama, fijado en el manifiesto al digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`. No hay entrenamiento, ajuste fino, RLHF ni DPO por parte de Thox-ai; el autor lo declara explícitamente como "configuration-derived".

La personalización se limita a dos capas: un perfil de sistema incluido en el Modelfile (derivado del catálogo de dispositivos y build kit de THOX) y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con 8 entradas públicas verificadas para respuestas con recuperación. El repositorio no contiene pesos (0,0 GB); solo el Modelfile (449 B), el manifiesto (369 B) y el knowledge pack.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Respuestas fundamentadas en contexto suministrado mediante el knowledge pack (recuperación por pasaje).
- Declinación de afirmaciones sobre topologías fabricadas: en la prueba de trampa, el modelo rechazó confirmar una topología inexistente.
- Respuesta a preguntas de enrutamiento como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como estado en vivo.
- Ejecución local y offline mediante Ollama, sin dependencia de red.
- Descubrimiento MeshStack y ejecución autorizada solo si se añade el runtime opcional de THOX; los pesos por sí solos no proporcionan enrutamiento ni acceso a malla.
- Tool calling, function calling, agentes multi-paso, visión, audio y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local offline en portátil: el build Q4-class ocupa 2,42 GB de RAM en CPU y funciona sin conexión, adecuado para entornos con requisitos de privacidad o redes aisladas.
- Respuestas fundamentadas sobre documentación propia: cargando el knowledge pack o pasajes equivalentes como contexto, el modelo responde con los hechos suministrados en lugar de inventar especificaciones, como muestra la puntuación de 6/8 temas del pack.
- Evaluación de comportamiento ante preguntas capciosas: útil para probar mecanismos de rechazo ante afirmaciones fabricadas antes de desplegar asistentes en producción.
- Prototipado de flujos de recomendación con etiquetado explícito: el modelo distingue entre recomendación y estado en vivo, lo que sirve para diseñar interfaces que no presenten inferencias como hechos.
- Despliegue en dispositivos de gama baja de 12 GB: el autor lo posiciona como configuración objetivo para ese perfil de hardware, aunque advierte que no está cualificado en hardware de dispositivo.
- Base para experimentos de investigación no comercial: al heredar la Qwen Research License, encaja en trabajos académicos de evaluación de asistentes locales con recuperación.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion larga | 11,66 tok/s | Benchmark de 1.024 tokens, host x86_64 solo-CPU (4 vCPU / 8 GB), contexto 8.192 |
| Respuestas cortas | 11,8–23,6 tok/s | Conjunto de smoke tests |
| Huella de memoria | 2,42 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Smoke tests de fabrica | 3/3 coherentes y alineados con el perfil | — |
| Grounding del Knowledge Pack v0.1 | 6/8 temas con hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazada correctamente | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); para el build Q4-class en GPU se puede estimar en torno a 2-3 GB, aunque el autor no publica esa cifra.
- RAM: 2,42 GB mientras el modelo está cargado, sobre un host de 4 vCPU / 8 GB.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo documenta ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (3B en Q4), pero no hay validación publicada.
- Despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxmini-chat-3b` o construcción local con `ollama create`). vLLM, llama.cpp directo y TGI no están documentados para este paquete.
- Latencia y throughput: 11,66 tok/s en generación larga y 11,8-23,6 tok/s en respuestas cortas, medidos el 2026-10-31 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMini-Chat-3B | 3B | 8.192 (evaluado) | Qwen Research (no comercial) | Ollama y HF (solo empaquetado) | Sin entrenamiento propio; perfil de sistema y knowledge pack |
| Qwen2.5-3B-Instruct | 3B | no disponible en la informacion proporcionada | Qwen Research | HF y Ollama | Modelo base exacto; mismos pesos sin perfil ni pack |
| ThoxMini-Phi4Mini | no disponible | no disponible | no disponible | no disponible | Variante entrenada por el mismo autor, distinta de esta configuracion |

No se dispone de datos de benchmarks comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 3B con razonamiento y recuperación de memoria materialmente limitados; el propio autor lo advierte.
- Grounding medido de 6/8 temas: dos de cada ocho preguntas del pack no se respondieron con los hechos suministrados.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Sin contexto suministrado, el modelo debe declarar que no lo tiene en lugar de inventar especificaciones de THOX; el riesgo de alucinación persiste fuera de ese guion.
- Las acciones externas requieren autorización del runtime; los pesos solos no dan enrutamiento ni acceso a malla.
- Licencia Qwen Research: prohibido el uso comercial y el marketing comercial de este listado.
- Solo inglés declarado; sin soporte multilingüe documentado.
- No cualificado en hardware de dispositivo; la configuración objetivo de 12 GB no está validada en ese hardware.
- Repositorio sin pesos (0,0 GB): requiere descargar la capa base desde Ollama, lo que añade dependencia de ese registro.
- Sin descargas ni likes en Hugging Face en la fecha de los datos; proyecto sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Chat-3B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxmini-chat-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct

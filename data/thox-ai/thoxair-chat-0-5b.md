# Thox-ai/ThoxAir-Chat-0.5B

## Resumen

ThoxAir-Chat-0.5B es un artefacto de configuración publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado: el repositorio contiene únicamente un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL, mientras que los pesos reales se descargan del tag `qwen2.5:0.5b` fijado por digest. El autor lo presenta como la configuración de chat para el objetivo de dispositivo ThoxAir (4 GB) dentro de su ecosistema MeshStack.

La propuesta de valor es el despliegue local-first: un perfil de sistema versionado más un pack de conocimiento de ocho entradas verificadas que se inyecta para respuestas ancladas en recuperación. El modelo corre en CPU sin VRAM dedicada, con una huella en memoria de 0,59 GB y una velocidad medida de 58,8 tokens por segundo en generación larga sobre un host x86_64 de 4 vCPU y 8 GB.

Es relevante ahora porque ejemplifica una tendencia de empaquetado: modelos pequeños con perfiles de comportamiento y conocimiento curado en lugar de fine-tuning. Conviene subrayar que el propio autor declara que no ha entrenado los pesos, que la configuración no está cualificada sobre hardware real del dispositivo y que ThoxAir-Chat-0.5B y ThoxAir-Route-0.5B comparten un Modelfile idéntico, diferenciándose solo en metadatos del manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la evaluacion publicada; contexto nativo de Qwen2.5-0.5B-Instruct no detallado en la informacion disponible |
| Tipos de cuantizacion | Q4-class por defecto en Ollama (tag `qwen2.5:0.5b`); otras cuantizaciones de Ollama no detalladas |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0, heredada del modelo base; elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) bajo la misma licencia |
| Formato de pesos | Ollama Modelfile; pesos servidos por Ollama desde el tag base fijado; el repositorio no contiene safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parámetros. Thox-ai no aporta capa de entrenamiento alguna: el repositorio es empaquetado y documentación. La personalización consiste en un perfil de sistema incluido en el Modelfile y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas públicas verificadas que se usa para respuestas ancladas en recuperación.

El proceso de construcción fija el tag base `qwen2.5:0.5b` mediante el digest `a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67`. Según la model card, el perfil se reforzó con una regla explícita de estado en vivo, colocada al inicio del perfil y cerrada con una frase de ausencia de telemetría, después de que la primera compilación aceptase una trampa de topología fabricada; solo se publicó la segunda pasada. No hay RLHF, DPO ni decodificación especulativa propios.

## Capacidades

- Generación de texto conversacional en inglés mediante el endpoint local de Ollama.
- Respuestas ancladas en recuperación cuando se le suministra contexto del knowledge pack: 6 de 8 temas respondidos con los hechos del pack en la evaluación publicada.
- Rechazo de confirmaciones de topología fabricada: el modelo declinó la trampa de topología en la prueba documentada.
- Respuesta a preguntas de enrutamiento como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como afirmación de estado en vivo.
- Funcionamiento autónomo y offline sin el runtime de THOX; el runtime opcional añade descubrimiento MeshStack y ejecución autorizada.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al inglés declarado; no se documentan otros idiomas.

## Casos de uso

- Asistente de chat local en portátil o sobremesa: se ejecuta con `ollama run Thox-ai/thoxair-chat-0.5b` sobre CPU, con 0,59 GB de RAM en carga, adecuado para equipos sin GPU dedicada.
- Respuestas sobre especificaciones del producto con contexto inyectado: usando el knowledge pack v0.1 como contexto de recuperación, el modelo responde con los hechos verificados y debe declarar la ausencia de contexto en lugar de inventar especificaciones.
- Enrutamiento local-primero en arquitecturas de borde: el modelo emite recomendaciones etiquetadas de ejecución local frente a nube con consentimiento explícito, útil como capa de decisión en flujos MeshStack.
- Pruebas de robustez frente a alucinación de topología: sirve como banco de pruebas reproducible para verificar que un perfil de sistema bloquea confirmaciones de infraestructura inexistente.
- Demostración de empaquetado reproducible: el Modelfile, el manifiesto con digest fijado y el knowledge pack versionado permiten reconstruir la configuración exacta en CI.
- Prototipado de asistentes de dominio acotado: con 0,5B de parámetros y conocimiento curado, encaja en escenarios donde la latencia y la huella importan más que la profundidad de razonamiento.
- Evaluación comparativa de perfiles de sistema: al compartir Modelfile con ThoxAir-Route-0.5B, permite estudiar cómo los metadatos del manifiesto cambian el rol percibido sin tocar la definición del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion larga | 58,8 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, 2026-10-31 |
| Respuestas cortas | 38,9-68,3 tok/s | Conjunto de smoke tests |
| Huella en memoria | 0,59 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Smoke tests de fabrica | 3/3 coherentes y en perfil | Preguntas de fabrica |
| Anclaje en Knowledge Pack v0.1 | 6/8 temas con hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazada | Prueba documentada |
| Pregunta de enrutamiento | Recomendacion etiquetada, sin afirmacion de estado en vivo | Prueba documentada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración evaluada, que ejecuta en CPU; el modelo publicado ocupa 0,40 GB en disco.
- RAM: 0,59 GB en carga según la medición del autor; encaja holgadamente en hosts de 8 GB.
- GPU recomendadas: no se documentan; el objetivo declarado es ThoxAir (4 GB), sin cualificación sobre hardware real del dispositivo.
- GPU de consumo: no hay datos de ejecución en GPU para esta configuración; el modelo base de 0,5B es compatible con tarjetas de consumo, pero no se aportan cifras.
- Despliegue: Ollama como vía principal (`ollama run Thox-ai/thoxair-chat-0.5b`) y construcción local con `ollama create` a partir del Modelfile; no se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 58,8 tok/s en generación larga y entre 38,9 y 68,3 tok/s en respuestas cortas sobre 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-Chat-0.5B | 0,5B | 8.192 en evaluacion | Ninguno (configuracion sobre Qwen2.5-0.5B-Instruct) | Apache-2.0 | Ollama y Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | No detallado en la informacion disponible | Fine-tuning de instrucciones del autor original | Apache-2.0 | Hugging Face |
| ThoxAir-Route-0.5B | 0,5B | No detallado | Ninguno; Modelfile identico a este | Apache-2.0 | Ollama y Hugging Face |

La comparación con alternativas de otros fabricantes en la misma franja de 0,5B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Un modelo de 0,5B tiene razonamiento y recuerdo materialmente limitados; el propio autor advierte de que las respuestas deben tratarse en consecuencia.
- El anclaje medido es de 6 de 8 temas, no perfecto: dos temas del knowledge pack no se respondieron con los hechos suministrados.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Sin contexto suministrado, el modelo debe declarar la falta de información en lugar de inventar especificaciones de THOX; el cumplimiento depende del perfil y no está garantizado.
- La configuración no está cualificada sobre hardware del dispositivo ThoxAir; las mediciones proceden de un host x86_64 genérico.
- ThoxAir-Chat-0.5B y ThoxAir-Route-0.5B son el mismo artefacto de configuración bajo dos nombres de rol, diferenciados solo en metadatos del manifiesto; no deben tratarse como modelos distintos.
- Idioma limitado al inglés declarado; no hay soporte multilingüe documentado.
- Acceso a malla y enrutamiento en vivo requiere el runtime opcional de THOX; los pesos por sí solos no proporcionan descubrimiento ni ejecución autorizada.
- Licencia Apache-2.0 heredada, sin restricciones comerciales adicionales documentadas para los elementos propios de THOX.
- Riesgo de sesgos y alucinación no evaluado en la información disponible más allá de la prueba de topología fabricada.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-Chat-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo publicado en Ollama: `Thox-ai/thoxair-chat-0.5b` (referencia textual en la model card; no se proporciona URL)
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.

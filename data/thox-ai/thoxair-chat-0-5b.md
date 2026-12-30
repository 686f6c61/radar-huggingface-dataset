# Thox-ai/ThoxAir-Chat-0.5B

## Resumen

ThoxAir-Chat-0.5B es un artefacto de empaquetado publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-0.5B-Instruct. No es un modelo entrenado por THOX: el repositorio contiene únicamente un `Modelfile` de Ollama, un `manifest.json` y un fichero de conocimiento JSONL (THOX Knowledge Pack v0.1 con 8 entradas), y la ejecución real se delega en la etiqueta `qwen2.5:0.5b` de Ollama fijada por digest. El modelo base es un transformer decoder-only de 0,5B parámetros con soporte multilingüe (aquí restringido a inglés en las etiquetas), licencia Apache 2.0 y ventana de contexto nativa de 32.768 tokens, ampliable a 131.072 en Qwen2.5.

El repositorio está marcado como **copia retirada**: THOX dejó de nombrar modelos según sus dispositivos y recomienda usar en su lugar `Thox-ai/ThoxIOS-Micro-0.5B` (Ollama: `Thox-ai/thox-ios-micro-0.5b`). Este repositorio se mantiene únicamente para que los enlaces existentes sigan funcionando y no recibirá actualizaciones. La model card indica además que el kit de dispositivo define `ThoxAir-Chat-0.5B` y `ThoxAir-Route-0.5B` con el mismo `Modelfile`, por lo que ambos listados son el mismo artefacto de configuración con dos nombres de rol.

Es relevante como ejemplo de patrón de distribución "local-first": un modelo pequeño empaquetado con un perfil de sistema versionado y un pack de conocimiento para respuestas con anclaje documental, con métricas declaradas de 58,8 tokens/s en CPU y 0,59 GB de RAM en carga. Para nuevo desarrollo, el interés se centra en la configuración y el flujo de trabajo, no en los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pesos upstream de Qwen2.5-0.5B-Instruct) |
| Parámetros totales | 0,5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5 (la evaluación de THOX se realizó a 8.192 tokens) |
| Tipos de cuantización | No disponible explícitamente; la model card indica un artefacto Ollama de 0,40 GB, compatible con clase Q4 |
| Idiomas soportados | Inglés (etiqueta `language: en`); el modelo base Qwen2.5 es multilingüe |
| Licencia | Apache 2.0 (heredada del modelo base; elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado) |
| Formato de pesos | `Modelfile` de Ollama; los pesos se descargan de la etiqueta `qwen2.5:0.5b` fijada por digest `a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67` |

## Arquitectura y entrenamiento

No hay entrenamiento propio. THOX no entrenó estos pesos: el repositorio empaqueta el modelo base Qwen/Qwen2.5-0.5B-Instruct (transformer decoder-only de 0,5B parámetros) mediante un `Modelfile` de Ollama que fija la etiqueta `qwen2.5:0.5b` por digest y añade un perfil de sistema procedente del THOX Device Model Catalog and Build Kit, junto con el THOX Knowledge Pack v0.1 (8 entradas públicas verificadas en JSONL) para respuestas con anclaje documental. Detalles de preentrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO): no disponibles en la información proporcionada.

La innovación declarada es de configuración, no de arquitectura: el perfil de sistema se reforzó con una regla explícita de estado en vivo (colocada al principio del perfil y con una frase final de ausencia de telemetría en vivo) después de que la primera compilación aceptase una trampa de topología fabricada; solo la segunda pasada se publicó. El conocimiento del dominio se inyecta mediante el knowledge pack, no vía ajuste fino.

## Capacidades

- Generación de texto en inglés con un modelo de 0,5B parámetros, orientado a respuestas breves y de perfil cerrado.
- Respuestas ancladas a un knowledge pack: 6 de 8 temas respondidos con los hechos del pack cuando se les suministra el pasaje correspondiente.
- Gestión de preguntas de enrutamiento tratadas como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como afirmación de estado en vivo.
- Rechazo de confirmaciones sobre topologías fabricadas (trampa de topología superada en la evaluación declarada).
- Ejecución local y offline mediante Ollama; el runtime opcional de THOX añade descubrimiento MeshStack y ejecución autorizada (los pesos por sí solos no proporcionan enrutamiento ni acceso al mesh).
- Tool calling / function calling: no disponible en la información proporcionada más allá de la mención genérica al runtime opcional de THOX.
- Capacidades de agente multietapa, visión, audio o modo de razonamiento: no disponibles.
- Capacidades multilingües: el modelo base Qwen2.5 es multilingüe, pero el empaquetado declara únicamente inglés.

## Casos de uso

- Asistente de chat local sin conexión: se ejecuta con `ollama run` sobre una máquina de 8 GB de RAM sin GPU, con un consumo medido de 0,59 GB mientras está cargado. Adecuado para entornos aislados donde no se desea tráfico saliente.
- Respuestas ancladas a un corpus reducido: inyectando pasajes del THOX Knowledge Pack v0.1 en el prompt, el modelo responde con los hechos del pack; útil para asistentes de ayuda sobre un conjunto cerrado de 8 temas verificados.
- Enrutamiento local/nube con consentimiento: el modelo formula recomendaciones etiquetadas (local primero, nube solo con consentimiento explícito) en lugar de afirmar estado en vivo; encaja en capas de decisión de política que requieren trazas explícitas.
- Punto de partida para inspectores de configuración: el repositorio sirve como plantilla reproducible de `Modelfile` + `manifest.json` + JSONL para versionar perfiles de sistema y packs de conocimiento junto a los pesos.
- Pruebas de robustez anti-alucinación a pequeña escala: el caso de la trampa de topología fabricada es un test reproducible de resistencia a confirmaciones falsas en modelos de menos de mil millones de parámetros.
- Generación de texto de baja latencia en CPU: 58,8 tokens/s en formato largo y 38,9–68,3 tokens/s en respuestas cortas sobre 4 vCPU, apto para automatizaciones donde no hay acelerador disponible.
- No adecuado para: análisis de documentos extensos, generación de código en producción, razonamiento matemático complejo o tareas que exijan agentes multietapa; el tamaño de 0,5B y la ausencia de tool calling declarada lo descartan para esos escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas declaradas provienen de la evaluación propia de THOX, realizada el 2026-10-31 en un host x86_64 solo-CPU (4 vCPU, clase 8 GB) con contexto de 8.192 tokens:

| Métrica | Resultado | Condiciones |
|---|---|---|
| Generación en formato largo | 58,8 tokens/s | Benchmark de 1.024 tokens |
| Respuestas cortas | 38,9–68,3 tokens/s | Conjunto de smoke tests |
| Huella de memoria en carga | 0,59 GB de RAM, 0 GB de VRAM | Ejecución en CPU |
| Smoke tests propios | 3/3 respondidos de forma coherente y conforme al perfil | Preguntas del kit |
| Anclaje al Knowledge Pack v0.1 | 6/8 temas | Con pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | Rechazada la confirmación | Test adversarial propio |
| Pregunta de enrutamiento | Respondida como recomendación etiquetada | Sin afirmación de estado en vivo |

## Requisitos de hardware

- En inferencia sobre CPU, la huella medida en carga es de 0,59 GB de RAM y 0 GB de VRAM; cabe en portátiles y escritorios modestos de 4 GB o más de memoria.
- Con cuantizaciones de clase Q4 el artefacto de Ollama ocupa 0,40 GB, por lo que también es desplegable en GPUs integradas y en dispositivos SBC con 2 GB o más de memoria.
- GPU recomendadas: no aplica de forma obligatoria; el modelo cabe en RTX 3060, RTX 4090, A100 u H100 sin saturarlas. Las pruebas declaradas son solo-CPU.
- Despliegue: Ollama (vía `Modelfile` o etiqueta `Thox-ai/thox-ios-micro-0.5b`); no se documenta soporte para vLLM, llama.cpp, Ollama, TGI u otros en la información disponible más allá de Ollama.
- Latencia y throughput declarados: 58,8 tokens/s en formato largo y 38,9–68,3 tokens/s en respuestas cortas sobre 4 vCPU, a 8.192 tokens de contexto y con cuantización Q4.
- No está cualificado en hardware de dispositivo según la propia model card ("not qualified on device hardware").

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAir-Chat-0.5B | 0,5B | 32.768 (nativo de Qwen2.5; eval a 8.192) | Apache 2.0 | Repo retirado; uso recomendado vía `ThoxIOS-Micro-0.5B` | Empaquetado, no reentrenado; 58,8 tok/s en CPU; 6/8 en anclaje al pack |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 (131.072 con variante de contexto largo de la familia) | Apache 2.0 | Hugging Face y Ollama (`qwen2.5:0.5b`) | Modelo base; pesos reales, sin perfil de sistema ni knowledge pack |
| Thox-ai/ThoxIOS-Micro-0.5B | 0,5B | No disponible | Apache 2.0 | Hugging Face y Ollama (`thox-ai/thox-ios-micro-0.5b`) | Reemplazo oficial de este repositorio |
| Thox-ai/ThoxAir-Route-0.5B | 0,5B | No disponible | Apache 2.0 | Hugging Face | Mismo `Modelfile` según la model card; idéntico artefacto de configuración con distinto nombre de rol |

No se dispone de datos de benchmarks publicados para comparar rendimiento frente a alternativas de tamaño equivalente (por ejemplo, otros modelos de 0,5B de la familia Qwen2.5 o modelos minúsculos de otros publicadores).

## Limitaciones y advertencias

- Repositorio retirado: la model card indica explícitamente que es una copia retirada sin actualizaciones; el modelo en Ollama `thoxair-chat-0.5b` (0,40 GB) también fue retirado. Usar `Thox-ai/thox-ios-micro-0.5b`.
- No es un modelo entrenado por THOX; el comportamiento depende íntegramente de los pesos de Qwen2.5-0.5B-Instruct más el perfil de sistema. No debe atribuirse al empaquetado la calidad del modelo base.
- Modelo de 0,5B parámetros: la propia model card advierte de que "un modelo de 0,5B tiene" limitaciones materiales (texto truncado en la información disponible). Riesgo de alucinación elevado en conocimiento factual fuera del knowledge pack.
- El anclaje al knowledge pack v0.1 cubre solo 6 de 8 temas incluso con el pasaje suministrado; fuera de ese conjunto no hay garantías.
- Idioma: etiquetado únicamente en inglés; el uso en castellano no está validado en el empaquetado.
- Ambigüedad de artefacto: `ThoxAir-Chat-0.5B` y `ThoxAir-Route-0.5B` comparten `Modelfile`; la diferenciación está solo en metadatos del manifest, no en la definición del modelo.
- No cualificado en hardware de dispositivo ("not qualified on device hardware"), lo que invalida cualquier afirmación de rendimiento en el objetivo ThoxAir de 4 GB sin medición previa.
- Licencia Apache 2.0 heredada: permite uso comercial, pero exige conservación de avisos de copyright y licencia; los elementos propios de THOX (perfil de sistema, knowledge pack y empaquetado) quedan también bajo esa licencia según la card.
- El runtime opcional de THOX es necesario para descubrimiento MeshStack y ejecución autorizada; los pesos por sí solos no habilitan ni enrutamiento ni acceso al mesh.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-Chat-0.5B
- Reemplazo recomendado en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Reemplazo en Ollama: https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Papers, blogs, repositorios o demos adicionales: no disponibles en la información proporcionada.

# Thox-ai/ThoxWork-Agent-8B

## Resumen

ThoxWork-Agent-8B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo Qwen3-8B de Alibaba. El autor declara explícitamente que no ha entrenado los pesos: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL con ocho entradas públicas verificadas. La personalización se limita a un perfil de sistema inyectado mediante el Modelfile, orientado a un rol de agente corporativo para sitios de tipo MeshGroup.

El modelo resuelve el caso de despliegue local de un agente con instrucciones de sistema predefinidas y recuperación de conocimiento acotada, empaquetado para ejecutarse offline a través de Ollama. Al heredar la arquitectura y los pesos de Qwen3-8B, sus capacidades reales de razonamiento, generación y multilingüismo son las del modelo base, no las de un fine-tuning específico.

Es relevante como ejemplo de patrón de publicación "configuration-derived": distribución de una configuración reproducible con digest fijado del modelo base, en lugar de un checkpoint nuevo. El contexto de 8.192 tokens usado en la evaluación es el configurado en la build, no necesariamente el máximo del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); el autor no detalla la arquitectura en la model card |
| Parámetros totales | 8B |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la configuración evaluada; máximo del modelo base no indicado en la información disponible |
| Tipos de cuantización | Q4-class según la model card; el tag por defecto de Ollama ocupa 5,23 GB; no se listan otras cuantizaciones |
| Idiomas soportados | Inglés (declarado en la model card); el multilingüismo del base Qwen3-8B no se documenta en esta ficha |
| Licencia | Apache-2.0, heredada del modelo base; elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) bajo la misma licencia según el autor |
| Formato de pesos | Modelfile de Ollama; los pesos se descargan del tag `qwen3:8b` fijado por digest; el repositorio no contiene safetensors ni GGUF propios |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo reutiliza los pesos de Qwen/Qwen3-8B obtenidos a través del tag `qwen3:8b` de Ollama, fijado en el momento de la build al digest `500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`. La única capa propia es el perfil de sistema incluido en el Modelfile, que define el rol de agente corporativo para sitios MeshGroup, más el Knowledge Pack v0.1 (ocho entradas JSONL) usado para respuestas con recuperación.

El autor documenta una iteración de la build: en la primera pasada el modelo aceptó una premisa falsa sobre topología de red, por lo que se reforzó el perfil con una regla explícita de estado en vivo al inicio del system prompt y una frase de cierre sobre ausencia de telemetría. Solo se publicó la segunda pasada. No se documentan datos de entrenamiento, tokens, RLHF, DPO ni innovaciones de atención o decodificación, porque no se ha realizado ningún proceso de ajuste sobre los pesos.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno, con las capacidades heredadas de Qwen3-8B.
- Respuestas ancladas al Knowledge Pack v0.1 cuando se le suministra el pasaje correspondiente (8/8 temas respondidos con los hechos del pack en la evaluación del autor).
- Declaración explícita de ausencia de contexto cuando no se le proporciona información: el perfil le exige decir que no dispone del dato en lugar de inventar especificaciones de THOX.
- Rechazo de premisas falsas sobre topología de red tras el refuerzo del perfil (trampa de topología fabricada superada en la build publicada).
- Recomendaciones etiquetadas como tales (por ejemplo, local primero y nube solo con consentimiento explícito), sin presentarlas como estado en vivo.
- Ejecución local y offline mediante el endpoint local de Ollama.
- Descubrimiento y ejecución autorizada en MeshStack solo si se añade el runtime opcional de THOX; los pesos por sí solos no proporcionan routing ni acceso a la malla.
- No se documentan en la información disponible capacidades de tool calling nativo, visión, audio, modo thinking explícito ni agentes multi-paso más allá del rol de sistema.

## Casos de uso

- Asistente corporativo interno con conocimiento acotado: desplegado con `ollama run Thox-ai/thoxwork-agent-8b`, responde consultas de un dominio concreto usando el Knowledge Pack v0.1 y declina responder cuando el dato no está en el pack, lo que reduce el riesgo de especificaciones inventadas.
- Despliegue en equipos sin GPU: con 6,68 GB de huella en RAM y ejecución en CPU a 8,59 tok/s en generación larga, es viable en portátiles y estaciones de trabajo de 8 GB, sin depender de servicios en la nube.
- Entornos con requisitos de soberanía de datos: al ejecutarse offline y no requerir llamadas externas, encaja en escenarios donde el contenido no puede salir de la máquina o de la red corporativa.
- Agente de primera línea para sitios MeshGroup: el perfil de sistema define el rol y las reglas de aislamiento entre dominios de seguridad; las peticiones entre sitios requieren concesiones de política explícitas y transporte autenticado, que aporta el runtime, no el modelo.
- Base reproducible para prototipos de agentes con system prompt versionado: el repositorio incluye Modelfile, manifiesto y hashes SHA-256, lo que permite reconstruir la build (`ollama create` sobre el Modelfile) y auditar exactamente qué configuración se desplegó.
- Evaluación de comportamiento ante preguntas capciosas: útil como banco de pruebas de instrucciones de sistema que deben evitar afirmar estado en vivo o topologías no verificadas, con un caso documentado de fallo y su corrección.
- Respuestas cortas en asistentes de consulta rápida: el autor mide 8,6–9,1 tok/s en el conjunto de smoke, adecuado para interacciones breves en local aunque no para cargas de alta concurrencia.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones del autor en una máquina x86_64 solo CPU (4 vCPU, clase 8 GB), a 8.192 tokens de contexto, el 1 de noviembre de 2026. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas estándar.

| Métrica | Resultado | Condiciones |
|---|---|---|
| Generación de texto largo | 8,59 tok/s | Benchmark de 1.024 tokens, CPU |
| Respuestas cortas | 8,6–9,1 tok/s | Conjunto de smoke |
| Huella de memoria cargado | 6,68 GB RAM, 0 GB VRAM | Ejecución en CPU |
| Preguntas de smoke | 3/3 coherentes y alineadas con el perfil | Conjunto de fábrica |
| Grounding del Knowledge Pack v0.1 | 8/8 temas | Pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | Rechazada | Build publicada (pasada 2) |
| Pregunta de routing | Respondida como recomendación etiquetada | Local primero, nube con consentimiento |

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida, que se ejecuta íntegramente en CPU; para ejecución en GPU con cuantización Q4 se puede estimar un rango de 5–6 GB, aunque el autor no publica esa medición.
- Huella en RAM medida: 6,68 GB con el modelo cargado, sobre un host de clase 8 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior podría alojar una cuantización Q4; GPU de datacenter (A100, H100) no están justificadas para un modelo de 8B en este contexto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM para Q4, aunque la única medición publicada es en CPU.
- Opciones de despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxwork-agent-8b` o build local con `ollama create`). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 8,59 tok/s en generación larga y 8,6–9,1 tok/s en respuestas cortas, medidos en CPU; no hay datos de throughput con GPU ni con concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWork-Agent-8B | 8B | 8.192 en la build evaluada | Configuración sobre Qwen3-8B, sin entrenamiento | Apache-2.0 | Ollama y empaquetado en Hugging Face |
| Qwen/Qwen3-8B | 8B | No indicado en la información disponible | Modelo base original | Apache-2.0 | Hugging Face y Ollama (`qwen3:8b`) |
| Alternativas de 8B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el propio modelo base: ThoxWork-Agent-8B no añade parámetros ni entrenamiento, solo un perfil de sistema y un knowledge pack, por lo que su rendimiento en tareas generales será el de Qwen3-8B y su ventaja se limita al comportamiento guiado por instrucciones y a la reproducibilidad de la build. No se dispone de datos para comparar con otras familias de 8B.

## Limitaciones y advertencias

- Modelo de 8B: el propio autor advierte de razonamiento y recall materialmente limitados; las respuestas deben tratarse con cautela en tareas que exijan precisión factual o cadenas de razonamiento largas.
- Riesgo de alucinación: el perfil de sistema intenta mitigarlo exigiendo declarar la falta de contexto, pero la primera build falló ante una premisa falsa de topología, lo que demuestra que la protección depende del prompt y no de un entrenamiento específico.
- Conocimiento restringido al Knowledge Pack v0.1 (ocho entradas) y a la recuperación que se le suministre; fuera de ese contexto no debe considerarse una fuente de especificaciones de THOX.
- Idiomas: solo se declara inglés; no hay evidencia publicada de calidad en castellano ni en otros idiomas para esta configuración.
- Contexto: la evaluación se realizó a 8.192 tokens; no se documenta el máximo soportado en esta build.
- Licencia: Apache-2.0 heredada; es obligatorio conservar el aviso de Apache. Los elementos propios de THOX (perfil, knowledge pack, empaquetado) se declaran bajo la misma licencia, pero conviene verificar los términos del runtime opcional, que es un componente separado.
- Acceso a malla: los pesos por sí solos no proporcionan routing ni acceso a MeshStack; cualquier acción externa requiere el runtime de THOX y autorización, y el aislamiento entre dominios de seguridad depende de concesiones de política explícitas.
- Sin datos de benchmarks estándar ni de rendimiento en GPU: las cifras publicadas provienen de un único host CPU y no deben extrapolarse a producción con concurrencia.
- Repositorio sin descargas ni likes en el momento de la consulta y con muy poca validación externa; tratar las métricas del autor como no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Agent-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo publicado en Ollama: `ollama run Thox-ai/thoxwork-agent-8b` (sin URL directa en la información disponible)
- Repositorio hermano citado en la model card (imagen de familia): https://huggingface.co/Thox-ai/ThoxWave-8B
- Paper, blog o demo adicionales: no disponible

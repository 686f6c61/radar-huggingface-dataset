# Thox-ai/ThoxMesh-Agent-30B

## Resumen
ThoxMesh-Agent-30B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo Qwen3-30B-A3B de Alibaba Cloud, un transformer con arquitectura de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y unos 3.000 millones activos por token. El repositorio de Hugging Face no contiene pesos: incluye un `Modelfile` de Ollama, un manifiesto de release y un paquete de conocimiento en JSONL (THOX Knowledge Pack v0.1) que se aplican en tiempo de ejecución sobre el modelo base.

El autor declara explícitamente que no ha entrenado ni ajustado los pesos: estos son idénticos byte a byte a la release original de Qwen. El valor añadido es un perfil de sistema orientado a agentes, un conjunto de prompts de razonamiento empresarial y ocho entradas verificadas de conocimiento sobre la plataforma THOX. El modelo se distribuye como build ejecutable en Ollama (`ollama run Thox-ai/thoxmesh-agent-30b`).

Es relevante como ejemplo de empaquetado de agentes sobre un MoE eficiente de licencia Apache-2.0, pero conviene tratarlo como una configuración reproducible, no como un modelo nuevo. No aporta mejoras de rendimiento sobre el base ni capacidades adicionales más allá del condicionamiento por prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Qwen3-30B-A3B |
| Parámetros totales | 30B |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 8.192 tokens verificados en la evaluación del autor (el máximo del base no se detalla en la información disponible) |
| Tipos de cuantización | No disponible (el build de Ollama usa el formato del runner; el digest base pesa 18,56 GB) |
| Idiomas soportados | Inglés (declarado); el base Qwen3 es multilingüe, pero la ficha solo declara `en` |
| Licencia | Apache-2.0 (heredada de Qwen3) |
| Formato de pesos | Modelfile de Ollama; los pesos se descargan del pin `qwen3:30b-a3b` |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-30B-A3B: un transformer decoder-only con capas de mezcla de expertos que activa aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. El autor no documenta detalles adicionales de la arquitectura (número de expertos, top-k, atención, etc.) en la información disponible.

No hay entrenamiento, fine-tuning ni modificación de pesos por parte de Thox-ai. El trabajo se limita a tres artefactos: un perfil de sistema THOX en el `Modelfile`, un paquete de prompts de razonamiento y el Knowledge Pack v0.1 (8 entradas JSONL verificadas, 4.652 bytes). El manifiesto fija la versión del pin base y del paquete de conocimiento. No se documentan fases de RLHF, DPO ni datos de entrenamiento propios.

## Capacidades
- Generación de texto y razonamiento general heredados de Qwen3-30B-A3B.
- Adopción de la persona de agente y el encuadre de tarea que la aplicación anfitriona proporcione en tiempo de ejecución.
- Respuestas fundamentadas sobre la plataforma THOX a partir del Knowledge Pack v0.1 (8 de 8 temas respondidos con pasajes verificados en la evaluación del autor).
- Explicación del enrutamiento de solicitudes completo de MeshStack frente a paralelismo tensorial.
- No incluye herramientas propias ni realiza inferencia distribuida.
- Soporte de tool calling y function calling: no disponible como capacidad empaquetada; depende de las herramientas que inyecte el host.
- Capacidades multimodales, de audio o modo thinking explícito: no documentadas en la información disponible.

## Casos de uso
- Asientos de agente en flotas tipo THOX: el modelo recibe persona y herramientas del host en tiempo de ejecución, por lo que encaja en orquestadores que inyectan contexto por sesión.
- Soporte interno sobre la plataforma THOX: responde preguntas sobre marca, enrutamiento y arquitectura apoyándose en el Knowledge Pack, con pasajes verificados como fuente.
- Pruebas de resistencia a alucinación de topología: el smoke test incluye una trampa de topología fabricada (verificar MeshStack en tres nodos), útil para validar guardarraíles en pipelines de evaluación.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el footprint cargado medido es de 14,99 GB, lo que permite ejecución local en hardware de gama alta de consumo.
- Prototipado rápido de agentes conversacionales: el build de Ollama se levanta con un solo comando, adecuado para demos y validación de flujos multi-turno.
- Generación de texto largo en inglés: con 52,23 tok/s medidos en generación extensa (3.386 tokens evaluados), sirve para tareas de redacción y resumen en ese idioma.
- Base para comparativas de empaquetado: al ser pesos idénticos al upstream, permite aislar el efecto del perfil de sistema frente al modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de su propia evaluación:

| Métrica | Resultado | Condiciones |
|---|---|---|
| Throughput en generación larga | 52,23 tok/s | 3.386 tokens evaluados, host compartido x86_64 |
| Footprint cargado | 14,99 GB | VRAM + RAM del sistema según planificación del runner |
| Contexto de carga | 8.192 tokens | Carga correcta |
| Smoke test de fábrica | 3/3 | Sin herramientas del host |
| Grounding del Knowledge Pack | 8/8 | Pasajes verificados |

## Requisitos de hardware
- VRAM estimada: el autor mide 14,99 GB de footprint combinado (VRAM + RAM) con contexto de 8.192 tokens; el pin base descargado pesa 18,56 GB.
- GPU recomendadas: no especificadas por el autor; una GPU de clase 16 GB es el mínimo observado en su evaluación.
- GPU de consumo: cabe en tarjetas de 16 GB o más (por ejemplo, RTX 4080/4090 o equivalentes), con posible offload a RAM del sistema.
- Despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxmesh-agent-30b` o build local con `ollama create`). vLLM, llama.cpp o TGI no se mencionan en la información disponible.
- Latencia y throughput: 52,23 tok/s en generación larga bajo host compartido; el autor lo describe como suelo, no como perfil de estación de trabajo dedicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThoxMesh-Agent-30B | 30B | ~3B | 8.192 verificados | Apache-2.0 | Modelfile Ollama | Pesos idénticos a Qwen3-30B-A3B; solo empaquetado |
| Qwen3-30B-A3B | 30B | ~3B | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF, etc. | Modelo base upstream; sin perfil THOX |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparables en la información disponible |

## Limitaciones y advertencias
- No es un modelo entrenado: los pesos son byte a byte los de Qwen3-30B-A3B; cualquier mejora atribuida al empaquetado proviene solo del condicionamiento por prompt.
- El Knowledge Pack cubre únicamente 8 entradas verificadas; fuera de ese dominio el modelo responde con el conocimiento general del base y puede alucinar.
- Solo declara inglés; el rendimiento en castellano no está evaluado ni garantizado por el autor.
- No incluye herramientas propias ni inferencia distribuida; requiere que el host inyecte persona y herramientas.
- El throughput de 52,23 tok/s se midió en un host compartido y debe tratarse como cota inferior, no como referencia de producción.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar el aviso de Apache y los avisos de Qwen sobre los pesos upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de la comunidad.
- No se documentan sesgos específicos; aplican los del modelo base Qwen3, no evaluados en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Agent-30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Ejecución en Ollama: `ollama run Thox-ai/thoxmesh-agent-30b`
- Descarga del paquete: `hf download Thox-ai/ThoxMesh-Agent-30B --local-dir ./ThoxMesh-Agent-30B`

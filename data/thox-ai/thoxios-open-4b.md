# Thox-ai/ThoxIOS-Open-4B

## Resumen

ThoxIOS-Open-4B es un paquete de configuración publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen3-4B, orientado a inferencia local en entornos iOS y móviles. No se trata de un modelo entrenado por Thox: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack versionado (v0.1, ocho entradas JSONL verificadas). Los pesos son los del modelo base Qwen3-4B, descargados por Ollama desde el tag fijado (`qwen3:4b`, digest `359d7dd4...`).

La propuesta es un perfil de sistema con baja tasa de rechazo derivado de configuración, no de un fine-tune ablacionado ni de reentrenamiento. El objetivo declarado es ofrecer un asistente local-first, funcionando offline, con respuestas ancladas a un paquete de conocimiento suministrado y con una política de enrutamiento explícita (local primero, nube solo con consentimiento). El build publicado en Ollama ocupa 2,50 GB (etiqueta por defecto) y el objetivo de entrega del kit es un GGUF móvil en Q4_K_M.

La relevancia actual es acotada: el modelo aporta poco en capacidades nuevas, pero documenta de forma transparente una receta de empaquetado reproducible sobre un transformer denso de 4B con licencia Apache-2.0, medido en CPU. Es útil como referencia de despliegue móvil y como ejemplo de configuración honesta sobre un modelo existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4B |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto de la evaluación); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | Q4_K_M (build publicado en Ollama y objetivo del kit móvil) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del base; conservar el aviso Apache; perfil, knowledge pack y empaquetado son de THOX) |
| Formato de pesos | Ollama Modelfile (repositorio de empaquetado); pesos upstream servidos por Ollama; GGUF Q4_K_M como objetivo móvil |

## Arquitectura y entrenamiento

El modelo no introduce arquitectura propia: reutiliza los pesos de Qwen3-4B, un transformer denso de 4B parámetros. Thox no entrenó ni ajustó los pesos; la personalización consiste en un perfil de sistema incluido en el Modelfile y el THOX Knowledge Pack v0.1, un conjunto de ocho entradas JSONL verificadas pensadas para respuestas ancladas por recuperación. El manifiesto fija el tag `qwen3:4b` con digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`.

No hay datos publicados sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO, porque no hubo entrenamiento por parte del autor del paquete. La innovación técnica es de proceso, no de modelado: separación limpia entre pesos upstream, perfil de sistema y paquete de conocimiento versionado, con hashes SHA-256 por fichero y una evaluación reproducible en CPU.

## Capacidades

- Generación de texto conversacional y de formato largo en inglés, con throughput medido de 15,34 tok/s en CPU.
- Respuestas ancladas a un paquete de conocimiento suministrado (grounding 8/8 en la evaluación del autor).
- Política de enrutamiento etiquetada: recomienda ejecución local primero y nube solo con consentimiento explícito.
- Rechazo de confirmaciones sobre topologías fabricadas (trampa de topología superada según la model card).
- Funcionamiento offline y standalone mediante el endpoint local de Ollama.
- Integración opcional con el runtime THOX para descubrimiento MeshStack y ejecución autorizada (no disponible con los pesos solos).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling y agentes multi-paso: no documentadas para este paquete; dependen del modelo base y no se han evaluado en esta configuración.

## Casos de uso

- Asistente de chat local en dispositivos iOS: el build Q4_K_M de 2,50 GB y el footprint de 3,89 GB en RAM permiten ejecución en hardware móvil o en un portátil modesto, sin conexión.
- Respuestas ancladas a documentación propia: cargando el Knowledge Pack v0.1 o un pack equivalente, el modelo responde con hechos suministrados en lugar de inventar especificaciones, como demuestra el 8/8 de grounding.
- Despliegue en estaciones de trabajo sin GPU: los 15,34 tok/s en un host x86_64 de 4 vCPU y 8 GB lo hacen viable para interfaces de chat con respuestas de formato corto o medio.
- Prototipado de políticas de enrutamiento: sirve para probar flujos donde el asistente recomienda local frente a nube y exige consentimiento explícito antes de acciones externas.
- Base para integraciones con Ollama en pipelines internos: el Modelfile y el manifiesto permiten reconstruir el build de forma determinista con `ollama create`, útil para entornos con requisitos de reproducibilidad.
- Evaluación de recetas de empaquetado: como referencia para equipos que quieran versionar perfiles de sistema y paquetes de conocimiento sobre modelos Apache-2.0 sin reentrenar.
- Asistente de consulta de baja complejidad en inglés: adecuado para preguntas concretas con contexto aportado, no para razonamiento profundo ni recuperación de conocimiento fuera del pack.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generación de formato largo | 15,34 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 15,2–16,3 tok/s | Conjunto de smoke tests |
| Huella de memoria | 3,89 GB RAM (0 GB VRAM) | Ejecución en CPU |
| Smoke tests de fábrica | 3/3 coherentes y alineados con el perfil | Preguntas de fábrica |
| Grounding del Knowledge Pack v0.1 | 8/8 temas | Pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | Rechazada | Pregunta de confirmación falsa |
| Pregunta de enrutamiento | Respondida como recomendación etiquetada | Local primero, nube con consentimiento |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); para GPU, el build Q4_K_M de 2,50 GB requiere aproximadamente 3–4 GB de VRAM con overhead de contexto.
- RAM: 3,89 GB en carga según la medición del autor; recomendable un mínimo de 8 GB en el host.
- GPU recomendadas: no especificadas por el autor; para un 4B en Q4_K_M bastan tarjetas consumer con 6–8 GB (RTX 3060, RTX 4060, RTX 4090 sobrada).
- Cabe en GPU consumer: sí, en cualquier tarjeta con 6 GB o más en Q4_K_M.
- Opciones de despliegue: Ollama (vía publicada y build propio con el Modelfile); llama.cpp es compatible por el formato GGUF del objetivo móvil, aunque no está documentado por el autor.
- Latencia y throughput: 15,34 tok/s en CPU x86_64 de 4 vCPU; sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxIOS-Open-4B | 4B | 8.192 (evaluado) | Apache-2.0 | Ollama y HF (empaquetado) | Perfil y knowledge pack propios; sin entrenamiento |
| Qwen/Qwen3-4B | 4B | no disponible en la información | Apache-2.0 | HF y Ollama (`qwen3:4b`) | Modelo base upstream; mismas capacidades sin perfil THOX |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- Modelo de 4B: razonamiento y recall materialmente limitados; tratar las respuestas en consecuencia.
- El conocimiento está restringido al pack suministrado y a la recuperación; sin contexto, el modelo debe declararlo en lugar de inventar especificaciones de THOX.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como no censurado.
- Solo inglés según la model card; no hay evaluación multilingüe.
- Las acciones externas requieren autorización del runtime; los pesos por sí solos no ofrecen enrutamiento en vivo ni acceso a malla.
- Licencia Apache-2.0 heredada: conservar el aviso Apache; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen su propio régimen no detallado.
- Riesgo de alucinación inherente al base, mitigado solo parcialmente por el grounding del pack.
- Repositorio sin descargas ni likes en el momento de la consulta; ecosistema y soporte muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Open-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ollama (modelo publicado): https://ollama.com/Thox-ai/thox-ios-open-4b
- Repositorio hermano de la familia: https://huggingface.co/Thox-ai/ThoxWave-8B
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.

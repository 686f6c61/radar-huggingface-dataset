# Thox-ai/ThoxMeshGroup-Federated-8B

## Resumen

ThoxMeshGroup-Federated-8B es un empaquetado del modelo base Qwen3-8B publicado por Thox-ai bajo licencia Apache-2.0. No se trata de un modelo entrenado por Thox-ai: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de versión y un knowledge pack (THOX Knowledge Pack v0.1, 8 entradas verificadas en formato JSONL). Los pesos son los originales de Qwen/Qwen3-8B, descargados por Ollama desde la etiqueta `qwen3:8b` fijada en el manifiesto.

El modelo resuelve un problema de despliegue más que de modelado: ofrece una configuración reproducible y local-first para inferencia en CPU mediante Ollama, con un perfil de sistema orientado a tareas de trabajo empresarial y enrutamiento de peticiones a nivel de sitio. La arquitectura subyacente es la de Qwen3-8B (transformer denso de 8B parámetros), con una huella medida de 6,68 GB en RAM a 8.192 tokens de contexto.

Es relevante ahora por su enfoque de empaquetado versionado y su énfasis en ejecución offline y soberanía de datos, aunque conviene subrayar que el término "federated" del nombre se refiere exclusivamente al enrutamiento de peticiones por sitio, no a inferencia distribuida (el propio autor lo aclara explícitamente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parámetros totales | 8B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración medida) |
| Tipos de cuantización | Q4-clase (etiqueta por defecto de Ollama, 5,23 GB); otras cuantizaciones de Qwen3-8B no especificadas |
| Idiomas soportados | inglés (declarado); capacidades multilingües del base no declaradas en esta ficha |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Modelfile de Ollama (GGUF subyacente gestionado por Ollama); el repositorio solo contiene empaquetado |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por Thox-ai. La arquitectura es la de Qwen3-8B, un transformer denso de 8.000 millones de parámetros desarrollado por Alibaba Qwen, con las innovaciones propias de esa familia (entre ellas el modo de razonamiento con etiquetas think, aunque esta ficha no documenta su comportamiento específico en el empaquetado). La personalización consiste en un perfil de sistema incluido en el Modelfile del kit THOX Work MeshGroup y en la recuperación aumentada sobre el knowledge pack v0.1.

El manifiesto fija el tag `qwen3:8b` al digest `500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`, lo que garantiza reproducibilidad del binario base. No hay datos sobre volumen de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO en la información proporcionada, ya que corresponden al modelo base y no se reproducen en esta model card.

## Capacidades

- Generación de texto en inglés, con respuestas cortas y de formato largo.
- Respuestas fundamentadas en el knowledge pack v0.1 (8 temas verificados), con una puntuación de grounding medida de 8/8.
- Enrutamiento de peticiones a nivel de sitio como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como estado en vivo.
- Rechazo de confirmaciones de topología fabricada (trampa de topología superada en la evaluación del autor).
- Ejecución local y offline mediante el endpoint local de Ollama.
- Integración opcional con el runtime THOX para descubrimiento MeshStack y ejecución autorizada.
- Tool calling, function calling, agentes multi-paso, visión, audio y modo thinking: no documentados en la información disponible para este empaquetado.

## Casos de uso

- Asistente interno de documentación: el knowledge pack v0.1 permite responder preguntas sobre los 8 temas verificados con recuperación de pasajes, adecuado para equipos que necesitan respuestas acotadas y auditables sin conexión.
- Despliegue en estaciones de trabajo sin GPU: con 6,68 GB de RAM y ejecución en CPU a 8,75 tok/s, es viable en portátiles y equipos de oficina de 8 GB para generación de borradores y resúmenes.
- Entornos con requisitos de soberanía de datos: al ejecutarse offline vía Ollama, ningún dato sale del equipo, lo que encaja en sectores regulados que no pueden usar APIs en la nube.
- Prototipado rápido de flujos de trabajo locales: `ollama run Thox-ai/thoxmeshgroup-federated-8b` permite tener un endpoint compatible con la API de Ollama en minutos para pruebas de integración.
- Enrutamiento de peticiones por sitio: el perfil del kit está diseñado para recomendar ejecución local frente a nube con consentimiento explícito, útil en políticas de cumplimiento internas.
- Reproducibilidad de builds: el manifiesto con digest fijado permite reconstruir exactamente el mismo entorno en auditorías o despliegues corporativos.
- Formación y demostraciones: la trampa de topología superada y el grounding medido lo hacen adecuado para talleres sobre límites de los LLM en entornos locales.

## Benchmarks y rendimiento

| Métrica | Resultado | Condiciones |
|---|---|---|
| Generación de formato largo | 8,75 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens (2026-11-01) |
| Respuestas cortas | 8,8–9,2 tok/s | mismo host, conjunto de smoke tests |
| Huella de memoria | 6,68 GB RAM, 0 GB VRAM | ejecución en CPU |
| Smoke tests de fábrica | 3/3 coherentes y alineados con el perfil | — |
| Grounding del knowledge pack | 8/8 temas | pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | rechazada | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); para GPU, una cuantización Q4 de 8B requiere aproximadamente 5-6 GB de VRAM, aunque no se documenta en la ficha del autor.
- RAM: 6,68 GB en carga con contexto de 8.192 tokens; se recomienda al menos 8 GB libres.
- GPU recomendadas: no documentadas por el autor; por tamaño, una RTX 3060 de 12 GB o superior podría alojar una cuantización Q4, pero no hay medición publicada.
- Cabe en GPU de consumo: probablemente sí con cuantización Q4 en GPUs de 8 GB o más, sin datos medidos.
- Opciones de despliegue: Ollama (vía `ollama run` o build local con el Modelfile); otros runners como llama.cpp, vLLM o TGI no están documentados para este empaquetado.
- Latencia y throughput: 8,75 tok/s en generación larga y 8,8–9,2 tok/s en respuestas cortas sobre CPU de 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxMeshGroup-Federated-8B | 8B | 8.192 (medido) | Apache-2.0 | Modelfile Ollama | Empaquetado con perfil y knowledge pack; sin entrenamiento propio |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Modelo base original; sin perfil THOX ni knowledge pack |
| Otros empaquetados de Qwen3-8B en Ollama | 8B | según tag | Apache-2.0 | GGUF | Configuración por defecto, sin perfil de sistema personalizado |

La comparativa con alternativas de otros fabricantes (Llama 3.1 8B, Mistral 7B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 8B: razonamiento y recall materialmente limitados, según reconoce el propio autor; no apto para tareas que exijan precisión factual alta sin verificación.
- Riesgo de alucinación inherente al modelo base; el grounding 8/8 se midió con pasajes suministrados, no en preguntas abiertas.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado.
- "Federated" no implica inferencia distribuida: se refiere únicamente a enrutamiento de peticiones por sitio; el autor lo aclara explícitamente.
- El repositorio no contiene pesos: requiere descargar el modelo base desde Ollama; sin conexión inicial no es posible el primer despliegue.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de Apache; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) tienen condiciones propias no detalladas.
- El knowledge pack v0.1 es mínimo (8 entradas); su cobertura es muy reducida y requiere ampliación para uso real.
- Sin datos publicados de benchmarks estándar ni de rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMeshGroup-Federated-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Familia THOX (imagen referenciada): https://huggingface.co/Thox-ai/ThoxWave-8B
- Ejecución en Ollama: `ollama run Thox-ai/thoxmeshgroup-federated-8b`
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.

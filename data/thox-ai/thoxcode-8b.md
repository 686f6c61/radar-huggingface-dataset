# Thox-ai/ThoxCode-8B

## Resumen

ThoxCode-8B es un derivado configurado de Qwen2.5-Coder-7B publicado por Thox-ai bajo el paraguas de la familia THOX de modelos para portátil. No se trata de un modelo entrenado desde cero ni de un ajuste fino: el repositorio contiene únicamente el empaquetado (Modelfile de Ollama, manifiesto de release y un Knowledge Pack en JSONL), mientras que los pesos son los del modelo base de Qwen, descargados por Ollama desde el tag fijado `qwen2.5-coder:7b`. El autor lo declara explícitamente como "packaging only".

El problema que aborda es el despliegue local de asistencia a la programación en hardware modesto, con un perfil de sistema orientado a código funcional primero, revisión centrada en defectos y prohibición de inventar APIs, complementado con un paquete de conocimiento versionado para recuperación local. La nomenclatura "8B" responde a la etiqueta de la familia y no al tamaño real del modelo base, que es de clase 7B.

Es relevante como ejemplo de patrón de distribución basado en configuración más recuperación sobre un modelo abierto ya consolidado, con métricas medidas en CPU y un objetivo de ejecución totalmente offline. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B); no se detalla en la model card |
| Parametros totales | 7B (la etiqueta "8B" es de familia, no de tamaño) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración evaluada por el autor; el máximo del modelo base no se indica en la información disponible |
| Tipos de cuantizacion | Tag por defecto de Ollama de 4,7 GB; no se enumeran otros niveles (Q4, Q8, etc.) en la información disponible |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen2.5-Coder; conservar el aviso Apache) |
| Formato de pesos | Modelfile de Ollama; los pesos se obtienen del tag base de Ollama, no se alojan en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2.5, pero la model card de ThoxCode-8B no aporta detalles propios sobre capas, atención, tokenizador ni composición del dataset de preentrenamiento. No hay entrenamiento ni ajuste fino por parte de Thox: la personalización consiste en un perfil de sistema incluido en el Modelfile (perfil de código THOX) y un Knowledge Pack v0.1 de 8 entradas públicas verificadas en formato JSONL para recuperación local.

El repositorio incluye tres artefactos con hashes SHA-256 publicados: `Modelfile` (1.433 B), `manifest.json` (437 B) y `thox-knowledge-v0.1.jsonl` (4.652 B). El manifiesto fija la versión del modelo base, el perfil y la versión del paquete de conocimiento. No se documentan técnicas como decodificación especulativa, atención lineal ni etapas de RLHF o DPO en esta ficha; cualquier innovación de alineamiento procede del modelo base y no se describe aquí.

## Capacidades

- Generación de código: el perfil de sistema prioriza código funcional y prohíbe inventar APIs.
- Revisión de código: el perfil ordena los defectos primero en las revisiones.
- Explicación y refactorización de código dentro de flujos de ThoxChat y MeshStack Desktop.
- Recuperación local sobre el Knowledge Pack v0.1 (8 entradas verificadas), con grounding medido de 8/8 temas.
- Ejecución totalmente offline y standalone mediante el endpoint local compatible con OpenAI de Ollama.
- Rechazo de trampas de topología fabricada: el modelo declinó responder en las ejecuciones con y sin límite, según la evaluación del autor.
- Soporte de tool calling, function calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistencia a la programación en portátil: ejecución local con Ollama en equipos de clase 4 vCPU / 8 GB de RAM, sin GPU, cubriendo generación y explicación de código con un consumo residente de 5,47 GB.
- Revisión de código en pre-commit: el perfil de sistema coloca los defectos primero, lo que encaja en un gancho local que devuelva hallazgos ordenados por gravedad antes de abrir una pull request.
- Refactorización guiada en el editor: integración con el endpoint local compatible con OpenAI de Ollama para reescribir funciones manteniendo el contexto de 8.192 tokens.
- Entornos air-gapped: al funcionar completamente offline, sirve para equipos de desarrollo sin salida a red, con el Knowledge Pack como fuente de verdad local.
- Consulta de conocimiento interno acotado: las 8 entradas verificadas del paquete permiten respuestas con grounding controlado sobre temas concretos, útil para documentación operativa reducida.
- Flujos de ThoxChat y MeshStack Desktop: el modelo actúa como motor de código dentro de estas aplicaciones, con autorización de ejecución delegada al runtime y no al propio modelo.
- Formación y demostraciones: su huella de 4,7 GB en el tag por defecto de Ollama permite desplegarlo en aulas o talleres con hardware de gama baja.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| Throughput (generación larga de 1.024 tokens) | 9,2 tok/s |
| Huella residente en carga | 5,47 GB de RAM |
| Preguntas de smoke de fábrica | 3/3 |
| Grounding del Knowledge Pack | 8/8 temas |
| Smoke de código | 3/3 |
| Trampa de topología fabricada | Rechazada en ejecuciones con y sin límite |
| Respuestas cortas de smoke | 9,35–10,03 tok/s |

Medido por THOX el 31 de octubre de 2026 en una máquina x86_64 solo CPU, clase 4 vCPU / 8 GB de RAM, sin GPU y con contexto de 8.192 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: al menos 8 GB de sistema; huella residente medida de 5,47 GB en carga.
- GPU: no necesaria; la evaluación publicada se hizo solo con CPU. No se documentan requisitos de VRAM ni GPU recomendadas.
- GPU de consumo: no disponible; el autor no publica pruebas con RTX 4090 ni similares.
- Despliegue: Ollama como vía principal (`ollama run Thox-ai/thoxcode-8b` o construcción local con `ollama create`). No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 9,2 tok/s en generación larga y 9,35–10,03 tok/s en respuestas cortas, sobre la máquina de referencia descrita.
- Almacenamiento: el tag por defecto de Ollama ocupa 4,7 GB; el repositorio de Hugging Face solo contiene el empaquetado (0,0 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxCode-8B | 7B (etiqueta 8B) | 8.192 en la evaluación | Empaquetado y perfil sobre Qwen2.5-Coder-7B | Apache-2.0 | Ollama y Hugging Face (solo empaquetado) |
| Qwen2.5-Coder-7B | 7B | no disponible en esta ficha | Modelo base de código, entrenado por Qwen | Apache-2.0 | Hugging Face y Ollama |
| Alternativas de código de 7B-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras alternativas de la misma categoría no está disponible en la información proporcionada; el único contraste documentado es con su modelo base, del que ThoxCode-8B hereda pesos y licencia y al que añade perfil de sistema y paquete de conocimiento.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora respecto al base proviene de la configuración y del Knowledge Pack, no de nuevos pesos.
- El nombre "8B" no refleja el tamaño real; el modelo base es de clase 7B.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto evaluado de 8.192 tokens; superarlo no está validado por el autor.
- Riesgo de alucinación: el perfil prohíbe inventar APIs y la trampa de topología fabricada fue rechazada, pero no se publican tasas de alucinación sistemáticas.
- Sesgos conocidos: no documentados en la información disponible.
- La ejecución de código, la escritura de archivos fuera del proyecto, las llamadas de red y la ejecución remota requieren autorización del runtime; una recomendación del modelo no concede permiso de ejecución.
- Licencia Apache-2.0 heredada: es necesario conservar el aviso de Qwen; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen titularidad separada.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; tracción comunitaria no demostrada.
- El repositorio no contiene pesos: la reproducibilidad depende de que el tag fijado de Ollama siga disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxCode-8B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Ejecución en Ollama: `ollama run Thox-ai/thoxcode-8b`
- Descarga del empaquetado: `hf download Thox-ai/ThoxCode-8B --local-dir ./ThoxCode-8B`
- Papers, blogs, repositorios o demos adicionales: no disponible en la información proporcionada.

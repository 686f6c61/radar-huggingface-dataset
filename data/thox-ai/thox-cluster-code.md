# Thox-ai/thox-cluster-code

## Resumen

thox-cluster-code es una distribución y configuración del modelo Qwen2.5-Coder-32B-Instruct de Alibaba Cloud, publicada por Thox-ai bajo el paraguas de su ecosistema MeshStack. No se trata de un modelo entrenado desde cero ni de un fine-tuning con pesos modificados: el autor declara explícitamente que THOX no entrenó estos pesos y que las capas de pesos de la distribución Ollama son byte-idénticas a la distribución upstream del proveedor original, verificado mediante SHA-256 en la revisión del 31 de octubre de 2026. El trabajo de THOX se limita a la capa de configuración, clustering (MagStack y MeshStack) y documentación.

El modelo base, Qwen2.5-Coder-32B-Instruct, es un transformer decoder-only especializado en código, con 32 mil millones de parámetros y una ventana de contexto de 128K tokens según la configuración servida (num_ctx 131072). Cubre 92 lenguajes de programación según el registro de Alibaba. La distribución de THOX se empaqueta en formato GGUF con cuantización Q4_K_M, con un tamaño aproximado de 20 GB según el listado de Ollama.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribución más que de un modelo nuevo, y el propio autor ha retirado afirmaciones previas de benchmarks y cifras de ROI por carecer de evaluaciones propias. Para desarrolladores que buscan un modelo de código local con licencia Apache 2.0, el interés real reside en el modelo base Qwen2.5-Coder-32B-Instruct, no en esta reempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (num_ctx 131072 en la configuración Ollama; la cifra de 32K en la etiqueta latest es un artefacto de visualización según el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (etiqueta de idioma del repo); 92 lenguajes de programación según el registro de Alibaba |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribución Ollama); repositorio HF sin pesos (solo model card e imagen) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-32B-Instruct: un transformer decoder-only denso con 32B parámetros, entrenado por Alibaba Cloud sobre un corpus especializado en código que cubre 92 lenguajes de programación. El modelo base incorpora las innovaciones estándar de la familia Qwen2.5, si bien la información proporcionada no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO específicas.

THOX no realizó ningún entrenamiento ni modificación de pesos. Su aportación es la configuración de runtime (num_ctx a 131072), el empaquetado en GGUF Q4_K_M y la integración con su capa de clustering MeshStack/MagStack, que distribuye el modelo entre dispositivos ThoxNova mediante pines pogo magnéticos o conexión inalámbrica. La model card no documenta detalles adicionales sobre el proceso de entrenamiento original más allá de atribuirlo a Alibaba.

## Capacidades

- Generación de código en 92 lenguajes de programación según el registro de Alibaba.
- Análisis y revisión de repositorios de código.
- Asistencia en tareas de infraestructura como código (IaC) y DevOps.
- Asistencia en automatización de pruebas y QA sobre bases de código privadas.
- Generación de texto general (pipeline text-generation).
- Capacidad de ejecución local mediante Ollama.
- Integración con la capa de clustering MeshStack para distribución entre dispositivos (funcionalidad separada del propio download).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Revisión de código en local: el modelo puede analizar repositorios privados sin enviar código a servicios externos, gracias a su despliegue vía Ollama y su ventana de 128K tokens para contexto de repositorio amplio.
- Asistencia a equipos de software en análisis de repositorios: con 32B parámetros y especialización en código, es adecuado para tareas de comprensión y explicación de bases de código existentes.
- Prototipado de infraestructura como código: startups y equipos DevOps pueden generar y revisar manifiestos de Terraform, Kubernetes o similares en local, manteniendo la confidencialidad de la infraestructura.
- Automatización de tests: generación y revisión de casos de prueba sobre bases de código privadas, aprovechando la cuantización Q4_K_M para caber en hardware de consumo.
- Despliegue en clústeres de dispositivos ThoxNova: la integración con MeshStack permite repartir la inferencia entre varios dispositivos conectados magnética o inalámbricamente, útil en entornos de edge computing.
- Entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local, encaja en organizaciones que no pueden usar APIs en la nube por motivos regulatorios o de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor ha retirado explícitamente las afirmaciones previas de competitividad con GPT-4o y las puntuaciones de Aider por carecer de evaluaciones propias, y declara que no se reclama ninguna cifra de benchmark, throughput, latencia, concurrencia, uptime, ahorro de costes o cumplimiento para esta release.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para la cuantización Q4_K_M en GGUF (tamaño del listado de Ollama); se requiere margen adicional para el contexto KV cache, especialmente con ventanas de 128K tokens.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, una GPU con 24 GB o más (RTX 3090, RTX 4090, A100, H100) sería necesaria para cargar el modelo completo en VRAM.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) con la cuantización Q4_K_M, aunque el contexto largo puede requerir offloading a RAM del sistema.
- Opciones de despliegue: Ollama (vía `ollama run Thox-ai/thox-cluster-code`); el autor menciona MeshStack para orquestación distribuida, aunque se distribuye por separado. No se documentan vLLM, llama.cpp directo ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor no reclama cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thox-cluster-code | 32B | 128K | Apache 2.0 | Ollama, HF (solo card) | Reempaquetado de Qwen2.5-Coder-32B-Instruct en GGUF Q4_K_M |
| Qwen2.5-Coder-32B-Instruct | 32B | 128K (según familia Qwen2.5) | Apache 2.0 | HF, Ollama upstream | Modelo base original; pesos idénticos según el autor |
| Alternativas de código de 30B+ | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparativa relevante es contra el propio modelo base: thox-cluster-code no aporta cambios en pesos ni mejoras de rendimiento respecto a Qwen2.5-Coder-32B-Instruct, por lo que la elección entre ambos depende de si se necesita la integración con MeshStack o simplemente el modelo upstream.

## Limitaciones y advertencias

- No es un modelo entrenado ni fine-tuneado: los pesos son idénticos al modelo base de Alibaba, por lo que hereda todos sus sesgos y limitaciones sin mitigación adicional.
- Riesgo de alucinación inherente al modelo base, no evaluado ni documentado por THOX.
- Idioma: la etiqueta del repositorio declara únicamente inglés; no se garantiza soporte de otros idiomas naturales.
- El repositorio de Hugging Face no contiene pesos (tamaño 0.0 GB); solo incluye la model card y una imagen. El build ejecutable está en Ollama.
- La model card ha corregido afirmaciones previas incorrectas (licencia MIT errónea, competitividad con GPT-4o, puntuaciones Aider, cifras de ROI); conviene tratar con cautela cualquier material promocional del ecosistema THOX.
- La funcionalidad MeshStack/MagStack requiere hardware ThoxNova específico o la app MeshStack, distribuida por separado del modelo.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base upstream deben respetarse igualmente.
- Sin datos de benchmarks, latencia ni throughput: no apto para decisiones de producción basadas en rendimiento medido.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-code
- Ollama: https://ollama.com/Thox-ai/thox-cluster-code
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Ecosistema THOX: https://thox.ai

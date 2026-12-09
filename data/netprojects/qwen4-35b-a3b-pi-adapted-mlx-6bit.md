# netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit

## Resumen

Qwen4-35B-A3B-pi-adapted-MLX-6bit es una compilación cuantizada en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Sobre el modelo base se ha fusionado un adaptador denominado "Harness Hub all-effort Pi", que ajusta el comportamiento del modelo para tareas de agente y razonamiento multi-paso. El resultado se ha cuantizado a 6 bits en las proyecciones de atención y se ha empaquetado específicamente para su ejecución en Apple Silicon mediante la librería MLX.

El repositorio, publicado por el usuario netprojects, contiene 43,9 GB de pesos y declara 56.823.261.843 parámetros totales según los safetensors. El pipeline declarado es image-text-to-text, lo que indica que el paquete conserva capacidad de visión en BF16, además de una cabeza MTP (multi-token prediction) también en BF16. La licencia es Apache 2.0.

Es relevante porque ofrece una vía práctica de ejecutar un modelo MoE de gran tamaño en hardware de Apple, algo poco habitual en el ecosistema open source. No obstante, el propio autor advierte que solo se han realizado pruebas de humo (smoke tests) y que no hay benchmarks ni afirmaciones de mejora de rendimiento del adaptador Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabeza MTP y torre de visión |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits uniforme en matrices seleccionadas del lenguaje; visión y cabeza MTP en BF16; tabla n-gram de 4 bits mapeada en memoria por el runner local |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. Sobre él se ha fusionado el adaptador "Harness Hub all-effort Pi": según la model card, las 40 proyecciones de atención se fusionaron en BF16 antes de la cuantización. El paquete final conserva la torre de visión y la cabeza MTP en BF16, mientras que las matrices del modelo de lenguaje se cuantizan a 6 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El adaptador Pi se describe como un ajuste orientado a "all-effort", presumiblemente para tareas de agente, pero la model card no detalla su metodología. Tampoco se especifica la innovación técnica del adaptador más allá de su fusión con el modelo base. El runner local incluye una tabla n-gram de 4 bits mapeada en memoria y desactiva la especulación durante la inferencia.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Llamada a herramientas estructurada (tool calling): la model card confirma que el paquete pasó una prueba de tool call estructurado con continuación de resultado.
- Razonamiento multi-paso y uso como agente, presumiblemente reforzado por el adaptador Pi.
- Decodificación especulativa mediante cabeza MTP (aunque el runner local la desactiva por defecto).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno en un equipo Apple Silicon con suficiente memoria unificada, sin depender de la nube, gracias al formato MLX optimizado para ese hardware.
- Automatización de agentes con tool calling: la prueba de tool call estructurado con continuación de resultado sugiere su uso en pipelines donde el modelo invoca funciones externas y procesa la respuesta, por ejemplo para consultar APIs o bases de datos.
- Análisis de documentos con imagen: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o formularios junto con texto, útil para extracción de información en entornos de escritorio.
- Prototipado e investigación en Apple Silicon: sirve como banco de pruebas para estudiar el comportamiento de un MoE de ~57B parámetros cuantizado a 6 bits en hardware consumer de Apple.
- Generación asistida de código en local: aunque no hay benchmarks que lo confirmen, el modelo base Qwen4 está orientado a tareas de código; el adaptador Pi podría mejorar el razonamiento multi-paso en refactorizaciones.
- Evaluación de adaptadores y cuantizaciones: el repositorio es útil para comparar el efecto del adaptador Pi y de la cuantización a 6 bits frente a otras compilaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Smoke tests only; no benchmarks or claims of improved Pi performance".

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 43,9 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar los pesos con holgura; 48 GB podría ser insuficiente por el overhead del runner y la tabla n-gram.
- GPU recomendadas: Apple Silicon de gama alta (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No está pensado para GPUs NVIDIA ni AMD, ya que usa MLX.
- Cabe en GPU consumer: solo en equipos Apple con memoria unificada suficiente; no en GPUs de escritorio convencionales.
- Opciones de despliegue: MLX con el runner incluido (`run_qwen4.py`) y las dependencias oMLX 0.8.5; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el runner desactiva la especulación, lo que probablemente reduce el throughput respecto a la inferencia con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-MLX-6bit | 56,8B (MoE) | no disponible | Apache 2.0 | Hugging Face, formato MLX | Cuantizado a 6 bits, solo Apple Silicon |
| Qwen4-35B-A3B (base) | ~35B nominales (MoE) | no disponible | Apache 2.0 | Hugging Face | Pesos originales en BF16, mayor huella de memoria |
| Otras compilaciones MLX del mismo modelo base | 56,8B (MoE) | no disponible | Apache 2.0 | Hugging Face | Variantes con distintas cuantizaciones y adaptadores |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se han ejecutado pruebas de humo; no hay benchmarks que respalden calidad o mejoras del adaptador Pi.
- El runner desactiva la especulación y la inferencia MTP no se ha probado, por lo que el rendimiento real puede diferir del esperado.
- El cliente Pi no se ha probado según la model card.
- El paquete está atado a Apple Silicon y a la librería MLX; no es portable a otros entornos sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica publicada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y del adaptador originales.
- La fecha de creación (2026-12-09) y el nombre "Qwen4" deben tratarse con cautela: conviene confirmar la procedencia y autenticidad del paquete antes de confiar en él.

## Enlaces

- [Hugging Face: netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit)
- [Modelo base: harness-hub/Qwen4-35B-A3B-pi-adapted](https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted)
- [Qwen4-35B-A3B (modelo original)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Guía de ejecución de Qwen4](https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md)

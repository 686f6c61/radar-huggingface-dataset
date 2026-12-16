# neronain/gpt-oss-120b-th-sec

## Resumen

`gpt-oss-120b-th-sec` es un ajuste fino mediante QLoRA del modelo `openai/gpt-oss-120b`, desarrollado por el usuario `neronain`. El modelo está especializado como asistente de ciberseguridad en tailandés, orientado exclusivamente a trabajo autorizado: pentesting con permiso, equipos azules (blue team) y educación. Responde en tailandés manteniendo terminología técnica en inglés y conserva la capacidad de llamada a herramientas (tool calling) en formato harmony del modelo base.

El modelo hereda la arquitectura MoE del `gpt-oss-120b` (128 expertos) con una ventana de contexto nativa de 131.072 tokens. La versión v2 (diciembre de 2026) incorpora 158 ejemplos de tool calling en formato harmony que restauran la llamada automática a funciones (`tool_choice: auto`), que se había degradado en la v1. Se distribuye en formato GGUF MXFP4_MOE (~60 GB) listo para servir con llama.cpp.

Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste (una sola DGX Spark GB10 con 128 GB de memoria unificada) sobre un modelo MoE grande, con foco en un nicho concreto (seguridad en tailandés) y con artefactos de entrenamiento reproducibles incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos), modelo base `openai/gpt-oss-120b` |
| Parametros totales | ~117,9 B (según datos de entrenamiento del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantizacion | MXFP4_MOE (GGUF); entrenamiento en 4-bit NF4 (QLoRA) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gpt-oss-120b-th-sec-MXFP4_MOE.gguf`, ~60 GB); checkpoint bf16 (~218 GB safetensors) no publicado |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un transformer de mezcla de expertos con 128 expertos, cargado en 4 bits mediante `unsloth/gpt-oss-120b`. El ajuste se realizó con QLoRA (NF4, LoRA r=16, α=32) apuntando a capas de atención y a los expertos MoE, con 1,07 B de parámetros entrenables sobre 117,9 B totales (0,91 %). El entrenamiento se ejecutó en una única NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada: 2 épocas, 2.074 pasos, learning rate 2e-4 lineal, `adamw_8bit`, `max_seq` 4096 y precisión bf16.

El conjunto de datos consta de ~8.721 ejemplos (8.293 de entrenamiento y 428 de validación), con una composición aproximada del 38 % en tailandés, 34 % de seguridad, 24 % general y 2 % de tool use. La versión v2 añadió 158 ejemplos de llamadas a herramientas en formato harmony (herramienta única, múltiple, encadenada y negativa) que corrigieron la deriva del formato de tool calling respecto al modelo base. La pérdida de entrenamiento pasó de ~16 a ~4 en la v1 y a ~3,8 en la v2. Todos los ejemplos de seguridad están enmarcados en un alcance autorizado y acompañados de detección o mitigación. El repositorio incluye el recetario completo (`train_unsloth_gpt_oss.py`, `build_dataset.py`, `gen_tooluse.py`, `validate_tooluse.py`) y los datos semilla.

## Capacidades

- Generación de texto y razonamiento en tailandés, manteniendo terminología técnica en inglés.
- Conocimiento de seguridad ofensiva y defensiva dentro de un marco autorizado: explicación de vulnerabilidades, remediación, mapeo a MITRE ATT&CK, PTES y OWASP.
- Tool calling y function calling en formato harmony, validado en modos `auto` y `required` (requiere servir con `--jinja`).
- Soporte para agentes y razonamiento multi-paso heredado del modelo base.
- Redacción de informes de pentesting, modelado de amenazas y guías de hardening.
- Modo de razonamiento: recomienda `max_tokens` de 8.000 o superior para evitar respuestas vacías.
- Capacidades multilingües limitadas a tailandés e inglés.
- Sin visión: el GGUF es solo texto.

## Casos de uso

- Asistente de seguridad en tailandés para equipos azules: el modelo explica detecciones, endurecimiento de sistemas y respuesta a incidentes en tailandés con terminología técnica en inglés, aprovechando el ajuste específico en seguridad y su contexto de 131.072 tokens para analizar logs extensos.
- Redacción de informes de pentesting: genera hallazgos estructurados con severidad, evidencia y remediación a partir de notas de pruebas autorizadas, manteniendo el formato metodológico PTES/OWASP.
- Formación y concienciación en ciberseguridad: responde preguntas de alumnos en tailandés sobre metodologías y conceptos defensivos, con ejemplos enmarcados en alcance autorizado.
- Agente de análisis con tool calling: integrado en un pipeline que consulta fuentes de inteligencia de amenazas o bases de vulnerabilidades mediante function calling en modo `auto`, encadenando varias llamadas para correlacionar hallazgos.
- Modelado de amenazas: a partir de una descripción de arquitectura, el modelo enumera superficies de ataque y controles mitigantes, útil en fases de diseño seguro.
- Automatización de triaje en un SOC: clasifica alertas y sugiere pasos de investigación en tailandés, con contexto largo para incluir el histórico de incidentes relevantes.
- Educación en respuesta a incidentes: genera guiones de tabletop exercises y procedimientos de contención adaptados a normativa tailandesa (Computer Crime Act, PDPA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~70 GB de memoria libre (GPU o memoria unificada) para el GGUF MXFP4_MOE de ~60 GB con contexto completo.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB unificados) para el entrenamiento; para inferencia, GPU con al menos 70-80 GB (A100 80 GB, H100, o configuraciones multi-GPU).
- No cabe en GPU de consumo doméstico estándar (RTX 4090 con 24 GB no es suficiente para el GGUF MXFP4_MOE completo).
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte CUDA y gpt-oss, flash-attention activado, `--jinja` para el template harmony y `--n-gpu-layers 999`. El endpoint es compatible con la API de OpenAI en `http://localhost:8011/v1`. El autor menciona disponibilidad del checkpoint bf16 bajo petición para servir con vLLM/NVFP4.
- Latencia y throughput: no disponibles. El autor indica que el tool calling se validó en un build de llama.cpp con `peg-native` estricto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b-th-sec | ~117,9 B (MoE) | 131.072 | Seguridad autorizada en tailandés + tool calling | Apache 2.0 | GGUF MXFP4_MOE (~60 GB) en HF |
| openai/gpt-oss-120b | ~117,9 B (MoE) | 131.072 | Uso general | Apache 2.0 | Pesos completos en HF |
| Ajustes QLoRA comunitarios de gpt-oss | variable | 131.072 (heredado) | Diversas | Apache 2.0 (heredada) | GGUF en HF |

El modelo se diferencia del base por el ajuste en tailandés y seguridad, pero hereda sus limitaciones y capacidades generales. Frente a otros ajustes comunitarios, destaca por incluir el recetario de entrenamiento y datos semilla reproducibles, así como por la corrección explícita del tool calling en la v2.

## Limitaciones y advertencias

- Es un modelo de razonamiento: con `max_tokens` bajo puede devolver contenido vacío; se recomienda 8.000 o más.
- Puede alucinar detalles de CVE y versiones concretas; el autor recomienda verificar los hallazgos antes de actuar.
- Cobertura en tailandés y seguridad más fuerte en los dominios ajustados; fuera de ellos el rendimiento depende del modelo base.
- Restricción de uso: el modelo está ajustado para trabajo autorizado y defensivo. No debe usarse para intrusiones sin autorización ni para generar malware, C2 o kits de phishing funcionales.
- El usuario es responsable de cumplir la legislación aplicable (por ejemplo, la Computer Crime Act y la PDPA de Tailandia) y de obtener autorización escrita antes de probar cualquier sistema.
- Sin capacidades de visión (GGUF solo texto).
- El checkpoint bf16 completo (~218 GB) no está publicado; solo se ofrece bajo petición, lo que limita el reentrenamiento y el despliegue con vLLM/NVFP4 sin contacto con el autor.
- El recuento de parámetros no está verificado por la plataforma.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones de uso responsable descritas por el autor no son cláusulas legales de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/neronain/gpt-oss-120b-th-sec
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de entrenamiento Unsloth para gpt-oss: https://huggingface.co/unsloth/gpt-oss-120b
- llama.cpp: https://github.com/ggml-org/llama.cpp

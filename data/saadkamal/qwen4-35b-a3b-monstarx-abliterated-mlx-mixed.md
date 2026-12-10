# saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed

## Resumen

Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed es una version "abliterated" (con el comportamiento de rechazo eliminado) del modelo Qwen4-35B-A3B, publicada por el usuario saadkamal bajo el paraguas de su proyecto MonstarX Studio. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen, del que se han editado directamente 105 matrices de pesos para proyectar fuera un subespacio de rechazo, sin fine-tuning adicional. La distribucion se hace en formato MLX, pensada exclusivamente para Macs con Apple Silicon.

La particularidad de esta build es su esquema de cuantizacion mixta: el grueso de los pesos esta en 4 bits, mientras que las 105 matrices editadas se conservan en 8 bits para preservar la fidelidad de la edicion. El repositorio ocupa 37,0 GB y los safetensors declaran 55.964.637.075 parametros totales, un dato que no cuadra con el nombre "35B-A3B" del modelo base y que conviene tratar con cautela (ver limitaciones). La licencia declarada es Apache 2.0.

El interes de esta ficha es doble: por un lado, documenta una tecnica de abliteration aplicada a un MoE moderno con capacidad de vision (pipeline image-text-to-text); por otro, ilustra el ecosistema emergente de herramientas para ejecutar modelos locales en Apple Silicon. No hay descargas ni likes registrados en el momento de la consulta, y no se han publicado resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con soporte de vision (image-text-to-text) |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre del modelo base indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con 105 matrices editadas a 8 bits (esquema mixto) |
| Idiomas soportados | no disponible (la app MonstarX Studio menciona 26 idiomas, no el modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no hay GGUF en el repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos de Qwen. Esta build no reentrena el modelo: aplica abliteration, una tecnica descrita en el paper arXiv:2406.11717 que consiste en identificar una direccion o subespacio en el espacio de activaciones asociado al comportamiento de rechazo y proyectar los pesos ortogonalmente a ese subespacio. En este caso se editaron 105 matrices directamente, y todo lo que queda fuera de la edicion permanece identico al modelo original. No hubo RLHF, DPO ni fine-tuning posterior.

La innovacion tecnica de esta version concreta es la cuantizacion mixta: las matrices editadas se almacenan a 8 bits para no degradar la precision de la edicion, mientras que el resto del modelo va a 4 bits, lo que reduce el peso total a 37,0 GB. El modelo conserva la capacidad multimodal del base (pipeline image-text-to-text) y el modo de razonamiento con etiquetas think, configurable mediante `reasoning_effort` (xhigh, high, low, off) o `enable_thinking`. El soporte de Qwen4 MoE en mlx-lm seguia en un pull request en el momento de la publicacion; mlx-vlm 0.8.3 o superior lo soporta para texto e imagenes.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking configurable en cuatro niveles de esfuerzo.
- Procesamiento de imagenes y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Respuestas a solicitudes que el modelo original rechaza, incluida la generacion de contenido danino (efecto directo de la abliteration).
- Integracion con API local compatible con OpenAI a traves de MonstarX Studio.
- Ejecucion en LM Studio, mlx-vlm y mlx-lm (este ultimo via pull request).
- Capacidades multilingues: no confirmadas para el modelo; la app asociada declara 26 idiomas.
- Tool calling y uso como agente: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado de como la abliteration altera la distribucion de rechazos, comparando respuestas con el base original en un entorno aislado.
- Procesamiento de imagenes en local en Mac: con mlx-vlm se pueden lanzar tareas de descripcion o VQA sobre fotos sin enviar datos a la nube, aprovechando la privacidad de la inferencia local.
- Prototipado de asistentes conversacionales en Apple Silicon: MonstarX Studio permite cargar el modelo con un clic y exponer una API compatible con OpenAI para conectar otras apps del Mac.
- Evaluacion de cuantizacion mixta: util para medir el impacto de mantener ciertas matrices a 8 bits frente a una cuantizacion uniforme a 4 bits en un MoE.
- Generacion de contenido creativo sin restricciones de rechazo: escritura de ficcion o guiones donde el modelo base podria negarse a tratar temas sensibles, siempre con revision humana.
- Docencia y demostraciones de tecnicas de edicion de pesos: el repo documenta el proceso de abliteration y sirve como material practico para cursos de mecanistica interpretability.
- Pruebas de robustez de filtros: equipos de seguridad pueden usar el modelo para generar casos adversarios y entrenar clasificadores de contenido danino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 37,0 GB; se recomienda un Mac con 64 GB de memoria unificada. Con 48 GB el ajuste es "muy justo" segun el autor.
- GPU: exclusivamente Apple Silicon (M-series). No hay build para CUDA ni ROCm en este repositorio.
- GPU de consumo: no aplica; el formato MLX no se ejecuta en RTX 4090 ni similares sin conversion previa a otro formato.
- Despliegue: MonstarX Studio (app de escritorio macOS), LM Studio, mlx-vlm (texto e imagenes), mlx-lm (solo texto, via pull request 2141). Ollama y llama.cpp no son compatibles porque el repo no incluye GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | safetensors | Apache 2.0 | Modelo original con rechazos intactos |
| Esta build (abliterated MLX) | 55,96B declarados en safetensors | no disponible | MLX 4/8 bits mixto | Apache 2.0 | Solo Apple Silicon, sin benchmarks |
| Alternativas abliterated de la comunidad | no disponible | no disponible | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

La comparacion directa con otras builds abliterated o con el base original en terminos de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- El modelo responde a solicitudes que el original rechaza, incluidas peticiones daninas; el autor advierte explicitamente de la responsabilidad del usuario.
- No hay benchmarks publicados, por lo que se desconoce la degradacion real causada por la abliteration frente al base.
- Discrepancia de parametros: los safetensors declaran 55,96B mientras el nombre indica 35B-A3B; conviene verificar el recuento real antes de dimensionar hardware.
- Solo funciona en Apple Silicon con MLX; no hay GGUF ni pesos para CUDA, lo que limita su uso en servidores convencionales.
- El soporte de Qwen4 MoE en mlx-lm depende de un pull request no fusionado en el momento de la publicacion.
- El modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad; tratar como experimental.
- La licencia Apache 2.0 permite uso comercial, pero la eliminacion de rechazos puede incumplir politicas de plataformas o legislacion sobre contenido danino.
- Riesgo de alucinacion no cuantificado; al ser una edicion directa de pesos sin reentrenamiento, se heredan los sesgos del base.
- Idiomas soportados no confirmados para el modelo (los 26 idiomas son de la app, no del modelo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- MonstarX Studio en GitHub: https://github.com/saadkamal/monstarx-studio
- Descarga de MonstarX Studio: https://github.com/saadkamal/monstarx-studio/releases/latest/download/MonstarX-Studio-mac-arm64.dmg
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- mlx-lm (pull request 2141): https://github.com/ml-explore/mlx-lm/pull/2141
- Perfil del autor en X: https://x.com/saadkamal

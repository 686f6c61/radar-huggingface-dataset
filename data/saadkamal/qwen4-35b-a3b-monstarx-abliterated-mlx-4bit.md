# saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit

## Resumen

Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el desarrollador saadkamal bajo el paraguas de su proyecto MonstarX Studio. El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, y esta version concreta ha sido convertida al formato MLX de Apple y cuantizada a 4 bits para su ejecucion en Macs con silicio de Apple.

La particularidad tecnica principal es la abliteration: en lugar de un fine-tuning, se proyecta un subespacio de rechazo fuera de los pesos del modelo, de modo que el comportamiento de negativa ante ciertas peticiones se elimina sin reentrenar. Todo lo que queda fuera de esa edicion permanece identico al modelo original. El resultado es un modelo capaz de responder a peticiones que el original rechaza, incluidas algunas daninas, lo que traslada toda la responsabilidad de uso al operador.

El interes actual de esta ficha es doble: por un lado, documenta una tecnica de modificacion de pesos (abliteration) cada vez mas extendida en la comunidad open source; por otro, muestra el estado del ecosistema de inferencia local en Apple Silicon, con soporte para vision (pipeline image-text-to-text), razonamiento configurable y una API local compatible con OpenAI. El repositorio pesa 32,1 GB y los pesos declarados en safetensors suman 55.964.637.075 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (configurable en la app; el valor maximo no se especifica) |
| Tipos de cuantizacion | 4 bits (MLX); el repositorio solo distribuye la variante 4-bit |
| Idiomas soportados | 26 idiomas (segun la model card, via la app MonstarX Studio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no incluye GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: el nombre sugiere 35B parametros totales con aproximadamente 3B activos por token, aunque los safetensors del repositorio declaran 55.964.637.075 parametros totales, una discrepancia que no se aclara en la informacion disponible. Esta version concreta no ha sido reentrenada: la model card indica explicitamente que "no hubo fine-tuning; los pesos se editaron directamente" mediante abliteration, una tecnica que proyecta un subespacio de rechazo fuera de los pesos (referencia arXiv:2406.11717).

El proceso de abliteration consiste en identificar las direcciones en el espacio de activaciones asociadas a la negativa a responder y restarlas de las matrices de pesos correspondientes. La model card menciona una tabla de versiones con columnas como "capas editadas", "senal de rechazo restante" y "ruido de redondeo anadido", lo que indica que se compararon distintas variantes del proceso. La cuantizacion a 4 bits se aplica despues, en formato MLX, y el autor advierte que el ruido de redondeo introduce diferencias respecto al modelo de referencia. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" configurable en cuatro niveles de esfuerzo: `xhigh`, `high`, `low` y `off` (etiquetas think gestionadas por la plantilla de chat).
- Procesamiento de imagenes: el pipeline declarado es image-text-to-text, con ejemplos de descripcion de imagenes mediante mlx-vlm.
- Soporte de 26 idiomas segun la model card.
- Respuestas a peticiones que el modelo original rechaza, incluida la generacion de contenido potencialmente danino (efecto directo de la abliteration).
- API local compatible con OpenAI para integrar el modelo en otras aplicaciones del Mac.
- Carga conjunta de modelo base y adaptador (funcionalidad de la app MonstarX Studio, no del modelo en si).

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B original permite estudiar que comportamientos dependen del subespacio de rechazo y como afecta la edicion a otras capacidades.
- Evaluacion de tecnicas de abliteration: el repositorio documenta variantes con distinto numero de capas editadas y senal de rechazo residual, lo que sirve como material de referencia para reproducir el metodo.
- Inferencia local privada en Mac: con 32,1 GB de pesos y una recomendacion de 48 GB de memoria, un Mac Studio o MacBook Pro de gama alta puede ejecutar el modelo sin enviar datos a la nube, util para prototipos con datos sensibles.
- Descripcion y analisis de imagenes en local: el pipeline image-text-to-text permite procesar fotografias con mlx-vlm sin conexion externa.
- Desarrollo de aplicaciones de escritorio con API local: la API compatible con OpenAI que expone MonstarX Studio permite conectar herramientas propias al modelo cargado, incluido el adaptador.
- Experimentacion con razonamiento configurable: ajustar el esfuerzo de razonamiento (`xhigh` a `off`) para medir el coste en latencia y tokens frente a la calidad en tareas de distinta dificultad.
- Generacion de contenido sin restricciones en entornos controlados de investigacion creativa o red teaming, asumiendo la responsabilidad de uso que advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 32,1 GB; el autor recomienda un Mac con 48 GB de memoria o mas.
- Hardware objetivo: Macs con silicio de Apple (Apple Silicon). El formato MLX no se ejecuta en GPU NVIDIA ni AMD de forma nativa.
- Cabe en consumer hardware de Apple: MacBook Pro con M-series Max o Ultra de 48 GB o mas, Mac Studio con memoria unificada suficiente.
- No es compatible con Ollama ni llama.cpp tal cual: esos motores cargan GGUF y este repositorio no incluye GGUF.
- Opciones de despliegue: MonstarX Studio (app de escritorio, MIT), LM Studio (versiones recientes), mlx-vlm 0.8.3 o superior para texto e imagen, y mlx-lm con el PR 2141 para soporte de la arquitectura Qwen4 MoE.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit | 55.964.637.075 totales (activos no disponibles) | no disponible | safetensors MLX 4-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nombre (activos ~3B) | no disponible | safetensors | Apache 2.0 | Modelo original con rechazos intactos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion |

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo: el modelo responde a peticiones que el original deniega, incluidas peticiones daninas. El autor advierte explicitamente que la responsabilidad de uso recae en el operador.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; al ser una edicion directa de pesos sin reentrenamiento, las tasas de alucinacion deberian ser similares a las del base, pero no hay datos.
- La cuantizacion a 4 bits introduce ruido de redondeo que puede degradar la calidad respecto al modelo de referencia; el autor lo reconoce en su tabla de versiones.
- Solo funciona en Apple Silicon con MLX: no hay GGUF, por lo que queda fuera de Ollama, llama.cpp y despliegues en GPU NVIDIA.
- El soporte de Qwen4 MoE en mlx-lm esta aun en un pull request, lo que implica riesgo de incompatibilidades o cambios en el motor.
- Los idiomas declarados (26) no se detallan; no hay evaluacion por idioma disponible.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso; conviene revisar las politicas de la plataforma de destino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- MonstarX Studio en GitHub: https://github.com/saadkamal/monstarx-studio
- Descarga de MonstarX Studio para Mac: https://github.com/saadkamal/monstarx-studio/releases/latest/download/MonstarX-Studio-mac-arm64.dmg
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- mlx-lm (PR de soporte Qwen4 MoE): https://github.com/ml-explore/mlx-lm/pull/2141
- Perfil del autor en X: https://x.com/saadkamal

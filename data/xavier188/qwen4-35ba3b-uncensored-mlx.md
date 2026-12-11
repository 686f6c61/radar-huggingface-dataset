# xavier188/Qwen4-35BA3B-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-Uncensored-MLX es una compilación cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicado por el usuario xavier188. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, y capacidades multimodales de entrada de texto e imagen. Esta versión concreta elimina el comportamiento de rechazo (refusal) mediante ablación de pesos, de modo que las peticiones que el modelo original declinaría suelen responderse de forma directa.

El artefacto está pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm, con pesos empaquetados a 4 bits afines con grupo de 64 y un promedio de 4,594 bits por peso. El repositorio ocupa 32,2 GB y contiene siete ficheros safetensors de 29,9 GiB en total, además de tokenizador, procesador y código del modelo copiados del checkpoint bfloat16 original. La torre de visión se mantiene en bfloat16 y no se cuantiza, mientras que la cabeza MTP (multi-token prediction) se descarta por no formar parte del camino de inferencia de MLX.

Su relevancia actual radica en dos factores: por un lado, permite ejecutar un modelo MoE multimodal de gran tamaño en equipos de consumo con memoria unificada de 32 GB o más; por otro, ilustra el ecosistema de variantes "uncensored" que eliminan la alineación de seguridad, con las implicaciones éticas y legales que ello conlleva. La licencia declarada es Apache 2.0, aunque el propio autor advierte de que no debe exponerse públicamente sin moderación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atención lineal y atención completa, hyper-connection mixers y tablas de embeddings n-gram PLE |
| Parametros totales | 55.964.637.075 (según safetensors; nominal 35B A3B) |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín, grupo de 64; excepciones a 8 bits en puertas de router (`mlp.gate`) y puerta de experto compartido (`shared_expert_gate`); torre de visión en bfloat16 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 7 shards), 29,9 GiB; promedio 4,594 bits/peso |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento por token, que combina capas de atención lineal y atención completa, además de módulos de mezcla tipo hyper-connection. Incluye una torre de visión de 27 capas para entrada de imagen y texto, y una cabeza MTP (multi-token prediction) orientada a decodificación especulativa que esta compilación MLX descarta. Las tablas de embeddings n-gram PLE del modelo base suman 38,2 GiB en precisión original y siguen siendo el grueso del artefacto tras la cuantización.

La cuantización se realizó con `mlx_vlm.convert` (mlx-vlm 0.8.4 / mlx 0.32.5) aplicando pesos afines de 4 bits con grupo de 64, con excepciones a 8 bits en las puertas de enrutamiento para preservar la estabilidad del MoE. La torre de visión se mantiene en bfloat16 por decisión del pipeline (el predicado de cuantización de mlx-vlm omite módulos multimodales). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La eliminación de rechazos se realizó por ablación de pesos, no por fine-tuning supervisado, según indica la model card.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (image-text-to-text); la torre de visión va incluida en los mismos pesos, sin fichero mmproj separado.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría, al haberse ablacionado el comportamiento de rechazo.
- Capacidades de código y matemáticas heredadas del modelo base (no se detallan métricas concretas en la información disponible).
- No se documenta soporte explícito de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso en la model card.
- Idiomas: inglés declarado; no se confirma cobertura multilingüe amplia.
- Servidor compatible con OpenAI a través de `mlx_vlm.server`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación de rechazos comparando respuestas con el modelo base, en un entorno controlado y sin exposición pública.
- Evaluación de robustez de filtros: sirve como generador adversario para probar sistemas de moderación de entrada y salida en pipelines propios.
- Procesamiento de documentos con imagen en local: al aceptar imagen y texto y ejecutarse en Apple Silicon, permite extraer y resumir contenido de capturas o páginas escaneadas sin enviar datos a la nube.
- Asistente personal offline: con 32 GB de memoria unificada arranca y mantiene contextos moderados, útil para borradores, resúmenes y preguntas técnicas en equipos Mac.
- Generación de texto creativo sin filtros: para guiones, ficción o material editorial donde el autor controla el contenido y asume la revisión posterior.
- Desarrollo y pruebas de aplicaciones mlx-vlm: sirve como referencia para validar integraciones con `mlx_vlm.generate`, `chat` y `server` en flujos de CI o demos locales.
- Análisis de imágenes técnicas: la torre de visión en bfloat16 permite describir diagramas o gráficos en entornos de investigación sin conexión.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Rechazos sobre 104 prompts (modelo fuente) | 4 / 104 |
| Consistencia del tokenizador | Idéntico token a token con la fuente (5 pruebas mixtas CN/EN); tokenizador rápido y lento también idénticos |
| Número de tensores de pesos | 3263 (fuente: 1466; la cuantización divide cada peso en peso/escalas/sesgos) |
| Módulos cuantizados tras carga | 645 QuantizedLinear + 120 QuantizedSwitchLinear + 129 QuantizedEmbedding |

Como referencia de la familia, la model card cita GGUF con 3–6 rechazos sobre 104 y W8A8 int8 con 5 sobre 104. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 29,9 GiB; hay que sumar caché KV y activaciones.
- 32 GB de memoria unificada: funciona, conviene mantener el contexto moderado.
- 48–64 GB: uso cómodo, contextos largos viables.
- 128 GB o más: sin restricciones prácticas.
- GPU: orientado a Apple Silicon (serie M); no está pensado para A100, H100 ni RTX 4090, ya que MLX no soporta CUDA.
- Despliegue: `mlx_vlm.generate`, `mlx_vlm.chat` y `mlx_vlm.server` (servidor compatible con OpenAI en el puerto indicado); requiere mlx-vlm y mlx actualizados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX (este) | 55,96B totales, ~3B activos | No disponible | MLX safetensors 4-bit | Apache 2.0 | Sin alineación de seguridad; solo Apple Silicon |
| Qwen4-35B-A3B-Uncensored (GGUF) | Mismos pesos base | No disponible | GGUF (Q4_K_M 33,6 GiB) | Apache 2.0 | Para llama.cpp; incluye capas MTP |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible | Safetensors bf16 | Apache 2.0 | Con alineación de seguridad original |
| Variante W8A8 int8 de la familia | Mismos pesos base | No disponible | Int8 | Apache 2.0 | 5 rechazos sobre 104 |

## Limitaciones y advertencias

- Sin alineación de seguridad: los pesos han sido ablacionados para eliminar rechazos; el modelo responderá con frecuencia a peticiones ilegales, peligrosas o explícitas sin advertir de riesgos.
- No exponerlo públicamente: el autor desaconseja servirlo como API pública, bot de atención al cliente o producto dirigido a menores sin moderación de entrada y salida y controles de acceso.
- Riesgo de alucinación: menos rechazos no implica mayor precisión; hay que verificar los hechos generados.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: la longitud máxima no se documenta; en máquinas de 32 GB conviene limitarla.
- Tokenizador: al llamar a `load()` directamente, mlx-vlm fuerza `trust_remote_code=True` y el tokenizador lento provoca un fallo (`Qwen4Tokenizer has no attribute stopping_criteria`); los entry points de CLI no se ven afectados. Se recomienda `trust_remote_code=False` en la API Python.
- Decodificación especulativa: la cabeza MTP se ha eliminado, por lo que no está disponible en esta compilación.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de alineación traslada toda la responsabilidad legal y ética al desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GGUF complementaria: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored
- Fuente en ModelScope: https://modelscope.cn/models/zonqio/Qwen4-35B-A3B-Uncen-MLX
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm

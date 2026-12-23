# Xylolabs/LemonDecider-4B-preview-MLX-4bit

## Resumen

LemonDecider-4B-preview-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX, `group_size=64`, cuantizacion afin) del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No es un modelo generativo de chat: es un clasificador de decisiones que responde preguntas tipadas sobre un texto o un estado JSON y devuelve probabilidades calibradas, en una sola pasada hacia delante. El backbone original es Qwen3.5-4B en configuracion hibrida (atencion lineal mas atencion completa periodica) con una cabeza de lectura lineal sobre el ultimo estado oculto.

La relevancia practica esta en el empaquetado: el repo pesa 2,53 GB (4,81 bits efectivos por peso) e incluye un runtime MLX autonomo (`lemondecider_mlx.py`) que no requiere PyTorch, pensado para equipos Apple Silicon con 8-16 GB de memoria unificada. El modelo procesa hasta 262.144 tokens por pregunta (plantilla incluida) y admite entre 1 y 255 opciones por pregunta, lo que permite evaluar varias decisiones sobre el mismo estado sin truncar la entrada.

La licencia es Apache 2.0 para los pesos del backbone y MIT para el protocolo de decision. Existen variantes hermanas en 6 y 8 bits del mismo autor para quienes necesiten mayor fidelidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal + atencion completa periodica) con cabeza de decision lineal |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | 4-bit MLX, `group_size=64`, afin (4,81 bpw efectivos); variantes 6-bit y 8-bit disponibles |
| Idiomas soportados | No disponible (la evaluacion del autor cubre EN, ZH y KO) |
| Licencia | Apache 2.0 (pesos backbone) y MIT (protocolo de decision) |
| Formato de pesos | safetensors (MLX), 2,53 GB |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en variante hibrida: capas con atencion lineal combinadas con capas de atencion completa periodica, con atencion no causal sobre las capas de atencion completa y SDPA como implementacion. Sobre el estado oculto final del ultimo token no de relleno se aplica una cabeza de lectura lineal que proyecta hasta 255 opciones. La precision original es BF16 con post-procesado de probabilidades en FP32.

El modelo responde a tres tipos de pregunta: `choice` (objeto de 1 a 255 opciones con nombre, devuelve probabilidades, opcion seleccionada y confianza en [0, 1]), `noul` (probabilidad de respuesta afirmativa) y `score` (lista ordenada de 2 a 255 descripciones, devuelve el nivel esperado con base cero y su distribucion). Cada pregunta se renderiza con el protocolo incluido y se responde de forma independiente; si una peticion excede el limite de contexto se lanza un error en lugar de truncar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion MLX se aplico sobre el checkpoint `7f64d78cc66e` del modelo base.

## Capacidades

- Clasificacion de decisiones tipada sobre texto libre o estado JSON estructurado.
- Preguntas de eleccion multiple con hasta 255 opciones y probabilidades calibradas.
- Preguntas booleanas con probabilidad de afirmacion (`noul`).
- Preguntas ordinales con distribucion sobre niveles ordenados.
- Evaluacion de hasta 256 preguntas nombradas sobre el mismo estado, cada una con visibilidad completa del estado.
- Procesamiento de entradas de hasta 262.144 tokens sin truncado silencioso.
- Capacidad multilingue observada en la evaluacion del autor (ingles, chino y coreano); el conjunto completo de idiomas soportados no esta documentado.
- No genera texto de respuesta ni mantiene bucles de conversacion: es un clasificador en una sola pasada.
- No soporta imagenes ni video; solo texto y JSON estructurado.
- No se documenta soporte de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Enrutado de tickets de atencion al cliente: el modelo recibe el texto del ticket como `state` y responde preguntas `choice` sobre intencion (reembolso, logistica, cuenta) y `score` sobre urgencia, devolviendo probabilidades utilizables para asignar cola o prioridad sin generar texto.
- Moderacion y triaje de contenido: con preguntas `noul` del tipo "el texto contiene una amenaza" se obtiene una probabilidad calibrada que puede umbralizarse en un pipeline de moderacion, con coste de una sola pasada por documento.
- Extraccion de atributos de formularios JSON: el modelo acepta el objeto JSON completo como `state` y responde preguntas tipadas sobre campos concretos, lo que evita construir prompts generativos y reduce el riesgo de salida mal formada.
- Clasificacion de documentos largos: gracias a los 262.144 tokens de contexto por pregunta, contratos o informes extensos pueden evaluarse sin trocear, lanzando un error explicito si se supera el limite en lugar de perder contenido.
- Evaluacion de calidad en pipelines de datos: preguntas `score` con niveles ordenados ("bajo", "medio", "alto") permiten puntuar lotes de textos de forma consistente y comparar distribuciones entre versiones del dataset.
- Despliegue local en portatiles Apple Silicon: el paquete de 2,53 GB con runtime MLX sin PyTorch cabe en 8-16 GB de memoria unificada, lo que permite ejecutar clasificacion sensible en local sin enviar datos a la nube.
- Sistemas de decision con multiples criterios: hasta 256 preguntas nombradas sobre el mismo estado permiten evaluar simultaneamente intencion, sentimiento, urgencia y cumplimiento normativo en una unica carga del modelo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a PyTorch BF16 sobre 75 peticiones de decision retenidas en EN/ZH/KO mas `example.json`:

| Variante | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00% (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00% (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00% (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas por idioma y las lineas base estan referenciadas en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio, pero sus valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: 2,53 GB de pesos en 4-bit; el autor indica que el archivo `model.safetensors` esta pensado para Apple Silicon con 8-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) con MLX; no se documenta soporte para GPU NVIDIA en esta variante MLX concreta.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 8 GB o mas de memoria unificada.
- Opciones de despliegue: runtime MLX autonomo incluido (`lemondecider_mlx.py`) con `mlx>=0.24`, `numpy`, `tokenizers<1`, `jinja2` y `huggingface_hub`; el modelo base documenta un cargador PyTorch (`LemonDeciderForDecisionClassification` con `trust_remote_code=True`) y ejecucion con `--device cuda:0`, pero esa ruta corresponde al paquete original, no a esta cuantizacion MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs LemonDecider-4B-preview MLX 4-bit | 4B (no verificado) | 262.144 tokens | MLX safetensors, 2,53 GB | Apache 2.0 + MIT | Hugging Face, 269 descargas |
| Xylolabs LemonDecider-4B-preview MLX 6-bit | 4B (no verificado) | 262.144 tokens | MLX safetensors, 3,42 GB | Apache 2.0 + MIT | Hugging Face |
| Xylolabs LemonDecider-4B-preview MLX 8-bit | 4B (no verificado) | 262.144 tokens | MLX safetensors, 4,47 GB | Apache 2.0 + MIT | Hugging Face |
| inclusionAI/LemonDecider-4B-preview | 4B (no verificado) | 262.144 tokens | PyTorch BF16 | Apache 2.0 + MIT | Hugging Face |

Las tres variantes cuantizadas mantienen el 100% de acuerdo top-1 en la evaluacion del autor; la diferencia esta en el tamano y en la divergencia KL (0,005883 en 4-bit frente a 0,000076 en 8-bit). No se dispone de comparacion con modelos de clasificacion de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: reducido por diseno, ya que el modelo no genera texto libre sino distribuciones sobre opciones predefinidas; aun asi, las probabilidades pueden estar mal calibradas fuera de los idiomas evaluados (EN, ZH, KO).
- Limitaciones de contexto: las peticiones que superan los 262.144 tokens lanzan un error en lugar de truncarse, lo que exige gestionar ese caso en produccion.
- Limitaciones de idioma: el conjunto completo de idiomas soportados no esta documentado; la evaluacion de fidelidad solo cubre ingles, chino y coreano.
- Restricciones de licencia: Apache 2.0 para los pesos del backbone y MIT para el protocolo de decision, ambas permisivas para uso comercial; debe conservarse el archivo `NOTICE` del modelo base.
- Caveats de produccion: el runtime incluido aplica la plantilla de chat y la temperatura; el autor advierte explicitamente de no anadir una plantilla de chat ni dividir probabilidades por temperatura por cuenta propia. El recuento de parametros de 4B proviene del nombre del modelo y no esta verificado. No hay soporte de imagenes, video, tool calling ni generacion de texto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-4bit/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Metricas detalladas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

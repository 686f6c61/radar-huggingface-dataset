# Xylolabs/LemonDecider-4B-preview-MLX-6bit

## Resumen

LemonDecider-4B-preview-MLX-6bit es una cuantización en 6 bits (MLX, `group_size=64`, afin) del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs para ejecución nativa en Apple Silicon mediante la librería MLX. No es un modelo generativo: es un clasificador de decisiones que, ante un estado textual o JSON, devuelve probabilidades calibradas sobre opciones de elección, una probabilidad afirmativa (`noul`) o una puntuación ordinal, todo en un único pase hacia delante y sin bucle de chat.

El modelo base deriva de un backbone Qwen3.5-4B híbrido (atención lineal más atención completa periódica) al que se añade una cabeza lineal de lectura sobre el último estado oculto, con capacidad para hasta 255 opciones y una ventana de 262.144 tokens por pregunta. La versión MLX elimina los tensores visuales no usados (0,67 GB) porque el modelo es solo texto, y ofrece un runtime autónomo (`lemondecider_mlx.py`) que no requiere PyTorch.

Su relevancia práctica está en el despliegue local en portátiles y equipos Apple Silicon de 16 GB de memoria unificada: con 3,42 GB de pesos y una coincidencia top-1 del 100 % frente al BF16 de referencia en 75 peticiones de evaluación, permite clasificación y enrutado de decisiones en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B híbrido (atención lineal + atención completa periódica) con cabeza lineal de decisión |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 6-bit, affine, `group_size=64` (6,51 bpw efectivos); builds hermanos de 8-bit y 4-bit |
| Idiomas soportados | No disponibles oficialmente; la evaluación de precisión cubre EN, ZH y KO |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decisión MIT |
| Formato de pesos | safetensors (MLX), 3,42 GB |
| Libreria | mlx (>=0.24), numpy, tokenizers, jinja2 |
| Pipeline | text-classification |
| Modalidades | Solo texto y JSON estructurado; sin imagen ni vídeo |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de la familia Qwen3.5-4B que combina capas de atención lineal con capas de atención completa periódica. Sobre el último token no relleno del estado oculto final se aplica una cabeza lineal de lectura que produce, en un solo pase, distribuciones sobre hasta 255 opciones etiquetadas. Las capas de atención completa usan atención no causal con SDPA, y el postprocesado de probabilidades se realiza en FP32 aunque los pesos estén en BF16.

El protocolo de decisión admite tres tipos de pregunta: `choice` (opciones con nombre, devuelve probabilidades, opción seleccionada y confianza en [0,1]), `noul` (probabilidad de respuesta afirmativa) y `score` (lista ordenada de 2 a 255 descripciones, devuelve nivel esperado y su distribución). Cada pregunta ve el estado completo y se responde de forma independiente; si una petición excede el límite de contexto se lanza un error en lugar de truncar. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización MLX 6-bit se aplica con `group_size=64` en formato affine y omite los tensores `backbone.visual.*` (0,67 GB) al ser un modelo solo texto. El runtime incluido (`lemondecider_mlx.py`) es autónomo y no depende de PyTorch.

## Capacidades

- Clasificación de decisiones tipada sobre texto libre o estado JSON estructurado.
- Preguntas de elección (`choice`) con hasta 255 opciones y confianza calibrada.
- Preguntas booleanas (`noul`) con probabilidad afirmativa.
- Puntuación ordinal (`score`) con distribución sobre niveles ordenados.
- Hasta 256 preguntas nombradas por petición, cada una con visibilidad del estado completo.
- Contexto de 262.144 tokens por pregunta, sin truncado silencioso.
- Procesamiento en un único pase hacia delante: sin generación de texto ni bucle conversacional.
- Multilingüe según la evaluación disponible (inglés, chino y coreano); otros idiomas no verificados.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de tickets de soporte: clasificar cada ticket en categorías (reembolso, logística, cuenta) con `choice` y usar la confianza para escalar a revisión humana los casos por debajo de un umbral.
- Moderación y detección de incidencias: usar preguntas `noul` para verificar condiciones como "¿el cliente indica daño en el producto?" sobre el texto completo del caso.
- Priorización de colas: aplicar `score` ordinal sobre niveles de urgencia para ordenar tareas de atención al cliente o incidencias internas.
- Extracción de decisiones sobre estado JSON: evaluar objetos JSON de pedidos, contratos o formularios con preguntas tipadas sin necesidad de generar texto.
- Clasificación de documentos largos: aprovechar la ventana de 262.144 tokens para decidir sobre contratos o informes completos sin fragmentar el contenido.
- Inferencia local en portátil Apple Silicon: ejecutar el clasificador en un Mac de 16 GB de memoria unificada mediante MLX, sin GPU dedicada ni PyTorch, para prototipos y pipelines offline.
- Enrutado en pipelines de datos: integrar el CLI (`model.py --input example.json`) que emite un objeto JSON por stdout para clasificar lotes en procesos automatizados.

## Benchmarks y rendimiento

Evaluación frente a PyTorch BF16 sobre 75 peticiones de decisión retenidas en EN/ZH/KO más `example.json`:

| Cuantización | Tamaño | KL de decisión | Coincidencia top-1 | PCC de logits válidos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,42 GB de pesos; el autor recomienda Apple Silicon con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con MLX; el modelo base se ejecuta con `--device cuda:0` o `auto` en el runtime PyTorch original.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 16 GB; no hay datos de ejecución en GPU NVIDIA de consumo para esta build MLX.
- Opciones de despliegue: MLX (>=0.24) con el runtime incluido `lemondecider_mlx.py`; el modelo base usa `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-6bit | No disponible | 262.144 tokens | KL 0,000278; top-1 100 % vs BF16 | Apache 2.0 (pesos) / MIT (protocolo) | Hugging Face, MLX |
| LemonDecider-4B-preview-MLX-8bit | No disponible | 262.144 tokens | KL 0,000076; top-1 100 % | Apache 2.0 / MIT | Hugging Face, MLX |
| LemonDecider-4B-preview-MLX-4bit | No disponible | 262.144 tokens | KL 0,005883; top-1 100 % | Apache 2.0 / MIT | Hugging Face, MLX |
| inclusionAI/LemonDecider-4B-preview (BF16) | No disponible | 262.144 tokens | Referencia BF16 | Apache 2.0 / MIT | Hugging Face |

No se dispone de comparativas con modelos de clasificación de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo devuelve probabilidades y etiquetas.
- Solo texto y JSON: no procesa imágenes, vídeo ni audio.
- Idiomas verificados limitados a EN, ZH y KO; el rendimiento en castellano no está documentado.
- Riesgo de alucinación de etiquetas: la salida se restringe a las opciones o niveles definidos por el usuario, pero la calibración de la confianza puede degradarse fuera de la distribución de entrenamiento.
- Sesgos del backbone Qwen3.5-4B no evaluados en esta ficha; pueden propagarse a las decisiones clasificadas.
- Si una petición excede los 262.144 tokens se lanza un error en lugar de truncar: hay que gestionar el tamaño de entrada en producción.
- No se debe añadir plantilla de chat ni dividir probabilidades por temperatura manualmente; el runtime incluido aplica renderizado y temperatura.
- La build MLX está pensada para Apple Silicon; en otras plataformas hay que usar el modelo base en PyTorch.
- Restricciones de licencia: pesos Apache 2.0 y protocolo MIT, pero conviene revisar el fichero NOTICE del modelo base para obligaciones de atribución.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse requisitos de memoria a partir de él.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Build MLX 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Repositorio de assets y cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

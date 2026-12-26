# Xylolabs/LemonDecider-4B-preview-MLX-4bit

## Resumen

LemonDecider-4B-preview en su variante MLX-4bit es una cuantización de 4 bits del modelo de decisión `inclusionAI/LemonDecider-4B-preview`, publicada por Xylolabs el 7 de diciembre de 2026. No es un modelo generativo al uso: resuelve preguntas de decisión tipadas sobre un texto o un estado JSON, devolviendo probabilidades calibradas sobre opciones, una probabilidad afirmativa (`noul`) o una puntuación ordinal, en una sola pasada hacia delante y sin bucle de chat.

El modelo base se construye sobre un backbone híbrido Qwen3.5-4B (atención lineal combinada con atención completa periódica) al que se añade una cabeza de decisión lineal sobre el último estado oculto, con capacidad para hasta 255 opciones y una ventana de 262.144 tokens por pregunta. Es relevante ahora porque propone una alternativa determinista y verificable a la generación de texto para tareas de clasificación y enrutado dentro de agentes y pipelines, con soporte nativo de Apple Silicon vía MLX y sin dependencia de PyTorch.

La cuantización 4-bit (grupo de 64, afin) reduce el checkpoint a 2,53 GB (4,81 bits efectivos por peso), lo que permite ejecutarlo en equipos Apple Silicon con 8-16 GB de memoria unificada manteniendo un 100 % de acuerdo top-1 frente al modelo BF16 en las 75 peticiones de evaluación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B híbrido (atención lineal + atención completa periódica) con cabeza de decisión lineal sobre el último estado oculto |
| Parámetros totales | 4B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); sin truncado silencioso |
| Tipos de cuantización | MLX 4-bit, grupo de 64, afin; builds hermanos en 6-bit y 8-bit |
| Idiomas soportados | No disponible (la evaluación de precisión cubre EN/ZH/KO) |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decisión MIT |
| Formato de pesos | safetensors (MLX), 2,53 GB, 4,81 bits efectivos por peso |

## Arquitectura y entrenamiento

El backbone es el Qwen3.5-4B en su variante híbrida: capas de atención lineal intercaladas con capas de atención completa periódica, con atención completa no causal implementada mediante SDPA. Sobre la representación del último token no de relleno se aplica una cabeza lineal de lectura (*linear readout*) que emite logits para hasta 255 opciones. La precisión de los pesos es BF16 y el postprocesado de probabilidades se realiza en FP32 con el runtime incluido (`lemondecider_mlx.py`), que no requiere PyTorch.

Las preguntas se renderizan con el protocolo empaquetado (plantilla de chat y temperatura aplicadas por el propio runtime, no por el usuario) y cada una se responde de forma independiente viendo el estado completo. El protocolo admite tres tipos de pregunta: `choice` (1-255 opciones con nombre, devuelve probabilidades, opción seleccionada y confianza en [0, 1]), `noul` (probabilidad de respuesta afirmativa) y `score` (lista ordenada de 2-255 niveles, devuelve el nivel esperado y su distribución). No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto y de estado JSON con probabilidades calibradas por opción.
- Preguntas de decisión tipadas: elección múltiple (`choice`), sí/no con probabilidad (`noul`) y puntuación ordinal (`score`).
- Hasta 256 preguntas nombradas por petición, cada una con visibilidad del estado completo.
- Razonamiento sobre contextos largos: hasta 262.144 tokens por pregunta, con error explícito al superar el límite en lugar de truncar.
- Procesamiento de entradas en cadena, lista o JSON estructurado.
- Salida sin texto generado: no hay bucle de chat ni generación autorregresiva.
- Capacidad multilingüe: la evaluación del autor cubre inglés, chino y coreano; no se declara una lista oficial de idiomas.
- Modo de ejecución standalone en MLX para Apple Silicon, sin PyTorch.
- No dispone de vision, audio, tool calling ni razonamiento multi-paso propios.

## Casos de uso

- Enrutado de intenciones en atención al cliente: con el tipo `choice` y criterios como «reembolso», «envío» o «cuenta», el modelo asigna probabilidades calibradas a cada intención en una sola pasada, lo que permite derivar la conversación a la cola adecuada y usar la confianza como umbral de escalado humano.
- Clasificación de tickets y correos a gran escala: el tipo `score` con niveles ordenados («baja», «media», «alta») cubre la asignación de prioridad y criticidad sin generar texto, con salida determinista y fácil de auditar.
- Validación de estado en agentes y pipelines JSON: el modelo recibe un estado estructurado y responde preguntas booleanas (`noul`) como «¿el pedido está dañado?» o «¿el pago está confirmado?», lo que sirve como guardarraíl determinista antes de ejecutar una acción.
- Evaluación de calidad y cumplimiento sobre documentos largos: la ventana de 262.144 tokens permite hacer preguntas de verificación sobre contratos o informes completos sin troceado ni truncado silencioso.
- Moderación y detección de contenido: con preguntas `noul` sobre criterios definidos por el equipo, el modelo actúa como clasificador configurable sin necesidad de entrenamiento adicional.
- Investigación sobre cuantización y calibración: el repo publica curvas de divergencia KL y acuerdo top-1 frente a tamaño del checkpoint (4/6/8 bits), lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de la cuantización en modelos de decisión.
- Despliegue local en portátiles Apple Silicon: con 2,53 GB de checkpoint y soporte MLX nativo, es viable ejecutar clasificación sensible en local, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Evaluación del autor frente a PyTorch BF16 sobre 75 peticiones de decisión reservadas (EN/ZH/KO) más `example.json`:

| Variante | Tamaño | Divergencia KL de decisión | Acuerdo top-1 | PCC de logits válidos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

Las métricas por idioma y las líneas base están en `BENCHMARKS.md` y `accuracy-by-size.csv`, que no se han podido consultar en la información disponible. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,53 GB de checkpoint en cuantización 4-bit; el autor lo recomienda para Apple Silicon con 8-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M) con MLX >= 0.24; el runtime incluido es específico de MLX, por lo que no se describe soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama de entrada con 8 GB de memoria unificada; no hay dato para GPUs de consumo NVIDIA.
- Opciones de despliegue: runtime standalone `lemondecider_mlx.py` con `mlx>=0.24`, `numpy`, `tokenizers<1`, `jinja2` y `huggingface_hub`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser una única pasada hacia delante por pregunta y no existir decodificación autorregresiva, el coste está dominado por el prellenado del contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs LemonDecider-4B-preview-MLX-4bit | 4B (no verificado) | 262.144 tokens | Probabilidades de opción / noul / score | Apache 2.0 (backbone), MIT (protocolo) | Hugging Face, MLX |
| Xylolabs LemonDecider-4B-preview-MLX-6bit | 4B (no verificado) | 262.144 tokens | Igual, con menor pérdida de precisión (KL 0,000278) | Apache 2.0 / MIT | Hugging Face, MLX, 3,42 GB |
| Xylolabs LemonDecider-4B-preview-MLX-8bit | 4B (no verificado) | 262.144 tokens | Igual, prácticamente idéntico a BF16 (KL 0,000076) | Apache 2.0 / MIT | Hugging Face, MLX, 4,47 GB |
| inclusionAI/LemonDecider-4B-preview (base) | 4B (no verificado) | 262.144 tokens | Igual, en BF16 | Apache 2.0 | Hugging Face, PyTorch |

No se dispone de alternativas de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no sirve para tareas conversacionales, resumen libre ni completado de código; cualquier uso que espere una respuesta en lenguaje natural requiere un modelo adicional.
- No admite imágenes ni vídeo; solo texto y JSON estructurado.
- El recuento de parámetros de 4B proviene del identificador del modelo y no está verificado por el autor del repo.
- La evaluación de precisión se limita a 75 peticiones reservadas en EN/ZH/KO más tres ejemplos, una muestra reducida; el rendimiento en otros dominios o idiomas no está validado.
- Las métricas publicadas miden la fidelidad de la cuantización respecto al BF16 del mismo modelo, no la calidad del modelo base frente a otros clasificadores.
- La cuantización 4-bit introduce una divergencia KL de 0,005883 frente al BF16, unas 77 veces superior a la de la variante de 8 bits; en aplicaciones sensibles a la calibración conviene usar 8-bit.
- El runtime es MLX y depende de `custom_code` (carga con código remoto en el caso de PyTorch), lo que exige revisar el código antes de ejecutarlo en entornos de producción.
- No se debe añadir plantilla de chat ni dividir probabilidades por temperatura manualmente: el protocolo empaquetado ya lo aplica.
- No se especifican sesgos conocidos; al tratarse de un clasificador, hereda los sesgos del backbone y de los criterios definidos por el usuario.
- Riesgo de alucinación no aplicable en el sentido habitual al no generar texto, pero las probabilidades pueden estar mal calibradas fuera de distribución.
- Licencia Apache 2.0 en los pesos y MIT en el protocolo; no se documentan restricciones adicionales para uso comercial, aunque conviene consultar el fichero `NOTICE` del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-4bit/
- MLX (ml-explore): https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

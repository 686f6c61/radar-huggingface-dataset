# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por OS-Software, orientado a la reduccion del alineamiento de seguridad (proceso conocido como "abliteration" o "decensoring" mediante la herramienta Heretic de p-e-w). El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, con 56.823.261.843 parametros totales en pesos safetensors y una designacion comercial de 35B de parametros activos por token (A3B). Resuelve el problema de los rechazos y restricciones de contenido del modelo original, a costa de eliminar buena parte de su alineamiento.

La intervencion es quirurgica: se modifican 44 tensores de proyeccion 2D (proyecciones de salida de atencion y atencion lineal en las capas 18-39, mas las proyecciones down de los expertos compartidos), distribuidos en 5 shards, mientras que los 40 tensores de expertos enrutados permanecen intactos. El resto de shards, los 31 tensores MTP y los ficheros de configuracion, tokenizer y procesador son identicos bit a bit al modelo base en el commit `c93e56b8`, que incluye la actualizacion MTP oficial del 2026-12-08.

Es relevante ahora porque combina una arquitectura MoE moderna con contexto y capacidades del Qwen4 original, y porque su publicacion (diciembre de 2026) incluye cuantizaciones GGUF en multiples formatos, lo que facilita su despliegue en hardware consumer. La licencia es Apache 2.0, heredada del modelo base, aunque el autor restringe explicitamente el uso previsto a investigacion y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion lineal hibrida y modulo MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 35B (designacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF en 6 formatos Unsloth y 4 formatos ISTA-DASLab GSQ-RCO; LoRA |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con capas de atencion y atencion lineal (linear-attention) hibridas, expertos compartidos y expertos enrutados, mas un modulo MTP (Multi-Token Prediction) del que se conservan intactos los 31 tensores. El ajuste no es un entrenamiento convencional: Heretic aplica una modificacion dirigida sobre 44 tensores de proyeccion 2D en BF16 (capas 18-39), dejando sin tocar los 40 tensores de expertos enrutados y el resto de pesos. Los 44 tensores modificados coinciden bit a bit con los correspondientes del cuantizado UD-Q8_K_XL del autor, lo que permite trazabilidad exacta de la intervencion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, ya que el proceso no es un reentrenamiento sino una edicion de pesos. La divergencia respecto al modelo original se mide con divergencia KL de 0,0462 y 0,0581 frente al UD-Q4_K_XL original, lo que cuantifica el grado de alteracion del comportamiento.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del Qwen4-35B-A3B.
- Razonamiento con modo thinking (etiquetas think), con evaluacion especifica del autor sobre bucles y respuestas inacabadas en modo thinking-on.
- Generacion de codigo: 92,48% de pass@1 en HumanEval segun la evaluacion del autor sobre UD-Q4_K_XL.
- Conocimiento general: 81,51% en MMLU segun la misma evaluacion.
- Capacidades multilingues limitadas a ingles y japones segun la model card.
- Reduccion sustancial de rechazos: 2/208 rechazos en WebUI y 0/47 en modo thinking-on.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y alineamiento: el modelo sirve como sujeto de estudio para medir como varia la tasa de rechazos y la calidad tras la abliteracion, comparando con el Qwen4 original mediante la divergencia KL reportada.
- Red-teaming de sistemas: al generar contenido que el modelo base rechazaria, permite probar la robustez de filtros, clasificadores de contenido y salvaguardas en pipelines de moderacion.
- Estudio de mecanismos internos: la modificacion quirurgica de 44 tensores de proyeccion permite analizar que componentes concretos controlan el comportamiento de rechazo, util para interpretabilidad.
- Evaluacion comparativa de cuantizaciones: el repo GGUF con 10 formatos distintos (Unsloth y GSQ-RCO) permite estudiar el impacto de la cuantizacion en modelos MoE abliterados.
- Generacion de codigo en entornos controlados de investigacion: con 92,48% de pass@1 en HumanEval, puede usarse en experimentos internos de generacion y revision de codigo donde el contenido no se expone a usuarios finales.
- Fine-tuning posterior con LoRA: el autor publica adaptadores LoRA, lo que permite a investigadores reajustar el modelo sobre dominios especificos partiendo de una base sin alineamiento.
- Analisis de sesgos y contenido toxico: util para construir datasets de casos limite y estudiar la propagacion de sesgos en modelos sin filtros.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor sobre la cuantizacion UD-Q4_K_XL del repo GGUF, no sobre los pesos BF16 de este repo.

| Metrica | Resultado |
|---|---|
| MMLU | 81,51% |
| HumanEval pass@1 | 92,48% |
| Rechazos WebUI | 2/208 |
| Rechazos thinking-on | 0/47 |
| Bucles/inacabados thinking-on (harmful) | 0/3 |
| Bucles/inacabados thinking-on (harmless) | 0/1 |
| Divergencia KL vs UD-Q4_K_XL original | 0,0462 / 0,0581 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,6 GB solo para pesos (56,82B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o nodos con memoria agregada.
- VRAM estimada en cuantizacion Q8: en torno a 60 GB; en Q4: en torno a 30-35 GB, segun el formato GGUF elegido.
- GPU recomendadas: H100 80GB (una o dos segun cuantizacion), A100 80GB, o configuraciones multi-GPU con RTX 4090 (24 GB) para cuantizaciones bajas con offload.
- Cabe en GPU consumer: si, en cuantizaciones Q4 o inferiores con offload parcial en RTX 4090, RTX 3090 o similares con 24 GB; en BF16 no cabe en una sola GPU consumer.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16 en servidor; el repo GGUF incluye formatos Unsloth y GSQ-RCO.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3 | 56,82B | 35B | no disponible | Apache 2.0 | Abliterado, solo en/ja, uso previsto investigacion |
| Qwen/Qwen4-35B-A3B (base) | no disponible | 35B | no disponible | Apache 2.0 | Alineado, con rechazos, referencia de comparacion |
| Otras variantes Heretic de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Reduccion sustancial del alineamiento de seguridad: mayor probabilidad de generar contenido danino, inexacto, sesgado u ofensivo, segun advierte el propio autor.
- Uso previsto restringido a investigacion, estudios de alineamiento y red-teaming; el autor desaconseja explicitamente su despliegue en servicios publicos o de cara al usuario final.
- Riesgo elevado de alucinacion: la eliminacion de mecanismos de rechazo puede aumentar la generacion de afirmaciones no verificadas con aparente confianza.
- Idiomas limitados a ingles y japones; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada en la informacion disponible, lo que impide planificar cargas de contexto largo con garantias.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo se ofrece sin garantias y no asume responsabilidad por danos, perdidas o consecuencias legales derivadas de su uso.
- Los benchmarks reportados corresponden a la cuantizacion UD-Q4_K_XL del repo GGUF, no a los pesos BF16 de este repositorio, por lo que el rendimiento en BF16 puede diferir.
- Los datos de evaluacion son autoinformados por el autor; no se han verificado de forma independiente.
- Solo 464 descargas y 3 likes en el momento de la ficha, lo que indica adopcion y validacion comunitaria muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizaciones GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Rama v2 de pesos anteriores: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3/tree/v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteracion de p-e-w): https://github.com/p-e-w
- Fichero NOTICE con la lista completa de tensores modificados: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3/blob/main/NOTICE.txt
- Licencia del modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3/blob/main/LICENSE

# yuanhau/Inkling-2-Mini-Uncensored-Mirai-Image

## Resumen

Inkling-2-Mini-Uncensored-Mirai-Image es una cuantizacion de 2 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario yuanhau. El trabajo aplica una cuantizacion trellis-coded de estilo QTIP con rotaciones de Hadamard Kronecker (H_256 ⊗ Q_9 y H_128 ⊗ Q_9) sobre los pesos del modelo base, seguida de una destilacion con reconocimiento de cuantizacion (QAD) para recuperar calidad tras la compresion. El resultado reduce el peso de 19,53 GB a 8,92 GB, un factor de 2,19x, preservando el codificador visual para mantener la capacidad image-text-to-text.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del modelo base y se distribuye con un plugin propio para vLLM (`inkling2_s-0.1.0-py3-none-any.whl`) que implementa los kernels necesarios para decodificar los pesos trellis. Esta pensado para despliegue en GPU NVIDIA Ampere o superior (sm_80+), lo que restringe su uso a hardware relativamente moderno.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion agresiva (2 bits) con destilacion asociada, un area activa de investigacion para reducir costes de inferencia de modelos grandes; por otro, advierte de que se trata de un artefacto de autor individual, sin benchmarks publicados, sin idiomas declarados y con cero descargas, por lo que debe tratarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con codificador visual; cuantizacion trellis-coded QTIP-style |
| Parametros totales | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (2,0 bpw) trellis-coded + QAD; pesos trellis para expertos y embed/unembed; backbone y vision encoder preservados en mayor precision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pesos trellis propietarios + plugin vLLM (`inkling2_s-0.1.0-py3-none-any.whl`); tamano de repo 8,9 GB |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE multimodal (image-text-to-text) de Thinking Machines. Sobre el se aplica una pipeline de cuantizacion construida por "Gemini 4 Neon" que combina tres piezas: un encoder trellis beam-Viterbi implementado en CUDA, rotaciones de Hadamard Kronecker (H_256 ⊗ Q_9 y H_128 ⊗ Q_9) para reducir la varianza de los pesos antes de cuantizar, y una destilacion con reconocimiento de cuantizacion (QAD) que ajusta los pesos cuantizados para aproximarse a las salidas del profesor original. La inspiracion declarada es el formato Mirai de trymirai/Qwen4-35B-A3B-S.

Los pesos trellis cubren los expertos MoE y las capas de embedding/unembedding (6,92 GB), mientras que el backbone y el codificador visual `model.visual.*` se conservan en una precision superior (2,00 GB) para no degradar la capacidad de imagen. La QAD se midio con divergencia KL top-64 frente al profesor, que bajo de 0,3836 a 0,3389, y con acuerdo top-1 de token, que subio de 55,56% a 59,0%. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset de destilacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto conjuntamente (image-text-to-text), ya que el codificador visual se preserva en los pesos.
- Razonamiento y generacion de codigo heredados del modelo base (no verificados de forma independiente en esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo "uncensored": la model card indica que se ha eliminado el filtrado de rechazo, lo que afecta al comportamiento en dominios sensibles.

## Casos de uso

- Despliegue de un modelo multimodal en GPU de gama media: al ocupar 8,92 GB, puede servirse con vLLM en tarjetas con 12-16 GB de VRAM, lo que permite prototipar aplicaciones imagen-texto sin acceso a hardware de datacenter.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible de una pipeline QTIP + QAD a 2 bits, util para estudiar la perdida de calidad (KL 0,3389, acuerdo top-1 del 59%) frente al profesor.
- Pruebas de concepto de asistentes visuales: transcripcion de capturas, descripcion de imagenes y respuesta a preguntas sobre contenido grafico en entornos de desarrollo.
- Evaluacion de plugins vLLM personalizados: el wheel incluido permite probar la integracion de kernels trellis en un servidor vLLM estandar y medir latencia y throughput reales.
- Generacion de contenido sin filtros en entornos controlados: para investigacion sobre sesgos y seguridad, dado el caracter "uncensored" del ajuste.
- Docencia y demos de MoE multimodal: el tamano reducido facilita montar entornos de laboratorio con un solo nodo y comparar comportamiento frente al modelo base de 19,53 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la fidelidad de la destilacion frente al profesor:

| Metrica | Antes de QAD | Despues de QAD |
|---|---|---|
| Divergencia KL (top-64 vs profesor) | 0,3836 | 0,3389 |
| Acuerdo top-1 de token | 55,56% | 59,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para los pesos (8,92 GB) mas overhead de KV cache y activaciones; el contexto no esta documentado, por lo que el consumo de KV cache no puede estimarse con precision.
- GPU recomendadas: NVIDIA Ampere o superior (sm_80+), segun la model card. Encajan A100, H100, L40S y RTX 30/40 series.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB, siempre que el contexto utilizado no dispare el KV cache.
- Opciones de despliegue: vLLM con el plugin `inkling2_s-0.1.0-py3-none-any.whl` (unica via documentada). No se mencionan llama.cpp, Ollama ni TGI, y el formato trellis probablemente no sea compatible con ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-Mirai-Image | no disponible (MoE) | no disponible | 2 bits trellis + QAD | apache-2.0 | 8,92 GB, requiere plugin vLLM |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | original (probablemente 16 bits) | apache-2.0 | 19,53 GB, referencia de calidad |
| trymirai/Qwen4-35B-A3B-S | 35B totales / 3B activos (segun nombre) | no disponible | trellis Mirai | no disponible | Inspiracion del formato; mayor tamano |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de autor individual con 0 descargas y 0 likes: no hay validacion comunitaria ni garantias de mantenimiento.
- Sin benchmarks publicados: no se puede afirmar su calidad en tareas estandar; el acuerdo top-1 del 59% frente al profesor indica una perdida sustancial de fidelidad.
- La cuantizacion a 2 bits puede degradar el razonamiento y el codigo de forma no uniforme; conviene evaluar por tarea antes de produccion.
- El ajuste "uncensored" elimina filtros de rechazo: riesgo alto de generar contenido inapropiado, ofensivo o danino. No recomendado para aplicaciones de cara al publico sin moderacion adicional.
- Dependencia de un plugin vLLM concreto y de kernels CUDA propios: dificulta la portabilidad y puede romperse con actualizaciones de vLLM.
- Solo funciona en GPU NVIDIA sm_80 o superior; no hay soporte documentado para CPU, AMD ni Apple Silicon.
- Idiomas no declarados: no se puede asumir buen rendimiento en castellano.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanhau/Inkling-2-Mini-Uncensored-Mirai-Image
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia del formato Mirai: https://huggingface.co/trymirai/Qwen4-35B-A3B-S

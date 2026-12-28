# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de generacion de texto de tipo hibrido creado por el usuario reaperdoesntknow (Convergent Intelligence LLC, division de investigacion), que fusiona a nivel de pesos Gemma-3 (1B) y Qwen-3 (0.6B) sin usar adaptadores. La arquitectura combina el cuerpo y los bloques MLP de Gemma-3 con los mecanismos de atencion y la cabeza de Qwen, proyectados y alineados al tamano oculto de Gemma. Posteriormente se somete a un ajuste supervisado (SFT) orientado a razonamiento paso a paso, y esta variante "redux" anade una fusion adicional con Qwen3-0.6B y escalado de RoPE basado en Yarn con ratio 1:1 respecto a `max_position_embeddings`.

El modelo parte de `reaperdoesntknow/Qemma-sft` como checkpoint base y se entrena con conjuntos de datos de razonamiento e instrucciones como OpenO1-SFT, alpaca-cleaned y un subconjunto STEM de razonamiento. Es relevante como experimento de investigacion sobre fusion de pesos entre modelos de arquitecturas distintas (Gemma y Qwen) y sobre tecnicas de interpretacion como el marco Discrepancy Calculus, aunque su alcance practico es limitado: usa solo ingles, tiene una licencia no estandar (OSL-3.0) y no publica benchmarks.

Con 12 GB de tamano de repositorio y alrededor de 1B de parametros, el modelo esta pensado para investigacion, ajuste adicional y experimentacion en entornos con recursos moderados, no para produccion en escenarios criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion estilo Qwen reagrupada a 4 cabezas de 256 |
| Parametros totales | no disponible (aprox. 1B segun fusion de Gemma-3 1B y Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (usa Yarn RoPE scaling con ratio 1:1 sobre `max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en el repo; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | osl-3.0 |
| Formato de pesos | safetensors (formato estandar de Transformers/PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido a nivel de pesos: toma el cuerpo y los bloques MLP de Gemma-3 (1B) con 26 capas, dimension oculta de 1152 y MLP de 6912, e incorpora mecanismos de atencion de estilo Qwen reagrupados en 4 cabezas de 256 dimensiones. La cabeza y la atencion provienen de Qwen3-0.6B, proyectadas y alineadas al tamano oculto de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. Esta variante redux anade una segunda fusion con Qwen3-0.6B y escalado de RoPE mediante Yarn con ratio 1:1 respecto a `max_position_embeddings`.

El entrenamiento se realizo con TRL 0.25.0 y Transformers 4.57.1 sobre PyTorch 2.8.0. El procedimiento documentado incluye aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre OpenO1-SFT, 128 pasos de SFT con un dataset STEM de razonamiento (Jackrong/gpt-oss-120b-reasoning-STEM-5K) y 256 pasos de SFT sobre OpenO1-SFT. No se documenta uso de RLHF ni DPO. El autor enmarca el desarrollo en el marco teorico Discrepancy Calculus (DISC), una aproximacion de teoria de la medida para analizar la brecha entre el comportamiento esperado y observado del modelo durante el entrenamiento.

## Capacidades

- Generacion de texto en ingles con plantilla de chat de Gemma-3.
- Razonamiento paso a paso (stepwise reasoning) gracias al SFT sobre datos de tipo razonamiento (OpenO1-SFT y dataset STEM).
- Seguimiento de instrucciones basicas derivado del ajuste con datos estilo Alpaca.
- Capacidad de analisis y asistencia en codigo y matematicas, segun el uso previsto declarado por el autor.
- Soporte base para ajuste adicional (SFT/RLHF), ya que se distribuye en formato Transformers compatible con TRL.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre fusion de pesos entre arquitecturas: el modelo sirve como caso de estudio reproducible para analizar como se comporta un hibrido Gemma-3/Qwen3 tras la fusion a nivel de pesos y el escalado RoPE con Yarn.
- Experimentacion academica con tecnicas de interpretacion: al estar enmarcado en el marco Discrepancy Calculus, es adecuado para estudiar singularidades de entrenamiento, conjuntos de salto y transferencia de conocimiento entre modelos.
- Generacion de texto en ingles de proposito general: puede usarse en prototipos de generacion de texto conversacional en ingles con la plantilla de chat de Gemma-3.
- Punto de partida para SFT adicional: su compatibilidad con TRL y Transformers permite continuar el ajuste supervisado en dominios especificos antes de evaluar en tareas de razonamiento.
- Asistencia en problemas STEM basicos: el entrenamiento con un dataset STEM de razonamiento lo hace util como banco de pruebas en tareas matematicas y cientificas de complejidad baja, siempre con validacion humana.
- Evaluacion comparativa de tokenizadores y arquitecturas: al usar el tokenizador de Gemma-3 con atencion de Qwen, permite estudiar el impacto del tokenizador y de la atencion en el rendimiento de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con aproximadamente 1B de parametros, la inferencia en bfloat16 requiere del orden de 2-3 GB de VRAM, y en cuantizacion de 4 bits podria bajar a aproximadamente 1 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en bfloat16 (no confirmado oficialmente).
- Opciones de despliegue: Transformers (codigo de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; no se documentan pesos GGUF ni integracion con Ollama o llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-redux | aprox. 1B (hibrido Gemma-3 1B + Qwen3-0.6B) | no disponible | sin benchmarks publicados | osl-3.0 | Hugging Face (2.251 descargas) |
| Gemma-3 1B | 1B | no disponible en la informacion proporcionada | no disponible | licencia Gemma | Hugging Face |
| Qwen3-0.6B | 0.6B | no disponible en la informacion proporcionada | no disponible | licencia Qwen | Hugging Face |

La comparativa se limita a los modelos de origen, ya que no se dispone de datos de benchmarks ni de contexto para establecer una comparacion cuantitativa. Qemma-redux se distingue por ser una fusion experimental sin adaptadores y por su licencia OSL-3.0, distinta de las licencias de los modelos originales.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion reconocido explicitamente por el autor.
- No debe usarse en decisiones criticas de seguridad, medicas, legales o financieras, segun la propia model card.
- Licencia OSL-3.0: es una licencia no estandar; conviene revisar sus terminos antes de cualquier uso comercial, ya que las condiciones de atribucion y redistribucion no son equivalentes a las de licencias permisivas habituales.
- Al ser una fusion de pesos entre dos arquitecturas distintas, el comportamiento puede ser inestable y no esta validado con benchmarks publicos.
- El escalado de RoPE con Yarn no documenta la longitud de contexto efectiva resultante.
- El modelo se enmarca en un marco teorico propio del autor (Discrepancy Calculus) cuyas afirmaciones no han sido validadas de forma independiente.
- No se documentan pesos cuantizados ni formatos GGUF, lo que limita su despliegue en entornos sin Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor (Convergent Intelligence LLC): https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Datasets utilizados: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT, https://huggingface.co/datasets/yahma/alpaca-cleaned, https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K

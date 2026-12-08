# Ruurd/BYOD-Gemma-2-9B

## Resumen

BYOD-Gemma-2-9B es un modelo de lenguaje de difusión discreta enmascarada (masked discrete diffusion) obtenido mediante la conversión del modelo autorregresivo google/gemma-2-9b-it. Lo desarrolla el investigador Ruurd (Ruurd Kuiper) y se publica como adaptador LoRA (librería PEFT) que, una vez fusionado con el modelo base, da lugar a un modelo con el mismo número de parámetros que el original (9B). La conversión se realiza con el método BYOD (Build Your Own DLM), descrito en el paper arXiv:2610.41574, cuyo objetivo es abaratar y simplificar el paso de modelos autorregresivos ya entrenados a modelos de difusión de lenguaje sin reentrenar desde cero.

El interés del modelo es metodológico: demuestra que un transformer causal de 9B puede adaptarse a denoising bidireccional entrenando únicamente adaptadores LoRA de rango 1024 sobre las proyecciones query y value. En lugar de generar token a token, el modelo predice en paralelo las posiciones enmascaradas de la respuesta y las refina iterativamente en varios pasos de denoising. Esto abre la puerta a decodificación no autorregresiva, generación paralela y control de calidad por pasos sobre un modelo base ampliamente conocido.

Se trata de un artefacto de investigación con 36 descargas y 1 like en el momento de la consulta, publicado en septiembre de 2026 y actualizado en noviembre de 2026. No es una variante cuantizada: el repositorio contiene el checkpoint `best` exacto del experimento `gemma-2-9b-mask`, y su uso previsto no es `generate()` causal estándar, sino el sampler bidireccional de la librería `lad-generic`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 2) adaptado a difusión discreta enmascarada; adaptador LoRA sobre proyecciones query y value |
| Parametros totales | 9B (heredados de google/gemma-2-9b-it; el adaptador añade parámetros temporales que desaparecen al fusionar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa `block_length=128` y `max_new_tokens=128`) |
| Tipos de cuantizacion | El repo contiene pesos sin cuantizar; el loader de `lad-generic` admite `quantization="none"` (otras opciones no documentadas en la información disponible) |
| Idiomas soportados | no disponible (hereda los del modelo base, no declarados en la model card) |
| Licencia | gemma (términos de Google Gemma; sujeto además a los del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-9b-it, un transformer decoder-only de 9B parámetros, y lo convierte en un modelo de difusión discreta enmascarada. La adaptación consiste en entrenar adaptadores LoRA de rango 1024 sobre las proyecciones query y value para permitir denoising bidireccional: el modelo recibe una secuencia con posiciones enmascaradas (token `MASK`) y predice todas las posiciones de respuesta en paralelo, refinándolas a lo largo de varios pasos. La configuración del run registra un máximo de 25.000 actualizaciones del optimizador; los detalles exactos están en `resolved_config.json`, incluido en el repositorio.

La innovación principal es el propio método BYOD: convertir un modelo autorregresivo ya entrenado en un diffusion language model (DLM) sin entrenamiento desde cero, con un coste de adaptación limitado y reversible. Al fusionar el adaptador con el modelo base tras el entrenamiento, el recuento de parámetros vuelve al del original, de modo que el incremento de parámetros es temporal. La inferencia no usa el `generate()` causal estándar, sino un sampler bidireccional con parámetros como `num_steps`, `noise_level`, `temperature`, `top_k`, `confidence_guided`, `permanent_unmask`, `proportional_unmask`, `confidence_eos_eot_inf` y `block_length`, implementado en la librería `lad-generic`. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional: el modelo base es una variante instruct (`-it`), y el ejemplo de la model card es una pregunta-respuesta con system prompt.
- Generación paralela con refinamiento iterativo: predice posiciones enmascaradas de forma simultánea y las corrige en varios pasos de denoising.
- Control del sampler: pasos de denoising, nivel de ruido, temperatura, top-k, guiado por confianza y desenmascarado permanente o proporcional.
- Modo conversacional con system prompt y tokens de fin de secuencia tratados por el sampler (`confidence_eos_eot_inf`).
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, multilingüismo): no verificadas ni documentadas específicamente para esta conversión en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en diffusion language models: punto de partida para estudiar decodificación no autorregresiva sobre un backbone de 9B ya entrenado, comparando calidad y latencia frente al Gemma 2 original.
- Experimentos de generación paralela: medir el efecto de `num_steps`, `block_length` y `confidence_guided` en la calidad del texto generado, con control fino del proceso de denoising.
- Prototipado de infilling y edición de texto: la formulación enmascarada permite rellenar o reescribir tramos de una respuesta condicionada por el contexto, útil en tareas de corrección o reescritura.
- Reproducción de resultados del paper BYOD: el repositorio incluye el checkpoint `best` y `resolved_config.json`, lo que facilita replicar el experimento `gemma-2-9b-mask`.
- Evaluación comparativa de samplers: banco de pruebas para comparar estrategias de desenmascarado (confianza frente a proporcional) sobre un modelo de tamaño medio.
- Demostración educativa: el Space ZeroGPU asociado permite mostrar en vivo cómo un modelo autorregresivo convertido genera texto mediante difusión, sin necesidad de infraestructura propia.
- Fine-tuning posterior sobre el adaptador: al ser un adaptador PEFT, puede servir de base para adaptaciones específicas de dominio manteniendo el esquema de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos sin cuantizar de un modelo de 9B, se requiere aproximadamente 18-20 GB en FP16/BF16 solo para los pesos, más overhead de activaciones y del sampler iterativo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en precisión nativa; el ejemplo de la model card usa `device_name="cuda"` con `quantization="none"`.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB o menos sería necesario cuantizar, opción no documentada en la información disponible.
- Opciones de despliegue: la vía prevista es la librería `lad-generic` (`diffusion_lm.inference`), no vLLM, llama.cpp, Ollama ni TGI, que asumen decodificación causal estándar. El Space ZeroGPU oficial ofrece una demo alojada.
- Latencia y throughput: no disponibles; dependen de `num_steps`, `block_length` y `max_new_tokens`, y el sampler requiere varias pasadas por secuencia, por lo que el coste es superior al de una decodificación autorregresiva equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BYOD-Gemma-2-9B | 9B | no disponible | Difusión discreta enmascarada (LoRA) | gemma | Hugging Face, 36 descargas |
| google/gemma-2-9b-it | 9B | no disponible en la información | Autorregresivo causal | gemma | Hugging Face, ampliamente usado |
| LLaDA (familia de DLMs) | 8B (variante publicada) | no disponible | Difusión enmascarada entrenada desde cero | no disponible en la información | Hugging Face |
| Diffusion-LM / Plaid (referencias del área) | variable | no disponible | Difusión de lenguaje | variable | Repositorios de investigación |

La comparación relevante es con el propio Gemma 2 9B instruct: BYOD reutiliza sus pesos y añade un adaptador reversible, por lo que no compite en parámetros sino en paradigma de decodificación. Frente a DLMs entrenados desde cero como LLaDA, la propuesta de BYOD reduce el coste de conversión, aunque no hay datos de rendimiento publicados en la información disponible para comparar calidad.

## Limitaciones y advertencias

- Modelo de investigación: la model card advierte explícitamente de que puede producir texto inexacto, repetitivo, sesgado o inseguro, y no debe usarse para decisiones de alto impacto sin verificación independiente.
- Hereda los sesgos y limitaciones del modelo base y de sus datasets de entrenamiento.
- No debe usarse con `generate()` causal estándar: el sampler previsto es el bidireccional de `lad-generic`, y usar la API convencional dará resultados incorrectos.
- El acceso al modelo base puede requerir aceptar la licencia de Google y un token de Hugging Face; el adaptador queda sujeto a los términos de Gemma.
- Restricciones de licencia para uso comercial: las de la licencia Gemma, no detalladas en la información disponible; conviene revisar los términos de Google antes de cualquier uso productivo.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado para esta conversión.
- Longitud de contexto efectiva no documentada; el ejemplo usa bloques de 128 tokens, lo que sugiere un uso orientado a respuestas cortas.
- Riesgo de alucinación y de repeticiones propio de los procesos de denoising iterativo con pocos pasos.
- Ecosistema limitado: 36 descargas y 1 like, sin benchmarks publicados ni validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/BYOD-Gemma-2-9B
- Paper BYOD: https://arxiv.org/abs/2610.41574
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Demo ZeroGPU: https://huggingface.co/spaces/Ruurd/byod-gemma-2-9b
- Código de inferencia (lad-generic): https://github.com/RuurdKuiper/lad-generic

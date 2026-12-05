# nvidia/Nemotron-Labs-Sigma-3B

## Resumen

Nemotron-Labs-Sigma-3B es un modelo de lenguaje de difusión continua desarrollado por NVIDIA Labs. A diferencia de los transformers autorregresivos convencionales, no genera texto token a token, sino que elimina ruido gaussiano en un espacio continuo de embeddings de tokens de 16 dimensiones, donde el denoiser y los embeddings se aprenden conjuntamente mediante optimización de verosimilitud. El texto se decodifica en bloques paralelos de tokens (64 por defecto), refinados durante un número configurable de pasos de denoising con samplers DDPM o DDIM y self-conditioning, reutilizando los tokens ya comprometidos mediante una caché KV estándar.

Con 3.834.051.618 parámetros reales según los pesos en safetensors, el modelo se presenta como la versión *base* (pretrained), pensada como punto de partida para investigación en generación paralela, fine-tuning y destilación, no como asistente conversacional. Para uso de chat existe una variante instruct separada. Su relevancia actual radica en demostrar que la difusión continua a escala de 3B puede competir en precisión de razonamiento con los diffusion LMs enmascarados (discretos) del estado del arte, manteniendo una decodificación en bloque que reduce el número de evaluaciones de función por token generado.

La arquitectura es un transformer decoder-only estilo Ministral con grouped-query attention, SwiGLU y rotary position embeddings, más una cabeza de generación de difusión continua. El contexto máximo es de 4.096 tokens (prompt más generación) y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de difusión continua en espacio de embeddings de 16 dimensiones |
| Parametros totales | 3.834.051.618 (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt más generación) |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | inglés |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (carga vía `transformers` con `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con grouped-query attention, activación SwiGLU y rotary position embeddings, sobre la que se añade una cabeza de generación de difusión continua. En lugar de predecir el siguiente token de forma autorregresiva, el denoiser opera en un espacio continuo de embeddings de tokens de 16 dimensiones que se aprende conjuntamente con la red mediante optimización de verosimilitud. La generación procede por bloques paralelos (64 tokens por defecto): cada bloque se refina durante un número configurable de pasos de denoising con self-conditioning y, opcionalmente, classifier-free guidance, usando samplers DDPM o DDIM. Los tokens ya comprometidos se reutilizan a través de una caché KV estándar, de modo que el coste se concentra en el bloque activo.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible. Sí se indica que el modelo es la versión base preentrenada y que la representación continua y suave lo hace apto para destilación en pocos pasos y para *trajectory steering*. La implementación de los samplers está en PyTorch puro dentro del repositorio, sin kernels personalizados ni flash-attention, lo que simplifica la reproducibilidad a costa de no explotar optimizaciones de bajo nivel.

## Capacidades

- Generación de texto mediante decodificación paralela por bloques con difusión continua, con control del número de pasos de denoising (NFE = pasos + 1 por bloque).
- Razonamiento y respuesta a prompts estilo benchmark o few-shot; la model card indica precisión de razonamiento competitiva con diffusion LMs enmascarados del estado del arte.
- Muestreo configurable con samplers DDPM y DDIM, self-conditioning y classifier-free guidance opcional.
- Acepta prompts de texto plano en inglés; no es un asistente instruccional en esta variante base.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso.
- No se documenta soporte multilingüe más allá del inglés.
- No se documentan capacidades de visión ni audio.
- No se documenta un modo de razonamiento extendido (thinking); la variante instruct es la indicada para chat.

## Casos de uso

- Investigación en decodificación paralela: el modelo sirve como banco de pruebas para estudiar el equilibrio entre número de pasos de denoising, calidad de muestreo y latencia, gracias a los samplers DDPM/DDIM incluidos en PyTorch puro.
- Destilación en pocos pasos: la representación continua y suave facilita entrenar variantes con menos NFE por bloque, un caso de uso explícitamente señalado en la model card.
- *Trajectory steering* y control de generación: investigadores pueden intervenir en la trayectoria de difusión para dirigir el contenido generado, aprovechando el espacio latente continuo.
- Fine-tuning hacia asistentes de dominio: al ser un modelo base preentrenado, es adecuado como inicialización para adaptar a tareas concretas (por ejemplo, clasificación de texto o extracción de entidades) mediante ajuste supervisado.
- Evaluación comparativa de paradigmas: útil para contrastar difusión continua frente a difusión discreta enmascarada y transformers autorregresivos en tareas de razonamiento con prompts few-shot.
- Generación por lotes en pipelines de investigación: la decodificación en bloques con caché KV permite procesar prompts de hasta 4.096 tokens en GPU NVIDIA, integrándose en scripts de evaluación automatizada.
- Reproducción de resultados académicos: al no requerir kernels personalizados ni frameworks de entrenamiento, se puede desplegar con `transformers >= 4.55` y `torch >= 2.4` en entornos estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente afirma que la precisión de razonamiento es competitiva con diffusion LMs enmascarados del estado del arte, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,7 GB solo para pesos (3.834.051.618 parámetros × 2 bytes), más overhead de caché KV, activaciones y estados de difusión; en la práctica se recomienda reservar 12-16 GB.
- GPU recomendadas: arquitecturas NVIDIA Ampere, Hopper, Lovelace y Blackwell, según la model card.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo, RTX 4080/4090) en bfloat16; en tarjetas de 12 GB puede requerir ajustes de longitud de contexto o lote.
- Inferencia en CPU no soportada: el sampler de difusión se degrada numéricamente y produce salidas inutilizables.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del número de pasos de denoising por bloque y del tamaño de bloque (64 por defecto).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de difusión continua a escala 3B.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones de forma fiable; para chat debe usarse la variante instruct.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Contexto máximo de 4.096 tokens, limitado para documentos largos o conversaciones extensas.
- La inferencia requiere GPU NVIDIA con CUDA en bfloat16; la ejecución en CPU produce salidas degradadas.
- Menos pasos de denoising implican menor calidad de muestreo; existe un compromiso explícito entre velocidad y fidelidad.
- No se documentan sesgos específicos ni tasas de alucinación; como todo modelo de lenguaje, puede generar contenido factualmente incorrecto.
- La licencia NVIDIA Nemotron Open Model License permite uso comercial y no comercial, pero impone términos que deben revisarse antes de un despliegue en producción.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar la revisión concreta antes de usarla.
- No hay servicio alojado por NVIDIA: el modelo se ejecuta en hardware propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-3B
- Variante instruct: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-3B-instruct
- Paper: https://arxiv.org/abs/2610.02665
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/

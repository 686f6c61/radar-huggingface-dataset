# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2500.5210

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2500.5210 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 2.500 de un calendario de 5.210 pasos, dentro de una ejecución identificada como NR_RUN=srralfmemo, brazo SRmemo, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El modelo está orientado a experimentación en entornos tipo ALFWorld (tareas de agente en mundos de texto, como navegación doméstica y manipulación de objetos descrita en lenguaje natural), a juzgar por el nombre del repositorio y del run. No es un modelo de propósito general ni un lanzamiento oficial: es un artefacto de investigación con 3.212.749.824 parámetros reales en safetensors, derivado directamente de la arquitectura Llama 3.2 de 3B.

Su relevancia es limitada fuera del contexto del experimento: no tiene descargas ni interacciones, carece de model card descriptiva más allá de la procedencia del checkpoint y no documenta datos de entrenamiento, hiperparámetros de inferencia ni evaluaciones. Resulta útil como referencia reproducible para quien quiera replicar o inspeccionar el entrenamiento del autor, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint conserva la estructura y el tamaño del modelo base, con 3.212.749.824 parámetros, y se distribuye únicamente en safetensors (tamaño del repositorio: 12,9 GB, lo que sugiere pesos en precisión alta junto con posibles copias de seguridad del estado del entrenamiento).

El ajuste fino se realizó sobre el entorno ALFWorld con un esquema de memoria denominado SRmemo (brazo SRmemo del run srralfmemo), batch size 16 y una rama de reproducción (repro/srreal) del repositorio imagined-experience. El autor indica que el estado del optimizador permanece en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna técnica de alineación adicional. Tampoco se documentan innovaciones técnicas propias más allá del esquema de memoria mencionado en el nombre.

## Capacidades

- Generación de texto en inglés (idioma del modelo base; no se documentan otros idiomas).
- Razonamiento multi-paso y toma de decisiones secuencial, presumiblemente adaptado a tareas de agente en ALFWorld.
- Seguimiento de instrucciones heredado del ajuste instructivo de Llama 3.2 3B.
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no verificado en este checkpoint.
- Capacidades de código y matemáticas limitadas por el tamaño (3B) y por el ajuste específico al dominio de agentes.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en agentes de texto: reproducir el experimento del autor cargando este checkpoint en el paso 2.500 y comparándolo con el estado final del entrenamiento para estudiar la curva de aprendizaje.
- Evaluación de esquemas de memoria en entornos ALFWorld: usar el modelo como política para tareas de navegación y manipulación de objetos y medir la tasa de éxito frente a la del modelo base.
- Ablación de checkpoints intermedios: comparar este paso 2.500 con otros pasos del mismo run para analizar la estabilidad del ajuste fino y el olvido catastrófico.
- Prototipado de pipelines de agentes con Llama 3.2 3B: servir el modelo con vLLM o llama.cpp en un entorno de laboratorio para probar bucles de razonamiento multi-paso con contexto corto.
- Docencia y experimentación académica: ejemplo práctico de fine-tuning sobre un modelo pequeño con licencia Llama 3.2 para cursos de aprendizaje por refuerzo o imitación.
- Verificación de reproducibilidad: contrastar los hashes del dataset y el commit de git del directorio `resume/` con los del repositorio imagined-experience para validar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 6,5 GB solo para pesos (3,2B parámetros × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits, unos 3,5 GB; en 4 bits, unos 2 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegues de laboratorio con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y superiores; en 4 bits también en GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un checkpoint safetensors estándar, es compatible con las herramientas habituales para Llama 3.2.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo (este) | 3,21B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09B | 32k tokens (128k en variantes ampliadas) | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face, muy usado |

La comparación de rendimiento no está disponible: este checkpoint no publica evaluaciones, por lo que no puede contrastarse numéricamente con los modelos anteriores.

## Limitaciones y advertencias

- Modelo de investigación sin model card descriptiva: no se documentan datos de entrenamiento, composición del dataset ni proceso de alineación.
- Riesgo elevado de alucinación y de comportamiento fuera de distribución en tareas distintas de ALFWorld.
- El checkpoint corresponde a un paso intermedio (2.500 de 5.210), por lo que no representa el estado final del entrenamiento y puede tener un rendimiento inferior al del modelo completado.
- Idiomas soportados no documentados; se asume inglés por herencia del modelo base, sin garantías.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligación de atribución "Built with Llama" y cláusulas de uso aceptable); conviene revisar el texto completo antes de desplegarlo.
- Sin descargas ni validación por parte de la comunidad: no hay evidencia externa de calidad ni de estabilidad.
- El estado del optimizador no se incluye, lo que impide reanudar el entrenamiento exactamente desde este punto sin acceso a la máquina original.
- No se especifican hiperparámetros de inferencia recomendados (temperatura, top-p, plantilla de chat), lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2500.5210
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

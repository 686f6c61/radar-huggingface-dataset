# patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.964.964

## Resumen

tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.964.964 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación: los pesos corresponden al paso 964 de un schedule de entrenamiento de 964 pasos, perteneciente a la ejecución identificada como `srrtauq38_s1`, brazo `SRreal`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El autor solo publica los pesos; el estado del optimizador permanece en la máquina de entrenamiento.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,2 mil millones), con una ventana de contexto de 128.000 tokens según la especificación del modelo base de Meta. El repositorio ocupa 7,2 GB en formato safetensors. No se documentan en la información disponible los datos de entrenamiento, la composición del dataset ni los hiperparámetros concretos más allá de la referencia al repositorio del autor.

La relevancia de esta ficha es limitada: se trata de un artefacto de reproducción experimental con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni evaluación publicada. Resulta útil únicamente como referencia para quien quiera reproducir el experimento `imagined-experience` o inspeccionar el efecto del ajuste fino sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (según el modelo base Llama-3.2-3B-Instruct; no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base: principalmente inglés, con soporte limitado de alemán, francés, italiano, portugués, hindi, español y tailandés según Meta) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con un corpus multilingüe de aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. Este checkpoint concreto no modifica la arquitectura; solo sustituye los pesos por los resultantes de un ajuste fino adicional.

Del proceso de ajuste fino propio solo se conoce lo que declara el autor: 964 pasos de entrenamiento, batch size aparente de 16 (según el identificador `bs16`), ejecución `srrtauq38_s1` con brazo `SRreal` y rama `repro/srreal` del repositorio `imagined-experience`. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO en esta fase ni innovaciones técnicas adicionales. El sufijo `ILSR.964.964` sugiere una intervención o regularización aplicada durante el entrenamiento, pero su significado no está documentado en la model card.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento básico, matemáticas elementales y generación de código, en el nivel propio de un modelo de 3B parámetros.
- Soporte de tool calling y function calling según el formato de plantilla de Llama 3.2, siempre que el ajuste fino no lo haya degradado (no verificado).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamaño del modelo.
- Multilingüismo heredado del modelo base (ocho idiomas oficiales de Llama 3.2).
- No se documentan capacidades especiales adicionales (visión, audio, modo thinking) en este checkpoint.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite verificar los resultados de la ejecución `srrtauq38_s1` comparando la salida con el modelo base y con otros brazos del mismo estudio.
- Análisis del efecto del ajuste fino: útil para estudiar cómo 964 pasos de entrenamiento con batch size 16 alteran el comportamiento del Llama-3.2-3B-Instruct original en tareas controladas.
- Baseline en experimentos de alineación: sirve como punto de comparación en estudios sobre regularización o intervenciones durante el entrenamiento, dado el identificador `ILSR` del checkpoint.
- Prototipado de bajo coste en local: con 3,6 mil millones de parámetros puede ejecutarse en GPU de consumo para pruebas rápidas de prompts, siempre que se acepte que no hay evaluación publicada de calidad.
- Fine-tuning posterior: al estar en safetensors y con la licencia Llama 3.2, puede servir como punto de partida para ajustes adicionales en dominios concretos.
- Docencia y divulgación: ejemplo práctico de artefacto de investigación reproducible con configuración, hashes y commit versionados en el repositorio del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2 GB de pesos, con 4-6 GB totales recomendados (requiere cuantizar el checkpoint, ya que no se distribuyen versiones GGUF).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para servir a varios usuarios o con contexto largo.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando cuantización, y en 12 GB o más en precisión completa.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (estos dos últimos requieren convertir previamente los pesos a GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.964.964 | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face, muy utilizado |
| google/gemma-2-2b-it | 2,6 B | 8.192 | Gemma Terms of Use | Hugging Face, muy utilizado |

El checkpoint de patrickamadeus no aporta mejoras documentadas frente al modelo base del que deriva; su interés es exclusivamente experimental. Los modelos Qwen2.5-3B-Instruct y Gemma-2-2b-it ofrecen licencias más permisivas para uso comercial (Apache 2.0 en el caso de Qwen) y cuentan con evaluaciones publicadas.

## Limitaciones y advertencias

- No hay evaluación publicada de capacidades ni de seguridad; se desconoce si el ajuste fino degrada las habilidades del modelo base.
- Riesgo de alucinación propio de un modelo de 3B parámetros, potencialmente agravado por un ajuste fino sin alineación posterior documentada.
- La model card no describe el dataset de entrenamiento, por lo que no puede evaluarse el riesgo de sesgos introducidos.
- El identificador `ILSR` y el sufijo `.964.964` no están explicados; se desconoce qué intervención concreta se aplicó durante el entrenamiento.
- Licencia Llama 3.2: permite uso comercial con restricciones (atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licencia automática, política de uso aceptable de Meta).
- El repositorio contiene solo pesos y configuración de reanudación; no incluye tokenizador propio, plantilla de chat ni código de inferencia, que deben tomarse del modelo base.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Al ser un checkpoint intermedio de un schedule de 964 pasos, no se garantiza que represente un estado convergido del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.964.964
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

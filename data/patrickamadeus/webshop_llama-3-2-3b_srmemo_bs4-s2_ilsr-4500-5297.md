# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.4500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.4500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un experimento de entrenamiento por refuerzo o memorización sobre el entorno WebShop, un benchmark de compras online en el que un agente debe navegar por un catálogo y seleccionar productos según una instrucción en lenguaje natural. El checkpoint corresponde al paso 4.500 de un schedule de 5.297 pasos de la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only con 3.606.752.256 parámetros reales en safetensors) y la licencia Llama 3.2. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación que documenta un estado intermedio de entrenamiento. El autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento, y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es por tanto acotada: sirve para reproducir o auditar un experimento concreto de la línea "imagined-experience" y como punto de partida para quien quiera continuar el entrenamiento desde el paso 4.500. No hay información publicada sobre rendimiento, idiomas o pipeline de uso, y el número de descargas y likes es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible; el repo solo contiene safetensors en precision de entrenamiento |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se distribuye en el modelo base de Meta. Este checkpoint no modifica la arquitectura, sino que aplica un ajuste fino adicional sobre ella. El nombre del repositorio sugiere un entrenamiento con batch size 4 y semilla 2 (`bs4-s2`), brazo `SRmemo` y una variante de ILSR (probablemente *Imagined Experience with Self-Reflection* o similar, según la nomenclatura del proyecto), sobre el entorno WebShop.

El entrenamiento se detuvo en el paso 4.500 de un total de 5.297, por lo que el checkpoint representa un estado intermedio y no el modelo final de la ejecución. El autor no documenta el número de tokens vistos, la composición del dataset ni si hubo RLHF o DPO; solo indica que la configuración exacta, los hashes del dataset y el commit de git están en la carpeta `resume/` del propio repositorio. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, selección de productos y seguimiento de instrucciones de compra.
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no se documenta explícitamente para este checkpoint.
- Capacidades multilingües no confirmadas para este ajuste; dependen del modelo base y del dataset de entrenamiento, que no se detalla.
- No se documentan modos especiales (thinking, visión, audio) ni comportamientos adicionales.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 4.500 para comparar curvas de aprendizaje con otros brazos del proyecto `imagined-experience` y validar la reproducibilidad del entrenamiento.
- Auditoría de un pipeline de RL o ajuste fino: inspeccionar los pesos y la carpeta `resume/` para verificar hiperparámetros, hashes de dataset y commit de git antes de reutilizar la receta.
- Punto de partida para continuar el entrenamiento: reanudar desde el paso 4.500 hasta el 5.297 usando la configuración guardada, útil para quien quiera completar la ejecución sin repetir el coste computacional.
- Evaluación de agentes en WebShop: usar el modelo como política de un agente que interpreta instrucciones de compra y emite acciones sobre el entorno, comparando su comportamiento con el del modelo base sin ajustar.
- Estudio de olvido catastrófico: medir cuánto se degradan las capacidades generales del Llama 3.2 3B Instruct tras el ajuste específico de dominio, comparando respuestas antes y después del fine-tuning.
- Docencia y divulgación: servir como ejemplo práctico de checkpoint intermedio con metadatos de entrenamiento completos (config, hashes, commit) para explicar buenas prácticas de trazabilidad en experimentos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB, aunque el repo no distribuye versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al ser un modelo Llama 3.2 estándar, las herramientas habituales son compatibles.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend, y no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3.606.752.256 | No disponible | No publicado | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128k tokens | Benchmarks públicos de Meta | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones | 32k tokens | Benchmarks públicos de Alibaba | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones | 128k tokens | Benchmarks públicos de Microsoft | MIT | Hugging Face |

La comparación es orientativa: este checkpoint es un artefacto de investigación sin evaluaciones publicadas, por lo que no puede situarse con rigor frente a los modelos base de su categoría. Su interés es reproducibilidad experimental, no rendimiento comparativo.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.500 de 5.297, por lo que no representa el estado final del entrenamiento y su comportamiento puede ser inestable.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de que supere al modelo base en tareas generales ni en WebShop.
- Riesgo de olvido catastrófico: el ajuste específico de dominio puede degradar capacidades conversacionales, de código o matemáticas del Llama 3.2 3B Instruct original.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento multi-paso.
- Idiomas no documentados: no se especifica qué lenguas cubre el ajuste; se asume herencia del modelo base, pero sin garantía.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Estado del optimizador no incluido: quien quiera reanudar el entrenamiento de forma exacta necesitará reconstruirlo a partir de la configuración en `resume/`.
- Cero descargas y cero likes: no hay comunidad que haya validado el artefacto, por lo que su calidad práctica es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.4500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: https://github.com/patrickamadeus/imagined-experience/tree/repro/srreal

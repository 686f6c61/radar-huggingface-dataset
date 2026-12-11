# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación más que de un modelo listo para producción: el nombre codifica el entorno de entrenamiento (WebShop), el brazo experimental (SRmemo), el tamaño de batch (bs4) y el paso de entrenamiento (1.500 de un total de 5.297). El modelo base es un transformer denso de 3.606.752.256 parámetros con licencia Llama 3.2.

El checkpoint forma parte del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, y parece corresponder a un estudio sobre memoria y experiencia imaginada en agentes que operan en el entorno WebShop (un benchmark de compras online con interacción en lenguaje natural). El autor conserva únicamente los pesos; el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta, hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de reproducción de ese experimento concreto: no hay pipeline declarado, no hay idiomas declarados, cero descargas y cero likes en el momento de la consulta, y la model card es mínima. No obstante, es un ejemplo útil de checkpoint intermedio de un fine-tuning sobre Llama 3.2 3B Instruct orientado a agentes de decisión secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Llama 3.2 3B Instruct, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parámetros. No se introduce ninguna modificación arquitectónica conocida: el checkpoint conserva la estructura del modelo base y solo actualiza los pesos mediante entrenamiento supervisado o el procedimiento que el autor haya definido en el repositorio imagined-experience. La información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que el entorno es WebShop y de que el autor publica hashes del dataset en `resume/`.

El checkpoint corresponde al paso 1.500 de un schedule de 5.297 pasos, con batch size 4 (bs4) y el brazo experimental denominado SRmemo (variante s2). No se indica si hubo RLHF, DPO u otra fase de alineamiento posterior; el modelo base ya incorpora el alineamiento de Llama 3.2 Instruct. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal: es un fine-tuning convencional sobre un transformer estándar.

## Capacidades

- Generación de texto en lenguaje natural heredada del Llama 3.2 3B Instruct.
- Razonamiento y seguimiento de instrucciones, presumiblemente especializado en el entorno WebShop (búsqueda de productos, comparación y selección).
- Capacidad de operar como agente en entornos de decisión secuencial con acciones y observaciones en texto.
- Soporte de tool calling / function calling: no confirmado en la información disponible; el modelo base lo soporta, pero el fine-tuning puede haber alterado este comportamiento.
- Razonamiento multi-paso: presumiblemente reforzado por el entrenamiento en WebShop, aunque no hay evaluación publicada que lo confirme.
- Capacidades multilingües: no disponibles (no declaradas).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de agentes en WebShop: cargar el checkpoint en el pipeline del repositorio imagined-experience para replicar los resultados del paso 1.500 con la configuración de `resume/`.
- Investigación sobre memoria y experiencia en agentes: usar el modelo como sujeto experimental para comparar el brazo SRmemo con otras variantes del mismo estudio.
- Evaluación de checkpoints intermedios: analizar cómo evoluciona el comportamiento del agente entre el paso 1.500 y el final del schedule de 5.297 pasos.
- Baseline para fine-tuning de agentes de compra: servir como punto de partida para experimentos propios sobre Llama 3.2 3B Instruct en dominios de comercio electrónico.
- Estudio de degradación de capacidades generales: medir cuánto conserva el modelo de sus habilidades originales (generación, instrucciones) tras el ajuste específico en WebShop.
- Docencia y divulgación: ejemplo práctico de cómo se estructura un checkpoint intermedio de fine-tuning con metadatos de reproducibilidad (hashes, commit, configuración).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB para pesos; en 4 bits, en torno a 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16; en 8 GB con cuantización de 8 bits; en 6 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF, ya que el repo no publica GGUF), así como transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1500.5297 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, repo de 7,2 GB |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 mil millones aprox. | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B-Instruct | 3,1 mil millones aprox. | 32k (según model card oficial) | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Phi-3.5-mini-instruct | 3,8 mil millones aprox. | 128k (según model card oficial) | MIT | Hugging Face, ampliamente distribuido |

La comparación con alternativas es solo estructural: este checkpoint no publica benchmarks y está especializado en WebShop, por lo que no es directamente comparable en rendimiento general con los modelos citados. Los datos de contexto y licencia de las alternativas provienen de sus model cards oficiales.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 1.500 de 5.297; no es el modelo final del entrenamiento y puede estar infraentrenado respecto al schedule completo.
- Sin pipeline declarado: no se especifica la tarea (text-generation, text-classification, etc.), lo que dificulta su uso directo con la API de transformers.
- Sin idiomas declarados: no hay garantía de comportamiento multilingüe.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de retención de capacidades del modelo base.
- Riesgo de sobreajuste al entorno WebShop: el fine-tuning específico puede degradar capacidades generales de conversación, código o matemáticas.
- Riesgo de alucinación: inherente a los modelos de 3B y potencialmente agravado por el ajuste en un dominio concreto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento desde este repo sin la máquina original.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide su funcionamiento.
- Fecha de creación futura (2026-12-11) en los metadatos: conviene verificar la integridad del repo antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.1500.5297
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

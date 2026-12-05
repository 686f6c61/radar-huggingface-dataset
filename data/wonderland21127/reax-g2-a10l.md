# wonderland21127/REAX-G2-A10L

## Resumen

REAX-G2-A10L es un modelo de la familia Gemma 4 publicado por el usuario wonderland21127 en Hugging Face, distribuido como un merge de dos checkpoints previos (danyloooah/reax-g2-soup2 y ronanlee777/sn92-x128). Está etiquetado para la tarea de image-text-to-text y text-classification, con un enfoque declarado en toma de decisiones (decision-making) y respuesta a preguntas de opción múltiple (multiple-choice). El repositorio tiene 31.273.088.876 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 31.000 millones de parámetros.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatible con la librería transformers y con endpoints de Hugging Face. El acceso está restringido (gated): es necesario aceptar las condiciones en la página del repositorio antes de poder descargar los pesos. El tamaño del repositorio es de 62,6 GB, coherente con pesos en precisión de 16 bits para un modelo de ~31B de parámetros.

La relevancia de esta ficha es limitada por la escasez de documentación pública: no hay model card detallada, no se especifican idiomas soportados ni se han publicado resultados de benchmarks. Se trata, por tanto, de un checkpoint de investigación derivado de merges, útil para quien quiera evaluar experimentalmente su comportamiento en tareas de clasificación y decisión, pero sin garantías documentadas de rendimiento ni de composición del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (según tag `gemma4`); detalles no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag principal del repositorio es `gemma4`, lo que indica que la arquitectura subyacente es la de la familia Gemma 4 de Google, es decir, un transformer decoder-only. El modelo es un merge de dos checkpoints: danyloooah/reax-g2-soup2 y ronanlee777/sn92-x128. No se dispone de información pública sobre la técnica de merge empleada (model soup, SLERP, TIES, DARE u otra), ni sobre los hiperparámetros del proceso.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas específicas del checkpoint (decodificación especulativa, atención lineal, etc.). Las etiquetas `decision-making`, `multiple-choice` y `text-classification` sugieren un ajuste orientado a tareas de selección entre opciones, pero no se detalla el corpus ni el procedimiento.

## Capacidades

- Generación de texto y razonamiento general, heredados de la arquitectura Gemma 4 subyacente.
- Procesamiento image-text-to-text según el tag del repositorio, aunque no se documenta el codificador visual ni la resolución de entrada.
- Clasificación de texto y respuesta a preguntas de opción múltiple (tags `text-classification` y `multiple-choice`).
- Toma de decisiones (tag `decision-making`), presumiblemente en formato de selección entre alternativas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Evaluación experimental de merges: el modelo sirve para comparar el efecto de combinar dos checkpoints Gemma 4 en tareas de clasificación, midiendo si el merge mejora o degrada la precisión respecto a los modelos base.
- Clasificación de texto en pipelines de investigación: al estar etiquetado como `text-classification`, puede emplearse para etiquetar documentos o muestras en experimentos controlados, siempre que se valide su comportamiento en el dominio concreto.
- Respuesta a preguntas de opción múltiple: adecuado para prototipos de evaluación tipo examen (MMLU u otros), donde el modelo debe seleccionar una alternativa entre varias.
- Toma de decisiones estructurada: en entornos de simulación o investigación, para seleccionar acciones entre un conjunto discreto de opciones, dado el tag `decision-making`.
- Experimentos multimodales image-text-to-text: para probar la capacidad de responder preguntas sobre imágenes en flujos de investigación, con la cautela de que no se documenta el componente visual.
- Base para ajuste fino posterior: al ser un checkpoint de ~31B con licencia Apache 2.0, puede servir como punto de partida para fine-tuning en tareas específicas de clasificación o decisión, sujeto a los recursos de hardware necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se requieren 2 GPU de 48 GB (A6000, L40S) o una H100 de 80 GB.
- Cuantización a 8 bits: en torno a 31-35 GB de VRAM, cabe en una A100 40 GB o en dos RTX 4090 de 24 GB.
- Cuantización a 4 bits: en torno a 16-18 GB de VRAM, cabe en una RTX 4090 de 24 GB o en una RTX 3090.
- GPU recomendadas: H100 80 GB para FP16 sin particionado; A100 80 GB o 2x A100 40 GB; para cuantización, RTX 4090, RTX 3090 o L40S.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en RTX 4090/3090; en FP16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en FP16/BF16; llama.cpp u Ollama solo si se generan cuantizaciones GGUF propias, ya que el repo no las incluye.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| REAX-G2-A10L | 31,27B | no disponible | Apache 2.0 | Gated en HF | Merge de dos checkpoints Gemma 4; sin benchmarks publicados |
| Gemma 2 27B (referencia de tamaño similar) | 27B | 8K | Gemma license | Abierto en HF | Familia previa de Google; contexto y licencia distintos |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Abierto en HF | Alternativa de tamaño comparable con benchmarks públicos |
| Yi-1.5 34B | 34,4B | 4K-32K | Apache 2.0 | Abierto en HF | Modelo denso de tamaño similar |

La comparación con Gemma 2 27B y Qwen2.5 32B es orientativa por tamaño; no se dispone de datos de rendimiento de REAX-G2-A10L para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, idiomas, contexto ni proceso de alineación, lo que impide evaluar sesgos y riesgos de forma rigurosa.
- Riesgo de alucinación: sin información sobre RLHF/DPO ni evaluación, no puede descartarse un comportamiento propenso a inventar contenido, especialmente en tareas abiertas.
- Sesgos conocidos: no disponibles; al derivar de checkpoints de la comunidad sin documentación, los sesgos heredados de los modelos base son desconocidos.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados; no debe asumirse un rendimiento multilingüe.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de checkpoints de terceros conviene verificar que los modelos base no impongan restricciones adicionales.
- Uso en producción: no recomendado sin una evaluación previa propia, dado que no hay benchmarks ni documentación de robustez.
- Origen comunitario: el autor es un usuario individual y el modelo no procede de un laboratorio con proceso de publicación revisado.

## Enlaces

- Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-A10L
- Modelo base 1: https://huggingface.co/danyloooah/reax-g2-soup2
- Modelo base 2: https://huggingface.co/ronanlee777/sn92-x128

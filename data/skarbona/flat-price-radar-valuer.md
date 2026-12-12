# skarbona/flat-price-radar-valuer

## Resumen

flat-price-radar-valuer es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B, publicado por el usuario skarbona en Hugging Face. Se trata de un modelo derivado entrenado mediante SFT (supervised fine-tuning) con la librería TRL de Hugging Face, según declara la propia model card. El nombre sugiere una especialización en valoración de precios inmobiliarios ("flat price radar valuer"), aunque la model card no documenta el conjunto de datos ni la tarea concreta de entrenamiento.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con aproximadamente 3.200 millones de parámetros y una ventana de contexto de 128.000 tokens (característica de la familia Llama 3.2). Al ser un derivado de un modelo base con licencia Llama 3.2 Community License, las condiciones de uso vienen determinadas por dicha licencia, aunque el campo de licencia del repositorio no está cumplimentado.

Su relevancia es limitada en el momento de publicación: cero descargas, cero likes y una model card mínima que no aporta detalles sobre datos de entrenamiento, evaluación ni rendimiento. Resulta útil únicamente como ejemplo de pipeline de SFT con TRL sobre Llama 3.2 3B, no como modelo listo para producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con SFT |
| Parametros totales | ~3.200 millones (heredados de Llama-3.2-3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.2-3B; no verificada en este ajuste) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors, probablemente fp16/bf16); cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | no disponibles (se heredan los de Llama 3.2, oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | no disponible en el campo del repositorio; el modelo base se rige por Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB (posiblemente solo adaptadores LoRA o pesos parciales) |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.20.0, Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0, Tokenizers 0.23.3 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B, un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado originalmente por Meta sobre billones de tokens. Sobre esta base se aplicó un ajuste supervisado (SFT) mediante TRL, la librería de Hugging Face para entrenamiento con transformers. La model card no especifica si se entrenaron todos los parámetros o solo adaptadores, ni el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores.

El tamaño del repositorio (0,1 GB) es llamativamente pequeño para un modelo de 3.200 millones de parámetros en fp16 (que ocuparía unos 6,4 GB). Esto sugiere que el repositorio podría contener únicamente adaptadores LoRA/PEFT o pesos en algún formato comprimido, aunque no hay confirmación en la información disponible. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras).

## Capacidades

- Generación de texto autoregresiva, heredada de Llama 3.2 3B.
- Razonamiento básico y respuesta a instrucciones conversacionales (formato chat con roles user/assistant, según el ejemplo de la model card).
- Capacidad multilingüe heredada del modelo base (oficialmente 8 idiomas en Llama 3.2).
- Posible especialización en valoración de precios inmobiliarios por el nombre del modelo, aunque no documentada.
- Soporte de tool calling / function calling: no documentado en este ajuste (el modelo base Llama 3.2 lo soporta, pero el SFT podría haber degradado esta capacidad).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de valoración inmobiliaria: usar el modelo como generador de estimaciones o explicaciones de precios a partir de descripciones de inmuebles, siempre con validación humana y datos externos, dado el nombre del modelo.
- Experimentación con pipelines de SFT: sirve como referencia de cómo TRL y Transformers pueden ajustar Llama 3.2 3B y publicar el resultado en Hugging Face.
- Generación de texto conversacional en prototipos: integrarlo en un pipeline de `transformers` para pruebas de concepto de chatbots, con la cautela de que no hay evaluación publicada.
- Fine-tuning adicional: al ser un checkpoint de 3B, puede servir como punto de partida para nuevos ajustes con datasets propios.
- Investigación sobre degradación de capacidades: útil para estudiar cómo un SFT pequeño afecta a las capacidades del modelo base (tool calling, multilingüismo, etc.).
- Docencia y demostraciones: ejemplo didáctico de model card generada automáticamente y de buenas prácticas de documentación (o de su ausencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~6,4 GB para los pesos de 3B, más overhead de KV cache (crece con la longitud de contexto).
- VRAM estimada en cuantización 8 bits: ~3,5 GB; en 4 bits (si se generan pesos GGUF/AWQ, no publicados): ~2 GB.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para fp16 con contexto largo; A100 40/80 GB o H100 para despliegues con contexto de 128K y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16 con contexto moderado; en 8 GB con cuantización.
- Opciones de despliegue: `transformers` (pipeline), vLLM, TGI, llama.cpp/Ollama (requiere convertir los pesos a GGUF, no publicado), así como `text-generation-inference`.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| skarbona/flat-price-radar-valuer | ~3,2B | 128K (heredado) | no disponible (base: Llama 3.2 Community License) | Hugging Face, 0 descargas | SFT sin documentar |
| meta-llama/Llama-3.2-3B | ~3,2B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| Qwen2.5-3B | ~3,1B | 32K (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini | ~3,8B | 128K | MIT | Hugging Face | Buen rendimiento en razonamiento y código |

## Limitaciones y advertencias

- Model card mínima: no se documentan datos de entrenamiento, evaluación ni intención de uso; el modelo no es apto para producción sin evaluación propia.
- Riesgo elevado de alucinación: al ser un SFT sobre Llama 3.2 3B sin datos de evaluación, no hay garantía de fidelidad en las respuestas.
- Sesgos heredados del modelo base (Llama 3.2), incluyendo sesgos de género, culturales y lingüísticos; el SFT podría amplificarlos si el dataset era sesgado.
- Licencia no especificada en el repositorio: es imprescindible verificar las condiciones de la Llama 3.2 Community License antes de cualquier uso comercial, ya que el modelo base la impone.
- Tamaño del repositorio (0,1 GB) inconsistente con un modelo de 3B completo: posible que solo contenga adaptadores o pesos incompletos; verificar antes de cargar.
- Contexto de 128K heredado pero no verificado tras el SFT; el rendimiento en contextos largos puede degradarse.
- Idiomas: no documentados; el SFT podría haber reducido el multilingüismo del modelo base.
- Sin métricas, sin demos y con cero descargas: no hay evidencia de la comunidad sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/skarbona/flat-price-radar-valuer
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Documentación de TRL: https://huggingface.co/docs/trl
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

# RoseG/StreetChat-v2.29

## Resumen

StreetChat-v2.29 es un ajuste fino (fine-tune) del modelo Qwen3-14B-Base, desarrollado por RoseG bajo la denominación TRiADiC Intelligence Labs. Se trata de un modelo de generación de texto de tipo conversacional, con 14.768.307.200 parámetros totales, construido sobre la arquitectura Qwen3 y distribuido en formato safetensors para su uso con la librería transformers. El modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de este modelo radica en su especialización conversacional sobre una base densa de 14B parámetros, un tamaño que equilibra calidad y requisitos de hardware. Al derivar del Qwen3-14B-Base, hereda la arquitectura transformer moderna de Qwen, aunque la model card no detalla innovaciones específicas del ajuste. El repositorio tiene 59,1 GB, coherente con pesos en precisión completa o bfloat16 para un modelo de este tamaño.

Con 362 descargas y escasa documentación técnica, StreetChat-v2.29 se posiciona como un fine-tune de nicho orientado a diálogo, con soporte declarado para inglés y español. La información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni procesos de alineación, lo que obliga a tratar muchas especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3) |
| Parametros totales | 14.768.307.200 (~14,77B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | inglés y español (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-14B-Base, un transformer denso de la familia Qwen3 con aproximadamente 14,77 mil millones de parámetros. La model card no especifica la arquitectura interna detallada (número de capas, dimensión oculta, mecanismo de atención), por lo que estos datos deben consultarse en la documentación del modelo base Qwen3-14B. Al ser un modelo denso, no emplea mezcla de expertos (MoE) y activa todos sus parámetros en cada paso de inferencia.

No se dispone de información sobre el proceso de ajuste fino: no se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas específicas del fine-tune. La única información de entrenamiento disponible es el modelo base (Qwen/Qwen3-14B-Base) y los idiomas declarados (inglés y español).

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-14B.
- Capacidades multilingües limitadas a inglés y español según la model card.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking (etiquetas think): no documentado para este fine-tune.
- Capacidades de visión o audio: no disponibles (modelo solo texto).
- Generación de código y matemáticas: presumiblemente heredadas del base, sin datos específicos publicados.

## Casos de uso

- Asistentes conversacionales en inglés y español: el modelo puede gestionar diálogos multi-turno en ambos idiomas declarados, adecuado para chatbots de atención al cliente donde se requiera fluidez bilingüe.
- Prototipado rápido de aplicaciones de chat: al estar en formato transformers y safetensors, se integra directamente con pipelines de Hugging Face para demos y pruebas de concepto.
- Generación de respuestas en español para productos dirigidos al mercado hispanohablante: el soporte nativo del idioma permite respuestas más naturales que modelos solo en inglés.
- Fine-tuning adicional sobre dominio específico: al ser Apache 2.0 y derivar de Qwen3-14B, sirve como punto de partida para ajustes posteriores en dominios verticales (legal, sanitario, soporte técnico).
- Investigación en alineación conversacional: útil como baseline para comparar técnicas de ajuste sobre una base Qwen3 conocida.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales sin las restricciones de otras licencias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 30 GB (14,77B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 15-16 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 8-9 GB (requiere generar cuantizaciones propias, no publicadas).
- GPU recomendadas: A100 40GB/80GB, H100, L40S para inferencia en precisión completa; RTX 4090 (24 GB) solo viable con cuantización 8 bits o inferior.
- Cabe en GPU de consumo (RTX 3090/4090 con 24 GB) únicamente mediante cuantización a 8 bits o 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama solo si se generan cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| StreetChat-v2.29 | ~14,77B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-14B (base/instruct) | ~14,77B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community | Hugging Face |
| Mistral Nemo 12B Instruct | ~12B | 128K | Apache 2.0 | Hugging Face |

La comparación de rendimiento con estas alternativas no puede establecerse por falta de benchmarks publicados para StreetChat-v2.29. El modelo base Qwen3-14B ofrece la referencia más directa, ya que StreetChat es un fine-tune del mismo.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Documentación técnica mínima: no se detallan datos de entrenamiento, proceso de alineación ni hiperparámetros, lo que dificulta evaluar su calidad y reproducibilidad.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin datos de alineación (RLHF/DPO) documentados, el riesgo no puede acotarse.
- Sesgos conocidos: no documentados; al derivar de Qwen3, puede heredar sesgos del corpus del modelo base.
- Limitaciones de idioma: solo inglés y español declarados; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se puede asumir la ventana del modelo base sin verificación.
- Uso comercial: permitido por Apache 2.0, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento en producción antes de desplegar.
- Escasa adopción (362 descargas, 0 likes): comunidad pequeña, menor probabilidad de encontrar soluciones a problemas específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoseG/StreetChat-v2.29
- Modelo base Qwen3-14B-Base: https://huggingface.co/Qwen/Qwen3-14B-Base

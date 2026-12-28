# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se trata de un modelo de generación de texto de 494 millones de parámetros (0,5B) construido sobre la arquitectura Qwen2 de Alibaba, orientado a tareas de razonamiento conversacional. El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con text-generation-inference.

El modelo ha sido entrenado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que sugiere un ajuste orientado a preferencias humanas mediante DPO (Direct Preference Optimization), aunque la model card no detalla el procedimiento exacto de entrenamiento ni los hiperparámetros. Forma parte de un portafolio más amplio de 41 modelos del mismo autor, que incluye variantes destiladas de Qwen3 y otros modelos pequeños optimizados para ejecución en CPU.

Su relevancia radica en su tamaño reducido (menos de 500 millones de parámetros), que permite ejecutarlo en hardware muy modesto, incluso en CPU, y en su enfoque en razonamiento conversacional. Sin embargo, la información técnica publicada es escasa y no se han difundido resultados de benchmarks ni especificaciones detalladas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 494 millones de parámetros. La arquitectura hereda las características de Qwen2: atención con RoPE, normalización RMSNorm y activación SwiGLU. No se dispone de información sobre modificaciones arquitectónicas específicas introducidas por el autor.

El entrenamiento se realizó sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que indica un ajuste fino orientado a alinear las respuestas del modelo con preferencias humanas mediante DPO. La model card menciona el marco teórico "Discrepancy Calculus" (DISC) del autor, una aproximación matemática que trata las singularidades de entrenamiento como señales estructurales, pero no se proporcionan detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de RLHF o SFT. Tampoco se documenta ninguna innovación técnica destacable como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento básico orientado a tareas de pregunta-respuesta, según la etiqueta "reasoning" del repositorio.
- Ajuste orientado a preferencias humanas (DPO) para respuestas más naturales.
- Capacidad multilingüe heredada del modelo base Qwen2.5, aunque no se documentan los idiomas soportados.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Prototipado rápido de chatbots conversacionales: el modelo, con 494 millones de parámetros, puede desplegarse en entornos de desarrollo con recursos limitados para validar flujos conversacionales antes de escalar a modelos mayores.
- Ejecución en dispositivos de borde o CPU: su tamaño reducido permite inferencia local en portátiles o servidores sin GPU, útil para demos offline y entornos con restricciones de hardware.
- Filtrado y clasificación de texto en pipelines ligeros: puede emplearse como modelo auxiliar para tareas de generación corta o reformulación dentro de pipelines de procesamiento de lenguaje natural.
- Educación e investigación sobre fine-tuning: sirve como ejemplo práctico de ajuste DPO sobre un modelo base pequeño, útil para quienes estudian técnicas de alineación con recursos computacionales mínimos.
- Generación de respuestas en asistentes internos de baja latencia: al requerir poca VRAM, puede integrarse en servicios con requisitos estrictos de latencia y coste.
- Base para experimentación en razonamiento conversacional: investigadores pueden partir de este checkpoint para probar técnicas de prompting o ajuste adicional en tareas de razonamiento acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB de pesos, más overhead de activaciones y KV cache (en torno a 1,5-2 GB en total).
- En cuantización de 8 bits: aproximadamente 0,5 GB de pesos; en 4 bits: alrededor de 0,25-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Qwen2) y llama.cpp/Ollama si se convierte a GGUF, aunque no se distribuye oficialmente en GGUF.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una latencia baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepReasoning_1R | 0,5B | No disponible | No disponible | Hugging Face (safetensors) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según documentación de Qwen) | Apache 2.0 (según Qwen) | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | 8K (según documentación de SmolLM2) | Apache 2.0 (según SmolLM2) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según documentación de Qwen) | Apache 2.0 (según Qwen) | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de la documentación pública de sus respectivos proyectos; para DeepReasoning_1R no se dispone de esa información en el repositorio. No hay benchmarks publicados que permitan comparar el rendimiento de DeepReasoning_1R frente a estas alternativas.

## Limitaciones y advertencias

- No se publica información sobre sesgos conocidos del modelo ni evaluación de seguridad.
- Riesgo de alucinación elevado por su tamaño reducido (0,5B) y por la falta de benchmarks que validen su fiabilidad.
- La licencia no está indicada en el repositorio, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de utilizarlo en producción.
- No se documentan los idiomas soportados ni la longitud de contexto; el comportamiento fuera del inglés o en contextos largos es incierto.
- La model card contiene referencias a un marco teórico propio (Discrepancy Calculus) sin evidencia empírica publicada que respalde su eficacia.
- El repositorio forma parte de un portafolio con muchos modelos de autor individual; la documentación técnica es escasa y no hay informes de evaluación independientes.
- No se distribuye en GGUF de forma oficial, por lo que el despliegue en llama.cpp u Ollama requeriría conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Documento Structure Over Scale: https://doi.org/10.57967/hf/8165
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)

# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo híbrido experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos distintos: el cuerpo MLP de Gemma-3 (1B) de Google y los mecanismos de atención y cabeza de Qwen3-0.6B de Alibaba. El resultado se proyecta y alinea al tamaño oculto de Gemma y se somete después a un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo no emplea adaptadores ni técnicas de mezcla estándar como mergekit: según la model card, se construye un híbrido nativo de HuggingFace combinando bloques de ambos modelos base. La arquitectura resultante conserva el backbone de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) pero reorganiza la atención al estilo Qwen en 4 cabezas de 256 dimensiones. El tokenizador y la plantilla de chat son los de Gemma-3.

Su relevancia es principalmente de investigación: explora la hibridación de pesos entre arquitecturas dispares y el ajuste posterior con datasets de razonamiento (OpenO1-SFT, alpaca-cleaned y un conjunto STEM de razonamiento). Con 2.143 descargas y un tamaño de repositorio de 28,1 GB, es un artefacto pequeño en parámetros pero pesado en almacenamiento, lo que sugiere la inclusión de múltiples checkpoints o formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen (4 cabezas de 256) |
| Parametros totales | No disponible de forma explícita; los modelos base son 1B (Gemma-3) y 0,6B (Qwen3), por lo que el híbrido se sitúa en el orden de los 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 según el ejemplo de la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | Safetensors (compatible con transformers; el repositorio ocupa 28,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido construido a nivel de pesos, sin adaptadores. Se toma el cuerpo de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) y se le injerta la atención de Qwen3-0.6B, reagrupada en 4 cabezas de 256 dimensiones para encajar en la dimensión oculta de Gemma. Las proyecciones se alinean al espacio de Gemma y el tokenizador y la plantilla de chat son los de Gemma-3. La model card no detalla cómo se resuelven las diferencias de normalización, RoPE o embedding entre ambos modelos, lo que limita la reproducibilidad del proceso de fusión.

El entrenamiento se realizó con TRL 0.25.0 sobre Transformers 4.57.1 y PyTorch 2.8.0 (CPU), según las versiones declaradas. El procedimiento consta de cuatro fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. No se menciona RLHF, DPO ni ninguna innovación técnica como decodificación especulativa o atención lineal. La model card enmarca el trabajo en un marco teórico propio denominado Discrepancy Calculus (DISC), sin evidencia empírica publicada en la ficha.

## Capacidades

- Generación de texto en inglés con plantilla de chat de Gemma-3.
- Razonamiento paso a paso, reforzado por el SFT sobre datasets de razonamiento (OpenO1-SFT y STEM-5K).
- Seguimiento de instrucciones básico, entrenado con datos estilo Alpaca.
- Capacidad de código y análisis, mencionada como uso previsto en la model card, aunque sin benchmarks que la respalden.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del SFT de razonamiento.
- Capacidades multilingües limitadas al inglés declarado.
- No se documenta visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación sobre fusión de pesos entre arquitecturas: el modelo sirve como caso de estudio reproducible para analizar cómo se comporta un híbrido Gemma/Qwen tras el ajuste, y para comparar con los modelos base originales en tareas de instrucción.
- Experimentos de SFT y RLHF posteriores: al ser un modelo de ~1B con licencia OSL-3.0 y compatible con transformers, es adecuado como punto de partida para fine-tuning académico en entornos con recursos limitados.
- Generación de explicaciones paso a paso en dominios STEM: el SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K está orientado a respuestas razonadas, por lo que puede emplearse en prototipos de tutoría técnica en inglés.
- Evaluación de técnicas de alineación de dimensiones: el reagrupamiento de la atención de Qwen a 4 cabezas de 256 sobre el hidden de Gemma permite estudiar el impacto de la proyección en la calidad de la atención.
- Prototipado de asistentes conversacionales en inglés: con la plantilla de chat de Gemma-3 y el formato de mensajes role/content, puede integrarse en pipelines de generación conversacional de un solo turno o multi-turno corto.
- Docencia y divulgación: como ejemplo didáctico de modelo híbrido construido sin adaptadores, útil en cursos de arquitecturas de transformers y ajuste supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2-3 GB para un modelo de ~1B de parámetros, más el overhead de activaciones y KV cache (no confirmado por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En A100/H100 funcionaría sin problemas, aunque el modelo es demasiado pequeño para aprovecharlas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más; en cuantización de 4 bits podría caber en 2 GB.
- Opciones de despliegue: transformers (según el ejemplo de la model card), text-generation-inference (el tag `text-generation-inference` está presente) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM, y al ser un híbrido con atención modificada es probable que requiera el código de transformers con la configuración específica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-sft | ~1B (híbrido Gemma-3 + Qwen3) | No disponible | OSL-3.0 | Hugging Face | Fusión experimental, sin benchmarks |
| google/gemma-3-1b-it | 1B | No disponible en la información | Gemma Terms of Use | Hugging Face | Modelo base oficial de Google, con soporte multilingüe |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la información | Apache 2.0 (según el modelo base) | Hugging Face | Modelo base oficial de Alibaba, con modo thinking |
| Modelos SFT de ~1B (p. ej. TinyLlama, SmolLM2) | 1B-1,7B | 2K-8K típicamente | Apache 2.0 / MIT | Hugging Face | Alternativas consolidadas con benchmarks públicos |

La comparativa se limita a los modelos base citados en la ficha; no hay datos de rendimiento del híbrido que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor; no debe usarse en decisiones sanitarias, legales, financieras o de seguridad crítica.
- La fusión de pesos entre dos arquitecturas con tokenizadores y normalizaciones distintos no está documentada en detalle, lo que dificulta verificar la corrección del proceso y reproducirlo.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Licencia OSL-3.0: es una licencia de código abierto con obligaciones de reciprocidad; conviene revisar sus términos antes de uso comercial.
- El repositorio ocupa 28,1 GB para un modelo de ~1B, lo que sugiere checkpoints duplicados o formatos redundantes; el espacio de almacenamiento puede ser un problema.
- No hay benchmarks públicos ni evaluación independiente; el rendimiento real frente a los modelos base es desconocido.
- El marco teórico Discrepancy Calculus que envuelve al modelo no cuenta con validación empírica en la información disponible.
- La model card incluye afirmaciones de marketing sobre el portfolio del autor que no deben interpretarse como evidencia técnica.
- No se documenta soporte de tool calling, agentes ni contexto largo, por lo que no es adecuado para pipelines de agentes en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/reaperdoesntknow

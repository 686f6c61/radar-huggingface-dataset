# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo de lenguaje híbrido publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo MLP de Gemma-3 (1B) de Google y el mecanismo de atención y cabeza de Qwen3 (0.6B) de Alibaba. La fusión se realiza sin adaptadores, proyectando y alineando los componentes al tamaño oculto de Gemma, y después se somete a un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo se ofrece como una alternativa de investigación de bajo coste computacional, con arquitectura de 26 capas, dimensión oculta de 1152 y MLP de 6912, heredando el tokenizador y la plantilla de chat de Gemma-3. Su relevancia radica en la combinación cross-family poco habitual (Gemma + Qwen) y en el marco teórico propuesto por el autor (Discrepancy Calculus), que trata las singularidades de entrenamiento como señales estructurales.

El repositorio ocupa 28,1 GB y se distribuye bajo licencia Open Software License 3.0 (OSL-3.0). Los datos de la model card no especifican el número total de parámetros ni la longitud de contexto, por lo que estos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a cabezas 4x256 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repositorio en formato transformers/bf16; no se listan GGUF u otras) |
| Idiomas soportados | en (inglés) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (vía transformers; el repositorio incluye pesos en bf16) |

## Arquitectura y entrenamiento

Qemma-sft es una fusión a nivel de pesos entre google/gemma-3-1b-it y Qwen/Qwen3-0.6B. El diseño combina el cuerpo MLP de Gemma-3 (26 capas, dimensión oculta 1152, MLP 6912) con la atención y la cabeza de Qwen3, proyectadas y alineadas a la dimensión oculta de Gemma. La atención Qwen se reagrupa en 4 cabezas de 256 dimensiones. El tokenizador y la plantilla de chat son los de Gemma-3, lo que condiciona el formato de entrada/salida.

El entrenamiento se realizó mediante ajuste supervisado (SFT) con TRL, en fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca (yahma/alpaca-cleaned), 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT adicionales sobre O1-OPEN/OpenO1-SFT. Las versiones de framework declaradas son TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documentan datos sobre volumen total de tokens, composición detallada del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto instructivo en inglés con razonamiento paso a paso.
- Seguimiento de instrucciones (instruction following) tras el ajuste SFT.
- Resolución de problemas de código y análisis, según los casos de uso declarados por el autor.
- Capacidad de razonamiento estructurado orientado a STEM (entrenado parcialmente con datos STEM-5K).
- Soporte de plantilla de chat propia (chat_template.jinja) heredada de Gemma-3.
- Punto de partida para SFT/RLHF adicional.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en fusión de modelos: servir de base para estudiar cómo se comportan híbridos cross-family (Gemma + Qwen) en tareas de razonamiento y qué propiedades emergen de la combinación de atención y MLP de distinto origen.
- Prototipado de asistentes de razonamiento paso a paso: el ajuste SFT con datos OpenO1-SFT y STEM-5K hace que el modelo sea adecuado para demostraciones de cadenas de razonamiento en entornos de laboratorio.
- Generación de código asistida en investigación: los datos de entrenamiento incluyen contenido de código y STEM, por lo que puede emplearse en tareas de generación y explicación de fragmentos cortos, siempre con verificación humana.
- Análisis técnico y resúmenes de documentación: al estar orientado a razonamiento estructurado, puede utilizarse en pipelines internos de análisis de textos técnicos en inglés.
- Punto de partida para fine-tuning posterior: su licencia OSL-3.0 y su tamaño reducido permiten reentrenar sobre dominios específicos con presupuesto de hardware modesto.
- Experimentos de destilación y alineamiento: dado el interés del autor en marcos como Discrepancy Calculus, el modelo puede emplearse como estudiante o base en experimentos de destilación desde profesores mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo derivado de Gemma-3-1B y Qwen3-0.6B, la carga en bf16 requiere aproximadamente 4-6 GB de VRAM (estimación orientativa; el número exacto de parámetros no está publicado). En cuantizaciones de 8 y 4 bits cabría en GPUs consumer de 8 GB o menos, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: GPUs consumer como RTX 3060, RTX 4060 o superiores pueden ejecutar el modelo en bf16/FP16; para entrenamiento SFT se recomienda al menos una RTX 3090/4090 o una A10/A100.
- Caber en GPU consumer: sí, previsiblemente en GPUs con 6 GB o más en bf16; la información disponible no detalla requisitos mínimos exactos.
- Opciones de despliegue: transformers (soporte nativo, según el ejemplo de la model card), text-generation-inference (etiqueta text-generation-inference en el repositorio), endpoints compatibles; no se mencionan Ollama, llama.cpp ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-sft (este) | no disponible (base 1B + 0.6B fusionados) | no disponible | sin benchmarks publicados | OSL-3.0 | Hugging Face |
| google/gemma-3-1b-it | ~1B | no disponible en la información | benchmarks públicos en la model card de Google | Gemma Terms | Hugging Face |
| Qwen/Qwen3-0.6B | ~0.6B | no disponible en la información | benchmarks públicos en la model card de Qwen | Apache 2.0 | Hugging Face |
| Otros SFT derivados de Gemma-3-1B | ~1B | varía | varía | varía | Hugging Face |

Nota: los datos de los modelos comparables provienen de fuentes externas a la información proporcionada y no se incluyen cifras concretas por no estar disponibles en la búsqueda.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor advierte que el modelo puede alucinar; no debe emplearse en decisiones críticas de seguridad, médicas, legales o financieras.
- Cobertura lingüística limitada al inglés (tag `language: en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada: dificulta planificar su uso en aplicaciones que requieran ventanas largas.
- Fusión experimental: al combinar componentes de dos familias distintas (Gemma y Qwen), la estabilidad numérica y la coherencia del modelo no están respaldadas por benchmarks públicos.
- Entrenamiento muy corto: las fases de SFT suman apenas unos pocos cientos de pasos, lo que sugiere un ajuste ligero y posibles carencias en seguimiento de instrucciones complejas.
- Licencia OSL-3.0: es una licencia copyleft; conviene revisar sus obligaciones antes de uso comercial o de redistribución derivada.
- Repositorio de 28,1 GB para un modelo de tamaño aparentemente reducido: puede deberse a checkpoints intermedios; conviene verificar el contenido antes de descargar.
- Los datos de benchmarks y de parámetros totales no están publicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Modelo base Gemma-3 1B: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3 0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Repositorio TRL: https://github.com/huggingface/trl

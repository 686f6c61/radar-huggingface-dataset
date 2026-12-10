# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo híbrido experimental creado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo MLP de Gemma-3 (1B) de Google y la atención de Qwen3-1.7B de Alibaba. El resultado es un transformer denso de aproximadamente 1.000 millones de parámetros (999.891.712 según safetensors) que hereda el tokenizador y la plantilla de chat de Gemma-3, con la atención de Qwen reproyectada a la dimensión oculta de Gemma.

El modelo no entrena desde cero: parte de una fusión de pesos y aplica un ajuste fino supervisado (SFT) breve, alrededor de 512 pasos de warm-start sobre UltraChat-200k y unos 256 pasos adicionales sobre una mezcla de MathInstruct y UltraChat, con rondas de realineamiento de embeddings. Incorpora escalado RoPE de tipo Yarn con una longitud máxima de posición declarada de 242.144 tokens, aunque la ventana efectiva útil no está validada de forma independiente.

Su relevancia es fundamentalmente de investigación: demuestra una técnica de fusión por capas (cuerpo de un modelo, atención de otro) y sirve como banco de pruebas para el marco teórico "Discrepancy Calculus" del autor. No es un modelo orientado a producción ni compite en benchmarks públicos; debe evaluarse como experimento arquitectónico reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (cuerpo MLP Gemma-3 + atención estilo Qwen3, fusionados a nivel de pesos) |
| Parametros totales | 999.891.712 (~1,0 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 242.144 tokens declarados vía RoPE scaling (Yarn, ratio 1:*); ventana efectiva no validada |
| Tipos de cuantizacion | No se publican GGUF ni cuantizaciones oficiales; pesos en safetensors bf16 (cuantización posible vía herramientas externas) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de Gemma-3 de 26 capas con dimensión oculta 1152 e intermedio MLP de 6912, y una atención de estilo Qwen3 reagrupada a 4 cabezas de 256 dimensiones por bloque (head_dim 128, hidden 2048, intermediate 6144, 16 cabezas de atención, 8 cabezas KV, 28 capas ocultas declaradas). Los tensores de atención de Qwen se proyectan y alinean a la dimensión oculta de Gemma; el tokenizador y la plantilla de chat son los de Gemma-3. La fusión se hace sin adaptadores, directamente en el espacio de pesos.

El entrenamiento es un SFT ligero con TRL 0.25.0 sobre Transformers 4.57.1 y PyTorch 2.8.0: unos 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, una ronda corta de 8 pasos de realineamiento de embeddings post-fusión y unos 256 pasos con TIGER-Lab/MathInstruct más UltraChat. No se documentan fases de RLHF ni DPO, ni el volumen total de tokens procesados. La innovación técnica principal es el propio método de fusión por capas con realineamiento de embeddings y el escalado RoPE Yarn, más que mejoras de eficiencia en inferencia.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Gemma-3 y etiquetas think para razonamiento paso a paso.
- Razonamiento aritmético y matemático básico, reforzado por el SFT sobre MathInstruct.
- Seguimiento de instrucciones de un solo turno y multi-turno, derivado del ajuste sobre UltraChat-200k.
- Soporte declarado de "stepwise reasoning" (razonamiento por pasos) mediante el formato de etiquetas think en el prompt.
- Capacidad multilingüe: limitada al inglés según la model card.
- Tool calling / function calling: no documentado ni verificado.
- Capacidades de agente multi-paso: no documentadas.
- Visión y audio: no soportados (solo texto).
- Modo thinking nativo: no confirmado más allá del formato de prompt.

## Casos de uso

- Investigación en fusión de modelos: sirve como caso reproducible para estudiar la fusión a nivel de pesos entre arquitecturas distintas (Gemma-3 y Qwen3) y el efecto del realineamiento de embeddings en la calidad final.
- Experimentos de razonamiento paso a paso: el formato de etiquetas think permite probar pipelines de cadena de pensamiento en un modelo de ~1B, útil para comparar con Qwen3-1.7B y Gemma-3-1B-it en tareas de MathInstruct.
- Prototipado de asistentes conversacionales en inglés: con ~1B parámetros cabe en una GPU de consumo y permite iterar rápidamente en flujos de chat antes de escalar a modelos mayores.
- Banco de pruebas para el marco Discrepancy Calculus: investigadores interesados en la teoría del autor pueden reproducir los experimentos de "jump sets" y "ghost imprinting" descritos en sus publicaciones.
- Educación y divulgación: ejemplo didáctico de cómo se combinan tokenizador, cuerpo y atención de modelos distintos, y de los problemas de alineación que surgen.
- Fine-tuning posterior: al ser un modelo pequeño con licencia OSL-3.0, sirve como base para SFT/RLHF experimental en dominios concretos en inglés, siempre que se respete la licencia.
- Evaluación de robustez de tokenizadores híbridos: útil para estudiar discrepancias entre el tokenizador de Gemma-3 y la atención de origen Qwen en textos largos o con código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2 GB para los pesos (1,0 B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 4-6 GB con contexto moderado.
- VRAM estimada en fp16: similar a bf16, ~2 GB de pesos.
- VRAM estimada en cuantización 8-bit: ~1,2 GB de pesos; en 4-bit: ~0,7 GB (requiere cuantización externa, no hay GGUF oficial).
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para bf16 con contexto corto; A100/H100 no son necesarias por tamaño, pero pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB e incluso en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag `text-generation-inference` en el repo), vLLM (compatibilidad no verificada por la fusión híbrida), llama.cpp/Ollama solo si se generan GGUF propios.
- Latencia y throughput: no disponibles; al ser ~1B parámetros, se espera throughput alto en GPU moderna, pero la arquitectura híbrida puede no estar optimizada en todos los runtimes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1,0 B | 242.144 (declarado) | OSL-3.0 | Hugging Face, transformers | Fusión híbrida experimental, solo inglés |
| Qwen/Qwen3-1.7B | 1,7 B | 32.768 nativo (extensible) | Apache-2.0 | Hugging Face, amplio ecosistema | Modelo base de la atención; multilingüe, con modo thinking |
| google/gemma-3-1b-it | ~1,0 B | 32.768 | Gemma Terms of Use | Hugging Face, gated | Modelo base del cuerpo; multimodal en la familia, esta variante solo texto |
| Meta Llama 3.2 1B Instruct | 1,2 B | 131.072 | Llama 3.2 Community License | Hugging Face, gated | Alternativa de ~1B con contexto largo y licencia restrictiva |

La comparación directa de rendimiento no es posible sin benchmarks publicados; los datos de la tabla reflejan parámetros, contexto y licencia, no calidad.

## Limitaciones y advertencias

- Riesgo alto de alucinación: el autor lo advierte explícitamente y no hay evaluaciones que lo cuantifiquen.
- No apto para decisiones críticas: el propio autor excluye usos médicos, legales, financieros o de seguridad.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en otros idiomas no está validado y probablemente sea pobre.
- Ventana de contexto: los 242.144 tokens son un valor declarado por RoPE scaling, no una ventana efectiva verificada; la calidad en contextos largos es desconocida.
- Arquitectura híbrida no estándar: la fusión de cuerpo Gemma con atención Qwen puede no ser compatible con optimizaciones de vLLM, TGI o llama.cpp sin trabajo adicional.
- Sin benchmarks: no hay MMLU, HumanEval ni GSM8K publicados, lo que impide comparar con alternativas establecidas.
- Licencia OSL-3.0: permite uso comercial con condiciones (incluida la obligación de compartir modificaciones bajo la misma licencia en ciertos casos); conviene revisarla antes de producción.
- Entrenamiento muy corto (~776 pasos SFT en total) y datasets limitados: la calidad esperada es la de un prototipo, no la de un modelo instruido pulido.
- Sin tool calling ni soporte de agentes documentado: integrarlo en pipelines que requieran function calling exige trabajo adicional.
- Repo de 8,1 GB para un modelo de 1B sugiere pesos duplicados o artefactos adicionales; verificar el contenido antes de descargar.
- Marco teórico del autor (Discrepancy Calculus) no validado por la comunidad: las afirmaciones sobre "ghost imprinting" y "jump sets" deben tratarse como hipótesis de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
- Colección DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069

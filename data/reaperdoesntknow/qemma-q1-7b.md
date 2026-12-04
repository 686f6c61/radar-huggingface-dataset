# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo híbrido experimental publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC (Research Division). Se construye mediante la fusión a nivel de pesos de dos modelos de distinta familia: el cuerpo y MLP de Gemma-3 (1B) de Google y la atención de Qwen3-1.7B de Alibaba, proyectada y alineada a la dimensión oculta de Gemma. No utiliza adaptadores: la combinación se realiza directamente sobre los tensores y se completa con un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo declara aproximadamente 1.000 millones de parámetros reales en safetensors (999.891.712), aunque el autor lo etiqueta comercialmente como "1.7B". Incorpora RoPE scaling de tipo YaRN con ratio 1:1 sobre un `max_position_embeddings` de 242.144, lo que sugiere una ventana de contexto teórica muy amplia, si bien no se documenta validación empírica de esa longitud. Está entrenado únicamente en inglés y se distribuye bajo licencia OSL-3.0.

Su relevancia es acotada y de carácter investigador: ejemplifica técnicas de fusión entre arquitecturas heterogéneas (Gemma y Qwen) y el marco teórico propio del autor, denominado Discrepancy Calculus (DISC). No cuenta con benchmarks publicados ni con validación independiente, por lo que debe tratarse como una prueba de concepto más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido por fusión de pesos: cuerpo/MLP de Gemma-3 (26 capas, hidden 1152, MLP 6912) + atención estilo Qwen (head_dim 128, hidden 2048, intermediate_size 6144, 16 cabezas de atención, 8 KV heads, 28 capas ocultas declaradas) |
| Parametros totales | 999.891.712 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_position_embeddings` = 242.144 con RoPE scaling YaRN ratio 1:1 (no validado empíricamente) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es una fusión híbrida a nivel de pesos sin adaptadores. El autor toma el backbone de Gemma-3 1B (26 capas, dimensión oculta 1152, MLP de 6912) y le injerta la atención de Qwen3-1.7B, reagrupada a las 4×256 cabezas de Gemma (head_dim 128, hidden 2048, intermediate_size 6144, 16 cabezas de atención y 8 KV heads). Las proyecciones se alinean a la dimensión oculta de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. La variante Q incorpora además RoPE scaling basado en YaRN con ratio 1:1 sobre un máximo de 242.144 posiciones, y una lógica de fusión actualizada que permite fusión por capa y realineamiento de embeddings posterior.

El entrenamiento combina una fase de warm-start de aproximadamente 512 pasos sobre HuggingFaceH4/ultrachat_200k, una ronda breve posterior a la fusión de 8 pasos para favorecer el realineamiento de embeddings, y una fase SFT de unas 256 iteraciones mezclando TIGER-Lab/MathInstruct y ultrachat_200k. El objetivo declarado es el seguimiento de instrucciones y el razonamiento paso a paso, con etiquetas think en la plantilla de chat. No se documentan fases de RLHF ni DPO, ni el número total de tokens procesados. Las versiones de framework empleadas son TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat propia de Gemma-3.
- Razonamiento paso a paso mediante etiquetas think en el prompt de sistema/usuario.
- Seguimiento de instrucciones tras el ajuste SFT sobre ultrachat_200k.
- Razonamiento matemático básico, incentivado por el entrenamiento con MathInstruct.
- Ayuda con código y análisis, según la sección de uso previsto de la model card.
- Base para ajuste fino adicional (SFT/RLHF), tal como declara el autor.
- Capacidad multilingüe: limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Investigación sobre fusión de modelos heterogéneos: sirve como banco de pruebas para estudiar cómo se comporta una atención de Qwen injertada en un cuerpo de Gemma, y para reproducir la metodología de fusión por capas descrita por el autor.
- Experimentos académicos sobre el marco Discrepancy Calculus: permite explorar las nociones de operador de discrepancia, conjuntos de salto y ghost imprinting en un modelo pequeño y manejable.
- Generación de texto en inglés para prototipos de chatbot: con su plantilla de chat de Gemma-3 y contexto declarado amplio, puede emplearse en demos de conversación multi-turno siempre que se validen las respuestas.
- Ajuste fino posterior (SFT) como punto de partida: al ser un modelo de ~1B parámetros, es asequible reentrenarlo en una sola GPU para tareas específicas de razonamiento o matemáticas.
- Razonamiento matemático elemental en entornos de investigación: el entrenamiento con MathInstruct lo hace adecuado para probar cadenas de razonamiento en problemas de nivel básico, sin garantías de corrección.
- Estudio de degradación y alucinación en fusiones: útil para medir cómo afecta la combinación de tokenizadores y arquitecturas distintas a la coherencia de las salidas.
- Docencia y divulgación: ejemplo didáctico de cómo se combinan dos modelos open source a nivel de pesos y de las limitaciones que ello conlleva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2 GB solo para pesos (≈1.000 M de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1-1,5 GB de pesos; en 4 bits, alrededor de 0,6-0,8 GB (no se distribuyen pesos cuantizados oficiales, habría que generarlos).
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, holgadamente, incluso en equipos con 8 GB de VRAM.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp u Ollama tras convertir a GGUF, aunque no se ofrece conversión oficial.
- Latencia y throughput: no disponibles; al ser un modelo de ~1B en bfloat16, la latencia por token debería ser baja en GPU consumer, pero no hay cifras publicadas.
- Nota: el repo ocupa 8,1 GB, muy por encima de lo esperado para 1B parámetros, lo que sugiere pesos duplicados o artefactos de entrenamiento; conviene revisar antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1.000 M (etiquetado 1.7B) | 242.144 declarados (YaRN, sin validar) | OSL-3.0 | Hugging Face, 1.939 descargas | Fusión experimental Gemma-3 + Qwen3, solo inglés, sin benchmarks |
| Qwen3-1.7B (base) | 1.700 M | 32.768 nativo (ampliable) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo original de atención; multilingüe y con benchmarks publicados |
| Gemma-3-1B-it (base) | ~1.000 M | 32.768 | Gemma Terms of Use | Hugging Face | Modelo original del cuerpo; instruido y multilingüe |
| SmolLM2-1.7B | 1.700 M | 8.192 | Apache 2.0 | Hugging Face | Alternativa pequeña con benchmarks y amplio ecosistema |

La comparación directa con los modelos base es la más informativa: Qemma hereda componentes de ambos pero no sus garantías de calidad, y su licencia OSL-3.0 es más restrictiva que Apache 2.0 para muchos usos comerciales.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación independiente: el rendimiento real es desconocido y podría ser inferior al de cualquiera de sus modelos base por separado.
- Riesgo elevado de alucinación: la model card lo reconoce explícitamente y no se documentan mitigaciones.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- La ventana de contexto de 242.144 tokens es una configuración teórica de RoPE (YaRN 1:1) sin validación empírica; el comportamiento más allá del contexto nativo de los modelos base es incierto.
- La fusión mezcla tokenizador de Gemma-3 con atención de Qwen3: posibles inconsistencias en la tokenización y en la plantilla de chat.
- El tamaño del repo (8,1 GB) no cuadra con 1B parámetros; verificar integridad de los pesos antes de usarlo.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de copyleft sobre obras derivadas y distribución del código fuente; revisar compatibilidad antes de integrar en productos propietarios.
- No apto para decisiones críticas (médicas, legales, financieras) según el propio autor.
- El marco teórico DISC y las referencias del autor (Structure Over Scale, Three Teachers to Dual Cognition, Discrepancy Calculus) no cuentan con revisión por pares conocida; tratar las afirmaciones como hipótesis.
- Sin soporte documentado de tool calling, agentes o multimodalidad; no asumir estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl

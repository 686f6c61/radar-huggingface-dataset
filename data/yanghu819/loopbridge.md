# yanghu819/LoopBridge

## Resumen
LoopBridge es una colección de adaptadores (checkpoints) para modelos transformer con arquitectura de profundidad recurrente ("looped transformers"), publicada por el usuario yanghu819 junto a un artículo titulado "Should Prefill and Decode Loop Equally?". El repositorio no contiene un modelo base entrenado desde cero, sino 24 adaptadores verificados por SHA256 que se aplican sobre modelos base concretos: los Ouro de ByteDance (1.4B y 2.6B, en versiones estándar y Thinking), TML-d24-varloop y Inkling-2-Mini de Thinking Machines.

El problema que aborda es la asimetría entre las fases de prefill y decode en modelos de profundidad recurrente: LoopBridge estudia si conviene aplicar el mismo número de "loops" (repeticiones del bloque recurrente) en prefill y en decode, y propone adaptadores ligeros (entre 0,017 % y 0,26 % de parámetros entrenables) que ajustan el comportamiento del modelo sin reentrenar los pesos base. La propuesta incluye variantes con y sin caché KV, configuraciones 4/3, 4/2, 4/1, 3/2, 3/1, 5/3 y adaptadores universales multi-profundidad.

La relevancia actual es doble: por un lado, ofrece una vía de bajo coste computacional para mejorar modelos recurrentes en tareas de agente y contexto largo (GPQA Diamond, GraphWalks 256K, MRCR 512K, BrowseComp-Plus, tau²-bench); por otro, publica adaptadores listos para vLLM con verificación de integridad byte a byte, lo que facilita la reproducibilidad. El repositorio ocupa 13,3 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped), adaptadores sobre base; variantes sparse-MoE (TML-d24-varloop, Inkling-2-Mini) y dense (Ouro) |
| Parámetros totales | No disponible para los modelos base; adaptadores entre 4,46M y 68,9M de parámetros entrenables |
| Parámetros activos | No disponible (los modelos base TML-d24-varloop e Inkling-2-Mini son sparse-MoE de 26,4B, pero no se detalla el número de activos) |
| Longitud de contexto | Hasta 512K evaluado (MRCR 512K); GraphWalks 256K; no se especifica el máximo nativo |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`); adaptadores LoRA fusionados o de solo KV; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento
Los modelos base son transformers de profundidad recurrente: un mismo bloque se aplica varias veces ("loops") sobre el estado oculto, lo que permite aumentar la capacidad efectiva sin incrementar el número de parámetros. LoopBridge introduce adaptadores que modifican el comportamiento de esos loops de forma asimétrica entre prefill y decode. Las variantes "kvonly" (por ejemplo, `loopbridge-4x3-kvonly-12m`) entrenan únicamente las proyecciones de clave y valor (r=0), mientras que las variantes "onpolicy" fusionan LoRA en los pesos. También existen variantes "V-only" con mapas de clave congelados (`--freeze-key-maps`) para mitigar la deriva de claves NoPE.

El entrenamiento se realizó sobre datos publicados en `yanghu819/LoopBridge-Data` (9 archivos) y se evaluó con configuraciones oficiales de Thinking Machines: temperatura 1.0, top_p 1.0, avg@4 en GPQA Diamond, GraphWalks 256K y MRCR 512K; avg@2 en BrowseComp-Plus; avg@4 en tau²-bench con Qwen3-235B como evaluador externo. Los adaptadores tienen entre 4,46M y 68,9M de parámetros entrenables (0,017 %–0,26 % del total), y las duraciones de entrenamiento van de 12M a 48M de pasos o tokens según la variante. La innovación principal es el control explícito de la relación de loops prefill/decode y la compatibilidad day-0 con vLLM.

## Capacidades
- Generación de texto y razonamiento de múltiples pasos sobre modelos base Ouro, TML-d24-varloop e Inkling-2-Mini.
- Razonamiento matemático y científico (evaluado en GPQA Diamond, con resultados como 83,8 % en Maj@8 para la variante 4/2 on-policy).
- Manejo de contexto largo: evaluado en GraphWalks 256K y MRCR 512K, con resultados de hasta 86,9 % en MRCR para la variante 4/3 V-only.
- Comportamiento agéntico y tool calling: evaluado en tau²-bench (hasta 75,4 %) y BrowseComp-Plus (hasta 48,7 %).
- Soporte de modo "thinking" en las variantes Ouro-2.6B-Thinking y Ouro-1.4B-Thinking.
- Adaptadores universales multi-profundidad (por ejemplo, `loopbridge-univ-0synth-18m`) que funcionan con varias relaciones de loops (4/3, 4/2, 3/2).
- Compatibilidad con vLLM para despliegue en producción.

## Casos de uso
- Razonamiento científico asistido: usar la variante 4/2 on-policy sobre TML-d24-varloop para responder preguntas de nivel GPQA Diamond, aprovechando el 83,8 % en Maj@8 y la integración con vLLM para servir múltiples muestras por consulta.
- Agentes autónomos con herramientas: desplegar la variante 4/3 flagship (`loopbridge-4x3-kvonly-12m`) en un pipeline de agente que necesite tau²-bench al 75,4 %, con la ventaja de que solo se entrenan 6,55M de parámetros y el adaptador es ligero.
- Recuperación y razonamiento sobre documentos largos: emplear la variante 4/3 V-only con mapas de clave congelados para tareas de MRCR 512K, donde alcanza 86,9 %, útil en análisis de contratos, expedientes o corpus extensos.
- Búsqueda web aumentada: integrar la variante 4/3 en un sistema BrowseComp-Plus (48,7 % y Conf@4 del 61,2 % en 112 s) para responder preguntas que requieren navegación y síntesis de fuentes.
- Investigación en arquitecturas recurrentes: usar los checkpoints de control (3/1, 4/1, 5/3) para reproducir las tablas del artículo y estudiar el efecto de la asimetría prefill/decode sin reentrenar los modelos base.
- Evaluación de adaptadores multi-profundidad: el adaptador universal `loopbridge-univ-0synth-18m` permite servir una sola pieza para varias relaciones de loops, simplificando el mantenimiento en entornos con distintos presupuestos de cómputo.
- Despliegue en clústeres con vLLM: al ser adaptadores de pequeño tamaño y compatibles day-0 con vLLM, se pueden cargar junto al modelo base en GPUs NVIDIA para servir cargas de trabajo de razonamiento y agentes con latencias controladas (por ejemplo, 57 s para GPQA Maj@8 en la variante 4/2).

## Benchmarks y rendimiento
Resultados publicados en la model card (configuración oficial de Thinking Machines, T=1.0, top_p=1.0, avg@4 salvo indicación):

| Variante | GPQA Diamond | GraphWalks 256K | MRCR 512K | BrowseComp-Plus | tau²-bench |
|---|---|---|---|---|---|
| `loopbridge-4x3-kvonly-12m` | No disponible | No disponible | No disponible | 48,7 % (Conf@4 61,2 %) | 75,4 % |
| `loopbridge-4x2-kvonly-12m` | +2,4* vs base | No disponible | No disponible | 43,9 % (Conf@4 58,4 %) | 73,0 % |
| `loopbridge-4x2-onpolicy-24m` | 83,8 % (Maj@8) | No disponible | No disponible | No disponible | No disponible |
| `loopbridge-4x1-v8-hybrid-24m` | 79,5 % (Maj@8) | No disponible | No disponible | 39,5 % | 60,6 % |
| `loopbridge-4x1-24m` | No disponible | No disponible | No disponible | 38,7 % | 61,6 % |
| `loopbridge-3x1-24m` | No disponible | No disponible | No disponible | 38,7 % | 60,4 % |
| `loopbridge-4x2-v7-vonly-32m` | 80,8 % | 58,4 % | 76,9 % | No disponible | No disponible |
| `loopbridge-4x3-v8-vonly-24m` | 81,9 % | 64,0 % | 86,9 % | No disponible | No disponible |
| `loopbridge-4x3-onpolicy-12m` | No disponible | No disponible | 82,2 % | No disponible | No disponible |

(*) Diferencias relativas al modelo base indicadas en la model card; no se detalla el valor absoluto del base en todos los casos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 13,3 GB, pero los modelos base (hasta 26,4B sparse-MoE) requieren bastante más memoria que el tamaño del adaptador.
- GPU recomendadas: NVIDIA con soporte vLLM (A100, H100, L40S, etc.); la model card menciona "isolated NVIDIA GPU live vLLM" sin especificar modelo.
- Cabe en GPU de consumo: no disponible; depende del modelo base elegido y de la cuantización, que no se documenta.
- Opciones de despliegue: vLLM (soporte day-0 indicado), PyTorch nativo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: se reportan tiempos de evaluación (por ejemplo, 57 s para GPQA Maj@8 en 4/2 on-policy, 74 s para BrowseComp-Plus Conf@4 en 4/2, 112 s en 4/3), pero no throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopBridge (adaptadores) | 4,46M–68,9M entrenables sobre bases de hasta 26,4B | Hasta 512K evaluado | Loops asimétricos prefill/decode | MIT | Hugging Face, ModelScope |
| Ouro-2.6B / Ouro-1.4B (ByteDance) | 1,4B–2,6B dense | No disponible | Transformer recurrente base | No disponible | ModelScope |
| TML-d24-varloop (Thinking Machines) | 26,4B sparse-MoE | No disponible | Looped transformer de investigación | No disponible | Hugging Face |
| Inkling-2-Mini (Thinking Machines) | No disponible (variante Mini) | No disponible | Looped transformer de investigación | No disponible | Hugging Face |

## Limitaciones y advertencias
- El repositorio contiene adaptadores, no un modelo autónomo: es imprescindible descargar el modelo base correspondiente (Ouro, TML-d24-varloop o Inkling-2-Mini) y aplicar el checkpoint, lo que añade complejidad operativa.
- Los resultados publicados provienen de configuraciones de evaluación muy concretas (T=1.0, top_p=1.0, avg@4, evaluador Qwen3-235B para tau²-bench); no se garantiza que se reproduzcan en otros ajustes de decodificación.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe; la ficha no puede confirmar calidad fuera del inglés.
- Riesgo de alucinación no cuantificado en la información disponible; al ser modelos de razonamiento, conviene aplicar verificación externa en producción.
- Las variantes "V-only" con mapas de clave congelados están pensadas para mitigar la deriva NoPE; su uso fuera de ese escenario no está validado.
- Aunque la licencia es MIT, los modelos base tienen sus propias licencias (no detalladas aquí), que pueden imponer restricciones adicionales al uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (diciembre de 2026) sin validación comunitaria amplia.
- No se especifican tipos de cuantización ni formatos GGUF/safetensors, lo que limita el despliegue en entornos de bajos recursos.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/yanghu819/LoopBridge
- Repositorio GitHub y artículo: https://github.com/yanghu819/loopbridge
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/yanghu819/LoopBridge-Data
- Dataset en ModelScope: https://modelscope.cn/datasets/torushy/LoopBridge-Data
- Mirror en ModelScope: https://modelscope.cn/models/torushy/LoopBridge
- Ouro-2.6B: https://modelscope.cn/models/bytedance-community/Ouro-2.6B
- Ouro-2.6B-Thinking: https://modelscope.cn/models/bytedance-community/Ouro-2.6B-Thinking
- Ouro-1.4B: https://modelscope.cn/models/bytedance-community/Ouro-1.4B
- Ouro-1.4B-Thinking: https://modelscope.cn/models/bytedance-community/Ouro-1.4B-Thinking
- TML-d24-varloop-research: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini

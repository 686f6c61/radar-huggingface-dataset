# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.500.5297 es un checkpoint intermedio de un ajuste fino (fine-tuning) sobre meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de los pesos correspondientes al paso 500 de un plan de entrenamiento de 5.297 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemo_s1, con el brazo experimental SRmemo y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del artefacto sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulada para agentes), aunque la model card no lo confirma explícitamente.

La relevancia de este checkpoint es acotada: al ser un estado intermedio de entrenamiento (paso 500 de 5.297) y no un modelo final, su utilidad principal es la reproducibilidad de experimentos y la inspección de la evolución del ajuste fino. Cuenta con 3.606.752.256 parámetros reales en safetensors y un repositorio de 7,2 GB, coherente con pesos en precisión completa o media para un modelo de ~3,6B de parámetros.

La model card es extremadamente escueta: solo indica la licencia, el modelo base y la procedencia de los pesos, señalando que el estado del optimizador no se publica y que la carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No hay información sobre datos de entrenamiento, idiomas, benchmarks ni capacidades específicas más allá de las heredadas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, propia de la familia Llama 3.2. Este checkpoint no modifica la arquitectura, sino que aplica un ajuste fino supervisado sobre ella. El nombre del artefacto (SRmemo, bs4-s1, ILSR) apunta a una variante de entrenamiento con memoria de estado recurrente o memorización de secuencias, batch size 4 y una etapa inicial (s1), pero la model card no detalla la metodología.

El entrenamiento se enmarca en un plan de 5.297 pasos, del cual este artefacto corresponde al paso 500 (aproximadamente el 9,4% del total). La model card indica que los pesos se publican sin el estado del optimizador y que la carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales sobre el ajuste supervisado. El contexto de la ejecución (imagined-experience, WebShop) sugiere un entrenamiento orientado a agentes en entornos simulados de compra, pero esto no se confirma en la documentación disponible.

## Capacidades

- Generación de texto y razonamiento conversacional: heredadas del modelo base Llama-3.2-3B-Instruct, si bien el ajuste fino intermedio puede alterar el comportamiento respecto al original.
- Soporte de tool calling / function calling: el modelo base lo soporta; no se confirma que este checkpoint lo preserve tras el ajuste.
- Razonamiento multi-paso y uso como agente: el nombre del artefacto (webshop) sugiere entrenamiento para tareas de agente en entornos de compra, pero no hay documentación que lo verifique.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 500 frente a otros brazos experimentales del mismo plan, usando la carpeta `resume/` para restaurar la configuración exacta.
- Investigación sobre dinámica de entrenamiento: al ser un estado intermedio, sirve para estudiar cómo evolucionan las capacidades del modelo a lo largo de un plan de 5.297 pasos, comparando el paso 500 con checkpoints posteriores.
- Evaluación de técnicas de memoria de estado (SRmemo): útil para medir el impacto de esta variante de entrenamiento en tareas de retención de contexto largo antes de completar el plan.
- Prototipado de agentes en entornos WebShop: si el ajuste está orientado a compra simulada, puede emplearse en pruebas tempranas de agentes que navegan catálogos y ejecutan acciones, aunque con la cautela de ser un checkpoint no final.
- Docencia y divulgación: como ejemplo práctico de artefacto intermedio de fine-tuning publicado en Hugging Face, con trazabilidad de configuración y dataset.
- Análisis de licencias y cumplimiento: útil para estudiar cómo se aplican las restricciones de la licencia llama3.2 a checkpoints derivados publicados por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 en una sola GPU consumer.
- ¿Cabe en GPU consumer? Sí: en FP16 cabe en GPUs con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en cuantización 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se genere una versión cuantizada a partir de los safetensors publicados (no se incluyen GGUF en el repositorio).
- Latencia y throughput: no disponibles; al ser un modelo de ~3,6B de parámetros, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.500.5297 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio (paso 500 de 5.297) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, ajustado para instrucciones, ampliamente validado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable a 131.072) | Apache 2.0 | Hugging Face (oficial) | Alternativa con licencia permisiva y buen rendimiento multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face (oficial) | Alternativa de Microsoft con licencia muy permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.297), no un modelo final; su calidad y estabilidad no están garantizadas.
- No hay información sobre sesgos, alucinación o comportamiento específico tras el ajuste; se heredan los riesgos del modelo base Llama-3.2-3B-Instruct.
- La model card no documenta idiomas, datos de entrenamiento ni evaluación, lo que impide validar su idoneidad para producción.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de cualquier despliegue.
- El estado del optimizador no se publica, por lo que la reanudación exacta del entrenamiento requiere acceso a la máquina original o a la configuración de `resume/`.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.
- No se incluyen versiones cuantizadas (GGUF, AWQ, GPTQ), lo que obliga a generarlas manualmente para despliegue en hardware limitado.
- El nombre del artefacto sugiere un uso orientado a WebShop, pero no se confirma; usarlo en otros dominios sin evaluación previa es arriesgado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

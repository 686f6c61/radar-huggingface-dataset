# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general nuevo, sino de un punto intermedio de un entrenamiento más largo: concretamente, los pesos correspondientes al paso 3.000 de un calendario de 5.053 pasos. El nombre del repositorio sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulada para agentes) con una variante de método denominada MemoSim y un tamaño de batch de 4.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer denso de 3.212.749.824 parámetros. El repositorio contiene únicamente los pesos en formato safetensors (12,9 GB en total, lo que implica pesos en precisión completa o bf16 junto con posibles estados auxiliares), mientras que el estado del optimizador permanece en la máquina de entrenamiento. La carpeta `resume/` del repositorio alberga la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

Su relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, pensado para quienes replican o continúan el experimento del autor (rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience). No está pensado como modelo de producción ni como sustituto del Llama 3.2 3B Instruct original, sino como evidencia intermedia de un proceso de entrenamiento sobre tareas de agente en entornos web simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct, 128.000 tokens segun la familia base, sin confirmar en este checkpoint) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors); compatible con cuantizacion posterior via llama.cpp, GPTQ o AWQ al derivar de Llama 3.2 |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin declarar en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3.000 de 5.053 |
| Tamano del repositorio | 12,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y tokenizador BPE de 128.256 entradas. Este checkpoint no modifica la arquitectura, sino que ajusta los pesos mediante fine-tuning supervisado (o un método derivado) sobre un entorno de agente. El nombre del repositorio indica la tarea WebShop (compra simulada en tiendas web), un brazo de entrenamiento llamado MemoSim, batch size 4 e "ILSR" como posible acrónimo del método de aprendizaje. La rama de git `repro/srreal` y el run `NR_RUN=srrwsmemoq` identifican la ejecución concreta.

El entrenamiento se detuvo en el paso 3.000 de un total de 5.053, por lo que estos pesos representan un estado intermedio, no el modelo final de la campaña. El repositorio no incluye el estado del optimizador, solo los pesos y la carpeta `resume/` con la configuración, hashes del dataset y commit de git. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se documentan innovaciones técnicas adicionales más allá del propio método MemoSim, cuyo detalle no aparece en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos web simulados (WebShop), presumiblemente con interacción multi-paso.
- Soporte de instrucciones en formato chat (heredado del modelo base Instruct).
- Capacidad multilingüe heredada de Llama 3.2 (no verificada en este checkpoint).
- Tool calling y function calling: no confirmado en este checkpoint; el modelo base Llama 3.2 3B Instruct soporta tool calling, pero el fine-tuning puede haber alterado esta capacidad.
- Modo thinking explícito: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Reproducción de experimentos de agente en WebShop: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 3.000 frente a otros brazos del mismo run, usando la configuración de `resume/`.
- Investigación sobre métodos de memoria y simulación (MemoSim): sirve como punto de control para analizar cómo evoluciona el comportamiento del agente a lo largo del entrenamiento.
- Evaluación de fine-tuning intermedio: útil para estudiar la curva de aprendizaje y decidir si continuar hasta el paso 5.053 o ajustar hiperparámetros.
- Baseline para comparativas de agentes en entornos de compra simulada: al derivar de Llama 3.2 3B Instruct, permite contrastar el efecto del ajuste frente al modelo original.
- Docencia y experimentación académica: modelo pequeño (3B) que cabe en GPU de consumo y permite reproducir pipelines de entrenamiento de agentes con recursos limitados.
- Desarrollo de prototipos de asistentes de compra: aunque no está pensado para producción, puede emplearse para validar flujos de decisión en entornos simulados antes de pasar a un modelo mayor.
- Análisis de reproducibilidad: la inclusión de hashes de dataset y commit de git facilita auditorías de experimentos y verificación de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits cabe incluso en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a los formatos correspondientes.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de fine-tuning para WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, propósito general, con tool calling |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar, licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.053, por lo que el modelo no ha completado su calendario de entrenamiento y su rendimiento puede ser inferior al de un modelo final.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en tareas generales ni en WebShop.
- Riesgo de alucinación: heredado de Llama 3.2 3B Instruct y potencialmente incrementado por el ajuste sobre una tarea específica.
- Sesgos conocidos: los del modelo base Llama 3.2, no evaluados en este checkpoint.
- Idiomas: no declarados; el fine-tuning podría haber reducido la competencia multilingüe del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier uso en producción.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este punto sin la configuración y el estado guardados en la máquina original, aunque `resume/` documenta la configuración.
- Uso previsto de investigación: cero descargas y ausencia de pipeline declarado sugieren que no está validado para producción.
- Contexto: aunque el modelo base soporta 128.000 tokens, no se confirma que este checkpoint conserve esa ventana tras el fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

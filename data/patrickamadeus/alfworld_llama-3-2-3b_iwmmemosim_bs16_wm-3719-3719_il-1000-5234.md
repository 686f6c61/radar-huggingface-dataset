# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1000.5234

## Resumen

alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1000.5234 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo forma parte de un experimento de investigación sobre "experiencia imaginada" (imagined experience) aplicada a tareas de agente en el entorno ALFWorld, un benchmark de mundos de texto domésticos donde un agente debe completar tareas como mover objetos o limpiar superficies mediante comandos en lenguaje natural.

El checkpoint corresponde al paso 1.000 de un entrenamiento planificado de 5.234 pasos, con un tamaño de batch de 16, bajo el brazo experimental etiquetado como IWM (probablemente "Imagined World Model" o "Imagined Experience World Model") en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo codifica los hiperparámetros e identificadores del experimento (WM.3719.3719_IL.1000.5234).

Se trata de un artefacto de investigación, no de un modelo listo para producción: no incluye model card descriptiva, no declara pipeline, idiomas ni resultados de evaluación, y acumula cero descargas y cero "likes" en el momento de la consulta. Su interés es fundamentalmente académico, para quienes investigan el ajuste de modelos pequeños en tareas de agente y planificación multi-paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 (3,6 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama-3.2-3B-Instruct; el autor no la declara) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantizaciones estándar de llama.cpp/vLLM, aunque no se documentan) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parámetros con atención causal estándar. El checkpoint no modifica la arquitectura: es un ajuste fino supervisado (o de preferencias, no se especifica) sobre el modelo instruct ya entrenado por Meta.

Los detalles de entrenamiento son escasos. El autor indica que se trata del paso 1.000 de un schedule de 5.234 pasos, con batch size 16, dentro de un brazo experimental denominado IWM y la rama repro/srreal del repositorio imagined-experience. El nombre del modelo sugiere el uso de "experiencia imaginada" (imagined experience) y un componente de "world model" (WM), probablemente entrenado sobre trayectorias del entorno ALFWorld. El repositorio resume/ contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git, pero esa información no se ha incluido en la model card pública. No se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredadas del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos de texto tipo ALFWorld: interpretación de observaciones, selección de acciones y planificación multi-paso.
- Razonamiento multi-paso y descomposición de tareas domésticas (localizar objetos, moverlos, limpiar, calentar, etc.).
- Soporte de instrucciones en formato conversacional (chat), al derivar de un modelo instruct.
- Capacidad multilingüe: no documentada específicamente para este checkpoint; la del modelo base no se detalla en la información disponible.
- Tool calling / function calling: no documentado para este checkpoint (el modelo base Llama-3.2-3B-Instruct lo soporta de forma limitada, pero no se confirma en este ajuste).
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo y experiencia imaginada: el checkpoint sirve como referencia para reproducir el experimento IWM y comparar el efecto del entrenamiento en el paso 1.000 frente a checkpoints posteriores.
- Evaluación de agentes en ALFWorld: permite medir la tasa de éxito en tareas domésticas de texto y estudiar la degradación o mejora respecto al modelo base.
- Estudio de ajuste fino de modelos pequeños (3B) para planificación: útil para analizar cuánto puede un modelo de 3,6 mil millones de parámetros aprender tareas de agente con un presupuesto de entrenamiento limitado.
- Reproducibilidad de experimentos: al incluir la configuración exacta en resume/, facilita la réplica del entrenamiento y la comparación de hiperparámetros.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones para aumentar datasets de entrenamiento de agentes.
- Análisis de alucinación en entornos de agente: permite estudiar cómo un modelo pequeño inventa objetos o acciones inexistentes en el mundo de ALFWorld.
- Baseline para ablaciones: comparar el brazo IWM con otras variantes del mismo repositorio (por ejemplo, sin world model) en igualdad de condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 4 GB; en 4 bits (GGUF Q4_K_M), aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante), y en 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. En una RTX 4090 en FP16 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación en el paso 1.000 de 5.234 |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128k tokens (según Meta) | llama3.2 | Hugging Face (ampliamente usado) | Modelo base; sin ajuste específico para ALFWorld |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia MIT |

La comparación de rendimiento en ALFWorld no está disponible para este checkpoint ni para los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay métricas de rendimiento, por lo que no se recomienda su uso en producción sin una evaluación propia.
- Checkpoint intermedio: corresponde al paso 1.000 de 5.234, por lo que probablemente no ha alcanzado su máximo rendimiento.
- Riesgo de alucinación: al ser un modelo de 3B ajustado para agentes, puede inventar objetos, ubicaciones o acciones no presentes en el entorno.
- Idiomas no documentados: se desconoce si el ajuste conserva la competencia multilingüe del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial (política de uso aceptable de Llama 3.2) y obligaciones de atribución; no es una licencia de código abierto permisiva.
- Sin model card descriptiva: no se documentan sesgos, datos de entrenamiento ni limitaciones específicas.
- Cero descargas y cero "likes": no hay evidencia de validación por parte de la comunidad.
- El estado del optimizador no se incluye: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de resume/.
- Fecha de creación futura (2026-12-13): metadato anómalo que conviene verificar antes de confiar en la trazabilidad del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ALFWorld: https://alfworld.github.io/

# ParadiseYu/TFRT-Qwen3-8B-Math-a0.25

## Resumen

TFRT-Qwen3-8B-Math-a0.25 es un ajuste fino del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario ParadiseYu. No se trata de un modelo entrenado desde cero, sino de una transferencia de capacidad matemática sin entrenamiento (training-free, TFRT) desde un modelo menor, Qwen3-4B, que sí había pasado por un proceso de aprendizaje por refuerzo (RL) sobre tareas de matemáticas. El resultado es un checkpoint de 8.190.735.360 parámetros que hereda la base densa de Qwen3-8B y le aplica una actualización de pesos compilada (denominada gradW) escalada por un factor alpha de 0,25.

El interés técnico del modelo reside en su método: en lugar de reentrenar el modelo de 8B con RL, el autor calcula una actualización de pesos a partir de rollouts de un modelo de 4B ya entrenado con RL y la aplica al modelo mayor. Este checkpoint forma parte de un barrido de valores de alpha (0,1 / 0,2 / 0,25 / 0,3 / 0,35 / 0,4 / 0,5) construido sobre una única actualización gradW compartida, calculada el 5 de diciembre de 2026 a partir del fichero rollouts_B.jsonl. Todos los checkpoints del barrido difieren únicamente en el valor de alpha.

La relevancia es doble: por un lado, explora si es posible transferir capacidades adquiridas por RL entre modelos de distinto tamaño sin coste de entrenamiento; por otro, lo hace sobre Qwen3-8B, un modelo denso de 8B parámetros con contexto largo y modo de razonamiento, ampliamente utilizado en entornos de producción. La model card es muy escueta: no detalla licencia, idiomas ni composición de datos, y limita la evaluación a un protocolo concreto (modo no-thinking, temperatura 1, top-p 1, max_tokens 39936, avg@32) sobre cuatro benchmarks de matemáticas de competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); no se detalla en la model card |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible; el repo contiene pesos en safetensors sin cuantizaciones publicadas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Metodo de ajuste | TFRT (training-free RL transfer), alpha = 0,25 |
| Tamano del repo | 16,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8B parámetros. La model card no describe capas, cabezas de atención ni configuración interna, por lo que los detalles arquitectónicos deben consultarse en la documentación del modelo base. Lo que sí documenta el autor es el procedimiento de ajuste: se parte de un modelo Qwen3-4B que ha recibido RL sobre matemáticas (checkpoint del paso 500) y se extraen rollouts (fichero rollouts_B.jsonl). A partir de esos rollouts se calcula una actualización de pesos compilada, gradW, fechada el 5 de diciembre de 2026. Esa actualización se aplica al modelo Qwen3-8B escalada por un coeficiente alpha; en este checkpoint, alpha = 0,25.

El aspecto diferencial es que no hay un bucle de entrenamiento sobre el modelo de 8B: la actualización se transfiere directamente, de ahí la denominación training-free. El barrido de alpha permite explorar cuánta de la capacidad matemática del modelo de 4B conviene inyectar en el de 8B, equilibrando la mejora en tareas matemáticas con la posible degradación de otras capacidades. La model card advierte de una inconsistencia de procedencia: el checkpoint con alpha = 0,2 del repositorio ParadiseYu/TFRT-Qwen3-8B-Math proviene de un cálculo de gradW anterior, mientras que los checkpoints de este barrido comparten la misma gradW. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO adicionales sobre el modelo final.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3-8B.
- Razonamiento matemático reforzado: el objetivo declarado del ajuste es transferir capacidad matemática adquirida por RL desde Qwen3-4B.
- Evaluado específicamente en problemas de competición (AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) bajo un protocolo concreto.
- Modo de razonamiento de Qwen3: la evaluación se realiza en modo no-thinking, pero el modelo base soporta etiquetas think.
- Soporte de tool calling y function calling: no confirmado en la model card; debe verificarse contra el modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Capacidades de visión o audio: no disponibles (Qwen3-8B es un modelo de texto).

## Casos de uso

- Evaluación de investigación sobre transferencia de capacidades: el modelo sirve como punto de comparación en el barrido de alpha para estudiar si el RL transferido desde un modelo de 4B mejora al de 8B sin reentrenar. Es adecuado porque todos los checkpoints comparten gradW y solo cambia el escalado.
- Resolución de problemas matemáticos de competición en pipelines de evaluación: útil para reproducir el protocolo declarado (no-thinking, T = 1, top-p 1, max_tokens 39936, avg@32) sobre AIME y HMMT y comparar con el Qwen3-8B original.
- Generación de soluciones paso a paso en entornos educativos: el modelo puede producir razonamientos matemáticos detallados, aunque requiere validación humana por el riesgo de alucinación en pasos intermedios.
- Prototipado de asistentes de cálculo simbólico: combinado con un verificador externo, puede proponer derivaciones y comprobaciones numéricas en cuadernos de investigación.
- Benchmarking interno de ajustes ligeros: como checkpoint de un barrido con siete valores de alpha, permite medir el coste/beneficio de cada escalado antes de adoptar una variante en producción.
- Base para experimentos de destilación o merging: al ser un ajuste de bajo coste sobre Qwen3-8B, puede servir como punto de partida para técnicas de model merging o para estudiar la transferencia entre tamaños.

## Benchmarks y rendimiento

La model card define el protocolo de evaluación (no-thinking, temperatura 1, top-p 1, max_tokens 39936, avg@32 sobre AIME24, AIME25, HMMT25 Feb y HMMT25 Nov), pero no publica los resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con TGI), vLLM y llama.cpp/Ollama previa conversión a GGUF, que no está publicada.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFRT-Qwen3-8B-Math-a0.25 | 8,19B | no disponible (heredado de Qwen3-8B) | TFRT, alpha 0,25 | no disponible | Hugging Face |
| Qwen/Qwen3-8B | 8,19B | definido en su model card | Base preentrenada + post-entrenamiento | definida en su model card | Hugging Face |
| ParadiseYu/TFRT-Qwen3-8B-Math (alpha 0,2) | 8,19B | no disponible | TFRT, alpha 0,2, gradW anterior | no disponible | Hugging Face |
| Qwen3-4B con RL matemático (paso 500) | ~4B | definido en su model card | RL sobre matemáticas | definida en su model card | Referenciado como origen |

La comparación de rendimiento con estas alternativas no puede establecerse porque la model card no publica métricas numéricas. La diferencia principal frente a Qwen3-8B es el ajuste TFRT; frente al checkpoint alpha 0,2, la única diferencia es el valor de alpha y la procedencia de gradW.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse la licencia de Qwen3-8B y aclararse con el autor.
- No se documentan idiomas soportados ni sesgos conocidos; al heredar Qwen3-8B, arrastra los sesgos de su base y de los datos de RL del modelo de 4B.
- Riesgo de alucinación en razonamientos matemáticos: la transferencia de RL no garantiza corrección formal; se recomienda verificación externa en producción.
- El ajuste es training-free y de bajo coste, por lo que la mejora puede ser frágil fuera del protocolo evaluado (no-thinking, T = 1, top-p 1) o en dominios distintos de las matemáticas de competición.
- El checkpoint alpha 0,2 del repositorio principal proviene de un gradW distinto, lo que complica comparaciones directas entre checkpoints si no se tiene en cuenta.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional de conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni resultados de terceros.
- La fecha de creación (diciembre de 2026) y la ausencia de resultados numéricos hacen recomendable tratar el modelo como experimental hasta disponer de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math-a0.25
- Checkpoint alpha 0,2 del mismo autor: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

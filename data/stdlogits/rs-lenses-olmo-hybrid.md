# stdlogits/rs-lenses-olmo-hybrid

## Resumen

R-lens y S-lens para Olmo Hybrid 7B es un conjunto de lentes lineales de interpretabilidad publicadas por stdlogits, no un modelo generativo. Cada lente es una matriz que transforma un vector interno del modelo en un ranking sobre el vocabulario, permitiendo leer qué token "espera" el modelo en una capa concreta. Se ajustan sobre cuatro checkpoints de la familia Olmo Hybrid 7B de AI2 (base, Instruct SFT, Instruct DPO y Think SFT), todos con arquitectura híbrida de Gated DeltaNet y atención softmax.

El paquete cubre dos direcciones de lectura: la R-lens (residual a salida, análoga a una logit lens generalizada mediante matrices jacobianas) y la S-lens (embeddings de entrada a una capa intermedia, que revela qué entradas producen un vector dado). Ambas se ajustan con un único estimador sobre los mismos 1.000 documentos web, lo que permite comparar entre capas y entre checkpoints de forma controlada.

La relevancia es doble: por un lado, extiende las técnicas de lens a una arquitectura híbrida poco explorada (DeltaNet con decaimiento y regla delta, sin codificación posicional en las capas de atención); por otro, publica el catálogo derivado de neuronas MLP, neuronas de atención y cabezas de atención leídas a través de estas lentes. El repositorio ocupa 30,2 GB y la licencia es CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices jacobianas) sobre Olmo Hybrid 7B (Gated DeltaNet + atención softmax) |
| Parámetros totales | No disponible (el modelo base es de 7B; el repo contiene matrices de lentes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (matrices en fp32) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (PyTorch, fp32) |

## Arquitectura y entrenamiento

El modelo subyacente, Olmo Hybrid 7B, tiene 32 capas y anchura d=3.840, e intercala tres capas de Gated DeltaNet con una de atención softmax (24 y 8 capas respectivamente). Las capas DeltaNet normalizan las entradas de sus subcapas (como Qwen3.5) y sus claves miden 96, con valores de 192; las capas de atención normalizan sus salidas (como OLMo 3) y no usan codificación posicional, de modo que el orden llega a través de las capas DeltaNet. Las compuertas elementales de DeltaNet (`norm(o) · silu(z)`) hacen que cada canal de salida se comporte como una neurona con simetría propia.

Las lentes se ajustan con un único estimador sobre 1.000 documentos web. La R-lens mapea la salida de la capa L (o la entrada de su MLP) a la salida de la penúltima capa, usando la norma final y la matriz de desanclaje `W_U`; las matrices `J[n−2]` y `J[n−1]` son la identidad. La S-lens mapea los embeddings de tokens a la entrada del MLP de la capa L (o a su salida) mediante matrices `K[L]`. Cada fichero es un diccionario de matrices fp32 por capa, de tamaño [d, d] (59 MB por capa, 1,9 GB por fichero). La fiabilidad se reporta como diferencia entre mitades (split-half) por capa, en el rango 0,00-0,08 para las cuatro variantes.

## Capacidades

- Lectura de representaciones internas: convierte un vector residual en un ranking de tokens mediante la R-lens.
- Lectura inversa: identifica qué entradas de embedding producen un vector dado mediante la S-lens.
- Cobertura de cuatro checkpoints: base, Instruct SFT, Instruct DPO y Think SFT, cada uno con sus propias lentes.
- Catálogo de neuronas: permite leer cada neurona MLP, neurona de atención y cabeza de atención de los modelos.
- Comparación entre etapas de post-entrenamiento: las lentes permiten contrastar cómo cambian las representaciones tras SFT, DPO y SFT de razonamiento.
- No realiza generación de texto ni tool calling: es una herramienta de análisis, no un modelo de inferencia.
- No soporta agentes ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Análisis de mecanismos internos en arquitecturas híbridas: aplicar la R-lens capa a capa para estudiar cómo la mezcla DeltaNet/atención distribuye la información y en qué capas emerge la predicción del siguiente token.
- Auditoría de post-entrenamiento: comparar las lentes de los checkpoints base, SFT, DPO y Think SFT para localizar qué capas cambian tras cada etapa y qué neuronas se ven más afectadas.
- Interpretabilidad de neuronas: usar el catálogo `neuron-lens-olmo-hybrid` para inspeccionar qué tokens activan cada neurona MLP o cabeza de atención, útil para estudiar circuitos y unidades interpretables.
- Investigación en seguridad y alineamiento: detectar representaciones asociadas a comportamientos indeseados leyendo vectores intermedios con la S-lens y la R-lens antes de que se materialicen en la salida.
- Docencia y divulgación: ilustrar cómo funcionan las logit lens y sus generalizaciones jacobianas sobre un modelo híbrido concreto, con matrices publicadas y reproducibles.
- Desarrollo de métodos de interpretabilidad: servir como referencia y línea base para comparar nuevas técnicas de lens frente a un estimador fijo sobre un corpus controlado de 1.000 documentos.
- Análisis de compuertas en DeltaNet: aprovechar la simetría de las neuronas de atención para estudiar el efecto de las compuertas elementales sobre la lectura de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la fiabilidad de las lentes como diferencia entre mitades por capa (0,00-0,08 en las cuatro variantes), sin métricas de tarea.

## Requisitos de hardware

- El repositorio ocupa 30,2 GB en disco; cada fichero de lentes pesa 1,9 GB (59 MB por capa) en fp32.
- Para cargar una sola lente en memoria se necesitan aproximadamente 2 GB de RAM/VRAM por fichero.
- Para cargar el conjunto completo de un checkpoint (R-lens y S-lens) se requieren varios GB; para los cuatro checkpoints, el espacio del repo completo.
- No requiere GPU para el almacenamiento, pero el cálculo de productos matriz-vector [d, d] con d=3.840 se acelera en GPU; una RTX 4090 o superior es suficiente para una lente individual.
- El modelo base Olmo Hybrid 7B, necesario para usar las lentes sobre activaciones reales, requiere hardware aparte (no especificado en la información disponible).
- Opciones de despliegue: no disponible; el paquete se distribuye como ficheros `.pt` para PyTorch y el código asociado está en GitHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Paquete | Modelo base | Capas / d | Lentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/rs-lenses-olmo-hybrid | Olmo Hybrid 7B (4 checkpoints) | 32 / 3.840 | R y S | CC-BY-4.0 | Hugging Face |
| stdlogits/rs-lenses-qwen3 | Qwen3 | No disponible | R y S | No disponible | Hugging Face |
| stdlogits/rs-lenses-olmo-3 | OLMo 3 7B | No disponible | R y S | No disponible | Hugging Face |
| stdlogits/rs-lenses-pythia | Pythia | No disponible | R y S | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; su uso es exclusivamente analítico.
- Las lentes son aproximaciones lineales; la fiabilidad split-half llega hasta 0,08, lo que indica cierta variabilidad entre mitades del corpus.
- El ajuste se hizo sobre 1.000 documentos web; el comportamiento fuera de esa distribución (código, matemáticas, otros idiomas) no está caracterizado.
- Los idiomas soportados no se especifican en la información disponible.
- El uso comercial está permitido por CC-BY-4.0, pero requiere atribución; conviene revisar también la licencia del modelo base Olmo Hybrid 7B de AI2.
- Las matrices en fp32 ocupan mucho espacio (30,2 GB el repo completo); su manejo exige planificación de almacenamiento y memoria.
- No se han publicado benchmarks de tarea, por lo que no es posible comparar su utilidad predictiva con otras técnicas de interpretabilidad de forma cuantitativa.
- La lectura de capas DeltaNet depende de supuestos sobre la matriz de mezcla de la regla delta; los resultados deben interpretarse con cautela en esas capas.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmo-hybrid
- Código y métodos: https://github.com/stdlogits/neuron-lens
- Modelo base: https://huggingface.co/allenai/Olmo-Hybrid-7B
- Checkpoint Instruct SFT: https://huggingface.co/allenai/Olmo-Hybrid-Instruct-SFT-7B
- Checkpoint Instruct DPO: https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B
- Checkpoint Think SFT: https://huggingface.co/allenai/Olmo-Hybrid-Think-SFT-7B
- Lentes Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Referencia de formato: https://huggingface.co/camilablank/workspace-lenses
- Paper citado: arXiv:2508.21258

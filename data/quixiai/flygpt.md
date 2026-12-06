# QuixiAI/FlyGPT

## Resumen

FlyGPT es un modelo de lenguaje a nivel de carácter desarrollado por QuixiAI cuya arquitectura recurrente es un subgrafo real del conectoma del cerebro de la mosca de la fruta (Drosophila melanogaster), extraído del release MaleCNS v1.0 del consorcio Janelia. A diferencia de aproximaciones previas como ngxson/fly-llm-hf, que congelaban los pesos sinápticos del conectoma y entrenaban solo las proyecciones de entrada y salida, FlyGPT entrena por descenso de gradiente un valor por cada conexión sináptica real manteniendo fija la topología de aristas del insecto, y compara el resultado contra un control con conexiones barajadas preservando el grado de cada neurona.

El modelo tiene 2.156.937 parámetros totales, de los cuales 524.324 corresponden a los valores de arista del núcleo recurrente y el resto a embeddings, proyecciones y cabeza de lenguaje. El grafo anatómico consta de 5.000 neuronas del cerebro central y 524.324 conexiones dirigidas que representan 8.300.915 contactos sinápticos. Es un modelo de investigación, no un producto: su tokenizador solo admite los 65 caracteres del corpus Tiny Shakespeare y su ventana de contexto no está definida en términos de tokens convencionales, sino que mantiene estado de neurona entre caracteres.

La relevancia actual reside en que es un banco de pruebas controlado para estudiar si la topología de un conectoma biológico real aporta ventaja frente a grafos aleatorios con la misma distribución de grados, usando un corpus fijo y semillas emparejadas. El checkpoint publicado corresponde a la condición "real", semilla 1, paso 94.000, con pérdida de validación de 1,5778 nats/carácter sobre el split fijo de Tiny Shakespeare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente dispersa sobre subgrafo del conectoma MaleCNS v1.0 (no transformer), con proyección de entrada lineal y cabeza de lenguaje lineal |
| Parametros totales | 2.156.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; estado recurrente de 5.000 neuronas propagado carácter a carácter, sin KV cache |
| Tipos de cuantizacion | no disponible; pesos almacenados en bfloat16 y matmul recurrente reconstruido en fp32 en tiempo de ejecución |
| Idiomas soportados | inglés (restringido al alfabeto de 65 caracteres de Tiny Shakespeare) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (con custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El núcleo es una red recurrente dispersa cuyas aristas son conexiones sinápticas reales del conectoma. Cada carácter se proyecta mediante un embedding de dimensión 32 y una capa lineal a 256 neuronas de entrada; el estado de 5.000 neuronas se actualiza con dos microsteps por carácter según `h_i ← (1 − leak_i) h_i + leak_i · proposal_i`, donde `proposal_i = tanh(Σ_j W_ij h_j / sqrt(in_degree_i) + external_input_i + bias_i)`. Los estados de 512 neuronas de salida se proyectan a 65 logits. La multiplicación matricial dispersa se reconstruye en fp32 con filas como destino y columnas como fuente, escalando cada arista entrante por `1/sqrt(in_degree)`.

La extracción del grafo es determinista a partir de MaleCNS v1.0: se parte de 37.108 neuronas del cerebro central (superclase `cb_`), se exige un mínimo de 3 sinapsis por conexión, se toma la componente fuertemente conexa mayor, se aplica un (k,k)-core dirigido con k=40 y se recorta por grado ponderado hasta 5.000 neuronas y 524.324 conexiones. El hash del grafo es `f82b783b7ccb5a354fc4cf3de6de4a98d75029303c55f8faae28ab807828a007` y cada nodo conserva su body id de MaleCNS. El entrenamiento se realizó sobre el split fijo de karpathy/tiny_shakespeare con semillas emparejadas contra un control de cableado barajado que preserva grados. Con el paquete connectome-kernels instalado, la pasada forward usa kernels CUDA fusionados aproximadamente 13 veces más rápidos que `torch.sparse`, con gradientes idénticos; sin él, cae automáticamente a `torch.sparse`.

## Capacidades

- Generación de texto a nivel de carácter sobre el dominio de Tiny Shakespeare (inglés isabelino, verso y prosa dramática).
- Modelado de secuencias con estado recurrente persistente entre caracteres en lugar de caché KV.
- Exposición de actividad de neuronas: la pasada forward devuelve estados de forma `[1, T, 5000]` tras cada carácter, junto con los body ids de MaleCNS para visualización y mapeo al release anatómico.
- Checkpoint de control incluido en el subfolder `scrambled` para comparación experimental con cableado barajado preservando grados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: el tokenizador es estricto y solo codifica 65 caracteres.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en neurociencia computacional: comparar la pérdida de validación del cableado real frente al barajado con semillas emparejadas para cuantificar si la topología del conectoma aporta ventaja sobre un grafo aleatorio con la misma distribución de grados.
- Estudio de cómputo recurrente disperso: usar el modelo como banco de pruebas de kernels CUDA fusionados para matmul disperso, midiendo la aceleración de connectome-kernels frente a `torch.sparse` en un grafo de 524.324 aristas.
- Visualización de dinámica neuronal: aprovechar la salida de estados `[1, T, 5000]` y el mapeo por body id para representar la actividad de neuronas concretas del cerebro central de la mosca durante la generación de texto.
- Docencia y divulgación: ilustrar con un modelo ejecutable de 2,1 millones de parámetros cómo se conecta un conectoma biológico real con un objetivo de aprendizaje automático, sin necesidad de infraestructura de GPU de datacenter.
- Reproducibilidad de experimentos: reentrenar o afinar sobre Tiny Shakespeare con el script de la model card y verificar la pérdida de referencia de 1,5778 nats/carácter en el paso 94.000.
- Pruebas de extracción de grafos: validar el pipeline `build_graph.py` y `data/fly/build_edges.py` contra el hash publicado para auditar la determinación del subgrafo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación (condición real, semilla 1, paso 94.000) | 1,5778 nats/carácter |
| Corpus de evaluación | Split fijo de karpathy/tiny_shakespeare |
| Comparación con control barajado | no disponible en la información proporcionada |
| MMLU, HumanEval, GSM8K u otros benchmarks estándar | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el repositorio completo ocupa 0,2 GB y los tensores suman aproximadamente 7,5 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA para la ruta fusionada de connectome-kernels; el modelo funciona también en CPU mediante la ruta `torch.sparse`.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, e incluso iGPU con suficiente memoria compartida), así como en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `dtype=torch.float32`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura es personalizada y no estándar.
- Aceleración: connectome-kernels ofrece aproximadamente 13 veces más velocidad que `torch.sparse` en la pasada forward, con gradientes idénticos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuixiAI/FlyGPT | 2.156.937 | estado recurrente de 5.000 neuronas, sin KV cache | Conectoma real con pesos sinápticos entrenados | cc-by-4.0 | Hugging Face |
| ngxson/fly-llm-hf | no disponible | no disponible | Conectoma congelado como reservorio; solo se entrenan proyecciones y readout | no disponible | Hugging Face |
| QuixiAI/MaleCNS | no aplica (tablas de conectividad) | no aplica | Empaquetado sin pérdida de las tablas de conectividad MaleCNS v1.0 | no disponible | Hugging Face |
| QuixiAI/FlyGPT (subfolder scrambled) | 2.156.937 | idéntico al modelo real | Control con cableado barajado preservando grados | cc-by-4.0 | Hugging Face |

## Limitaciones y advertencias

- No es una simulación biológica de una mosca viva: los "pesos" del release MaleCNS son recuentos anatómicos de sinapsis, almacenados como `graph.synapse_count`, y no son parámetros del modelo.
- El tokenizador es estricto: solo se pueden codificar los 65 caracteres de Tiny Shakespeare, lo que descarta cualquier uso fuera de ese alfabeto.
- El modelo está entrenado exclusivamente en inglés isabelino y no generaliza a otros dominios ni idiomas.
- Riesgo alto de alucinación y de texto incoherente fuera de los patrones del corpus; la pérdida de 1,5778 nats/carácter implica una perplejidad de aproximadamente 4,84 por carácter.
- El umbral de 3 sinapsis por conexión es una decisión de ingeniería, no una afirmación biológica, y condiciona la topología resultante.
- La arquitectura personalizada requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el módulo antes de usarlo en entornos sensibles.
- El estado recurrente crece con la longitud de la secuencia y no usa caché KV, por lo que la generación de secuencias largas es costosa en tiempo.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- No se han publicado comparaciones numéricas del control barajado en la información disponible, por lo que la ventaja de la topología real no puede verificarse con los datos aportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuixiAI/FlyGPT
- Modelo base MaleCNS: https://huggingface.co/QuixiAI/MaleCNS
- Modelo previo con conectoma congelado: https://huggingface.co/ngxson/fly-llm-hf
- Repositorio de kernels CUDA: https://github.com/QuixiAI/connectome-kernels
- Release del conectoma MaleCNS v1.0: https://male-cns.janelia.org/
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/tiny_shakespeare
- DOI del modelo: 10.57967/hf/11780

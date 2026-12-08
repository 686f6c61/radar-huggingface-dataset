# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 4.500 de un calendario de 5.080 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemoqr3s4, con la variante (arm) MemoSimR3S4 y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (agentes que navegan y compran en entornos web simulados) combinado con alguna técnica de memoria o simulación, aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.212.749.824 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos pequeños aptos para GPU de consumo. No se documentan en la información disponible ni los datos de entrenamiento, ni los idiomas soportados, ni resultados de benchmarks, ni detalles sobre el pipeline. El repositorio ocupa 12,9 GB e incluye únicamente los pesos, junto con una carpeta resume/ que contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es fundamentalmente de investigación: al ser un checkpoint intermedio de un experimento reproducible (con rama y repositorio públicos), resulta útil para estudiar la dinámica de entrenamiento de agentes sobre WebShop y para reproducir o continuar el experimento, más que como modelo listo para producción. La licencia heredada es llama3.2, con las restricciones que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parámetros. El modelo publicado es un fine-tune de ese checkpoint base, no una arquitectura nueva: el autor no describe cambios estructurales, por lo que se asume que se mantienen las capas, la tokenización y el mecanismo de atención del modelo original.

El entrenamiento se realizó sobre un calendario de 5.080 pasos con tamaño de batch 4 (bs4 en el nombre), y este repositorio contiene los pesos del paso 4.500, es decir, un checkpoint intermedio a falta de 580 pasos para completar el schedule. La ejecución se identifica como NR_RUN=srrwsmemoqr3s4 con la variante MemoSimR3S4, dentro de la rama repro/srreal del repositorio imagined-experience. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación posterior. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El estado del optimizador no se publica: solo se incluyen los pesos, y la carpeta resume/ conserva la configuración exacta, los hashes del dataset y el commit de git para reproducibilidad.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct base.
- Generación de código y resolución de problemas matemáticos básicos, en la medida en que lo permite un modelo de 3B parámetros.
- Soporte de instrucciones y formato de chat del modelo base (no se documenta un formato específico propio).
- Capacidad potencial para tareas de agente en entornos tipo WebShop, dado el nombre y el contexto del experimento, aunque no se aportan métricas que lo confirmen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la model card; se desconoce si el fine-tune lo preserva.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o auditar el entrenamiento en el paso 4.500 usando la configuración y los hashes guardados en resume/, lo que facilita la verificación de resultados en la rama repro/srreal.
- Estudio de dinámica de entrenamiento: al ser un checkpoint intermedio, sirve para comparar el comportamiento del modelo en distintos puntos del schedule (por ejemplo, frente al checkpoint final) y analizar cómo evolucionan las capacidades de agente.
- Evaluación de agentes en WebShop: el nombre del modelo sugiere un ajuste orientado a tareas de compra y navegación web simulada; puede emplearse como política candidata en un banco de pruebas de agentes, siempre validando empíricamente su rendimiento.
- Experimentos de memoria y simulación: la variante MemoSimR3S4 apunta a técnicas de memoria o simulación que pueden estudiarse con este modelo como sujeto de prueba en entornos controlados.
- Base para fine-tunes posteriores: al partir de Llama-3.2-3B-Instruct, puede reutilizarse como punto de partida para ajustes adicionales con licencia llama3.2, siempre que se respeten sus términos.
- Prototipado local en GPU de consumo: con 3.200 millones de parámetros, es viable ejecutarlo en una única GPU consumer para pruebas de concepto y demostraciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues de producción o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con comodidad.
- GPU de consumo: cabe en tarjetas con 8 GB o más en fp16 y en tarjetas con 6 GB o más si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a GGUF si se usa llama.cpp u Ollama (no se publican conversiones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (según el modelo base original) | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3.820 millones | 128.000 tokens | MIT | Hugging Face |

La comparación con Llama-3.2-3B-Instruct es la más directa, ya que este modelo es un fine-tune suyo; las diferencias de rendimiento no pueden cuantificarse sin benchmarks publicados. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la ventaja de este checkpoint es su carácter reproducible y su orientación a un experimento concreto, no su rendimiento general.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.080): no representa el estado final del entrenamiento y puede tener un rendimiento inferior al del modelo completado.
- No se han publicado benchmarks, por lo que se desconoce su rendimiento real en tareas de agente, texto o código.
- No se documentan los datos de entrenamiento ni su composición, lo que impide evaluar sesgos y riesgos de contaminación.
- Riesgo de alucinación inherente a los modelos de 3B parámetros y al modelo base Llama-3.2-3B-Instruct.
- Idiomas soportados no disponibles; se desconoce si el fine-tune degrada el multilingüismo del modelo original.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar sus términos antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad; conviene tratarlo como material experimental.
- No se publican conversiones a GGUF ni configuraciones de despliegue, lo que añade trabajo de preparación para usarlo con llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)

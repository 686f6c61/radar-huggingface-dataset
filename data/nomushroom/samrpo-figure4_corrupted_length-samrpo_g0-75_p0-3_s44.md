# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44 es un checkpoint experimental de ajuste fino por refuerzo (RL) publicado por el usuario noMushroom sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Forma parte de los experimentos SA-MRPO (una variante de optimizacion de politica con multiples recompensas) y corresponde concretamente a la Figura 4 del estudio, centrada en el escenario de recompensa de longitud corrupta. El entrenamiento combina una recompensa de correccion con una recompensa cuadratica de longitud en el rango de 1000 a 4000 tokens, corrompida con probabilidad 0.3, y un coeficiente gamma de 0.75.

El modelo tiene 3.397.103.616 parametros en pesos completos (aproximadamente 3,4 mil millones) y se distribuye en formato safetensors en float32, con un tamano de repositorio de 13,6 GB. Su relevancia es fundamentalmente de investigacion: sirve como artefacto reproducible para estudiar como afecta una recompensa de longitud ruidosa al comportamiento de un modelo de razonamiento matematico, y permite replicar los resultados de la figura correspondiente mediante el codigo publicado por el autor.

No es un modelo orientado a produccion ni a uso general: es un checkpoint intermedio de un barrido experimental, con 44 descargas y sin resultados de benchmarks publicados en la informacion disponible. Su interes radica en la metodologia de RL multi-recompensa y en la trazabilidad del experimento (semilla 44, configuracion YAML concreta, numero de pasos y datos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada de Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 (aproximadamente 3,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el limite de respuesta durante el entrenamiento fue de 4096 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se publican en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5-3B-Instruct, no documentados en esta ficha) |
| Licencia | qwen-research (Qwen Research License, heredada del modelo base) |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 13,6 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de entrenamiento | SA-MRPO con gamma = 0.75, semilla 44 |
| Dataset de entrenamiento | DeepScaleR-Preview |
| Pasos de entrenamiento | 149 pasos (1 epoca), 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y embeddings rotatorios (RoPE), con 3,4 mil millones de parametros. Sobre ese modelo base se aplica un ajuste fino por refuerzo con el metodo SA-MRPO, que optimiza una politica con multiples recompensas simultaneas: una recompensa de correccion (respuesta correcta en tareas de matematicas) y una recompensa cuadratica de longitud definida sobre el intervalo (L_min, L_max) = (1000, 4000) tokens.

El detalle distintivo de este checkpoint es que la recompensa de longitud se corrompe con probabilidad 0.3, es decir, en aproximadamente un 30 % de los casos la senal de longitud es ruidosa o incorrecta. El objetivo del experimento (Figura 4) es medir la robustez del algoritmo SA-MRPO frente a esa corrupcion. El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. El coeficiente gamma del metodo se fijo en 0.75 y la semilla en 44.

No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO distintas del propio esquema de RL multi-recompensa. Tampoco se especifica la composicion exacta del dataset DeepScaleR-Preview ni el numero total de tokens procesados.

## Capacidades

- Generacion de texto autoregresiva en el estilo instructivo heredado de Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas de varios pasos, reforzado especificamente mediante la recompensa de correccion durante el RL.
- Generacion de cadenas de razonamiento extensas (hasta 4096 tokens por respuesta durante el entrenamiento), con control de longitud inducido por la recompensa cuadratica.
- Conversacion multi-turno en formato instructivo, segun la plantilla del modelo base.
- Capacidad multilingue heredada del modelo base (no documentada en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende de lo que herede del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo de pensamiento explicito (etiquetas think): no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion en RL multi-recompensa: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de una recompensa de longitud corrupta (probabilidad 0.3) sobre la longitud y la correccion de las respuestas, replicando la Figura 4 del estudio con el script `eval_math.py`.
- Analisis de robustez de algoritmos de RL: permite comparar el comportamiento de SA-MRPO con gamma = 0.75 frente a otras semillas y configuraciones del mismo barrido, midiendo si la politica colapsa hacia respuestas cortas o mantiene la correccion cuando la senal de longitud es ruidosa.
- Evaluacion de modelos de razonamiento matematico en entornos controlados: util para medir exactitud en conjuntos como MATH o MATH500 mediante el pipeline de evaluacion publicado, y para analizar la distribucion de longitudes de respuesta.
- Estudio de la relacion entre longitud y precision: al disponer de un modelo entrenado con una recompensa cuadratica de longitud en (1000, 4000) tokens, se puede trazar la curva de precision frente a numero de tokens generados y detectar sobre-razonamiento o infra-razonamiento.
- Reproducibilidad de experimentos academicos: el repositorio incluye configuracion YAML (`samrpo/configs/figure4_corrupted_length.yaml`), semilla y parametros exactos, lo que facilita la replicacion en entornos de investigacion con 4 GPU (valor por defecto de `--tp`).
- Generacion de respuestas matematicas con control de verbosidad: en escenarios donde se necesita limitar la extension de la respuesta a un rango concreto de tokens, el modelo ha sido optimizado para respetar ese rango, aunque con la advertencia de que la senal de longitud fue parcialmente corrupta.
- Base para experimentos de destilacion o comparacion: al estar en float32 y ser compatible con transformers, puede usarse como referencia para medir el impacto de la cuantizacion en modelos ajustados con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el procedimiento de evaluacion (`scripts/prepare_matheval.py` y `scripts/eval_math.py`, con resultados volcados en `matheval.csv`), pero no incluye cifras de exactitud ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos (3,4 B parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 16-20 GB para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB de pesos. No se publican variantes cuantizadas oficiales, pero al ser un modelo Qwen2 estandar es convertible con herramientas habituales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia en float32 sin cuantizar; el script de evaluacion usa `--tp` con 4 GPU por defecto.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, RTX 3090) usando cuantizacion de 8 o 4 bits; en float32 completo requiere alrededor de 16 GB o mas de VRAM.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), y previsiblemente llama.cpp, Ollama o vLLM tras conversion a GGUF o formatos compatibles, aunque no se documentan en la ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44 | 3,4 B | No disponible (limite de respuesta 4096 tokens en entrenamiento) | RL multi-recompensa (SA-MRPO) sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face, 44 descargas |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3,1 B | 32.768 tokens (segun documentacion de Qwen2.5, no verificada en esta ficha) | Instruct generalista | qwen-research | Ampliamente disponible |
| Otros checkpoints del barrido SA-MRPO del mismo autor | 3,4 B | No disponible | Variantes de gamma, semilla y corrupcion | qwen-research | Hugging Face (repositorio del autor) |

La comparacion con el modelo base es la mas relevante: este checkpoint anade un ajuste por RL orientado a matematicas y control de longitud, a costa de un posible deterioro en capacidades generales no evaluadas. Frente a otros modelos de 3 B de la familia Qwen2.5, la diferencia principal es el metodo de entrenamiento, no la arquitectura ni el tamano. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas como Llama-3.2-3B-Instruct o Gemma-2-2B.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion, no un modelo afinado para produccion; no se han publicado evaluaciones de calidad ni de seguridad.
- La recompensa de longitud fue corrompida con probabilidad 0.3 durante el entrenamiento, por lo que el control de longitud aprendido puede ser imperfecto o inconsistente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de 3 B ajustados con RL en matematicas pueden degradar su comportamiento en dominios generales.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen2.5-3B-Instruct, no analizados en esta ficha.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no se documenta; el entrenamiento limito las respuestas a 4096 tokens, lo que puede afectar a tareas que requieran razonamientos mas largos.
- Restricciones de licencia: la licencia qwen-research (Qwen Research License) no permite uso comercial sin autorizacion expresa; es adecuada para investigacion, no para despliegues comerciales.
- El repositorio ocupa 13,6 GB en float32, lo que dificulta su descarga y despliegue en entornos con recursos limitados.
- No se documentan variantes cuantizadas oficiales ni soporte verificado en motores de inferencia distintos de transformers y TGI.
- El modelo no incluye informacion sobre tool calling, agentes ni modo de pensamiento; no debe asumirse que estas capacidades funcionen correctamente.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.75_p0.3_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de codigo del estudio (referenciado en la model card como "code release"): no se proporciona URL en la informacion disponible
- Configuracion del experimento: `samrpo/configs/figure4_corrupted_length.yaml` (dentro del code release, sin URL directa)
- Paper o blog del metodo SA-MRPO: no disponible en la informacion proporcionada

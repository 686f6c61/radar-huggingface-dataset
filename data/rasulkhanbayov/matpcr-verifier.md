# rasulkhanbayov/matpcr-verifier

## Resumen

MatPCR-verifier es un conjunto de 13 adaptadores LoRA sobre Qwen2.5-0.5B-Instruct, publicados por rasulkhanbayov (Hasan Kurban, Rasul Khanbayov y Mustafa Kurban) junto al articulo *Physics as the label for measuring and correcting materials reasoning in multimodal models*, aceptado en Knowledge-Based Systems (2027). El modelo no genera texto: es un clasificador binario de secuencias que recibe la descripcion de un item de ciencia de materiales y la cadena de razonamiento de un modelo (sin la imagen asociada) y predice si esa cadena contiene una violacion de consistencia fisica.

La relevancia es metodologica: propone usar la fisica como etiqueta de supervision (oracle labels, sin anotacion humana) para auditar el razonamiento de modelos multimodales en dominios cientificos. El tamano es minimo (0,5 mil millones de parametros en el modelo base, adaptadores de rango 16) y el repositorio ocupa 0,1 GB, lo que permite ejecutarlo en una sola GPU de gama media.

La advertencia principal esta en la propia model card: el rendimiento solo es util en distribucion (ROC AUC 0,850) y cae a nivel de azar en las seis familias de restricciones no vistas durante el entrenamiento. No es, por tanto, un detector agnostico de modalidad ni una herramienta de validacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con cabeza de clasificacion de secuencias (2 etiquetas) y adaptadores LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); adaptadores LoRA con r=16, alpha=32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima usada en entrenamiento); el contexto nativo del modelo base no se documenta en la informacion disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los datos son textos cientificos en ingles presumiblemente) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El verificador reutiliza Qwen2.5-0.5B-Instruct como encoder con una cabeza de clasificacion binaria. Sobre el modelo base se aplican adaptadores LoRA (r=16, alpha=32, dropout 0,05) en las proyecciones q_proj, k_proj, v_proj y o_proj. El entrenamiento usa 4 epocas, learning rate 2e-4, batch size 8 y longitud maxima 512. Los runs del articulo se hicieron en bfloat16 sobre A100; los adaptadores publicados se reentrenaron en float32 sobre una NVIDIA P100 (sin soporte bfloat16) con los mismos datos, particiones y semilla (seed 0), porque los runs originales no guardaron los adaptadores.

Los datos de entrenamiento son 2.152 registros con etiquetas oracle en 6 familias (xrd, sem, spectrum, stability, metallicity, magnetism), disponibles en `experiments/exp5_verifier_dataset.jsonl` del repositorio de GitHub, con los items completos y las etiquetas en Zenodo. Las particiones estan separadas por item de origen (source-disjoint). Se publican 13 adaptadores: una particion `random/` (80 % de items de origen con las 6 familias, 20 % reservado) y seis pares `modality_heldout_<m>/` y `constraint_heldout_<m>/` que excluyen una familia; en MatPCR modalidad y tipo de restriccion coinciden, por lo que ambas particiones son equivalentes. No se documenta RLHF ni DPO; la innovacion es el esquema de etiquetado por consistencia fisica.

## Capacidades

- Clasificacion binaria: predice si una cadena de razonamiento sobre materiales contiene una violacion de consistencia fisica.
- Entrada de solo texto: descripcion del item mas la cadena de razonamiento; no procesa imagenes.
- Discriminacion fuerte en distribucion para las familias de microscopia (AUC 0,92 en el run del articulo) y estabilidad (0,80).
- Discriminacion moderada para magnetismo (0,73) y difraccion (0,70) dentro de la particion aleatoria.
- Capacidad casi nula para metalicidad y espectros en distribucion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un generador.
- Capacidades multilingues: no documentadas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Triaje de cadenas de razonamiento en microscopia: dado un item de SEM y la cadena generada por un modelo multimodal, el verificador produce una puntuacion para priorizar que respuestas revisa un experto humano. Es su caso de uso previsto y el de mejor rendimiento (AUC 0,92 en el run del articulo).
- Auditoria de afirmaciones de estabilidad termodinamica: filtrado previo de razonamientos sobre estabilidad de fases antes de enviarlos a revision, aprovechando el AUC 0,80 en esa familia.
- Control de calidad en pipelines de generacion aumentada por recuperacion cientifica: insertar el clasificador como paso de validacion sobre las explicaciones generadas antes de mostrarlas al usuario final, restringido a las familias con senal util.
- Investigacion sobre etiquetado por fisica: replicar el esquema de oracle labels en otros dominios cientificos partiendo del codigo de `experiments/exp5_train_verifier.py`.
- Deteccion de regresiones en modelos multimodales de materiales: comparar la tasa de violaciones fisicas entre versiones de un modelo generador usando el verificador como metrica automatica en la particion en distribucion.
- Experimentos de evaluacion controlada: usar las particiones held-out publicadas para medir la generalizacion de verificadores de consistencia a familias no vistas y documentar el fallo a nivel de azar.
- Prototipado docente: ejemplo compacto (0,1 GB, 0,5 B de parametros) de fine-tuning PEFT con cabeza de clasificacion sobre un LLM pequeno para cursos de NLP cientifico.

## Benchmarks y rendimiento

Resultados de ROC AUC en particiones source-disjoint, comparando el run del articulo con los adaptadores publicados (intervalo de confianza del 95 %):

| Particion | Run del articulo | Adaptadores publicados (IC 95 %) |
|---|---|---|
| En distribucion (`random`) | 0,850 | 0,850 [0,814, 0,884] |
| Held-out difraccion | 0,497 | 0,532 [0,451, 0,614] |
| Held-out microscopia | 0,527 | 0,602 [0,542, 0,662] |
| Held-out espectros | 0,558 | 0,536 [0,465, 0,604] |
| Held-out estabilidad | 0,436 | 0,383 [0,322, 0,445] |
| Held-out metalicidad | 0,582 | 0,542 [0,470, 0,615] |
| Held-out magnetismo | 0,503 | 0,502 [0,429, 0,578] |

Dentro de la particion en distribucion, el articulo reporta AUC por familia: microscopia 0,92, estabilidad 0,80, magnetismo 0,73, difraccion 0,70, y cerca del azar para metalicidad y espectros. Una linea base que solo conoce la familia del item alcanza AUC 0,76, lo que contextualiza la senal del clasificador. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada: menos de 2 GB en fp16 para el modelo base de 0,5 B mas los adaptadores; alrededor de 1 GB en cuantizacion de 8 bits y menos de 1 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; probado en NVIDIA P100 durante el reentrenamiento y en A100 en los runs del articulo.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con peft (ruta oficial de carga), vLLM o TGI no aplican directamente por ser un clasificador con cabeza de secuencia; se puede servir con un wrapper de FastAPI sobre transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatPCR-verifier (este) | 0,5 B + LoRA r=16 | 512 tokens | Clasificacion binaria de consistencia fisica en razonamiento de materiales | MIT | Hugging Face, 13 adaptadores |
| Qwen2.5-0.5B-Instruct (base) | 0,5 B | Contexto nativo de Qwen2.5 (no documentado aqui) | Generacion de texto general | Apache 2.0 (segun el modelo base) | Hugging Face |
| Verificadores de razonamiento genericos tipo reward model | 1-7 B tipicamente | variable | Puntuacion de cadenas de razonamiento | variable | variable |

No se dispone de comparativas publicadas frente a otros verificadores especificos de consistencia fisica en ciencia de materiales en la informacion proporcionada.

## Limitaciones y advertencias

- No generaliza a tipos de restriccion no vistos: AUC entre 0,383 y 0,602 en las seis familias held-out, es decir, practicamente azar. No debe usarse como detector agnostico de modalidad.
- La senal en distribucion depende fuertemente de la familia: util para microscopia y estabilidad, debil para magnetismo y difraccion, casi nula para metalicidad y espectros.
- La linea base por familia alcanza AUC 0,76, por lo que parte de la capacidad predictiva puede reflejar el prior de la familia y no la deteccion de la violacion.
- Entrena solo con etiquetas oracle, sin anotacion humana: los sesgos del generador de etiquetas se heredan sin contraste humano.
- No procesa imagenes pese a formar parte de un trabajo sobre modelos multimodales; recibe solo texto.
- Longitud maxima de 512 tokens: cadenas de razonamiento mas largas se truncan y pueden perder la violacion.
- Idiomas soportados no documentados; no se garantiza funcionamiento fuera del ingles cientifico.
- Licencia MIT permite uso comercial, pero el rendimiento fuera de distribucion hace desaconsejable cualquier despliegue en produccion sin validacion propia.
- Los adaptadores publicados son reentrenamientos (float32 en P100), no los pesos originales del articulo; las metricas difieren ligeramente de las publicadas.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero sus puntuaciones pueden interpretarse erroneamente como veredictos definitivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasulkhanbayov/matpcr-verifier
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper (Knowledge-Based Systems): https://doi.org/10.1016/j.knosys.2026.117295
- arXiv: https://arxiv.org/abs/2609.12181
- Codigo (GitHub): https://github.com/KurbanIntelligenceLab/matpcr
- Datos (Zenodo): https://doi.org/10.5281/zenodo.21829643

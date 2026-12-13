# yuanphd/jevmark

## Resumen

jevmark es un conjunto de adaptadores LoRA publicados por el investigador independiente yuanphd que implementan un modelo de decisión sobre los modelos base Qwen3-0.6B-Base y Qwen3-1.7B-Base. A diferencia de un modelo generativo convencional, jevmark no produce texto: recibe un estado textual y un conjunto de preguntas tipadas (sí/no, elección entre opciones o puntuación en una escala), y devuelve en un único forward pass una distribución de probabilidad completa para cada pregunta. Las opciones de respuesta forman parte de la petición, de modo que el modelo las lee en lugar de memorizar un conjunto fijo de etiquetas.

El proyecto es una reimplementación independiente del concepto detrás del modelo Jev de TypeSafe AI, sin afiliación con dicha empresa. Su objetivo declarado es medir con rigor la precisión, la calibración y las condiciones en las que el aprendizaje por refuerzo para decisiones calibradas (RLCD, por sus siglas en inglés) aporta mejoras frente al ajuste supervisado convencional. Para ello se entrena sobre CLINC150 y SST-5, y se evalúa también en esquemas no vistos como AG News, Emotion, Banking77 y escalas de estrellas de Yelp.

La relevancia actual del modelo reside en su enfoque: separa la tarea de decisión de la generación de lenguaje y expone explícitamente la incertidumbre mediante una distribución calibrada, algo útil en pipelines de enrutamiento, moderación o clasificación donde la confianza del modelo debe ser interpretable y auditable. El repositorio incluye informes, métricas por registro y los registros de despliegue que respaldan cada cifra publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA (r=16, alpha=32 sobre q, k, v, o) y cabeza de decisión sobre logits de letras |
| Parametros totales | No disponible (adaptadores LoRA sobre Qwen3-0.6B-Base y Qwen3-1.7B-Base; el tamaño del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona una longitud de codificación configurable en `config.yaml`, sin cifra concreta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), con `adapter_config.json`, `config.yaml`, `calibration.json` y `model_id.txt` |

## Arquitectura y entrenamiento

jevmark no es un modelo autónomo sino un conjunto de adaptadores LoRA montados sobre backbones Qwen3 (0.6B y 1.7B). La arquitectura subyacente es un transformer decoder-only estándar; la innovación está en la interfaz: el texto de entrada y las preguntas tipadas se codifican de forma que cada pregunta ocupa un slot de respuesta, y la distribución de probabilidad se lee directamente de los logits de las letras correspondientes a las opciones en ese slot. Esto permite que las opciones se definan en tiempo de petición y que el modelo no dependa de un vocabulario de etiquetas fijo.

El adaptador `sft_06b` y su variante `sft_17b` se entrenan con ajuste supervisado (SFT) sobre CLINC150 y SST-5. El adaptador `rlcd_banking77_06b` parte de `sft_06b` y se adapta a Banking77 mediante 5000 interacciones registradas en un despliegue real, donde solo se revela si la respuesta elegida por el propio modelo fue correcta, sin etiquetas de referencia. El entrenamiento usa una pérdida Brier pathwise sobre la probabilidad de la acción elegida, denominada CAPS-Brier (Chosen-Action Proper Scoring) en el artículo asociado. Los adaptadores se publican con temperatura 1.0, es decir, tal como se evaluaron, sin ajuste posterior de temperatura. Cada carpeta incluye la procedencia exacta (commit del repositorio y run de origen) y el hash sha256 del fichero de pesos.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de tipo sí/no, elección entre un conjunto de opciones definido en la petición y puntuación en una escala también definida en la petición.
- Salida de distribuciones calibradas: devuelve una probabilidad por opción y una confianza derivada de la entropía normalizada (1 - H(p) / ln K para preguntas de elección y de puntuación).
- Enrutamiento y triaje: puede asignar un mensaje a un departamento o categoría a partir de criterios descritos en la propia petición.
- Generalización a esquemas no vistos: los resultados muestran rendimiento razonable en conjuntos de etiquetas no presentes en el entrenamiento (AG News, Emotion, Banking77, escalas de estrellas).
- Adaptación a dominios específicos mediante aprendizaje por refuerzo con feedback de despliegue (adaptador de Banking77).
- No soporta generación de texto libre, tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüismo limitado al inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente y una pregunta de elección con los equipos disponibles (facturación, técnico, otros) y devuelve la distribución sobre cada equipo junto con una confianza, lo que permite derivar a revisión humana los casos con baja certeza.
- Moderación y clasificación de contenido: preguntas de tipo sí/no definidas en la petición (por ejemplo, si un mensaje contiene una solicitud de reembolso) permiten construir filtros auditables con umbrales fijados por el llamante.
- Análisis de sentimiento con escala configurable: usando preguntas de puntuación sobre una escala de cinco niveles, el modelo produce una distribución sobre la escala en lugar de una etiqueta única, útil para agregar sentimiento con incertidumbre.
- Triaje de correos y formularios: combinación de varias preguntas tipadas en una sola petición (departamento, urgencia, intención) aprovechando que el modelo devuelve una distribución por pregunta en un único forward pass.
- Adaptación a taxonomías propias en producción: al definirse las opciones en la petición, se puede desplegar el mismo adaptador con taxonomías nuevas sin reentrenar, y ajustar con feedback registrado (como en el adaptador de Banking77) cuando se disponga de logs de despliegue.
- Investigación sobre calibración y aprendizaje con feedback parcial: el paquete incluye los scripts, configuraciones y métricas para reproducir los experimentos de RLCD y comparar la calibración entre tamaños de backbone.
- Sistemas de decisión de bajo coste y baja latencia: con latencias medianas de 47,7 ms (0.6B) y 74,8 ms (1.7B) en una T4 con batch 1, es viable en entornos con requisitos de tiempo real moderados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las divisiones de test completas (precisión / ECE con 15 bins sobre la probabilidad top-1, en las preguntas cuya respuesta depende de una etiqueta de referencia):

| Division | Que evalua | sft_06b | sft_17b |
|---|---|---|---|
| test_indomain | Intenciones CLINC150 y preguntas sí/no vistas en entrenamiento | .956 / .013 | .952 / .015 |
| test_unseen_intents | 20 intenciones CLINC150 nunca entrenadas (precisión de elección .868 y .885) | .892 / .068 | .897 / .070 |
| test_sst5 | Escala de sentimiento SST-5 y preguntas de sentimiento | .773 / .030 | .790 / .025 |
| test_agnews | Esquema no visto: tema de noticias | .788 / .164 | .847 / .113 |
| test_emotion | Esquema no visto: emoción | .628 / .207 | .645 / .217 |
| test_banking77 | Esquema no visto: subconjuntos de Banking77 con 10 opciones | .851 / .067 | .852 / .087 |
| test_yelp | Esquema no visto: escala de estrellas de 5 niveles | .505 / .169 | .527 / .218 |

Latencia mediana con batch 1 en una GPU T4: 47,7 ms para sft_06b y 74,8 ms para sft_17b. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de decisión sin generación de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de adaptadores LoRA sobre Qwen3-0.6B-Base y Qwen3-1.7B-Base, el requisito dominante es el del backbone, que en precisión completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: T4 validada en las mediciones de latencia publicadas; cualquier GPU con al menos la VRAM necesaria para el backbone Qwen3 elegido debería ser suficiente.
- GPU de consumo: sí, tanto el backbone de 0.6B como el de 1.7B son aptos para GPUs de consumo, aunque no se publican cifras concretas de VRAM por cuantización.
- Opciones de despliegue: el paquete se instala desde GitHub (`pip install git+https://github.com/yuan-phd/jevmark`) y se invoca mediante la API `systemone` o la clase `JevMark`, apuntando `JEVMARK_CHECKPOINT` a una carpeta del repositorio de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 47,7 ms (0.6B) y 74,8 ms (1.7B) con batch 1 en T4; no se publican cifras de throughput para batches mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevmark (sft_06b / sft_17b) | Adaptadores sobre Qwen3-0.6B / 1.7B | No disponible | Decisión tipada con distribución calibrada | Apache 2.0 | Hugging Face (`yuanphd/jevmark`) |
| Jev (TypeSafe AI) | No disponible | No disponible | Decisión tipada; inspiración declarada de jevmark | No disponible | No disponible en la información proporcionada |
| Qwen3-0.6B-Base / 1.7B-Base | 0.6B / 1.7B | No disponible | Modelo generativo base | Apache 2.0 | Hugging Face (`Qwen/Qwen3-0.6B-Base`, `Qwen/Qwen3-1.7B-Base`) |

No se dispone de datos de benchmarks de Jev ni de otros modelos de decisión comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde preguntas tipadas con distribuciones de probabilidad; no es adecuado para tareas generativas.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- El rendimiento cae de forma notable en esquemas no vistos y en escalas subjetivas: la precisión en Yelp es de .505 (0.6B) y .527 (1.7B), con ECE elevado (.169 y .218), lo que indica calibración deficiente fuera de la distribución de entrenamiento.
- La calibración empeora en dominios no vistos (ECE de .164 en AG News y .207 en Emotion para el modelo de 0.6B); los umbrales y el enrutamiento son responsabilidad del llamante, según indica el autor.
- Los adaptadores se publican con temperatura 1.0, sin ajuste de calibración posterior; el autor lo señala explícitamente.
- El adaptador `rlcd_banking77_06b` se entrena con feedback parcial (solo corrección de la acción elegida, sin etiquetas), lo que puede introducir sesgos derivados de la política de despliegue original.
- Proyecto independiente sin afiliación con TypeSafe AI; el modelo Jev original es la inspiración, no una base verificada.
- Sin descargas ni likes en el momento de la consulta, y sin pipeline declarado en Hugging Face; madurez y soporte comunitario limitados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del backbone Qwen3 subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanphd/jevmark
- Repositorio de código, datos e informes: https://github.com/yuan-phd/jevmark
- Resultados por registro y logs de despliegue: https://huggingface.co/datasets/yuanphd/jevmark-runs
- Artículo: "Learning a calibrated decision head from logged bandit feedback": https://arxiv.org/abs/2611.15572
- Especificación de la API: https://github.com/yuan-phd/jevmark/blob/main/docs/API_SPEC.md
- Informe de resultados v1: https://github.com/yuan-phd/jevmark/blob/main/docs/RESULTS_v1.md
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base

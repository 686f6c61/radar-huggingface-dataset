# reaperdoesntknow/Discovered

## Resumen

Discovered es un modelo de lenguaje publicado en Hugging Face por el usuario reaperdoesntknow, asociado al portfolio de Convergent Intelligence LLC (Research Division). Se distribuye como un checkpoint de tipo transformers con pesos en safetensors y un total de 54.657.008 parametros, lo que lo situa en la categoria de modelos pequenos (aproximadamente 55 millones de parametros). El repositorio ocupa 0,7 GB, coherente con un modelo de ese tamano almacenado en precision de 16 bits.

La model card es practicamente una plantilla autogenerada por Hugging Face: la mayoria de los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) aparecen como "[More Information Needed]". La unica informacion sustantiva adicional es una seccion sobre el marco teorico "Discrepancy Calculus" (DISC) de Convergent Intelligence LLC, que describe conceptos como el operador de discrepancia, conjuntos de salto y "ghost imprinting", y que enlaza a otros documentos del mismo autor.

Por tanto, la relevancia practica del modelo es limitada y dificil de evaluar: no hay documentacion sobre arquitectura, datos de entrenamiento ni resultados de evaluacion. Los tags del repositorio (trl, sft, convergentintel, moa_metric) sugieren que fue sometido a un proceso de fine-tuning supervisado (SFT) con la libreria TRL, pero no se especifica la base sobre la que se entreno ni el objetivo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer por el tag `transformers`, sin confirmar) |
| Parametros totales | 54.657.008 |
| Parametros activos | no aplica (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB |
| Libreria | transformers |
| Tags | trl, sft, convergentintel, moa_metric, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El tag `transformers` y el formato safetensors apuntan a un modelo de la familia transformer, pero la model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni tokenizador. El recuento de 54,6 millones de parametros es compatible con un transformer pequeno de tipo GPT-2 small o similar, aunque esto es una inferencia por tamano y no un dato confirmado.

Respecto al entrenamiento, los tags `trl` y `sft` indican que se aplico un ajuste supervisado (supervised fine-tuning) mediante la libreria TRL de Hugging Face. No se documenta el modelo base, el volumen de datos, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La seccion "Discrepancy Calculus Foundation" de la model card describe un marco teorico del autor (operador de discrepancia, jump sets, ghost imprinting) y enlaza a documentos con DOI, pero no aporta detalles verificables sobre el procedimiento de entrenamiento de este checkpoint concreto.

## Capacidades

- Generacion de texto: no confirmada de forma explicita, pero es la funcion esperada de un modelo transformers con fine-tuning SFT.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de inferencia de Hugging Face, pero no se detalla el contrato de entrada/salida.

## Casos de uso

- Experimentacion academica con modelos pequenos: con 54,6 millones de parametros, el modelo puede cargarse y ejecutarse en CPU o en GPUs de gama baja para estudiar el efecto del fine-tuning SFT frente a su base, siempre que se identifique dicha base.
- Pruebas de integracion en pipelines de transformers: util para validar flujos de carga de safetensors y despliegue en endpoints compatibles antes de migrar a modelos mayores.
- Reproduccion de investigacion sobre el marco DISC: el modelo forma parte de un portfolio teorico del autor, por lo que puede servir para reproducir o contrastar los experimentos descritos en los documentos enlazados (Discrepancy Calculus, Structure Over Scale, DualMind).
- Prototipado rapido de tareas de generacion de texto en entornos con recursos limitados: su tamano permite iterar con bajo coste de computo, aunque la calidad es incierta sin evaluacion publicada.
- Fine-tuning adicional como punto de partida: al ser un checkpoint SFT pequeno, puede emplearse como base para ajustes especificos de dominio en tareas de clasificacion o generacion corta.
- Docencia y formacion: adecuado para demostrar el ciclo completo de publicacion de un modelo en Hugging Face (tags, safetensors, model card autogenerada) en cursos de NLP.

En todos los casos, la ausencia de documentacion y de evaluacion obliga a validar el comportamiento del modelo antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,11 GB en fp16 (55 M de parametros x 2 bytes), alrededor de 0,22 GB en fp32. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU para inferencia de baja latencia en lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en sistemas integrados.
- Opciones de despliegue: transformers con PyTorch, Text Generation Inference (TGI) si el modelo es compatible, endpoints de Hugging Face (tag `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles; por tamano, se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Discovered (reaperdoesntknow) | 54,6 M | no disponible | no disponible | Hugging Face, safetensors |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face, transformers |
| DistilGPT-2 (Hugging Face) | 82 M | 1.024 tokens | Apache 2.0 | Hugging Face, transformers |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face, amplio ecosistema |

La comparacion es aproximada: no se conocen modelos directamente equivalentes en tamano y proposito con documentacion publica. Discovered es aproximadamente la mitad de GPT-2 small y de DistilGPT-2 en parametros, pero carece de la documentacion, licencia clara y evaluacion que acompanan a esos modelos. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla sin rellenar; no se conocen arquitectura, datos, idiomas ni objetivos.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no evaluado; en modelos pequenos de este tamano es habitualmente alto, pero no hay datos.
- Sesgos: desconocidos, al no documentarse la composicion del dataset de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; no se puede planificar su uso en tareas que requieran ventanas largas o multilingues.
- Modelo base no identificado: imposible evaluar que capacidades hereda del preentrenamiento y cuales provienen del SFT.
- Marco teorico propio: la seccion DISC y los documentos enlazados son material del autor sin revision externa conocida; conviene tratarlos como propuesta teorica, no como validacion empirica del modelo.
- Sin versiones cuantizadas ni formato GGUF: el despliegue en herramientas como llama.cpp u Ollama requiere conversion manual.
- Fecha de creacion futura en los metadatos (2026): indica posible inconsistencia en la publicacion; verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento teorico del marco DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento relacionado "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento relacionado "DualMind": https://huggingface.co/reaperdoesntknow/DualMind_Me
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019) citado: https://arxiv.org/abs/1910.09700

# ThinkMorph/ThinkMorph-SSL-Base

## Resumen

ThinkMorph-SSL-Base es un modelo multimodal any-to-any desarrollado por ThinkMorph, obtenido mediante fine-tuning del modelo base ByteDance-Seed/BAGEL-7B-MoT sobre el dataset Pretext-270K. El modelo se entrena con tareas pretexto de razonamiento autosupervisado: dada una imagen corrupta, describe la imagen, genera una version restaurada y describe el resultado. Este entrenamiento se realiza sin preguntas ni respuestas supervisadas, lo que lo convierte en un checkpoint de partida para el modelo posterior ThinkMorph-SSL-Instruct.

El modelo conserva la arquitectura Mixture-of-Transformers (MoT) de BAGEL-7B-MoT, con aproximadamente 7.000 millones de parametros totales y capacidades nativas de generacion y comprension de imagenes junto con texto. Su pipeline es any-to-any, lo que permite entrada y salida en multiples modalidades.

Su relevancia radica en que explora el escalado del razonamiento multimodal intercalado mediante tareas pretexto autosupervisadas, un enfoque que no requiere anotaciones humanas de pares pregunta-respuesta. El checkpoint esta publicado bajo licencia Apache 2.0 y su repo ocupa 29,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), heredada de BAGEL-7B-MoT |
| Parametros totales | aproximadamente 7.000 millones (7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout identico a BAGEL-7B-MoT) |

## Arquitectura y entrenamiento

El modelo parte de BAGEL-7B-MoT, un transformer multimodal con arquitectura Mixture-of-Transformers que combina expertos para el procesamiento de texto e imagenes. ThinkMorph-SSL-Base mantiene el mismo layout de checkpoint, por lo que se carga con el codigo oficial de BAGEL. La salida del modelo sigue el formato de etiquetas think, una imagen generada y de nuevo etiquetas think.

El entrenamiento consiste en un fine-tuning autosupervisado sobre el dataset Pretext-270K, compuesto por tareas pretexto en las que el modelo debe describir una imagen corrupta, generar su version restaurada y describir el resultado. No se utilizan preguntas ni respuestas etiquetadas. El modelo se entrena con el mismo system prompt que ThinkMorph-SSL-Instruct. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de imagenes: descripcion de contenido visual, incluyendo imagenes corruptas o degradadas.
- Generacion de imagenes: produccion de versiones restauradas a partir de una imagen de entrada.
- Razonamiento multimodal intercalado: alterna texto de razonamiento (etiquetas think) con generacion de imagen y nueva descripcion.
- Procesamiento any-to-any: entrada y salida en texto e imagen.
- Restauracion de imagenes: capacidad entrenada explicitamente mediante tareas pretexto de corrupcion y reconstruccion.
- No se ha confirmado soporte de tool calling ni function calling.
- No se ha confirmado soporte de agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Restauracion de imagenes degradadas: el modelo puede recibir una imagen con ruido, oclusiones o corrupcion y generar una version restaurada, gracias al entrenamiento especifico en tareas pretexto de reconstruccion.
- Preprocesamiento en pipelines de vision por computador: usar el modelo para limpiar o restaurar imagenes antes de pasarlas a un detector o clasificador posterior, aprovechando su capacidad de generar la version restaurada.
- Generacion de descripciones robustas a corrupcion: en escenarios de imagenes de baja calidad (camaras de vigilancia, escaneos deficientes), el modelo puede describir el contenido pese a la degradacion.
- Investigacion en razonamiento multimodal autosupervisado: sirve como checkpoint base para experimentos que estudien como escalan las tareas pretexto en modelos any-to-any, al ser el punto de partida de ThinkMorph-SSL-Instruct.
- Fine-tuning posterior para tareas especificas: al estar bajo Apache 2.0 y compartir layout con BAGEL, puede adaptarse a dominios concretos (medico, industrial, satelital) con datos propios.
- Generacion de pares imagen-texto sinteticos: el modelo puede producir descripciones y reconstrucciones que sirvan como datos de aumento para entrenar otros sistemas.
- Prototipado de asistentes visuales que razonan sobre imagenes corruptas: util en entornos donde la calidad de captura es variable y se requiere tanto analisis como reconstruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 7B parametros con componentes de generacion de imagen, se estima un minimo de 16-24 GB en precision reducida (FP16/BF16) solo para los pesos; la generacion de imagenes anade overhead de memoria. No se dispone de cifras oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) para inferencia en cuantizacion.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 con cuantizacion, aunque no se ha verificado oficialmente.
- Opciones de despliegue: el modelo requiere el codigo oficial de BAGEL (libreria bagel); no se ha confirmado soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkMorph-SSL-Base | ~7B | no disponible | any-to-any (texto+imagen) | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT | ~7B | no disponible | any-to-any (texto+imagen) | Apache 2.0 | Hugging Face |
| ThinkMorph-SSL-Instruct | ~7B | no disponible | any-to-any (texto+imagen) | no disponible | Hugging Face |

ThinkMorph-SSL-Base se diferencia de BAGEL-7B-MoT por el fine-tuning autosupervisado en tareas pretexto de restauracion, y de ThinkMorph-SSL-Instruct por ser su checkpoint de partida, sin entrenamiento en instrucciones. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo fue entrenado sin preguntas ni respuestas: no esta disenado para responder instrucciones directas, sino para ejecutar el formato de tareas pretexto (describir, restaurar, describir).
- La salida sigue un formato fijo (etiquetas think, imagen, etiquetas think); desviarse de ese formato puede producir resultados degradados.
- Riesgo de alucinacion en las descripciones de imagenes corruptas, especialmente cuando la informacion visual es ambigua.
- No se dispone de informacion sobre sesgos demograficos, culturales o de otro tipo.
- Idiomas soportados no confirmados; el comportamiento multilingue es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base BAGEL-7B-MoT debe verificarse por separado para confirmar compatibilidad.
- Requiere el codigo oficial de BAGEL para cargarse; no hay soporte confirmado en frameworks de inferencia estandar.
- Al ser un checkpoint base sin alineacion con instrucciones, no es recomendable para produccion directa sin fine-tuning posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Base
- Paper (arXiv 2611.32183): https://arxiv.org/abs/2611.32183
- Codigo en GitHub: https://github.com/ThinkMorph/ThinkMorph-SSL
- Pagina del proyecto: https://thinkmorph.github.io/ssl/
- Dataset Pretext-270K: https://huggingface.co/datasets/ThinkMorph/Pretext-270K
- Modelo ThinkMorph-SSL-Instruct: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Instruct
- Modelo base BAGEL-7B-MoT: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Codigo de BAGEL: https://github.com/ByteDance-Seed/Bagel

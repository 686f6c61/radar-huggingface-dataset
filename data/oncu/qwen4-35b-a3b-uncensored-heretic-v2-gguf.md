# oncu/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es la distribucion en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, un ajuste fino sin censura (uncensored) derivado de la familia Qwen4. El repositorio lo publica el usuario oncu y esta pensado para su uso con llama.cpp y entornos de inferencia local que consumen pesos cuantizados. La model card es minima: unicamente indica que se trata de las versiones GGUF del modelo base y no documenta detalles de entrenamiento, dataset ni hiperparametros.

El nombre sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (el sufijo A3B), aunque esta cifra no aparece confirmada en la informacion proporcionada. El dato de parametros real registrado en safetensors es de 446.571.248 parametros, muy inferior al que implicaria el nombre, lo que apunta a una discrepancia entre la denominacion comercial y el contenido efectivo del repositorio. El tamano del repo es de 0,9 GB.

La relevancia de esta ficha radica en documentar con rigor un modelo de escasa trazabilidad: la model card no aporta informacion sobre el proceso de ajuste, los datos utilizados ni evaluaciones. Se distribuye bajo licencia Apache 2.0 y declara soporte para ingles y japones, con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 446.571.248 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la model card) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El nombre "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y alrededor de 3.000 millones activos, patron habitual en la familia Qwen MoE, pero no hay confirmacion en la model card. El pipeline declarado es image-text-to-text, lo que implica un componente de vision para procesar imagenes junto con texto.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El calificativo "Uncensored-Heretic" indica un ajuste fino orientado a eliminar los filtros de rechazo del modelo original, pero se desconoce la metodologia concreta empleada para ello. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Capacidades multilingues limitadas a ingles y japones segun los metadatos.
- Ajuste sin censura: el modelo esta disenado para no aplicar rechazos por contenido, lo que implica un comportamiento menos restrictivo que el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Experimentacion con modelos sin censura en entornos controlados: util para investigadores que estudian el comportamiento de modelos con filtros de rechazo desactivados, siempre en contextos de laboratorio y con supervision.
- Procesamiento local de imagenes y texto con llama.cpp: el formato GGUF permite ejecutar el modelo en hardware de consumo sin depender de servicios en la nube, adecuado para prototipos de descripcion de imagenes o respuesta a preguntas visuales.
- Generacion de contenido creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que requiera explorar temas que los modelos alineados suelen rechazar.
- Investigacion sobre sesgos y seguridad: analisis de como un ajuste "uncensored" afecta a la calidad, coherencia y seguridad de las respuestas en comparacion con el modelo original.
- Desarrollo de asistentes conversacionales en japones e ingles: el modelo declara soporte para ambos idiomas, lo que permite prototipar interfaces conversacionales bilingues en local.
- Evaluacion de tecnicas de cuantizacion: al distribuirse en GGUF, sirve para comparar la degradacion de calidad entre distintas cuantizaciones sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Con 446.571.248 parametros reales, una cuantizacion de 4 bits ocuparia aproximadamente 0,25 GB de pesos, y una de 8 bits alrededor de 0,45 GB, mas el overhead de contexto y del componente de vision.
- Si el modelo fuera realmente de 35B parametros como indica el nombre, una cuantizacion Q4 requeriria del orden de 20 GB de VRAM, cifra no confirmada.
- GPU recomendadas: no disponible. Para el tamano real registrado, cualquier GPU consumer con 8 GB o mas seria suficiente; para un hipotetico modelo de 35B, se necesitarian GPUs de 24 GB (RTX 4090) o superiores (A100, H100) segun cuantizacion.
- Cabe en GPU consumer: probablemente si, dado el tamano real de parametros registrado, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras opciones como vLLM, Ollama o TGI no estan confirmadas en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones suficientes para establecer una comparacion fiable con alternativas de la misma categoria. La discrepancia entre el nombre (35B-A3B) y los parametros reales registrados (446M) impide identificar con certeza modelos comparables.

## Limitaciones y advertencias

- Discrepancia grave entre el nombre del modelo (35B-A3B) y los parametros reales registrados en safetensors (446.571.248), lo que sugiere que el repositorio no contiene lo que el nombre indica o que la informacion de parametros es erronea.
- Model card practicamente vacia: sin detalles de entrenamiento, dataset, evaluaciones ni metodologia de ajuste.
- Modelo "uncensored": eliminacion deliberada de filtros de seguridad, con riesgo elevado de generar contenido danino, ofensivo o ilegal. No apto para produccion orientada al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no evaluado: sin benchmarks ni evaluaciones publicadas.
- Idiomas limitados a ingles y japones; el castellano no esta declarado como soportado.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste sin censura pueden conllevar implicaciones legales y reputacionales en determinadas jurisdicciones.
- Sin descargas ni likes en el momento de la consulta: trazabilidad y validacion por parte de la comunidad inexistentes.
- El pipeline image-text-to-text no esta documentado en detalle; se desconoce el componente de vision y su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oncu/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2

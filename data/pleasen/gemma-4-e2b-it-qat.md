# pleasen/Gemma-4-E2B-IT-QAT

## Resumen

Gemma-4-E2B-IT-QAT es una variante optimizada del modelo Gemma 4 E2B en su version instruction-tuned, publicada por el usuario pleasen en Hugging Face bajo licencia Apache 2.0. El modelo parte de la familia Gemma de Google y aplica un proceso de cuantizacion consciente del entrenamiento (QAT) junto con una serie de recortes arquitectonicos orientados a reducir el peso en disco y el consumo de recursos, con el objetivo declarado de facilitar el despliegue en dispositivos moviles y entornos con memoria limitada.

Las optimizaciones documentadas por el autor incluyen la eliminacion de los encoders de audio, la cuantizacion de las capas de vision a Q8_0 o Q4_0, la conversion de los embeddings posicionales de FP32 a FP16 y el recorte del vocabulario en la variante "latin only". El resultado es un modelo multimodal (texto e imagen) con aproximadamente 3.570 millones de parametros segun los pesos en safetensors, distribuido en formato GGUF y compatible con endpoints conversacionales.

La relevancia de esta ficha radica en que se trata de una publicacion de terceros, no oficial, sobre una arquitectura de Google. La model card es muy breve y no documenta el proceso de entrenamiento, los datos utilizados ni resultados de evaluacion, por lo que muchos campos tecnicos deben marcarse como no disponibles. El modelo acumula 452 descargas y 1 like desde su creacion en septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision); detalles no disponibles |
| Parametros totales | 3.572.588.067 (aprox. 3,57 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 (capas de vision); QAT en el modelo base; GGUF |
| Idiomas soportados | no disponible; existe una variante "latin only" con vocabulario recortado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,7 GB; incluye fichero mmproj) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de la familia Gemma 4, con modulos separados para texto y vision (el fichero mmproj corresponde al proyector multimodal). El autor indica que se han eliminado los encoders de audio, que las capas de vision se han cuantizado a Q8_0 o Q4_0 y que los embeddings posicionales se han convertido de FP32 a FP16. Estas modificaciones reducen el tamano del fichero mmproj-BF16 a aproximadamente el 20 % del original en la variante Q8_0.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo IT indica instruction tuning y el sufijo QAT indica quantisation-aware training, pero el autor no aporta detalles sobre el procedimiento seguido. Tampoco se especifica la longitud de contexto nativa ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y el sufijo IT confirman el ajuste para dialogos multi-turno.
- Procesamiento de imagenes: conserva las capas de vision (cuantizadas), por lo que mantiene entrada multimodal de imagen.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integracion con la infraestructura de inferencia de Hugging Face.
- Ejecucion en formato GGUF: apto para llama.cpp y entornos de inferencia ligeros.
- Variante "latin only": vocabulario reducido que limita el soporte a alfabetos no latinos, segun la model card.
- Sin soporte de audio: los encoders de audio han sido eliminados explicitamente.
- Tool calling, agentes, modo thinking y capacidades matematicas o de codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en movil: el modelo esta optimizado para despliegue en dispositivos con recursos limitados, con pesos GGUF cuantizados y un fichero multimodal reducido al 20 % del original, lo que permite ejecutarlo en telefonos de gama alta con memoria unificada.
- Descripcion de imagenes en el dispositivo: las capas de vision cuantizadas a Q8_0 o Q4_0 permiten tareas de captioning o respuesta a preguntas visuales sin enviar imagenes a la nube, util para aplicaciones de privacidad.
- Prototipado rapido con llama.cpp: el formato GGUF y la compatibilidad con endpoints facilitan montar un servidor de inferencia local para pruebas de concepto sin GPU dedicada.
- Aplicaciones offline en entornos sin conectividad: al caber en dispositivos de consumo, puede integrarse en herramientas de campo, kioscos o sistemas embebidos con acceso intermitente a red.
- Filtrado y clasificacion de contenido en el borde: un modelo de 3,5 mil millones de parametros cuantizado puede ejecutar tareas de moderacion o etiquetado de texto e imagen con latencia baja en CPU o GPU integrada.
- Educacion y demos interactivas: su tamano reducido permite distribuir una demo funcional en portatiles sin GPU dedicada, con la variante "latin only" para reducir el peso del vocabulario en idiomas de alfabeto latino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamano, un modelo de 3,57 mil millones de parametros en Q4 ocupa aproximadamente 2-2,5 GB y en Q8 aproximadamente 4 GB, ademas del proyector multimodal; estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar funcionamiento en GPU de consumo tipo RTX 3060/4060 en adelante, pero no hay confirmacion en la model card.
- GPU de consumo: previsiblemente si, dado el tamano y la cuantizacion, aunque no se documenta ninguna prueba.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; el tag "endpoints_compatible" apunta a la infraestructura de endpoints de Hugging Face. vLLM, TGI u Ollama no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-IT-QAT (este) | 3,57 mil millones | no disponible | Apache 2.0 | GGUF | Vision cuantizada, sin audio, variante latin only |
| Gemma 4 E2B IT (original de Google) | no disponible en esta ficha | no disponible | no disponible | no disponible | Modelo base del que deriva esta publicacion |
| Alternativas de ~3-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Publicacion de terceros: el autor es "pleasen", no Google; no hay garantia de que las modificaciones preserven el comportamiento del modelo original.
- Model card muy escasa: no documenta datos de entrenamiento, evaluacion ni contexto, lo que dificulta validar su calidad.
- Perdida de capacidades: la eliminacion de los encoders de audio suprime cualquier funcionalidad de voz presente en el modelo base.
- Degradacion por cuantizacion: las capas de vision en Q4_0 pueden perder precision frente al modelo original; el autor solo indica que los embeddings posicionales se mantienen en FP16 por este motivo.
- Restriccion linguistica: la variante "latin only" recorta el vocabulario y previsiblemente degrada el rendimiento en idiomas con alfabetos no latinos (chino, arabe, cirilico, etc.).
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que las condiciones del modelo base de Google sean compatibles con la redistribucion de esta variante modificada.
- Contexto desconocido: al no publicarse la longitud de ventana, no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pleasen/Gemma-4-E2B-IT-QAT

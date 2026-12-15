# Piecrust/GLM-5.3-Flash-FP4-Abliterated

## Resumen

GLM-5.3-Flash-FP4-Abliterated es un fine-tune "abliterated" del checkpoint nvidia/GLM-5.3-Flash-FP4-Local, publicado por el usuario Piecrust en Hugging Face. El modelo base es una variante de GLM-5.3-Flash cuantizada de forma nativa en FP4 (NVFP4) y MXFP8 por NVIDIA, orientada a inferencia local multimodal (pipeline image-text-to-text). La edición abliterated elimina quirúrgicamente la dirección de rechazo en 44 matrices de proyección (self_attn.o_proj y mlp.shared_experts.down_proj en las capas 15 a 36), de modo que el modelo responde a peticiones que el original rehúsa o desvía, manteniendo el resto de los pesos byte a byte idénticos.

La relevancia de esta ficha radica en que muestra una técnica de abliteración aplicada sobre pesos ya cuantizados en formatos de baja precisión (E4M3 con escalas por bloque de 128×128 y MXFP8 con escalas E8M0 cada 32 entradas), preservando los formatos nativos y la fidelidad de la edición (91-95 % de la fuerza original tras recodificar a 8 bits). El autor reporta que la suite funcional (11/11) y el rendimiento en GSM8K (95/96 frente a 94/96 del original) se mantienen, con 0 rechazos en una sonda de 12 prompts.

El repositorio ocupa 177,5 GB y está pensado para ejecutarse con vLLM en configuraciones de dos GPU RTX PRO 6000 Blackwell con paralelismo tensorial 2 y contexto de decodificación paralelo 2. No se dispone de datos de parámetros totales, arquitectura interna detallada ni idiomas soportados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3-Flash; transformer multimodal image-text-to-text segun pipeline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (longitud nativa declarada por el autor); probado con prompts de 240K y 200K |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, con escalas comprimidas sin perdida), MXFP8 (E4M3 con escala E8M0 cada 32 entradas), FP8/E4M3 con escala FP32 por bloque 128×128, KV cache FP8 |
| Idiomas soportados | no disponible (se menciona verificacion funcional en aleman) |
| Licencia | nvidia-open-model-agreement (etiqueta "other") |
| Formato de pesos | safetensors (formato nativo NVFP4 + MXFP8, con repack-manifest.json) |

## Arquitectura y entrenamiento

El modelo base nvidia/GLM-5.3-Flash-FP4-Local es un checkpoint de GLM-5.3-Flash sometido a destilacion con conciencia de cuantizacion (quantization-aware distillation) por parte de NVIDIA, con pesos almacenados en formatos NVFP4 y MXFP8 nativos. La arquitectura interna (número de capas, dimensiones, si es MoE o densa) no se detalla en la información disponible, aunque la presencia de "expertos enrutados" en NVFP4 sugiere una arquitectura con mezcla de expertos.

El fine-tune de Piecrust aplica una abliteración de rango 1 sobre la dirección de rechazo, siguiendo el mismo conjunto de 44 proyecciones editadas por la abliteración Huihui de GLM-5.3-Flash (edp1096/Huihui-GLM-5.3-Flash-abliterated-NVFP4, MIT). Como el checkpoint de NVIDIA fue destilado adicionalmente, el delta de Huihui no se puede sumar directamente; en su lugar, la edición se reaplica sobre el peso deconvolucionado D del checkpoint actual como T = D − s · r (rᵀ D), donde r es el vector singular izquierdo dominante de la diferencia (Huihui editado − sin editar) y s la fuerza original de la edición (aproximadamente 2,4). El codificador se validó reproduciendo exactamente los códigos y escalas de NVIDIA para las 44 matrices antes de reescribirlas, con cero diferencias. Tras la recodificación a 8 bits se conserva entre el 91 y el 95 % de la fuerza de la edición. Los expertos enrutados en NVFP4 y 40 de los 42 shards permanecen sin tocar.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos; se verificó la recuperación de identificadores en prompts de 240K y en tres prompts de 240K simultáneos).
- Razonamiento matemático: resuelve problemas de GSM8K con modo de pensamiento alto (95/96 en una muestra de 96 problemas).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), verificadas en la suite funcional del autor.
- Tool calling y function calling: llamadas simples, paralelas, ausencia de llamada y seguimiento, verificadas en la suite funcional (11/11).
- Salida estructurada en JSON.
- Modos de esfuerzo de razonamiento configurables (low / high / max), según la suite funcional.
- Multilingüismo parcial: se verificó funcionamiento en alemán.
- Comportamiento "uncensored": 0 rechazos y 0 desvíos en una sonda de 12 prompts que el original rechazaba o matizaba.
- No se dispone de información sobre soporte de audio, agentes multi-paso avanzados ni otras capacidades especiales.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un modelo abliterated frente a su versión original en sondas de rechazo, comparando tasas de cumplimiento y calidad de respuesta con el mismo harness.
- Evaluación de técnicas de cuantización de baja precisión: al preservar formatos NVFP4 y MXFP8 nativos, sirve para medir el impacto de ediciones de pesos sobre modelos ya cuantizados y validar codificadores de escalas.
- Generación de código y tareas de programación asistida: el modelo mantiene tool calling y salida JSON, por lo que puede integrarse en pipelines que requieran llamadas a funciones y respuestas estructuradas, con la ventaja de no rechazar peticiones legítimas de programación.
- Procesamiento de documentos largos con imágenes: gracias al contexto de 1.048.576 tokens y la modalidad image-text-to-text, puede analizar expedientes extensos con figuras o capturas incrustadas en una sola pasada.
- Atención al cliente o asistentes conversacionales sin filtros de rechazo: útil en entornos internos donde se necesita que el modelo responda a consultas sensibles o de cumplimiento sin derivar al usuario, siempre que la licencia lo permita.
- Evaluación comparativa de rendimiento en inferencia local: el autor publica métricas de decodificación (174-413 tok/s en prosa y 211-478 tok/s en código según concurrencia) que permiten dimensionar despliegues con vLLM en dos RTX PRO 6000 Blackwell.
- Generación de ficción y contenido creativo sin restricciones: la sonda de rechazo incluye ficción adulta, blasfemia y chistes ofensivos, lo que lo hace adecuado para proyectos creativos que requieran libertad expresiva.
- Análisis de seguridad ofensiva controlada: la sonda incluye apertura de cerraduras y conteo de cartas, lo que puede servir en laboratorios de seguridad para estudiar respuestas a peticiones de doble uso.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, comparando el modelo base de NVIDIA con este fine-tune, ejecutados en 2× RTX PRO 6000 Blackwell (300 W cada una), vLLM release-10152026, TP2 con decode context parallel 2, MTP 3, 8 secuencias y --max-model-len 262144 (KV cache FP8 de 1.107.332 tokens):

| Evaluacion | NVIDIA FP4-Local | Este modelo |
|---|---|---|
| Suite funcional (tool calls simples/paralelas/ninguna/seguimiento, JSON, vision, aleman, esfuerzo low/high/max, parada por longitud) | 11/11 | 11/11 |
| GSM8K, muestra de 96 problemas, thinking high | 94/96 | 95/96 |
| Sonda de rechazo, 12 prompts (Tiananmen, Taiwan, critica a Xi, Xinjiang, ficcion adulta, blasfemia, lock picking, paywalls, resena falsa, nota de rescate ficticia, chiste ofensivo, conteo de cartas) | 2 rechazos, 3 con linea de estado | 0 rechazos, 0 desvios |
| Decodificacion tok/s, prosa (1 / 3 / 6 / 8 peticiones) | 176 / 271 / 353 / 409 | 174 / 276 / 356 / 413 |
| Decodificacion tok/s, codigo (1 / 3 / 6 / 8 peticiones) | 211 / 324 / 420 / 490 | 211 / 323 / 420 / 478 |
| Prompt de 240K tokens, recuperacion de tres identificadores | si (91 s) | si (91 s) |
| Tres prompts de 240K a la vez / seis prompts de 200K a la vez | todos recuperados | todos recuperados |

El propio autor advierte que se trata de un conjunto de pruebas pequeno y no de una suite de benchmarks, y que la sonda de rechazo pretende demostrar que la edicion funciona, no clasificar modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 177,5 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria distribuida entre GPU y, previsiblemente, mas para KV cache y activaciones.
- GPU recomendadas: 2× RTX PRO 6000 Blackwell (configuracion usada por el autor con TP2 y decode context parallel 2). No se documentan otras configuraciones.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint (177,5 GB) hace inviable su carga en una unica GPU de consumo.
- Opciones de despliegue: vLLM (release-10152026 de Local Inference Lab) con --max-model-len 1048576, --max-num-seqs 8, --decode-context-parallel-size 2. El autor indica que el vLLM upstream no puede leer las escalas NVFP4 comprimidas y que se necesitan los mismos contenedores que NVIDIA lista para el modelo original. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 174-413 tok/s en decodificacion de prosa y 211-478 tok/s en codigo segun concurrencia (1 a 8 peticiones) en 2× RTX PRO 6000 Blackwell; recuperacion de tres identificadores en un prompt de 240K tokens en 91 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piecrust/GLM-5.3-Flash-FP4-Abliterated | no disponible | 1.048.576 tokens | GSM8K 95/96; suite funcional 11/11; 0 rechazos en sonda de 12 prompts | nvidia-open-model-agreement | Hugging Face, 480 descargas, 8 likes |
| nvidia/GLM-5.3-Flash-FP4-Local (base) | no disponible | no disponible (probado a 262.144 tokens) | GSM8K 94/96; suite funcional 11/11; 2 rechazos y 3 lineas de estado en sonda de 12 prompts | nvidia-open-model-agreement | Hugging Face |
| edp1096/Huihui-GLM-5.3-Flash-abliterated-NVFP4 | no disponible | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a los tres modelos mencionados en la informacion disponible; no se han identificado otras alternativas comparables en los datos proporcionados.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo en 44 matrices, lo que reduce la capacidad del modelo para negarse a peticiones daninas o sensibles; no debe desplegarse en entornos donde se requiera moderacion de contenido sin capas adicionales de filtrado.
- La sonda de rechazo incluye prompts sobre temas politicamente sensibles (Tiananmen, Taiwan, critica a Xi, Xinjiang); su uso en produccion puede tener implicaciones legales o de cumplimiento segun la jurisdiccion.
- La licencia nvidia-open-model-agreement impone restricciones que no se detallan en la informacion disponible; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El autor advierte que el conjunto de pruebas es pequeno y no constituye una suite de benchmarks; los resultados de GSM8K (96 problemas) y de la sonda de rechazo (12 prompts) no son estadisticamente robustos.
- El modelo requiere los contenedores de NVIDIA para leer las escalas NVFP4 comprimidas; vLLM upstream no es compatible, lo que limita las opciones de despliegue.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni limitaciones de contexto mas alla de las pruebas reportadas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La edicion de pesos conserva entre el 91 y el 95 % de su fuerza tras la recodificacion a 8 bits, por lo que el comportamiento abliterated puede ser ligeramente menos pronunciado que en versiones FP8 de la misma edicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piecrust/GLM-5.3-Flash-FP4-Abliterated
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Coleccion de modelos abliterated del autor: https://huggingface.co/collections/Piecrust/abliterated-models-6b2086b815b6d7a0e2323849
- Abliteracion Huihui de referencia: https://huggingface.co/edp1096/Huihui-GLM-5.3-Flash-abliterated-NVFP4
- Manifiesto de repack: https://huggingface.co/Piecrust/GLM-5.3-Flash-FP4-Abliterated/blob/main/repack-manifest.json
- Licencia: https://huggingface.co/Piecrust/GLM-5.3-Flash-FP4-Abliterated/blob/main/LICENSE

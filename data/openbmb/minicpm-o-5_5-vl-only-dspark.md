# openbmb/MiniCPM-o-5_5-VL-only-DSpark

## Resumen

MiniCPM-o-5_5-VL-only-DSpark es un checkpoint borrador (draft checkpoint) publicado por OpenBMB dentro de la familia MiniCPM-o. No es un modelo autonomo: se ha entrenado para emparejarse de forma exacta con el modelo objetivo MiniCPM-o-5.5 y su tokenizador, y se utiliza como mecanismo de decodificacion especulativa del metodo DSpark (paper arXiv:2607.05147). Su funcion es proponer hasta 15 tokens por pasada de forward para que el modelo objetivo los verifique en paralelo, reduciendo la latencia de generacion.

El checkpoint tiene 389.235.457 parametros en BF16 (unos 0,8 GB de pesos) y consta de 5 capas de borrador que consumen las representaciones ocultas de las capas [3, 11, 19, 27, 35] del modelo objetivo. Esta variante es "VL-only", es decir, cubre texto y vision, pero no el modo duplex (conversacion bidireccional de audio/tiempo real) de la familia MiniCPM-o.

Su relevancia actual es practica: permite acelerar la inferencia de un modelo multimodal de despliegue en dispositivo o edge sin cambiar la calidad de las respuestas, ya que la verificacion la realiza siempre el modelo objetivo. Se distribuye con licencia Apache 2.0 y soporte en vLLM mediante `speculative-config` con `method: "dspark"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DSpark (5 capas) sobre representaciones ocultas de un transformer Qwen3 multimodal (MiniCPM-o-5.5) |
| Parametros totales | 389.235.457 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento; el ejemplo de vLLM usa `max-model-len 40960` para el modelo objetivo |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otros formatos cuantizados |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DSpark es un metodo de decodificacion especulativa en el que un modelo borrador ligero predice varios tokens por paso y el modelo objetivo valida el bloque completo en una sola pasada. En esta implementacion, el borrador tiene 5 capas y se alimenta de los estados ocultos de las capas 3, 11, 19, 27 y 35 del objetivo MiniCPM-o-5.5, con 15 tokens propuestos por forward pass. Al compartir el tokenizador y el modelo objetivo, la aceptacion de tokens es exacta respecto a la distribucion del modelo de referencia.

El entrenamiento se realizo con respuestas generadas por el propio MiniCPM-o-5.5 a partir de una mezcla de prompts multimodales: 2 millones de secuencias de origen, 6 epocas, longitud maxima de secuencia de 16.384 tokens y optimizador AdamW. La funcion objetivo combina perdida de entropia cruzada (CE), perdida L1 y una perdida de confianza, esta ultima orientada a que el borrador estime la probabilidad de aceptacion de cada token propuesto.

## Capacidades

- Aceleracion de inferencia por decodificacion especulativa para el modelo objetivo MiniCPM-o-5.5: propone hasta 15 tokens por paso con verificacion adaptativa desactivable mediante `enable_adaptive_verification`.
- Cobertura de texto y vision, coherente con los dominios evaluados (MMMU, MathVista, CharXiv reasoning, OCRBench, MM-Arena, Arena, HumanEval, LongBench, GraphWalks).
- Compatibilidad con tool calling y generacion de codigo heredada del modelo objetivo, ya que la salida final siempre la produce MiniCPM-o-5.5.
- Soporte de modo thinking del modelo objetivo, con aceptacion medida tanto sin thinking como con thinking.
- Compatible con vLLM (backend de atencion FlashAttention) y con la libreria transformers.
- No soporta el modo duplex de la familia MiniCPM-o (marcado explicitamente como "Not for Duplex mode").

## Casos de uso

- Despliegue en dispositivos edge o moviles con MiniCPM-o-5.5: el borrador de 389 millones de parametros (0,8 GB en BF16) anade poca huella de memoria y reduce el numero de pasos de verificacion, lo que resulta clave en entornos con latencia y VRAM limitadas.
- Atencion al cliente multimodal (envio de capturas, facturas o fotos junto al texto): con aceptaciones de 4,82-9,78 tokens en tareas de vision, el sistema mantiene conversaciones multi-turno con menor latencia percibida.
- Analisis de documentos y OCR en produccion: en OCRBench la longitud de aceptacion llega a 6,07 con thinking, util para pipelines que extraen texto e interpretan documentos escaneados en servidores modestos.
- Asistentes de codigo con tool calling: HumanEval alcanza 8,18 tokens aceptados sin thinking, lo que acelera la generacion de completados en IDE o pipelines de CI/CD sin alterar la salida del modelo objetivo.
- Procesamiento de contexto largo (resumenes, analisis de contratos, grafos de conocimiento): LongBench y GraphWalks muestran aceptaciones de 5,05 y 5,16 sin thinking, adecuado para tareas de hasta 16.384 tokens de entrada.
- Razonamiento matematico sobre imagenes (MathVista, 5,77 de aceptacion sin thinking): util en herramientas educativas o de correccion automatica de problemas manuscritos o diagramados.
- Servicio self-hosted con vLLM en configuracion tensor-parallel-size 2 y `max-num-seqs 1`: el ejemplo oficial permite montar un endpoint compatible con la API de OpenAI para demos o entornos de investigacion.

## Benchmarks y rendimiento

El autor publica la longitud media de aceptacion (tokens de salida totales divididos por pasos de verificacion especulativa), con terminacion natural por EOS y `max_new_tokens=8192`. No mide calidad de respuesta.

| Dominio | Tarea | Aceptacion sin thinking | Aceptacion con thinking |
|---|---|---|---|
| Vision | MMMU | 4,82 | 4,81 |
| Vision | MathVista | 5,77 | 5,64 |
| Vision | CharXiv reasoning | 5,41 | 5,29 |
| Vision | OCRBench | 4,86 | 6,07 |
| Vision | MM-Arena | 9,78 | 5,70 |
| Texto | Arena | 4,18 | 4,90 |
| Texto | HumanEval | 8,18 | 5,12 |
| Contexto largo | LongBench | 5,05 | 3,70 |
| Contexto largo | GraphWalks | 5,16 | 5,01 |

No se publican resultados de benchmarks de calidad (MMLU, GSM8K u otros) porque dependen del modelo objetivo, no del borrador.

## Requisitos de hardware

- VRAM del borrador: unos 0,8 GB en BF16, adicionales a los del modelo objetivo MiniCPM-o-5.5, que no se detallan en la informacion disponible.
- GPU recomendadas: el ejemplo oficial usa `tensor-parallel-size 2`, pensado para GPUs de datacenter como A100 o H100, aunque no se especifican modelos concretos.
- GPU de consumo: no hay datos oficiales sobre encaje en RTX 4090 u otras consumer GPU; el borrador es pequeno, pero el consumo dominante depende del modelo objetivo.
- Despliegue: vLLM con backend FlashAttention y `speculative-config` (`method: "dspark"`, `num_speculative_tokens: 15`); tambien es compatible con transformers. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; el propio autor advierte que las ganancias dependen del hardware, la carga y la configuracion de servicio.

## Comparativa con modelos similares

| Aspecto | MiniCPM-o-5_5-VL-only-DSpark | Modelos borrador EAGLE/Medusa (genericos) | MiniCPM-o-5.5 (objetivo) |
|---|---|---|---|
| Rol | Borrador especulativo DSpark | Borrador especulativo | Modelo completo multimodal |
| Parametros | 389,2 M | variable, tipicamente centenas de millones | no disponible en la informacion |
| Contexto | 16.384 en entrenamiento | variable | 40.960 en configuracion vLLM |
| Licencia | Apache 2.0 | variable | Apache 2.0 |
| Emparejamiento | Requiere MiniCPM-o-5.5 y su tokenizador | Requiere reentrenar por modelo | Autonomo |
| Rendimiento evaluado | Longitud de aceptacion por tarea | no disponible | no disponible |

No se dispone de datos publicados para comparar frente a borradores especulativos concretos de otros proveedores; la comparacion con el modelo objetivo es estructural porque el borrador no funciona sin el.

## Limitaciones y advertencias

- Dependencia estricta del modelo objetivo MiniCPM-o-5.5 y su tokenizador; no puede usarse con otros modelos.
- Solo cubre texto y vision; el modo duplex de la familia MiniCPM-o no esta soportado.
- Las metricas publicadas miden velocidad de aceptacion, no calidad de respuesta; la calidad depende integramente del modelo objetivo.
- Riesgo de alucinacion y sesgos heredados del modelo objetivo: el autor advierte de salidas inexactas, sesgadas u ofensivas y de posibles respuestas no deseadas ante prompts manipulados.
- Las respuestas sobre salud, finanzas o derecho no deben tratarse como asesoramiento profesional.
- Solo se documentan idiomas en y zh; el rendimiento en castellano no esta evaluado.
- Las ganancias de velocidad son dependientes del hardware y de la configuracion; en configuraciones con `max-num-seqs 1` la concurrencia es minima.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se entrega "AS IS" sin garantias y con responsabilidad del usuario sobre el uso legal y etico y el etiquetado de contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Modelo objetivo MiniCPM-o-5.5: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Paper DSpark: https://arxiv.org/abs/2607.05147

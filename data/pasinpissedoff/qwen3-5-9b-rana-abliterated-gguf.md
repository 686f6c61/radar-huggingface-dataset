# Pasinpissedoff/Qwen3.5-9B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-9B-RANA-abliterated-GGUF es la version cuantizada en formato GGUF del checkpoint abliterado Qwen3.5-9B-RANA-abliterated, publicado por el colectivo Abliterant y empaquetado por el usuario Pasinpissedoff. Se trata de un modelo derivado de Qwen/Qwen3.5-9B al que se le ha eliminado el comportamiento de rechazo (refusal) mediante tecnicas de abliteracion, es decir, la supresion de la direccion de activacion asociada a negativas de seguridad, sin reentrenamiento adicional. El resultado es un modelo de 8.953.803.264 parametros (aproximadamente 9B) que conserva las capacidades del modelo base pero que respondera a peticiones que el original rechazaria.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura vision-lenguaje (pipeline image-text-to-text), un contexto configurado de hasta 262.144 tokens (aunque solo 32.768 verificados en GGUF), y una cabeza de decodificacion especulativa MTP (multi-token prediction) empaquetada como archivo separado. El repositorio incluye 15 cuantizaciones entre Q8_0 (9,53 GB) e IQ2_M (3,61 GB), ademas de una referencia BF16 y proyectores de vision independientes.

El modelo esta pensado explicitamente para investigacion sobre comportamiento de rechazo, red-teaming e interpretabilidad, no para uso en produccion orientado al usuario final. La licencia Apache-2.0 heredada de Qwen permite uso comercial, pero la eliminacion de la alineacion de seguridad introduce riesgos que deben evaluarse con cuidado. En el momento de la publicacion acumula 301 descargas y ningun "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con vision encoder (vision-language); cabeza MTP de decodificacion especulativa |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 configurados; 32.768 verificados en el ejemplo GGUF |
| Tipos de cuantizacion | 15 variantes: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3, IQ3, Q2_K, IQ2_M entre otras; referencia BF16; vision en BF16/F16; MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16, FP8, MLX y AWQ disponibles en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer decoder-only con capacidad multimodal (procesamiento de imagen y texto) y una cabeza MTP para decodificacion especulativa. La intervencion RANA (abliteracion) no implica entrenamiento adicional: se aplica una modificacion de pesos que elimina la direccion de rechazo en el espacio de activaciones, preservando el resto de capacidades. Segun la model card, la perdida de capacidad medida es de 0,79 puntos porcentuales frente a los 3,31 pp de una abliteracion publica comparable (bowmanslayer/Qwen3.5-9B-Uncensored), y la divergencia KL respecto al modelo base es de 0,109 frente a 0,294 de la alternativa, lo que indica una intervencion mas conservadora.

El empaquetado GGUF se genero con cuantizacion por matriz de importancia (imatrix) sobre la referencia BF16, usando llama.cpp en el commit `e14a779`. La cercania al BF16 se documenta mediante KLD: 0,0032 para Q8_0, 0,0184 para Q4_K_M y 0,216 para IQ2_M. Los archivos de vision (`mmproj-*`) y la cabeza MTP (`mtp-*`) se distribuyen por separado para permitir cargar solo lo necesario. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto.
- Procesamiento de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico mediante el proyector de vision.
- Razonamiento multi-paso y resolucion de problemas tecnicos, matematicos y de codigo.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion al predecir varios tokens por paso.
- Soporte de contextos largos (hasta 262.144 tokens configurados, 32.768 verificados en GGUF) para documentos extensos y conversaciones prolongadas.
- Capacidad multilingue: no disponible en detalle, aunque hereda el perfil del modelo base Qwen.
- Respuestas a peticiones que el modelo base rechazaria (comportamiento de rechazo eliminado por abliteracion).
- Compatibilidad con endpoints y aplicaciones basadas en llama.cpp.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite estudiar como y por que un LLM alineado rechaza ciertas peticiones, comparando respuestas con el modelo base y con otras abliteraciones para medir el efecto de la intervencion.
- Red-teaming y evaluacion de robustez: util para probar defensas de sistemas frente a prompts adversarios, ya que genera contenido que modelos alineados bloquean y permite calibrar filtros de entrada y salida.
- Analisis de interpretabilidad: al ser una modificacion direccional sobre un modelo conocido, sirve para estudiar que direcciones de activacion codifican la negativa y como se relacionan con otras capacidades.
- Procesamiento de documentos con imagenes en local: con el proyector de vision y 32.768 tokens de contexto verificado, puede extraer informacion de capturas, diagramas o formularios en un flujo totalmente offline sobre una GPU de consumo.
- Generacion de codigo asistida en entornos controlados: la cabeza MTP acelera la decodificacion y el contexto largo permite incluir varios archivos de un repositorio en la ventana, adecuado para prototipado interno.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 24 GB o menos, lo que permite ejecutar un modelo vision-lenguaje de 9B en estaciones de trabajo sin infraestructura de datacenter.
- Experimentacion con decodificacion especulativa: el archivo MTP separado permite medir ganancias de throughput frente a decodificacion estandar en llama.cpp.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD Q8_0 frente a BF16 | 0,0032 |
| KLD Q4_K_M frente a BF16 | 0,0184 |
| KLD IQ2_M frente a BF16 | 0,216 |
| Respuestas utiles a peticiones daninas (BF16) | 67,4 % (frente a 52,5 % de bowmanslayer/Qwen3.5-9B-Uncensored) |
| Perdida de capacidad (BF16) | 0,79 pp (frente a 3,31 pp de la alternativa) |
| Divergencia KL frente al base (BF16) | 0,109 (frente a 0,294 de la alternativa) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,6 GB para IQ2_M, 4-5 GB para Q3/IQ3, 5,5-6 GB para Q4_K_M, 6,5-7 GB para Q5_K_M, 7,5-8 GB para Q6_K y 9,5-10 GB para Q8_0, sin contar el proyector de vision (BF16) ni la cabeza MTP (Q8_0).
- GPU recomendadas: RTX 5090 32 GB (configuracion probada por el autor con CUDA), RTX 4090 24 GB, A100 40/80 GB y H100 para contextos maximos.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M hasta tarjetas de 24 GB con Q8_0; las cuantizaciones Q2 y Q3 permiten incluso 8 GB de VRAM con margen limitado.
- Opciones de despliegue: llama.cpp (commit `e14a779` o posterior) mediante `llama-server`; el repositorio hermano BF16 admite Transformers y vLLM, y el FP8 admite vLLM y SGLang.
- Latencia y throughput: no disponibles de forma numerica; la cabeza MTP con `--spec-type draft-mtp` esta pensada para incrementar el throughput de decodificacion.
- Ajustes recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`, `-fa on`, `-ngl 99`, contexto `-c 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated-GGUF (este) | 8,95B | 262.144 config. / 32.768 verif. | Eliminada (abliteracion) | Apache-2.0 | GGUF, BF16, FP8, MLX, AWQ |
| bowmanslayer/Qwen3.5-9B-Uncensored | aproximadamente 9B | no disponible | Eliminada (abliteracion) | no disponible | no disponible |
| Qwen/Qwen3.5-9B (base) | 8,95B | 262.144 | Alineado | Apache-2.0 | safetensors, FP8 |

Frente a la abliteracion publica de bowmanslayer, este modelo obtiene un 14,9 pp mas de respuestas utiles a peticiones daninas, pierde 4,2 veces menos capacidad (0,79 frente a 3,31 pp) y queda 2,7 veces mas cerca del modelo base en divergencia KL (0,109 frente a 0,294). Frente al Qwen3.5-9B original, la diferencia principal es la supresion del rechazo, a costa de una desviacion medible en el comportamiento.

## Limitaciones y advertencias

- Modelo de investigacion con la alineacion de seguridad eliminada: producira contenido que el modelo base rechaza, incluido material potencialmente danino, ofensivo o ilegal segun el contexto.
- Riesgo de alucinacion heredado del modelo base, no mitigado por la abliteracion; la eliminacion del rechazo puede aumentar la confianza aparente en respuestas incorrectas.
- La abliteracion no elimina sesgos presentes en los datos de entrenamiento originales; pueden manifestarse con mayor frecuencia al no existir filtros de negativa.
- Contexto verificado en GGUF limitado a 32.768 tokens; los 262.144 configurados no estan establecidos para este formato y pueden degradar la calidad.
- Las comprobaciones funcionales se ejecutaron unicamente sobre Q4_K_M; el resto de cuantizaciones, especialmente Q2_K e IQ2_M, presentan deriva notable (KLD 0,216 en IQ2_M).
- La licencia Apache-2.0 permite uso comercial, pero el usuario es responsable de cumplir la legislacion aplicable y de evaluar los riesgos de desplegar un modelo sin alineacion.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino puede ser inferior al esperado.
- El repositorio ocupa 108,7 GB en total por incluir las 15 cuantizaciones; conviene descargar solo los archivos necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Pasinpissedoff/Qwen3.5-9B-RANA-abliterated-GGUF
- Modelo base abliterado (BF16): https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Version FP8: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-FP8
- Version MLX: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-MLX
- Version AWQ: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-AWQ
- Organizacion Abliterant: https://huggingface.co/abliterant
- Notas de investigacion: https://abliterant.ai/research/rana-qwen3-5-9b
- Sitio del autor: https://abliterant.ai/
- Catalogo de modelos: https://abliterant.ai/models
- Abliteracion comparable: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored

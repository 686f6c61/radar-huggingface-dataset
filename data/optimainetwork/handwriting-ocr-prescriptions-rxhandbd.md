# optimainetwork/handwriting-ocr-prescriptions-rxhandbd

## Resumen

El modelo `optimainetwork/handwriting-ocr-prescriptions-rxhandbd` es un checkpoint ajustado (fine-tuned) de PaddleOCR-VL-1.6, publicado por el usuario `optimainetwork`, orientado al reconocimiento de palabras manuscritas recortadas de recetas medicas. Se trata de un modelo de tipo image-text-to-text (vision-lenguaje) cuyo unico proposito es transcribir palabras aisladas presentes en imagenes de recetas (RxHandBD, split de entrenamiento), y no de realizar OCR de documentos completos ni de interpretar la receta.

Tecnicamente es un fine-tuning de todos los pesos del modelo base `PaddleOCR-VL-1.6`, entrenado con una sola semilla y con el prompt `OCR:`. El repositorio ocupa 1.8 GB en formato safetensors y hereda del modelo base el procesador y el tokenizador; el propio autor advierte que el `lm_head` atado puede faltar al cargar el `state_dict` (por eso usa `strict=False`).

Su relevancia radica en que muestra un caso de uso muy acotado (lectura de palabras manuscritas en recetas) construido sobre un modelo OCR-VL open source, pero con una licencia restringida a investigacion (`research-use-only`) y una advertencia explicita de que no es un dispositivo medico. No se han publicado datos de parametros, contexto ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: PaddleOCR-VL-1.6, pipeline image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | research-use-only (`license: other`, `license_name: research-use-only`) |
| Formato de pesos | safetensors (`paddleocr-vl-1.6-seed0/model.safetensors`) |
| Tamano del repositorio | 1.8 GB |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.6 |
| Prompt de entrenamiento | `OCR:` |
| Entorno de entrenamiento | transformers 5.20.2 |

## Arquitectura y entrenamiento

No se detallan en la informacion disponible los detalles arquitectonicos internos del modelo (tipo de backbone visual, componentes de lenguaje, atencion, etc.). Lo que si se indica es que es un ajuste completo de todos los pesos de `PaddleOCR-VL-1.6`, entrenado con una unica semilla (`seed0`) sobre el split de entrenamiento del dataset RxHandBD, con imagenes de palabras manuscritas recortadas de recetas medicas.

El prompt empleado durante el entrenamiento del modelo base es `OCR:`. La carga se realiza tomando el procesador y el tokenizador del modelo base y cargando los pesos del checkpoint con `strict=False`, ya que el autor advierte que puede faltar unicamente el `lm_head` atado. No se indica uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito a partir de imagenes: transcripcion de palabras aisladas recortadas de recetas medicas.
- OCR de imagen a texto (image-text-to-text) en un dominio muy especifico (recetas manuscritas).
- Entrada multimodal (imagen + prompt `OCR:`).
- Salida en ingles (`language: en`).
- Capacidad limitada a palabras recortadas; no se documenta OCR de documentos completos ni de lineas o parrafos.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision general, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion de palabras manuscritas en recetas para investigacion: el modelo permite transcribir palabras recortadas de imagenes del dataset RxHandBD en pipelines de investigacion sobre reconocimiento de escritura, gracias a su entrenamiento especifico en ese dominio.
- Etiquetado asistido de datasets de OCR manuscrito: se puede usar para pre-anotar transcripciones de palabras recortadas en un corpus de investigacion, con revision humana posterior.
- Estudio comparativo de OCR vision-lenguaje en dominio medico: sirve como punto de partida para comparar el rendimiento de un fine-tuning de PaddleOCR-VL-1.6 frente al modelo base sobre un subconjunto acotado de palabras.
- Pruebas de concepto sobre extraccion de nombres de medicamentos manuscritos en entornos de laboratorio: solo con fines de investigacion y nunca para dispensar o prescribir, segun la advertencia del autor.
- Componente de un pipeline de investigacion en salud digital: integrado detras de un recortador de palabras para estudios sobre legibilidad de recetas manuscritas, asumiendo que el modelo solo procesa palabras aisladas.
- Evaluacion de robustez de modelos OCR-VL ante escritura manuscrita: al disponer de un checkpoint con semilla unica, permite analizar variabilidad y sensibilidad del ajuste en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1.8 GB en safetensors; el modelo base no especifica su tamano de parametros en la informacion disponible.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no determinado por falta de datos de parametros y contexto. El tamanio de pesos (1.8 GB) sugiere que podria cargarse en GPU de consumo con al menos ~4-6 GB de VRAM libre aproximadamente, pero esto no esta confirmado por el autor.
- Opciones de despliegue: la unica ruta documentada es via `transformers` (`AutoModelForImageTextToText` y `AutoProcessor` del modelo base) cargando los safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optimainetwork/handwriting-ocr-prescriptions-rxhandbd | no disponible | no disponible | no disponible | research-use-only | Hugging Face (repositorio disponible) |
| PaddlePaddle/PaddleOCR-VL-1.6 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (disponible) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: `research-use-only`. No apta para uso comercial ni para produccion sin autorizacion expresa; el uso permitido es unicamente de investigacion.
- No es un dispositivo medico: el autor advierte explicitamente que el modelo comete errores de lectura, incluidos nombres de medicamentos, y que no debe usarse para dispensar ni prescribir.
- Dominio extremadamente acotado: entrenado sobre palabras manuscritas recortadas de recetas (RxHandBD, split de entrenamiento); el comportamiento fuera de ese dominio no esta documentado.
- Entrada limitada a palabras aisladas: no se documenta OCR de documentos completos, lineas ni parrafos.
- Idioma unico: solo ingles (`en`); no se indica soporte para otros idiomas ni para caracteres propios de recetas en espanol.
- Riesgo de alucinacion en transcripcion: al ser un modelo generativo (image-text-to-text), puede generar salidas plausibles pero incorrectas; su uso en investigacion clinica requiere revision humana.
- Carga fragil: el autor indica que puede faltar el `lm_head` atado al cargar el checkpoint, por lo que sugiere `strict=False`; conviene verificar el impacto de esta carga incompleta en la calidad de salida.
- Datos no incluidos: el repositorio no contiene imagenes de entrenamiento ni transcripciones.
- Entrenado con una sola semilla: no hay informacion sobre variabilidad entre semillas ni robustez frente a cambios de prompt.
- Contexto y parametros desconocidos: no se publican datos de ventana de contexto ni de numero de parametros, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimainetwork/handwriting-ocr-prescriptions-rxhandbd
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Dataset RxHandBD (DOI): https://doi.org/10.5281/zenodo.18478741

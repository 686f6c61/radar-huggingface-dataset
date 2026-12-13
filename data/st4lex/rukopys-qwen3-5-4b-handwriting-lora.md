# St4lex/rukopys-qwen3.5-4b-handwriting-lora

## Resumen

Rukopys-qwen3.5-4b-handwriting-lora es un adaptador LoRA para el modelo multimodal Qwen/Qwen3.5-4B, desarrollado por Oleh Hutsuliak y Oleksandr Stadnik (publicado en Hugging Face bajo la cuenta St4lex) como proyecto final de un curso de IA en la Universidad Católica Ucraniana. Su funcion es la transcripcion (OCR) de lineas manuscritas en ucraniano: recibe el recorte de una linea de escritura a mano y devuelve el texto transcrito. No es un modelo autonomo, sino un adaptador que requiere el modelo base en una revision concreta (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`).

El modelo resuelve un problema acotado pero relevante: el reconocimiento de escritura manuscrita en ucraniano, un idioma con pocos recursos en el ecosistema OCR. Se apoya en la torre de vision y el decoder de Qwen3.5-4B (arquitectura image-text-to-text) y anade capacidad especifica de lectura de caligrafia mediante un LoRA de rango 64 aplicado tanto a las capas de lenguaje como a las de vision.

Es relevante por su enfoque practico y sus resultados medidos: sobre el conjunto de test de RUKOPYS v3.0 alcanza un CER del 9,11% en lineas anotadas, frente al 12,73% de una linea base supervisada con TrOCR sobre las mismas lineas. El adaptador ocupa unos 0,6 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal image-text-to-text Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica ejecucion en BF16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text que combina una torre de vision con un decoder de lenguaje. El LoRA tiene rango 64 y alpha 128, y se aplica tanto a las capas de lenguaje como a las de vision del modelo base. El entrenamiento se realizo en dos etapas: primero, 3 epocas sobre lineas humanas de RUKOPYS v2.2 y lineas etiquetadas automaticamente (silver) procedentes de 1.050 paginas revisadas de la version v3.0, con una tasa de aprendizaje de 1,5e-4; despues, un afinado ("human polish") de 2 epocas solo con lineas humanas y tasa de aprendizaje de 3e-5. El checkpoint se selecciono sobre 133 paginas de validacion y todo el entrenamiento se ejecuto en una unica RTX 5090 alquilada.

La innovacion principal no esta en la arquitectura, sino en la estrategia de datos: el uso combinado de anotaciones humanas y etiquetas automaticas revisadas permite ampliar el corpus de entrenamiento manteniendo una fase final de refinamiento con datos puramente humanos. El prompt de inferencia es fijo ("Transcribe this Ukrainian handwritten line crop exactly as written. Output only the transcription.") y la model card recomienda decodificacion greedy y no modificar el prompt ni el limite de tamano de imagen.

## Capacidades

- Transcripcion de lineas manuscritas en ucraniano a partir de recortes de imagen.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Salida de transcripcion directa, sin razonamiento intermedio (la model card usa `enable_thinking=False`).
- Funciona sobre lineas individuales con tamanos de imagen normalizados (minimo 32 px por lado, maximo 327.680 px de area).
- No cubre deteccion de lineas: requiere un detector previo para paginas completas.
- No soporta (segun la model card) formulas, tablas ni texto impreso.
- Capacidades multilingues: solo ucraniano.
- Tool calling, agentes y multi-step reasoning: no disponible (no es el proposito del adaptador).

## Casos de uso

- Digitalizacion de archivos historicos ucranianos: el adaptador obtiene un CER del 7,93% en lineas de archivo, por lo que es adecuado para transcribir documentos manuscritos antiguos tras segmentar las lineas con un detector.
- Procesamiento de dictados escolares o academicos: con un CER del 7,25% en lineas de dictado, sirve para convertir ejercicios manuscritos en texto editable en entornos educativos.
- Apoyo a la accesibilidad: transcripcion de notas manuscritas de estudiantes o pacientes para su posterior procesamiento, combinando el adaptador con un detector de lineas y un pipeline de OCR.
- Construccion de corpus linguisticos: generacion de transcripciones a escala de colecciones manuscritas ucranianas para investigacion en linguistica o historia, con revision humana posterior.
- Integracion en flujos de digitalizacion documental: al ser un adaptador ligero (0,6 GB) sobre un modelo de 4B, puede desplegarse junto a un detector RF-DETR Small 1536 para procesar paginas completas y obtener un CER de pagina del 15,78%.
- Prototipado rapido en investigacion OCR: su naturaleza PEFT permite experimentar con el modelo base y el adaptador en una sola GPU consumer (RTX 5090 o similar) con BF16.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de RUKOPYS v3.0 (CER y WER, menor es mejor):

| Entrada | CER | WER |
|---|---:|---:|
| 6.612 lineas anotadas | 9,11% | 21,11% |
| 382 paginas completas (lineas detectadas con RF-DETR Small 1536) | 15,78% | no disponible |

CER por fuente en lineas: archivo 7,93%, dictado 7,25%, universidad 11,09%, escuela 14,00%. En las mismas lineas, la linea base supervisada con TrOCR obtiene un CER del 12,73%. El CER de pagina incluye lineas omitidas, sobrantes y desordenadas.

## Requisitos de hardware

- GPU con soporte BF16 y mas de 8 GB de memoria; con lotes de 32 lineas se observo un pico de 14 GB.
- GPU recomendadas: RTX 5090 (usada en entrenamiento), asi como cualquier GPU consumer con BF16 y al menos 8-14 GB (por ejemplo, RTX 4090, RTX 4080, RTX 3090).
- Cabe en GPU consumer: si, con al menos 8 GB para inferencia por linea y 14 GB para lotes de 32.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), con atencion SDPA y autocast BF16. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CER (RUKOPYS v3.0, lineas) | Licencia |
|---|---|---|---:|---:|---|
| Rukopys-qwen3.5-4b-handwriting-lora | LoRA sobre Qwen3.5-4B | 4B (base) | no disponible | 9,11% | Apache 2.0 |
| TrOCR baseline (supervisado) | OCR transformer | no disponible | no disponible | 12,73% | no disponible |
| Qwen/Qwen3.5-4B (base, sin adaptador) | Multimodal image-text-to-text | 4B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con lineas individuales: las paginas completas necesitan un detector de lineas previo.
- Puede generar palabras fluidas que no aparecen en la imagen (riesgo de alucinacion); se recomienda revisar la salida antes de confiar en ella.
- No entrenado con formulas, tablas ni texto impreso.
- Solo soporta ucraniano; no hay capacidades multilingues.
- Requiere el modelo base en una revision concreta; usar otra revision puede degradar los resultados.
- El prompt, el limite de tamano de imagen y la decodificacion greedy deben mantenerse tal como se documentan.
- Los datos de entrenamiento (RUKOPYS) son CC BY 4.0, con requisito de atribucion a la Universidad Catolica Ucraniana; el adaptador es Apache 2.0.
- No se han publicado datos de sesgos, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/St4lex/rukopys-qwen3.5-4b-handwriting-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Codigo y resultados completos: https://github.com/intersect1on/pandemonium-rukopys

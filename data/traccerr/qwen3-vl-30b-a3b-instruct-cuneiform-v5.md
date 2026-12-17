# TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5

## Resumen

TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5 es un adaptador LoRA de vision-lenguaje especializado en escritura cuneiforme sumeria, desarrollado por TRACCERR sobre el modelo base Qwen/Qwen3-VL-30B-A3B-Instruct. Resuelve un problema muy concreto y poco cubierto por los modelos generalistas: el reconocimiento optico (OCR) y la traduccion de tablillas cuneiformes sumerias a partir de imagenes. El pipeline declarado es image-text-to-text, con soporte para ingles (en) y sumerio (sux).

El adaptador se entrena con el dataset TRACCERR/Sumtables-Cuneiform-Master-v2 y se distribuye como repositorio de 0,3 GB, coherente con un LoRA y no con un modelo completo. Al heredar la arquitectura del Qwen3-VL-30B-A3B Instruct, el sistema subyacente es un modelo vision-lenguaje de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos, lo que permite inferencia relativamente economica para su tamano.

Su relevancia actual radica en que abre el uso de modelos VLM modernos a un nicho academico (asiriologia, historia antigua, museistica y digitalizacion de archivos) que hasta ahora dependia de pipelines de OCR especializados y transcripcion manual. La licencia es propia (traccerr-tful-1.1) y el acceso esta restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL-30B-A3B (transformer MoE con encoder visual); el artefacto publicado es un adaptador LoRA |
| Parametros totales | 30B en el modelo base (el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | Aproximadamente 3B (MoE del modelo base, segun la nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y sumerio (sux) |
| Licencia | traccerr-tful-1.1 (etiquetada como "other"); acceso restringido (gated) |
| Formato de pesos | No disponible en la informacion proporcionada (repositorio de 0,3 GB, consistente con adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo publicado es un adaptador LoRA (entrenado con Unsloth, segun las etiquetas del repositorio) montado sobre Qwen/Qwen3-VL-30B-A3B-Instruct. El modelo base es un VLM de arquitectura Mixture-of-Experts con 30B parametros totales y unos 3B activos por token, con un encoder visual que procesa imagenes y las proyecta al espacio del modelo de lenguaje. El adaptador anade capacidad especifica de lectura y traduccion de signos cuneiformes sin modificar los pesos del modelo base.

El entrenamiento se realizo sobre el dataset TRACCERR/Sumtables-Cuneiform-Master-v2, orientado a tablillas sumerias. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se documentan innovaciones tecnicas propias del adaptador mas alla del ajuste LoRA sobre el VLM base.

## Capacidades

- Reconocimiento optico de caracteres cuneiformes sumerios a partir de imagenes de tablillas.
- Traduccion entre sumerio (sux) e ingles (en) en el contexto de textos cuneiformes.
- Generacion de texto y descripcion de imagenes heredada del modelo base Qwen3-VL.
- Procesamiento image-text-to-text: entrada de imagen mas prompt textual y salida textual.
- Capacidades generales de Qwen3-VL-30B-A3B-Instruct (razonamiento, codigo, matematicas, tool calling) potencialmente preservadas, aunque no verificadas en la informacion proporcionada para este adaptador.
- No se documenta soporte explicito de agentes, multi-step reasoning, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos museisticos: procesar fotografias de tablillas cuneiformes y obtener transcripciones normalizadas y traduccion al ingles, reduciendo el trabajo manual de catalogacion en colecciones de asiriologia.
- Investigacion academica en asiriologia: asistir en la lectura preliminar de corpus sumerios para acelerar la identificacion de signos y la propuesta de transliteraciones que el investigador revisa despues.
- Plataformas educativas de historia antigua: generar ejercicios interactivos donde el estudiante sube una imagen de tablilla y recibe una lectura y traduccion comentada en ingles.
- Catalogacion automatica en bibliotecas y archivos: enriquecer registros con metadatos textuales extraidos de imagenes de tablillas y fragmentos, facilitando la busqueda por contenido.
- Verificacion cruzada de transcripciones: comparar una transcripcion humana existente con la salida del modelo para detectar discrepancias en signos dudosos.
- Prototipos de asistente de investigacion: integrar el adaptador en un pipeline de VLM que reciba imagenes y prompts en ingles para explorar hipotesis de lectura sobre fragmentos danados.
- Preservacion de patrimonio documental: generar descripciones textuales indexables de piezas cuneiformes para repositorios digitales abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Qwen3-VL-30B-A3B-Instruct completo.
- VRAM estimada para el modelo base en precision bf16: del orden de 60-70 GB, incluyendo pesos y overhead de inferencia; no se documenta en la informacion proporcionada una cifra oficial.
- Con cuantizacion de 8 bits o 4 bits el modelo base podria reducir su huella aproximadamente a la mitad o a un cuarto, pero no se confirman formatos de cuantizacion soportados para este adaptador.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantizacion agresiva, GPUs de 24-48 GB como RTX 4090 o A6000 podrian ser viables, sin datos verificados.
- Opciones de despliegue habituales para VLMs de este tipo: vLLM, TGI, llama.cpp u Ollama, siempre que soporten el modelo base y la carga de adaptadores LoRA; no se documenta compatibilidad especifica en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5 | 30B totales / ~3B activos (base) | No disponible | VLM especializado en cuneiforme sumerio | traccerr-tful-1.1 | Gated en Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Instruct | 30B totales / ~3B activos | No disponible | VLM generalista | No disponible en la informacion proporcionada | Publico en Hugging Face |
| Modelos OCR generalistas (p. ej. pipelines tipo Tesseract o VLMs genericos) | Variable | Variable | OCR de texto moderno, sin soporte nativo de cuneiforme | Variable | Publicos |

La comparativa se limita al modelo base y a alternativas genericas, ya que no se dispone de datos de otros adaptadores especializados en cuneiforme en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia traccerr-tful-1.1 en Hugging Face antes de descargar el modelo.
- Licencia "other" con identificador propio (traccerr-tful-1.1): no se detallan en la informacion proporcionada las restricciones exactas para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de desplegarlo en produccion.
- Ambito linguistico muy reducido: solo ingles y sumerio; no hay soporte declarado para castellano ni para otras lenguas antiguas.
- Riesgo de alucinacion en signos danados o fragmentarios: como cualquier VLM, puede proponer lecturas plausibles pero incorrectas, especialmente en tablillas erosionadas.
- Dependencia del modelo base: el rendimiento final depende de Qwen3-VL-30B-A3B-Instruct y de la calidad del montaje del LoRA; no se documentan metricas de evaluacion que respalden la precision del adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por parte de la comunidad.
- No se documentan requisitos de hardware, formatos de cuantizacion ni latencias, lo que dificulta planificar un despliegue en produccion.
- El uso en contextos academicos o patrimoniales deberia acompanarse siempre de revision humana de las transcripciones y traducciones.

## Enlaces

- Hugging Face: https://huggingface.co/TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/TRACCERR/Sumtables-Cuneiform-Master-v2

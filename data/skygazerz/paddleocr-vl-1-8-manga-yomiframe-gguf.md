# SkyGazerZ/PaddleOCR-VL-1.8-manga-yomiframe-GGUF

## Resumen

PaddleOCR-VL-1.8-manga-yomiframe es una adaptacion mediante fine-tuning del modelo multimodal PaddleOCR-VL-1.8 de PaddlePaddle, especializada en reconocimiento optico de caracteres (OCR) sobre recortes de paginas de manga japones. El autor, SkyGazerZ, la distribuye en formato GGUF (BF16) para el servidor multimodal de llama.cpp y forma parte del traductor de manga YomiFrame. El modelo procesa un recorte de region de texto cada vez: bocadillos, narracion, cartelas, onomatopeyas dibujadas y elementos de pagina como titulos, creditos o avisos.

El modelo soluciona un problema concreto de los pipelines de traduccion automatica de manga: la mayoria de los OCR genericos fallan con tipografia manuscrita, onomatopeyas dibujadas y texto muy pequeno, y ademas generan lecturas inventadas en recortes sin texto. Segun la model card, esta version lee mejor que la anterior (PaddleOCR-VL-1.6 manga) en 66 de 3.889 regiones de texto revisadas a ciegas y reduce las falsas lecturas en recortes sin texto de 182 a 62 sobre 500.

Su relevancia ahora es practica: permite ejecutar OCR de manga en local con llama.cpp, sin dependencias de APIs externas, con un total de unos 466 millones de parametros y un repositorio de 1,8 GB repartido entre el modelo de lenguaje y el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multimodal image-text-to-text (codificador visual con proyector y modelo de lenguaje transformador; arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unicos ficheros publicados); GGUF, por tanto compatible con las cuantizaciones que genere llama.cpp |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero principal de 935.767.904 bytes y fichero mmproj del codificador visual de 881.769.760 bytes) |

## Arquitectura y entrenamiento

El modelo parte de PaddlePaddle/PaddleOCR-VL-1.8 (revision `7ce6ff8e4aac449e61f6086641912161b09216ae`) y anade adaptadores LoRA de rango 64 en el codificador visual y el proyector, y rango 32 en el decodificador, con alpha el doble del rango, batch 16, bf16 y calentamiento con decaimiento coseno. El entrenamiento se realizo en tres fases: una primera de 101.957 filas con tasa de aprendizaje 1e-4 (83.457 recortes de texto impreso de 99 libros de Manga109 y 18.500 generados); una segunda de 28.800 filas con tasa 5e-5, centrada en texto corto reactivo, recortes sin texto, titulos, creditos y ornamentos; y una tercera de 184.279 filas con tasa 1e-4 sobre el texto impreso restante, 61.786 onomatopeyas dibujadas procedentes de las anotaciones de Manga109, 8.000 recortes sin texto y 17.068 filas generadas, seguida de una ronda corta con los diez libros reservados.

Los pesos publicados resultan de mezclar la base con la mitad del cambio de la tercera fase y la mitad de 0,75 veces el cambio promedio de las fases primera y segunda. Las imagenes generadas se dibujaron con tipografias de licencia SIL Open Font License y se construyeron a partir de pares de palabras de las etiquetas de entrenamiento segmentadas con UniDic (unidic-lite). Los objetivos siguen una convencion de marcas: guion largo impreso como `——`, marca de un em como `ー`, un `…` cada tres puntos y como maximo tres `〜`. La conversion a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp release b9842 con `--outtype bf16`.

## Capacidades

- Reconocimiento de texto japones en recortes de manga: bocadillos, narracion, cartelas, titulos, creditos, avisos y adornos.
- Reconocimiento de onomatopeyas dibujadas y texto manuscrito, con 1.319 de 1.500 aciertos en onomatopeyas dibujadas en la evaluacion del autor.
- Devolucion de cadena vacia cuando el recorte no contiene texto legible, tratada como resultado valido.
- Preservacion de puntuacion y marcas tipograficas segun convencion (`——`, `…`, `〜`, `♡`).
- Uso mediante API de chat con contenido multimodal en lista de partes (texto e imagen).
- Decodificacion voraz (greedy) recomendada con temperatura 0 y un maximo de 256 tokens nuevos.
- Prompt de entrenamiento fijo en ingles: peticion de reconocer todo el texto japones del recorte y devolver solo el texto exacto sin traducir ni explicar.
- No se documentan capacidades de generacion general, tool calling, agentes ni vision fuera del OCR.

## Casos de uso

- Pipeline de traduccion automatica de manga: llamada una vez por recorte detectado por el detector de regiones, con greedy y maximo 256 tokens, tal como hace YomiFrame; encaja porque el modelo esta entrenado para devolver solo el texto japones sin explicaciones.
- Limpieza automatica de paginas: al devolver cadena vacia en recortes sin texto, permite descartar falsos positivos del detector de regiones antes de pasar a OCR o a un traductor.
- Digitalizacion de onomatopeyas para edicion y lettering: las 61.786 anotaciones de onomatopeyas de Manga109 entrenadas cubren la categoria que los OCR genericos suelen perder.
- Extraccion de titulos, creditos y avisos de cabecera: valida 135 de 150 lineas generadas de titulo y credito modernos, util para catalogar y metadatizar escaneos.
- Ejecucion local en estaciones de trabajo sin GPU dedicada: dos ficheros GGUF que suman unos 1,8 GB permiten servicio de OCR en llama.cpp en entornos de escritorio.
- Procesado por lotes de archivos completos: el prompt de 256 tokens y la decodificacion greedy dan un comportamiento determinista y facil de paralelizar por region.
- Evaluacion comparativa de OCR en investigacion sobre manga: la model card aporta cifras de referencia frente a la version anterior para publicar en trabajos academicos con cita a Manga109-v2026 y COO.

## Benchmarks y rendimiento

| Comprobacion | Esta version | PaddleOCR-VL-1.6 manga, build YomiFrame |
|---|---|---|
| 600 paginas de una serie publicada, 3.889 regiones, juicio ciego de una persona: regiones leidas mejor que con el otro build | 66 | 14 |
| Recortes sin texto leidos como palabras, de 500 (menor es mejor) | 62 | 182 |
| Texto largo generado, tasa de error por caracter | 0,28 % | 0,52 % |
| Lineas generadas de titulo y credito modernos correctas, de 150 | 135 | 131 |
| Texto generado con tipografias no entrenadas, correcto, de 400 | 322 | 308 |

El autor tambien indica que la mezcla sin la ultima ronda leyo correctamente 13.729 de las 14.163 cajas de texto de esos libros frente a 13.623, y 1.319 de 1.500 onomatopeyas dibujadas frente a 987. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con dos ficheros BF16 de 935,8 MB y 881,8 MB, el peso combinado ronda los 1,8 GB, por lo que un entorno de 4 GB de VRAM deberia ser suficiente para BF16 con overhead razonable.
- GPU recomendadas: no disponibles en la informacion; el formato GGUF de llama.cpp habilita GPU de consumo NVIDIA y tambien ejecucion en CPU.
- Cabida en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` y API de chat; cualquier motor compatible con GGUF multimodal. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card solo recomienda temperatura 0 y como maximo 256 tokens nuevos por recorte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR manga | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 manga YomiFrame (este) | 466.654.208 | no disponible | 66 regiones mejor de 3.889; 62 falsas lecturas de 500; 0,28 % CER | Apache-2.0 | GGUF en Hugging Face |
| PaddleOCR-VL-1.6 manga, build YomiFrame | no disponible | no disponible | 14 regiones mejor de 3.889; 182 falsas lecturas de 500; 0,52 % CER | no disponible en la informacion | no disponible en la informacion |
| PaddleOCR-VL-1.8 (base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, PaddlePaddle/PaddleOCR-VL-1.8 |

## Limitaciones y advertencias

- Aproximadamente uno de cada ocho recortes sin texto sigue recibiendo una lectura inventada corta; se recomienda alimentar regiones de texto ya detectadas.
- La letra manuscrita poco frecuente sigue siendo dificil de reconocer.
- El texto muy pequeno de revista junto a una linea larga (fechas de numero, etiquetas pequenas) se omite en ocasiones.
- Un guion largo impreso puede leerse como corto (`ー`) y las filas de `!` pueden tener uno de mas o de menos.
- La salida vacia debe interpretarse como recorte sin texto legible y no como error, lo que exige gestionarlo en el pipeline.
- El modelo esta entrenado solo para japones y una tarea: OCR de recortes de manga. No es apto para generacion de texto, traduccion ni otras tareas visuales.
- El prompt de entrenamiento es fijo en ingles; desviarse de el puede degradar la salida.
- No se documentan sesgos linguisticos especificos; el entrenamiento con datos de Manga109 implica dominio sesgado a estilos de publicacion japoneses.
- No se incluyen imagenes de entrenamiento, etiquetas ni ficheros de fuentes en el repositorio; el uso academico requiere citar Manga109-v2026, COO: Comic Onomatopoeia Dataset y la publicacion de Manga109 (IEEE MultiMedia).
- La cuantizacion BF16 es la unica publicada; no hay ficheros Q4/Q8 listos para uso, aunque llama.cpp puede generarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SkyGazerZ/PaddleOCR-VL-1.8-manga-yomiframe-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Referencia de Manga109-v2026 (cita en la model card): Baek, Miyai, Onohara, Ikuta y Aizawa, ICML Workshop 2026
- Referencia COO (onomatopeyas, CC BY 4.0): Baek, Matsui y Aizawa, ECCV 2022
- Referencia Manga109: Aizawa y otros, IEEE MultiMedia 2020
- No se aportan enlaces adicionales de papers, demos ni repositorios en la informacion disponible.

# SeoulStreamingStation/LEXA-FX9E

## Resumen

LEXA-FX9E es un codificador de contenido de voz y canto (speech and singing content encoder) de tipo offline desarrollado por Seoul Streaming Station AI Lab, cuyo propietario es Seung Hyun Han. El modelo funciona como embedder para el sistema SEREN dentro de KLM Trainer 1.65.0, y su proposito es extraer caracteristicas foneticas a partir de audio para tareas de conversion de voz (voice conversion) y reconocimiento de fonemas. Se distribuye en tres ramas de idioma (coreano, japones e ingles) que no conmutan automaticamente a mitad de locucion.

La arquitectura trabaja sobre una ruta de analisis a 16 kHz que estima evidencia de fonemas a nivel de frame directamente desde el audio, sin necesidad de transcripcion, identificador de hablante ni modelo de lenguaje. La salida es un vector de 768 dimensiones cada 20 ms, que el pipeline de SEREN alinea con su flujo de condicionamiento de 10 ms. El paquete pesa 589,2 MB comprimido (unos 633 MB instalados) y el repositorio ocupa 0,6 GB.

El modelo es relevante para desarrolladores que trabajan en pipelines de conversion de voz y canto con SEREN, ya que sustituye a ContentVec y a la version anterior LEXA-FX8E con mejoras medidas en tasa de error de fonemas en coreano, japones e ingles, segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder acustico con multiples redes de alineamiento temporal, adaptador especifico de idioma y bloques de convolucion residual con compuertas (6 bloques); proyeccion a 768 dimensiones cada 20 ms |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frames a 16 kHz; salida cada 20 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko), japones (ja), ingles (en) |
| Licencia | no disponible (la model card indica que los componentes de terceros se rigen por sus propios terminos) |
| Formato de pesos | safetensors (8 archivos safetensors y 2 manifiestos dentro del paquete) |

## Arquitectura y entrenamiento

LEXA-FX9E emplea una ruta de analisis a 16 kHz que estima evidencia fonetica a nivel de frame directamente desde el audio, independientemente de la tasa de salida del generador (32 o 40 kHz). Varias redes acusticas evaluan distintos alineamientos temporales para recuperar indicios cerca de ataques consonanticos, transiciones vocalicas y huecos breves. El coreano usa cinco redes acusticas sobre 15 vistas, mientras que japones e ingles usan una ruta de tres redes cada uno.

Cada frame de salida se describe con 42 valores de entrada: el fono primario, siete descriptores de temporizacion, 16 valores de fonos competidores, seis indicios de transicion y doce caracteristicas de forma espectral. Un adaptador especifico de idioma combina estas senales con seis bloques de convolucion residual con compuertas, y una proyeccion genera 768 valores cada 20 ms. El entrenamiento incluyo teacher-guided training para mantener las salidas compatibles con los generadores SEREN existentes. El encoder liberado funciona sin ContentVec ni FX8E en inferencia. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Extraccion de caracteristicas foneticas a nivel de frame desde audio de voz y canto, sin transcripcion ni identificador de hablante.
- Conversion de voz (voice conversion) como embedder para el pipeline SEREN.
- Reconocimiento de fonemas en coreano, japones e ingles.
- Tres ramas de idioma seleccionables manualmente; no hay conmutacion automatica de idioma a mitad de locucion.
- Procesamiento offline basado en archivos; compatible con la tasa de generacion de 32 o 40 kHz de SEREN.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Conversion de voz en produccion musical: usar LEXA-FX9E como embedder en SEREN para convertir pistas vocales entre voces objetivo, aprovechando la mejora en tasa de error de fonemas en canto coreano (de 38,623 % con ContentVec a 22,471 % con LEXA-FX9E).
- Doblaje y localizacion de contenido: procesar locuciones en coreano, japones o ingles con la rama de idioma correspondiente para preservar ataques consonanticos y transiciones, con perdida de consonante inicial reducida al 2,465 % en coreano hablado.
- Prototipado de voces sinteticas: construir un proyecto nuevo en KLM Trainer seleccionando el inicializador oficial de 32 o 40 kHz y extraer caracteristicas con la rama de idioma dominante del material.
- Investigacion en fonetica computacional: analizar la evidencia de fonos competidores y los descriptores de transicion que expone el encoder para estudiar articulacion y coarticulacion.
- Reentrenamiento de modelos existentes: continuar el entrenamiento de checkpoints SEREN manteniendo el mismo embedder y construyendo un indice de recuperacion nuevo si se usa uno.
- Evaluacion comparativa de embeddings: archivar el proyecto original y comparar distintas representaciones (ContentVec, FX8E, FX9E) sobre el mismo material antes de migrar un pipeline.
- Procesamiento de canto con letra: emplear la rama coreana para material cantado, teniendo en cuenta que la ganancia audible en letra es limitada segun las propias mediciones del autor.

## Benchmarks y rendimiento

Tasa de error de fonemas (%, menor es mejor), sobre 1.988 clips retenidos y tres voces SEREN congeladas:

| Entrada | Clips | ContentVec | LEXA-FX8E | LEXA-FX9E |
|---|---:|---:|---:|---:|
| Habla coreana | 439 | 19,570 | 10,768 | 6,643 |
| Canto coreano | 547 | 38,623 | 25,529 | 22,471 |
| Habla japonesa | 606 | 19,466 | 11,535 | 7,421 |
| Habla inglesa | 396 | 32,286 | 33,323 | 25,563 |

Perdida de consonante inicial (%, menor es mejor):

| Entrada | ContentVec | LEXA-FX8E | LEXA-FX9E |
|---|---:|---:|---:|
| Habla coreana | 12,540 | 6,752 | 2,465 |
| Canto coreano | 24,952 | 7,996 | 7,225 |
| Habla japonesa | 33,247 | 10,909 | 5,628 |
| Habla inglesa | 13,090 | 13,765 | 9,852 |

Notas del autor sobre las mediciones: la tasa de error de fonemas se calcula como sustituciones, inserciones y eliminaciones respecto al numero de fonos de referencia, mediante lecturas automaticas ponderadas por evento sobre audio convertido, e incluyen errores del lector y del generador. No miden precision pura del encoder ni preferencia del oyente. En ingles, la tasa de error de palabras subio de 5,775 % a 6,560 % frente a FX8E y la similitud coseno con la voz objetivo bajo de 0,4568 a 0,4363. Un lector de silabas coreanas independiente puntuo 63,510 % de error en canto frente a 63,631 % de FX8E, con un error de la fuente sin convertir de 62,312 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el paquete instalado ocupa unos 633 MB y requiere unos 1,3 GB libres durante la verificacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integracion dentro de KLM Trainer 1.65.0 (libreria klm-trainer) para procesamiento de SEREN basado en archivos; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Rendimiento (PER habla coreana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LEXA-FX9E | Encoder de contenido para SEREN | ko, ja, en | 6,643 % | no disponible | Paquete de 589,2 MB en Hugging Face |
| LEXA-FX8E | Encoder de contenido para SEREN (version anterior) | ko, ja, en | 10,768 % | no disponible | Incluido como seleccion inicial del cliente publico |
| ContentVec | Embedder de contenido de voz | no disponible | 19,570 % | no disponible | Referencia externa usada en las pruebas |

## Limitaciones y advertencias

- Las mejoras no son uniformes: FX9E no mejoro todas las metricas para todas las voces objetivo, y en ingles empeoraron la tasa de error de palabras y la similitud coseno con la voz objetivo.
- El lector independiente de silabas coreanas no muestra evidencia clara de ganancia audible en la letra del canto (63,510 % frente a 62,312 % del material sin convertir).
- No hay conmutacion automatica de idioma a mitad de locucion; es necesario elegir la rama de idioma dominante antes de la extraccion y usar la misma rama en inferencia.
- No se garantiza generalizacion a idiomas no vistos, aplicaciones de streaming ni checkpoints arbitrarios.
- Los inicializadores oficiales de 32 kHz (epoca 95) y 40 kHz (epoca 75) registran LEXA-FX8 en sus metadatos; las comprobaciones de compatibilidad con FX9E se limitaron a un paso de optimizacion sintetica cada uno y no establecen calidad a largo plazo.
- Dimensiones vectoriales iguales no implican que dos conjuntos de caracteristicas sean intercambiables; al cambiar de embedder hay que reconstruir el indice de recuperacion y archivar el proyecto original.
- Un archivo de voz exportado solo para inferencia no puede sustituir a ambos checkpoints de entrenamiento.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; los componentes de terceros se rigen por sus propios terminos.
- El modelo esta disenado para procesamiento de SEREN basado en archivos; RVC-V2, KLM-X y Live Voice tienen rutas de entrada propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeoulStreamingStation/LEXA-FX9E
- Descarga del paquete de tres ramas de idioma (589,2 MB): https://huggingface.co/SeoulStreamingStation/LEXA-FX9E/resolve/main/LEXA-FX9E.zip?download=true
- KLM Trainer: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer
- Datos de evaluacion: https://huggingface.co/SeoulStreamingStation/LEXA-FX9E/blob/main/metrics.json

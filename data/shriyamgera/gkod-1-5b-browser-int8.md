# shriyamgera/gkod-1.5b-browser-int8

## Resumen

`gkod-1.5b-browser-int8` es una copia cuantizada a 8 bits del modelo GKod, un ajuste fino con LoRA (rango 16) de `Qwen/Qwen2.5-Coder-1.5B-Instruct` desarrollado por shriyamgera. Su tarea es convertir peticiones en lenguaje natural (por ejemplo, "Wall hook, 40 mm tall, with two 4 mm screw holes") en código OpenSCAD con dimensiones nombradas, listo para fabricar una pieza imprimible en 3D, y aplicar ediciones tipadas sobre una pieza existente ("make it 10 mm wider").

La relevancia de esta copia concreta es su formato: un único grafo ONNX exportado con `onnxruntime-genai` 0.20.0 para ejecutarse en el navegador mediante WebGPU, con pesos en 8 bits (MatMulNBits, bloques de 32) y activaciones en 16 bits. El repositorio ocupa 1,9 GB y el modelo se descarga una sola vez en la caché del navegador, de modo que la inferencia ocurre en la GPU del visitante sin clave de API, sin servidor y sin que el texto salga del equipo.

El ajuste se entrenó con 5.592 filas generadas por un generador propio de GKod (árboles de features compilados y validados con comprobaciones de impresión), sin filas escritas por modelos de lenguaje. Sobre 400 peticiones de test, el modelo ajustado alcanza un 27,3% de piezas exactamente correctas y un 86,8% listas para imprimir, frente al 13,0% y 31,8% del modelo base sin entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct con adaptador LoRA rango 16 fusionado), exportado a grafo ONNX |
| Parametros totales | 1.500 millones (modelo base de 1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos INT8 (MatMulNBits, bloques de 32), activaciones FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), configuracion `genai_config.json`, tokenizer JSON, plantilla de chat Jinja |
| Libreria de ejecucion | onnxruntime-genai 0.20.0 (exportacion), ONNX Runtime Web 1.31.1 (navegador) |
| Tamano del repositorio | 1,9 GB |
| Paso de entrenamiento | Run 1, step 699 (LoRA, 699 actualizaciones de 8 filas, una pasada) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,5B parametros, al que se le fusiona un adaptador LoRA de rango 16. El ajuste se hizo en una sola pasada de 699 actualizaciones con lotes de 8 filas, ejecutado en un MacBook con M4 y 16 GB usando MLX LM. El dataset de entrenamiento consta de 5.592 filas (piezas nuevas y ediciones) producidas por el generador con semilla de GKod: cada pieza se construye desde un arbol de features, se compila y se somete a comprobaciones de impresion. Ninguna fila fue escrita por un modelo de lenguaje.

La exportacion a ONNX se realizo con el model builder de `onnxruntime-genai` 0.20.0 (`ml/scripts/export-onnx.sh int8` en el repositorio de GKod) para el backend WebGPU. Se eligio la copia de 8 bits tras comparar tres variantes sobre 50 peticiones de practica respondidas de forma greedy en Chrome headless con WebGPU: la de 4 bits (850 MB) obtuvo 13 piezas exactas, 44 compilaciones y 40 aciertos de tamanos; la de 4 bits k-quant con capas sensibles en 8 bits (1,1 GB) obtuvo 11, 49 y 44; y la de 8 bits (1,9 GB, esta copia) obtuvo 9, 50 y 49, igualando al modelo probado en MLX (bf16 + adaptador: 9, 50 y 49). La regla de seleccion estaba escrita antes de las ejecuciones decisivas (`PICK_RULE.md`) y exige la copia mas pequena cuyas tasas de compilacion y de tamanos declarados no caigan mas de 2 peticiones por debajo del modelo probado, con al menos 6 piezas exactas.

## Capacidades

- Generacion de codigo OpenSCAD a partir de peticiones en ingles, con dimensiones nombradas y rangos de control deslizante en cada tamano de nivel superior (por ejemplo, `width = 80; // [50:1:160]`).
- Edicion tipada de piezas existentes mediante instrucciones como "make it 10 mm wider".
- Respuesta en un unico bloque de codigo `openscad`, con la plantilla de sistema propia de GKod y el formato de peticion "Make this part: ...".
- Generacion greedy (decodificacion determinista, `do_sample=False`), con longitud maxima de 1.024 tokens adicionales sobre el prompt.
- Ejecucion local en el navegador con WebGPU, sin servidor ni clave de API; alternativa en Python con `onnxruntime-genai` sobre CPU.
- Capacidades de codigo general heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct (no evaluadas en la informacion disponible).
- No soporta vision ni imagenes: fotos y bocetos quedan fuera de su entrenamiento.

## Casos de uso

- Generacion de piezas imprimibles en el navegador: un usuario describe un gancho, soporte o bandeja y el modelo devuelve codigo OpenSCAD compilable que pasa cuatro comprobaciones de impresion (cerrada, cabe en la cama, apoyada plana, sin voladizos problematicos). El modelo es adecuado porque el 86,8% de sus respuestas en test quedan listas para imprimir.
- Edicion iterativa de disenos: el usuario pide cambios sobre una pieza ya generada ("hazla 10 mm mas ancha") y el modelo aplica la modificacion manteniendo las dimensiones nombradas y sus rangos de control deslizante.
- Herramienta CAD privada sin conexion: la inferencia ocurre en la GPU del visitante con WebGPU, de modo que el texto no sale del equipo; encaja en entornos con requisitos de privacidad o sin acceso a servicios en la nube.
- Generacion de parametros configurables para fabricacion: al anotar cada tamano de nivel superior con un rango de slider, el codigo generado se integra directamente en la interfaz de parametros de OpenSCAD para que el usuario ajuste medidas sin reescribir codigo.
- Generacion de codigo asistida en pipelines de fabricacion aditiva: el codigo OpenSCAD generado se compila y valida automaticamente con las mismas comprobaciones de impresion del entrenamiento (cierre, ajuste a la cama, apoyo plano, voladizos), lo que permite filtrar piezas defectuosas antes de enviarlas a produccion.
- Prototipado rapido de accesorios domesticos: ganchos, soportes, tazas, bandejas, platos y clips son familias cubiertas por el entrenamiento (15 familias en total), por lo que el modelo produce piezas utiles con una sola peticion y unos 14 segundos de generacion.
- Demostracion educativa de modelos en el navegador: sirve como ejemplo de despliegue de un modelo cuantizado ONNX con WebGPU, con verificacion de integridad mediante el archivo `SHA256SUMS` incluido en el repositorio.

## Benchmarks y rendimiento

Resultados de la comparativa de cuantizaciones sobre 50 peticiones de practica, decodificacion greedy en Chrome headless con WebGPU:

| 50 peticiones de practica | Descarga | Exactamente correctas | Compila | Comprobaciones de impresion | Tamanos declarados | Mismo texto que el modelo probado |
|---|---|---|---|---|---|---|
| Modelo probado (MLX, bf16 + adaptador) | no disponible | 9 | 50 | 50 | 49 | no disponible |
| 4 bits, WebGPU | 850 MB | 13 | 44 | 42 | 40 | 5 |
| 4 bits k-quant, capas sensibles en 8 bits, WebGPU | 1,1 GB | 11 | 49 | 47 | 44 | 8 |
| 8 bits, WebGPU (esta copia) | 1,9 GB | 9 | 50 | 50 | 49 | 23 |

Resultados del modelo ajustado sobre el conjunto de test (400 peticiones, una pasada, medidos sobre el modelo MLX probado):

| Metrica | Modelo ajustado | Modelo base sin entrenar |
|---|---|---|
| Exactamente correctas | 27,3% | 13,0% |
| Listas para imprimir | 86,8% | 31,8% |

Esta copia de 8 bits se comparo con el modelo probado solo sobre peticiones de practica; no se ejecuto sobre el conjunto de test. La diferencia de piezas exactas entre la copia de 4 bits y la de 8 bits no es significativa con 50 peticiones (McNemar p = 0,125).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,9 GB y los pesos estan en 8 bits, por lo que el peso del modelo en memoria ronda esa cifra, mas el espacio de activaciones en 16 bits y la cache KV.
- Ejecucion en navegador: requiere un navegador con soporte de WebGPU. Medido en Chrome headless sobre un MacBook con M4 y 16 GB (con otras tareas en ejecucion): 26 tokens por segundo y una mediana de unos 14 segundos por pieza.
- Primera visita: descarga de 1,9 GB en la Cache Storage del navegador; visitas posteriores cargan desde cache en unos segundos.
- GPU dedicadas: no se proporcionan datos de rendimiento para A100, H100 ni RTX 4090 en la informacion disponible.
- Ejecucion en CPU: posible con `onnxruntime-genai` en Python; las respuestas difieren ligeramente de WebGPU porque el orden de las sumas es distinto.
- Opciones de despliegue: ONNX Runtime Web 1.31.1 (WebGPU, en el navegador) y `onnxruntime-genai` (Python, CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26 tokens/s en el hardware citado; mediana de 14 segundos por pieza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gkod-1.5b-browser-int8 (esta copia) | 1,5B | no disponible | 9/50 exactas, 50/50 compilan en practica; 27,3% exactas en test (modelo MLX) | Apache-2.0 | Hugging Face, ONNX WebGPU |
| GKod 4 bits, WebGPU | 1,5B | no disponible | 13/50 exactas, 44/50 compilan en practica | Apache-2.0 (base) | Variante de cuantizacion del mismo ajuste |
| GKod 4 bits k-quant, capas sensibles 8 bits, WebGPU | 1,5B | no disponible | 11/50 exactas, 49/50 compilan en practica | Apache-2.0 (base) | Variante de cuantizacion del mismo ajuste |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base sin ajustar) | 1,5B | no disponible | 13,0% exactas, 31,8% listas para imprimir en test | Apache-2.0 | Hugging Face |

Las tres variantes de cuantizacion comparadas pertenecen al mismo ajuste GKod; la informacion disponible no incluye otros modelos de generacion de OpenSCAD con los que comparar.

## Limitaciones y advertencias

- Solo cubre las familias de piezas con las que se entreno (15: ganchos, soportes, tazas, bandejas, platos, clips y otras). Una pieza de una familia no vista sera normalmente un fallo cercano pero incorrecto.
- Los tamanos que la peticion omite se adivinan con el valor habitual de la familia.
- Solo acepta peticiones en ingles con la redaccion del generador y reformulaciones cotidianas; fotos y bocetos quedan fuera del entrenamiento.
- Una pieza puede imprimirse y aun asi estar mal: hay que revisarla antes de imprimirla.
- No genera partes moviles (bisagras, roscas).
- Riesgo de alucinacion en el codigo generado: las copias de 4 bits produjeron errores como variables desconocidas o tamanos que ya no coinciden; la copia de 8 bits elimina esos fallos en las 50 peticiones de practica, pero no hay garantia en entradas fuera de distribucion.
- La evaluacion de esta copia de 8 bits se hizo solo sobre 50 peticiones de practica y no sobre el conjunto de test de 400 peticiones.
- El modelo se ejecuta en el navegador con WebGPU; sin soporte de WebGPU no funciona en ese modo.
- La licencia del modelo es Apache-2.0 (la del modelo base), pero el codigo del sitio de GKod es GPL-3.0-or-later porque incluye una copia compilada de OpenSCAD; hay que tenerlo en cuenta si se reutiliza el sitio.
- El modelo esta especializado en OpenSCAD y no se han evaluado sus capacidades generales de codigo o conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shriyamgera/gkod-1.5b-browser-int8
- Repositorio GKod: https://github.com/shriyamgera/gkod
- Regla de seleccion de cuantizacion: https://github.com/shriyamgera/gkod/blob/main/ml/PICK_RULE.md
- Documentacion de entrenamiento: https://github.com/shriyamgera/gkod/blob/main/ml/README.md
- Prompts del sistema del sitio: https://github.com/shriyamgera/gkod/blob/main/app/src/engine/prompts.ts
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

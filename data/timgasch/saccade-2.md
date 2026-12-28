# TimGasch/saccade-2

## Resumen

saccade-2 es un sistema de "gui grounding" orientado a agentes de interfaz grafica (GUI agents / computer-use), desarrollado por TimGasch y publicado en solo 0.2 GB en el repositorio de Hugging Face. Recibe una captura de pantalla y una instruccion breve en ingles (por ejemplo, "the search icon" o "Save") y devuelve un unico punto de clic en coordenadas de pixel de la imagen. No ejecuta acciones sobre el raton: solo localiza el objetivo, lo que lo hace encajable en pipelines de automatizacion donde el agente decide si hacer clic.

El modelo esta etiquetado como research preview y se disena para ejecutarse exclusivamente en CPU, sin GPU, lo que lo convierte en una pieza ligera para agentes locales. Su arquitectura no es una red neuronal unica de extremo a extremo, sino un ensamblaje de redes pequenas (43,16 M de parametros en total) mas reglas fijas y un componente OCR PP-OCRv5 no incluido en ese recuento. Es relevante ahora porque los agentes "computer-use" necesitan localizadores de elementos robustos y baratos que no dependan de modelos multimodales gigantes.

Incluye una variante mas pequena, saccade-2-nano, con 23,56 M de parametros, y mantiene el mismo pipeline. Ambas usan licencia Apache-2.0 y se distribuyen en formato ONNX junto con el codigo Python de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de redes pequenas (detector de elementos, tres redes de simbolos, matcher de iconos y nombres, codificador de prompt y red de glifos, dos "cores" de comparacion) mas reglas fijas y OCR PP-OCRv5 externo; no es una red unica de extremo a extremo |
| Parametros totales | 43.162.975 (saccade-2); 23.558.847 (saccade-2-nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32; 172,7 MB en saccade-2 y 94,2 MB en nano) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (algunos glifos de Fluent UI System Icons bajo MIT) |
| Formato de pesos | ONNX (con codigo Python propio y modelos OCR incluidos en el repositorio) |

## Arquitectura y entrenamiento

El sistema descompone la tarea de localizacion en varias piezas. Un detector de elementos, un modulo de contexto de pantalla y un ranking de texto aportan la base (12.511.424 parametros); tres redes de simbolos para iconos suman 2.707.429; un matcher de iconos y nombres aporta 1.904.001; un codificador de prompt y una red de glifos menor aportan 445.625; y dos "cores" que comparan la instruccion con cada elemento y deciden conjuntamente suman 25.594.496. En total, 43.162.975 parametros. El OCR PP-OCRv5 detecta el texto en pantalla y no se cuenta en esa cifra. Las reglas resuelven los casos claros (por ejemplo, etiquetas exactas) y las redes deciden el resto.

Todas las redes de Saccade se entrenaron desde cero; la unica parte preentrenada es el OCR PP-OCRv5. Los datos de entrenamiento incluyen capturas y anotaciones de OS-Atlas, capturas de paginas web publicas con instrucciones generadas automaticamente, imagenes de interfaz generadas y dibujos renderizados a partir de colecciones de iconos gratuitas, descripciones breves de la funcion de los controles (en parte redactadas por Claude, de Anthropic) y relaciones entre palabras en ingles de Wiktionary para la parte linguistica de uno de los cores. No se documenta el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Localizacion de elementos en pantalla (gui grounding): dado un screenshot y una instruccion en ingles, devuelve un punto (x, y) en pixeles.
- Identificacion de etiquetas literales, texto, iconos, elementos funcionales y posicionales.
- Nos ejecuta acciones: no mueve el raton ni hace clic; eso corresponde al agente que lo consuma.
- Ejecucion en CPU exclusivamente, sin necesidad de GPU.
- Integracion via Python (`inference.py`) con la clase `Saccade2`, incluyendo `screen(loc)` y `locate(instruction)`.
- El objeto devuelto expone `stage`, que indica que parte del sistema tomo la decision (no es una puntuacion de confianza).
- No soporta tool calling, agentes multi-paso ni razonamiento encadenado de forma nativa; una instruccion produce un unico punto.
- Multilingue: no; evaluado y entrenado en ingles.

## Casos de uso

- Automatizacion de escritorio en local: un agente recibe una captura de pantalla de una aplicacion de escritorio y una instruccion corta en ingles ("the settings gear") y usa el punto devuelto para decidir donde hacer clic, ejecutandose todo en CPU y sin depender de la nube.
- Pruebas end-to-end de interfaces web: en una pipeline de QA se lanzan instrucciones generadas contra capturas de paginas y se verifica que el localizador apunta a los controles esperados para detectar regresiones de maquetacion.
- RPA ligero sobre aplicaciones legacy: sistemas de gestion interno sin API pueden automatizarse combinando saccade-2 para localizar botones y un agente de bajo nivel para interactuar con el sistema operativo.
- Navegacion asistida de paginas publicas: dado un objetivo en lenguaje natural ("the search icon", "Save") se obtiene un punto sobre el que el agente puede hacer clic; util en asistentes de accesibilidad que traducen instrucciones a acciones.
- Preprocesado para agentes multimodales mayores: usar saccade-2 como localizador previo que acota la region de interes y reduce el coste de un modelo VLM grande que luego planifica la accion.
- Investigacion en computer-use: banco de pruebas barato (una CPU, menos de 1 GB de RAM) para experimentar con politicas de agente que consuman puntos de clic generados por un modulo externo.
- Verificacion de capturas en CI: ejecutar el modelo sobre conjuntos de screenshots nuevos para comprobar que los controles criticos siguen siendo localizables tras un rediseno.

## Benchmarks y rendimiento

Resultados publicados en FoveaBench-Real v2 (exactitud en porcentaje; un acierto significa que el punto cae dentro de una caja objetivo aceptada). Split dev con 564 instrucciones:

| Modelo | Literal | Guided | Icon | Functional | Positional | Overall |
|---|---:|---:|---:|---:|---:|---:|
| Saccade-1-6M | 97,25 | 72,07 | 20,00 | 29,21 | 28,85 | 57,45 |
| Saccade-1-29M | 97,80 | 71,17 | 20,77 | 33,71 | 34,62 | 58,87 |
| Saccade-1.1-6M | 98,35 | 81,08 | 27,69 | 31,46 | 34,62 | 62,23 |
| saccade-2-nano | 99,45 | 78,38 | 70,00 | 55,06 | 53,85 | 77,30 |
| saccade-2 | 99,45 | 81,08 | 70,77 | 60,67 | 53,85 | 78,90 |

Split test con 50 instrucciones: saccade-2-nano 38/50 (76%), saccade-2 39/50 (78%); el autor advierte que la muestra es demasiado pequena para separar ambos modelos.

Metrica de velocidad y memoria (20 capturas locales, 135 instrucciones, tres ejecuciones, 4 hilos de CPU, sin contar el tiempo de OCR):

| Metrica | saccade-2-nano | saccade-2 |
|---|---:|---:|
| Parametros | 23.558.847 | 43.162.975 |
| Pesos (fp32) | 94,2 MB | 172,7 MB |
| Primera instruccion por pantalla, mediana | 718 ms | 743 ms |
| Instrucciones siguientes, mediana | 274 ms | 275 ms |
| Memoria pico, mediana de tres ejecuciones | 846 MB | 940 MB |

Notas metodologicas del autor: se puntuaron al menos 21 versiones congeladas de saccade-2 en ambos splits durante el desarrollo y algunos candidatos se descartaron por sus totales en dev, por lo que las cifras pueden ser optimistas. En dev, saccade-2 y saccade-2-nano difieren en 17 tareas (13 a 4, McNemar exacto p = 0,049). Las puntuaciones se midieron con la salida almacenada de PP-OCRv5, mientras que `inference.py` ejecuta su propio OCR, por lo que los resultados extremo a extremo pueden variar ligeramente.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- Memoria RAM estimada: unos 940 MB de pico para saccade-2 y unos 846 MB para saccade-2-nano en las mediciones del autor (4 hilos de CPU).
- GPU recomendadas: ninguna. Funciona en cualquier CPU moderna; con 4 hilos se obtienen medianas de 743 ms para la primera instruccion de una pantalla y 275 ms para las siguientes (saccade-2, sin contar el OCR).
- Cabe en GPU consumer: si, aunque no es necesario usarla.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt`, y el modelo se descarga con `hf download TimGasch/saccade-2` o `snapshot_download`. Los pesos estan en ONNX. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Requisitos de software: probado con Python 3.13 sobre Windows 11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (FoveaBench-Real v2 dev) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| saccade-2 | 43.162.975 | No disponible | 78,90 | Apache-2.0 | Hugging Face (TimGasch/saccade-2) |
| saccade-2-nano | 23.558.847 | No disponible | 77,30 | Apache-2.0 | Hugging Face (TimGasch/saccade-2-nano) |
| Saccade-1.1-6M | 6 M (aprox.) | No disponible | 62,23 | Apache-2.0 | Hugging Face (familia Saccade) |
| Saccade-1-29M | 29 M (aprox.) | No disponible | 58,87 | Apache-2.0 | Hugging Face (familia Saccade) |

No se dispone de datos de comparacion con otros localizadores GUI externos en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview: en dev, 119 de 564 instrucciones no aciertan el objetivo. El autor recomienda comprobar el punto antes de dejar que un agente haga clic.
- Las instrucciones funcionales y posicionales son las mas debiles (por ejemplo, "go back to the previous page" o "the third tab from the left"); sus tasas de acierto rondan el 54-61 % en dev.
- Evaluado solo en ingles y sobre capturas de Windows y web; no se ha probado en otros idiomas ni en pantallas de movil o de macOS.
- Una instruccion produce un unico punto: no hay tareas multi-paso ni confianza calibrada. El campo `stage` indica que componente tomo la decision, no una probabilidad.
- El modelo no ejecuta acciones: no mueve el raton ni hace clic por si mismo.
- Las cifras del split dev pueden ser optimistas por la seleccion repetida de versiones sobre ese conjunto.
- Rendimiento real distinto al reportado si el OCR dentro de `inference.py` difiere de la salida almacenada de PP-OCRv5 usada en las mediciones.
- Licencia Apache-2.0 permite uso comercial, pero parte de los glifos provienen de Fluent UI System Icons (MIT), con su propio archivo `LICENSE-fluentui.txt`; hay que revisar el `NOTICE` para fuentes y licencias de terceros.
- La descripcion indica que parte de los datos de entrenamiento (descripciones de controles) fueron redactadas en parte por Claude (Anthropic), lo que debe tenerse en cuenta segun la politica de datos de cada organizacion.

## Enlaces

- Hugging Face: https://huggingface.co/TimGasch/saccade-2
- Variante nano: https://huggingface.co/TimGasch/saccade-2-nano
- Coleccion Saccade en Hugging Face: https://huggingface.co/collections/TimGasch/saccade-2-6b317b6c974774185c1e1bb1
- Repositorio GitHub (fovea): https://github.com/TimGasch/fovea
- Dataset FoveaBench-Real v2: https://huggingface.co/datasets/TimGasch/foveabench-real-v2
- Licencia en el repositorio: https://huggingface.co/TimGasch/saccade-2/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/TimGasch/saccade-2/blob/main/NOTICE
- Licencia de iconos Fluent UI: https://huggingface.co/TimGasch/saccade-2/blob/main/LICENSE-fluentui.txt

# TimGasch/saccade-2-nano

## Resumen

saccade-2-nano es un modelo de grounding de interfaz grafica (GUI grounding) desarrollado por TimGasch, disenado como el componente de "vision" de agentes de IA locales. Su funcion es recibir una captura de pantalla y una instruccion breve en ingles (por ejemplo, "the search icon") y devolver un unico punto de clic en pixeles de imagen, sin ejecutar ninguna accion sobre el raton. Es la variante pequena de saccade-2, con un 45 % menos de parametros y 1,6 puntos porcentuales menos de precision en el split de desarrollo de FoveaBench-Real v2.

El modelo cuenta con 23.558.847 parametros (23,6 millones) y esta etiquetado como research preview. Su relevancia radica en que funciona integramente en CPU, con un peso en fp32 de 94,2 MB y un pico de memoria de 846 MB, lo que lo hace viable para agentes de computer-use que se ejecutan en local sin GPU. Emplea licencia Apache-2.0 y un pipeline image-text-to-text, con soporte unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema modular de redes neuronales pequenas y reglas fijas (detector de elementos, contexto de pantalla, ranking de texto, tres redes de simbolos para iconos, matcher de iconos y nombres, encoder de prompt, red de glifos y nucleo comparador) |
| Parametros totales | 23.558.847 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (tag del repo); fp32 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / codigo Python propio en el repositorio; tamano del repo 0,1 GB |
| Tarea (pipeline) | image-text-to-text (GUI grounding) |
| Dependencias externas | PP-OCRv5 para OCR (no incluido en el recuento de parametros) |

## Arquitectura y entrenamiento

saccade-2-nano no es una red neuronal end-to-end, sino un sistema compuesto por varias subredes pequenas combinadas con reglas deterministas. El desglose de parametros es el siguiente: base (detector de elementos, contexto de pantalla y ranking de texto) 12.511.424; tres redes de simbolos para iconos 2.707.429; matcher de iconos y nombres 1.904.001; encoder de prompt y red pequena de glifos 445.625; nucleo comparador de instruccion contra cada elemento 5.990.368. El OCR localiza el texto en pantalla, el detector y reglas de imagen proponen elementos adicionales, las reglas resuelven casos claros (como etiquetas exactas) y las redes deciden el resto.

Todas las redes de Saccade se entrenaron desde cero; la unica parte preentrenada es el OCR PP-OCRv5, que no forma parte del recuento de parametros. Los datos de entrenamiento incluyen capturas y anotaciones de OS-Atlas, capturas de paginas web publicas con instrucciones generadas automaticamente, imagenes de interfaz generadas y dibujos renderizados de colecciones de iconos gratuitas, y descripciones breves de la funcion de cada control, parcialmente escritas por Claude (Anthropic). No se documenta el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- GUI grounding: devuelve un unico punto de clic en pixeles de imagen a partir de una captura y una instruccion corta en ingles.
- Localizacion de texto y elementos de interfaz mediante OCR (PP-OCRv5) combinado con detector de elementos y reglas de imagen.
- Reconocimiento de iconos mediante tres redes de simbolos y un matcher de iconos y nombres.
- Resolucion de instrucciones literales (etiquetas exactas) con alta fiabilidad (99,45 % en el split de desarrollo).
- Ejecucion en CPU sin GPU, con latencia medida y bajo uso de memoria.
- Salida estructurada: coordenadas `x`, `y` y una etiqueta `stage` que indica que parte del sistema decidio (no es una puntuacion de confianza calibrada).
- No soporta tareas multi-paso ni acciones sobre el raton: solo devuelve el punto.

## Casos de uso

- Automatizacion de escritorio en local: un agente recibe una captura y una instruccion como "the search icon" y obtiene las coordenadas del clic para ejecutarlo el mismo, sin necesidad de GPU y con 846 MB de memoria pico.
- Rellenado y navegacion de formularios web en entornos controlados: la localizacion de etiquetas exactas alcanza el 99,45 % en dev, lo que lo hace adecuado para campos con texto literal identificable.
- Agentes de computer-use en equipos sin aceleracion grafica: la inferencia en CPU con 4 hilos rinde 274 ms medianos por instruccion adicional tras la primera sobre la pantalla (718 ms).
- Prototipado de asistentes de accesibilidad que señalan controles en pantalla a partir de instrucciones en lenguaje natural.
- Pipelines de pruebas de interfaz asistidas: localizacion de botones e iconos para verificar la presencia y posicion de elementos en capturas.
- Investigacion sobre grounding de GUI con modelos de muy bajo coste computacional, como linea base frente a modelos mayores.

## Benchmarks y rendimiento

Resultados en FoveaBench-Real v2 (precision en porcentaje; un acierto es un punto dentro de la caja objetivo aceptada). Split de desarrollo, 564 instrucciones:

| Modelo | Literal | Guided | Icon | Functional | Positional | Overall |
|---|---:|---:|---:|---:|---:|---:|
| Saccade-1-6M | 97,25 | 72,07 | 20,00 | 29,21 | 28,85 | 57,45 |
| Saccade-1-29M | 97,80 | 71,17 | 20,77 | 33,71 | 34,62 | 58,87 |
| Saccade-1.1-6M | 98,35 | 81,08 | 27,69 | 31,46 | 34,62 | 62,23 |
| saccade-2-nano | 99,45 | 78,38 | 70,00 | 55,06 | 53,85 | 77,30 |
| saccade-2 | 99,45 | 81,08 | 70,77 | 60,67 | 53,85 | 78,90 |

Split de test (50 instrucciones): saccade-2-nano 38/50 (76 %), saccade-2 39/50 (78 %). El autor indica que este split es demasiado pequeno para separar ambos modelos.

Notas metodologicas del autor: al menos 21 versiones congeladas de saccade-2 se evaluaron en ambos splits durante el desarrollo, por lo que las puntuaciones pueden ser optimistas; en dev, saccade-2 y saccade-2-nano difieren en 17 tareas (13 a 4, McNemar exacto p = 0,049); las puntuaciones se midieron con salida OCR almacenada de PP-OCRv5, mientras que `inference.py` ejecuta su propio codigo OCR.

Rendimiento en CPU (20 capturas locales, 135 instrucciones, tres ejecuciones, 4 hilos, sin tiempo de OCR):

| Metrica | saccade-2-nano | saccade-2 |
|---|---:|---:|
| Parametros | 23.558.847 | 43.162.975 |
| Pesos (fp32) | 94,2 MB | 172,7 MB |
| Primera instruccion en una pantalla (mediana) | 718 ms | 743 ms |
| Instrucciones adicionales (mediana) | 274 ms | 275 ms |
| Memoria pico (mediana de tres ejecuciones) | 846 MB | 940 MB |

## Requisitos de hardware

- Inferencia en CPU: disenado para ejecutarse solo en CPU (el autor indica 4 hilos en las mediciones).
- Memoria pico medida: 846 MB (mediana de tres ejecuciones), incluyendo el sistema completo con OCR.
- Pesos fp32: 94,2 MB; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no se requiere GPU; no hay datos de despliegue en A100, H100 o RTX 4090.
- Cabe en cualquier equipo con CPU, incluidos portatiles consumer y entornos sin acelerador.
- Despliegue: codigo Python propio en el repositorio (`inference.py`, clase `Saccade2`), con `huggingface_hub.snapshot_download`; pesos en ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia mediana (CPU, 4 hilos, sin OCR): 718 ms para la primera instruccion y 274 ms para las siguientes. Throughput no documentado de forma explicita, aunque la latencia por instruccion de 274 ms equivale aproximadamente a 3,6 instrucciones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (dev, FoveaBench-Real v2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| saccade-2-nano | 23.558.847 | No disponible | 77,30 | Apache-2.0 | Hugging Face (TimGasch) |
| saccade-2 | 43.162.975 | No disponible | 78,90 | Apache-2.0 | Hugging Face (TimGasch) |
| Saccade-1.1-6M | No disponible (aprox. 6M por nombre) | No disponible | 62,23 | No disponible | Hugging Face (TimGasch) |
| Saccade-1-29M | No disponible (aprox. 29M por nombre) | No disponible | 58,87 | No disponible | Hugging Face (TimGasch) |

No se dispone de comparativas con modelos de grounding generalistas fuera de la familia Saccade.

## Limitaciones y advertencias

- Research preview: en dev falla 128 de 564 instrucciones; el autor recomienda comprobar el punto antes de permitir un clic.
- Las instrucciones funcionales y posicionales son las mas debiles (por ejemplo, "go back to the previous page" o "the third tab from the left").
- Evaluado solo en ingles y en capturas de Windows y web; otros idiomas, movil y macOS no estan probados.
- Una instruccion produce un solo punto: no hay tareas multi-paso ni confianza calibrada (`stage` no es una puntuacion de confianza).
- Las puntuaciones pueden estar sesgadas al alza por el proceso de seleccion de candidatos durante el desarrollo (21 versiones evaluadas en los splits).
- Los resultados end-to-end pueden diferir ligeramente de los de benchmark porque `inference.py` ejecuta su propio OCR.
- Licencia Apache-2.0 para el modelo; algunas formas de iconos provienen de Fluent UI System Icons (MIT), con terminos adicionales en `LICENSE-fluentui.txt`.
- Es un componente de localizacion, no un agente: no ejecuta clics ni controla el raton, y requiere que un sistema externo aplique la accion.
- Riesgo de alucinacion no cuantificado: `locate` devuelve `None` cuando no encuentra objetivo, pero el autor no documenta tasas de falsos positivos.

## Enlaces

- Hugging Face: https://huggingface.co/TimGasch/saccade-2-nano
- Modelo mayor saccade-2: https://huggingface.co/TimGasch/saccade-2
- Coleccion Saccade: https://huggingface.co/collections/TimGasch/saccade-2-6b317b6c974774185c1e1bb1
- Dataset FoveaBench-Real v2: https://huggingface.co/datasets/TimGasch/foveabench-real-v2
- Repositorio GitHub (fovea): https://github.com/TimGasch/fovea

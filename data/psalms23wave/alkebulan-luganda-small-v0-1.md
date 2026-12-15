# Psalms23Wave/alkebulan-luganda-small-v0.1

## Resumen

LugaFlow 0.1 (Katonyeze Emu) es un modelo de lenguaje muy pequeno (1.695.232 parametros) para luganda (`lg`), una lengua bantu de Uganda, desarrollado por Mathew Sekanjako en Alkebulan Lab y Psalms23Wave LLC. Su unica tarea es la continuacion de texto: recibe el inicio de una frase y la completa. No responde preguntas, no traduce ni sigue instrucciones.

El modelo se entrenó en unos 75 segundos en un MacBook con chip M1 Pro, lo que lo convierte en una prueba de concepto de bajo coste para lenguas africanas con pocos recursos. Utiliza el tokenizador propio ABLT version 2.0 (6.981 piezas) y el optimizador Sekan, tambien del autor. Su arquitectura es un transformer de 4 capas, 4 cabezas de atencion y anchura 128, con una ventana de contexto de 64 piezas.

Es relevante como ejemplo de investigacion abierta sobre modelado de lenguas de bajos recursos y como referencia reproducible para experimentos de tokenizacion y optimizacion en luganda. Su licencia Apache 2.0 facilita su reutilizacion, aunque su tamano y alcance lo limitan a usos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 capas, 4 cabezas, anchura 128) |
| Parametros totales | 1.695.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 piezas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Luganda (`lg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer pequeno de 4 capas, 4 cabezas y dimension de modelo 128. Usa el tokenizador ABLT version 2.0, con un vocabulario de 6.981 piezas disenado especificamente para la gramatica del luganda. La ventana de contexto es de 64 piezas, suficiente para frases cortas pero no para documentos.

El entrenamiento se realizo con el optimizador Sekan, propiedad del autor, en aproximadamente 75 segundos sobre un MacBook M1 Pro. La mayor parte del texto de entrenamiento proviene del conjunto de datos SALT de Sunbird AI (licencia CC BY-SA 4.0), con una particion reservada para evaluacion. No se menciona uso de RLHF, DPO ni datos sinteticos. El resultado en texto reservado es de 1,5055 bits por caracter en una unica ejecucion; en una comparacion separada de cinco ejecuciones, ABLT 2.0 con Sekan promedió 1,5030 ± 0,0006 bits por caracter.

## Capacidades

- Continuacion de texto en luganda a partir de un inicio de frase.
- Generacion de una unica frase por ejecucion, con muestreo configurable (`--draw`).
- No responde preguntas, no traduce, no sigue instrucciones y no mantiene conversaciones.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingue limitada al luganda; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Pruebas de tokenizacion: sirve para evaluar el comportamiento del tokenizador ABLT 2.0 sobre frases reales de luganda y comprobar la calidad de la segmentacion en un modelo entrenado con esas piezas.
- Investigacion academica sobre lenguas de bajos recursos: permite reproducir un experimento completo de entrenamiento en menos de dos minutos en hardware de consumo, util para validar metodologias antes de escalar.
- Generacion de ejemplos gramaticales: a partir de inicios de frase controlados, produce continuaciones que respetan la concordancia nominal en luganda, utiles como material de estudio linguistica.
- Comparacion de optimizadores: el modelo actua como linea base para contrastar el optimizador Sekan frente a alternativas estandar en tareas de modelado de lenguaje en luganda.
- Demostracion educativa: por su tamano y tiempo de entrenamiento, es adecuado para talleres y cursos sobre transformers y tokenizacion de lenguas africanas.
- Evaluacion de calidad de datos: al entrenarse sobre SALT, permite medir de forma rapida el impacto de cambios en la composicion del corpus sobre la perplejidad en texto reservado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la perplejidad en texto reservado:

| Metrica | Valor |
|---|---|
| Bits por caracter (texto reservado, una ejecucion) | 1,5055 |
| Bits por caracter (media de 5 ejecuciones, ABLT 2.0 + Sekan) | 1,5030 ± 0,0006 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (1.695.232 parametros); practicamente despreciable en cualquier GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU y en cualquier GPU de consumo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en portatiles con chip M1 Pro, donde fue entrenado.
- Opciones de despliegue: scripts propios (`generate.py`) con PyTorch y safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo unos 75 segundos en un M1 Pro, lo que sugiere inferencia de milisegundos por frase.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de continuacion de texto en luganda con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo es muy pequeno: produce una frase que suena correcta, pero el significado se desvia con frecuencia.
- No responde preguntas, no traduce ni sigue instrucciones; solo continua texto.
- Gran parte del texto de entrenamiento proviene de la Biblia, por lo que aparecen con frecuencia reyes, Babilonia y Jerusalen.
- Con algunos inicios de frase termina la linea de inmediato sin anadir nada.
- Los ejemplos publicados fueron revisados por un solo hablante de luganda y dos modelos de traduccion; no se ha realizado una lectura ciega por varios hablantes.
- La ventana de contexto de 64 piezas impide procesar parrafos o documentos.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo `NOTICE` en cualquier copia o trabajo derivado.
- ABLT, Sekan y Alkebulan AI son marcas de Psalms23Wave LLC; el metodo del optimizador Sekan no forma parte de esta publicacion.
- El texto de entrenamiento SALT esta bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion sobre derivados del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Psalms23Wave/alkebulan-luganda-small-v0.1
- Tokenizador ABLT: https://huggingface.co/Psalms23Wave/ablt-luganda
- Serie LugaFlow (Katonyeze): https://huggingface.co/Psalms23Wave/alkebulan-katonyeze
- Archivos Alkebulan AI: https://huggingface.co/Psalms23Wave/Alkebulan-AI
- Laboratorio Alkebulan: https://huggingface.co/alkebulanlab
- Primer experimento LugaFlow: https://www.alkebulanlab.com/research/lugaflow-1/
- Biblioteca de investigacion: https://www.alkebulanlab.com/research/
- Resultados LugaFlow: https://www.alkebulanlab.com/research/lugaflow/
- Web de Alkebulan Lab: https://www.alkebulanlab.com/
- Web de Psalms23Wave: https://www.psalms23wave.com/
- Autor: https://www.sekanjakomathew.com
- Contacto: https://www.psalms23wave.com/contact
- Dataset SALT: https://github.com/SunbirdAI/salt

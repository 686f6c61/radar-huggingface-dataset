# ruslanmv/autoteach-supertux-world

## Resumen

AutoTeach SuperTux World es un clasificador de imagenes basado en PyTorch que recibe una captura de pantalla del videojuego libre SuperTux y predice a que mundo pertenece el nivel: `ice` (Icy Island), `forest` (Rooted Forest) o `night` (niveles de Halloween). Lo desarrolla el autor ruslanmv como parte del proyecto BOT-MMORPG-AI y se distribuye como un "mundo de prueba para desarrolladores", es decir, un artefacto pensado para validar el pipeline de entrenamiento AutoTeach y no como un modelo de produccion. El propio autor lo etiqueta explicitamente como no recomendado para uso general.

La relevancia es acotada: sirve como demostracion de un flujo de etiquetado automatico en el que las etiquetas se extraen directamente de los ficheros de nivel de SuperTux, sin anotacion humana. El modelo es de clasificacion de imagenes (pipeline `image-classification`), no un modelo generativo ni de lenguaje, por lo que no dispone de contexto textual, parametros publicados ni capacidades de razonamiento. El repositorio ocupa 0.0 GB, lo que sugiere pesos muy ligeros o un artefacto minimo.

El rendimiento reportado es desigual: acierta el 100 % en niveles no vistos de `ice` (92/92) y `forest` (38/38), pero solo el 12 % en `night` (12/101), que confunde mayoritariamente con `forest`. El global es 142/231 con un macro-F1 de 0.56 frente a 0.20 de una linea base aleatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes PyTorch; no se detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida son etiquetas de clase: ice, forest, night) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (libreria PyTorch; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

No se especifica la arquitectura concreta de la red neuronal en la informacion disponible. El modelo se enmarca en el pipeline AutoTeach de BOT-MMORPG-AI, orientado a la clasificacion de imagenes de videojuegos. La entrada es una captura de pantalla de SuperTux y la salida es una de tres clases de mundo.

El entrenamiento emplea etiquetado automatico: las respuestas se derivan de los propios ficheros de nivel de SuperTux, de modo que no hubo anotacion humana. No se detalla el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion. El autor indica que SuperTux solo contiene 6 niveles de Halloween y que unicamente 3 se usaron para entrenamiento, lo que explica el bajo rendimiento en la clase `night`. La evaluacion se realizo sobre 13 niveles no vistos.

## Capacidades

- Clasificacion de imagenes: asigna una captura de SuperTux a una de tres clases (`ice`, `forest`, `night`).
- Reconocimiento fiable de los mundos `ice` y `forest` en niveles no vistos (100 % de acierto reportado en la muestra de evaluacion).
- Etiquetado automatico derivado de los ficheros de nivel, sin intervencion humana.
- Integracion con BOT-MMORPG-AI mediante ModelHub (descarga y prueba sobre capturas propias).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Validacion del pipeline AutoTeach: sirve para comprobar de extremo a extremo que el flujo de etiquetado automatico y entrenamiento de BOT-MMORPG-AI funciona sobre un juego nuevo, antes de escalar a otros titulos.
- Prueba de integracion en ModelHub: permite verificar la descarga, carga y ejecucion de un modelo desde el hub del proyecto sobre una captura propia.
- Demostracion de clasificacion de escenas de videojuego: ejemplo docente de como un clasificador de imagenes distingue entornos visualmente distintos (hielo frente a bosque) a partir de capturas.
- Generacion de datos de prueba para bots: en un bot de SuperTux, la prediccion de mundo puede usarse como senal auxiliar para seleccionar estrategias o rutas especificas del nivel.
- Benchmark interno de referencia: el resultado 142/231 con macro-F1 0.56 sirve como linea base contra la que comparar futuros clasificadores del mismo pipeline.
- Deteccion de limitaciones de dataset: el fallo sistematico en `night` ilustra el impacto de la escasez de clases (3 niveles de entrenamiento) y ayuda a disenar recolecciones de datos mas equilibradas.
- No se recomienda su uso en produccion ni en sistemas que requieran clasificacion fiable de niveles de Halloween.

## Benchmarks y rendimiento

Evaluacion sobre 13 niveles no vistos:

| Mundo | Aciertos | Total |
|---|---|---|
| Ice | 92 | 92 |
| Forest | 38 | 38 |
| Night (Halloween) | 12 | 101 |
| Global | 142 | 231 |

Metricas agregadas reportadas: macro-F1 de 0.56 frente a 0.20 de una prediccion aleatoria. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.0 GB, lo que sugiere un modelo muy ligero que probablemente cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por el tipo de tarea (clasificacion de imagenes de un juego 2D) es razonable esperar que funcione en GPU modesta o incluso en CPU, pero no se confirma en la informacion.
- Cabe en GPU consumer: probablemente si, aunque no se especifica.
- Opciones de despliegue: integracion nativa en BOT-MMORPG-AI (ModelHub) y ejecucion con PyTorch. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Se trata de un artefacto de prueba especifico del pipeline BOT-MMORPG-AI para SuperTux, sin equivalentes publicos conocidos en la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach SuperTux World | no disponible | no aplica | 142/231, macro-F1 0.56 | GPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado por el propio autor como "developer test world", no recomendado para uso general.
- Rendimiento muy bajo en la clase `night` (12/101), con confusion sistematica hacia `forest` por escasez de datos de entrenamiento (solo 3 niveles).
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No se documentan sesgos especificos, pero el desequilibrio de clases del dataset condiciona fuertemente las predicciones.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en escenarios visualmente ambiguos o no representados.
- Sin informacion sobre idiomas, parametros, arquitectura ni cuantizacion, lo que dificulta su evaluacion tecnica independiente.
- Licencia GPL-3.0: impone obligaciones de copyleft si se integra en software distribuido; conviene revisar compatibilidad antes de un uso comercial.
- El juego SuperTux no se incluye en el repositorio y debe obtenerse de su sitio oficial.
- No apto para produccion sin una evaluacion previa sobre el dominio concreto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-supertux-world
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de SuperTux: https://www.supertux.org/

# ruslanmv/autoteach-openttd-climate

## Resumen

`ruslanmv/autoteach-openttd-climate` es un clasificador de imágenes basado en PyTorch que identifica el clima de un mapa del juego de estrategia libre OpenTTD (con gráficos OpenGFX) a partir de una captura de pantalla. Devuelve una de cuatro etiquetas: `temperate`, `arctic`, `tropic` o `toyland`. Lo desarrolla el usuario ruslanmv como parte del proyecto BOT-MMORPG-AI, y se distribuye como "mundo de pruebas de desarrollador" (dev-test-world), es decir, una pieza de validación del pipeline AutoTeach más que un modelo destinado a producción.

El modelo se entrenó de forma automática con el flujo Premium AutoTeach de BOT-MMORPG-AI: cada mapa aleatorio nuevo se generaba con su clima predefinido, de modo que las etiquetas se derivan del propio proceso de generación y no de anotación humana. El autor reporta un resultado de 164/240 aciertos (68 %) y un macro-F1 de 0,69 sobre 12 mapas aleatorios no vistos, frente a un 0,10 de acierto por azar en una clasificación de cuatro clases.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de entrenamiento autoetiquetado para agentes de juego, y como caso de uso de clasificación visual de bajo coste en un entorno de código abierto (GPL-2.0). No se dispone de información sobre arquitectura de red, número de parámetros ni resolución de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes en PyTorch; backbone no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las etiquetas de salida son nombres de clima en ingles: temperate, arctic, tropic, toyland) |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible (repositorio en PyTorch; tamano del repo 0.0 GB) |

Otros metadatos: pipeline `image-classification`, libreria `pytorch`, etiquetas `game-ai`, `bot-mmorpg-ai`, `autoteach`, `research`, `strategy`, `dev-test-world`, `region:us`. Descargas y likes registrados: 0.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red neuronal: no se indica el backbone (CNN, ViT u otro), ni el numero de capas, ni la resolucion o preprocesado de las capturas de entrada. Tampoco se especifica el volumen del conjunto de entrenamiento, el numero de epocas, la funcion de perdida ni si se aplico aumento de datos.

El entrenamiento se realizo mediante el flujo Premium AutoTeach de BOT-MMORPG-AI, un sistema de generacion automatica de datos para agentes de juego. El mecanismo de etiquetado es indirecto: se lanzan mapas aleatorios de OpenTTD con el clima fijado de antemano y la etiqueta del clima se hereda del parametro de generacion, sin intervencion humana. Esto elimina el coste de anotacion, pero tambien introduce el sesgo de que el modelo aprende la apariencia de los mapas generados por el propio juego en lugar de una nocion semantica de clima. La evaluacion se hizo sobre 12 mapas aleatorios nuevos no vistos durante el entrenamiento.

## Capacidades

- Clasificacion de imagenes en cuatro clases cerradas: `temperate`, `arctic`, `tropic`, `toyland`.
- Entrada: capturas de pantalla de OpenTTD con graficos OpenGFX.
- Salida: etiqueta de clima del mapa.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso por si mismo; su papel en BOT-MMORPG-AI es el de perceptron auxiliar dentro de un pipeline mayor.
- No tiene capacidades multilingues: las etiquetas de salida estan en ingles.
- No dispone de modo de razonamiento (thinking), vision general fuera del dominio del juego, audio ni otras modalidades.
- No se documenta deteccion de objetos, segmentacion ni localizacion de elementos de la interfaz.

## Casos de uso

- Validacion del pipeline AutoTeach: el modelo actua como caso de prueba de extremo a extremo del flujo de generacion de datos y entrenamiento de BOT-MMORPG-AI, comprobando que un clasificador entrenado sin etiquetado humano alcanza un rendimiento util (68 % de acierto frente a 10 % por azar).
- Seleccion automatica de escenario en un bot de OpenTTD: antes de aplicar una politica de juego especifica, el bot clasifica el clima de la captura para cargar la configuracion de vehiculos, industria y terreno correspondiente (por ejemplo, trenes electricos o vehiculos adaptados a la nieve en `arctic`).
- Filtrado y organizacion de capturas de partidas: un script puede etiquetar automaticamente un directorio de imagenes de OpenTTD por clima para construir un conjunto de datos etiquetado sin revision manual.
- Deteccion de cambio de escenario en grabaciones: al procesar un video de partida fotograma a fotograma, el clasificador permite segmentar la grabacion por climas y localizar transiciones.
- Generacion de datos sinteticos para investigacion en agentes de juego: sirve como referencia de como construir clasificadores de percepcion con etiquetas derivadas del generador de entornos, replicable en otros juegos con mapas parametrizables.
- Prototipado docente de clasificacion de imagenes: por su dominio acotado y su licencia GPL-2.0, es un ejemplo sencillo para explicar el ciclo de autoetiquetado, entrenamiento y evaluacion con F1 por clase.
- Verificacion de integridad de mapas personalizados: en un servidor o comunidad que distribuye mapas, el clasificador puede comprobar que el clima declarado en los metadatos coincide con la apariencia visual del mapa.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 12 mapas aleatorios no vistos:

| Clima | F1 |
|---|---|
| Temperate | 0.76 |
| Arctic | 0.51 |
| Tropic | 0.79 |
| Toyland | 0.69 |
| Global | 164 / 240 aciertos (68 %), macro-F1 0.69 |

Referencia de azar: 0.10 de acierto (cuatro clases). El propio autor advierte de que las tierras bajas articas sin nieve se confunden a menudo con `toyland` o `temperate`, y que algunas vistas de desierto se clasifican como `arctic`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un clasificador de imagenes de dominio cerrado.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio es de 0.0 GB y no se especifica el backbone, por lo que no puede estimarse con rigor; un clasificador de imagenes de este tipo suele ejecutarse en CPU.
- GPU recomendadas: no disponible. No hay indicacion de que se requiera GPU; la inferencia sobre una unica captura es compatible con CPU.
- Cabe en GPU de consumo: previsiblemente si, dado que no se documenta ningun requisito de VRAM, aunque no hay confirmacion del autor.
- Opciones de despliegue: el autor indica usar la interfaz ModelHub de BOT-MMORPG-AI (ruta Download models, seccion Test worlds) y la funcion Try it sobre una captura propia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de climas de OpenTTD ni de percepcion visual para agentes de juego con metricas publicadas. Como referencia interna del propio proyecto, el unico punto de comparacion documentado es el clasificador aleatorio, con un 10 % de acierto frente al 68 % de este modelo.

## Limitaciones y advertencias

- El autor lo declara explicitamente como modelo de prueba de desarrollador ("not a recommended model"): no esta pensado para uso en produccion.
- Riesgo de confusion documentado: tierras bajas articas sin nieve se clasifican como `toyland` o `temperate`, y algunas vistas de desierto como `arctic`. La clase `arctic` es la mas debil (F1 0.51).
- Evaluacion muy reducida: solo 12 mapas no vistos, lo que implica alta varianza en las metricas y ausencia de intervalos de confianza.
- Dependencia del dominio: solo funciona con capturas de OpenTTD con graficos OpenGFX; no se ha validado con otros graficos, resoluciones, mods ni interfaces.
- Sesgo de etiquetado: las etiquetas provienen del parametro de generacion del mapa, no de anotacion humana, por lo que el modelo puede aprender correlaciones espurias del generador de mapas.
- Sin informacion sobre sesgos demograficos ni de otro tipo: no disponible.
- Licencia GPL-2.0: es una licencia copyleft; su integracion en productos propietarios exige analizar las obligaciones de distribucion del codigo derivado. No es una licencia permisiva tipo Apache o MIT.
- El juego OpenTTD no se incluye en el repositorio y debe obtenerse por separado.
- No se documentan requisitos de version de PyTorch, dependencias ni formato exacto de los pesos, lo que dificulta la reproducibilidad.
- Descargas y likes registrados: 0, sin evidencia de adopcion externa ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-openttd-climate
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Video de demostracion: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-openttd-climate.mp4
- Dataset de videos: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos
- OpenTTD (juego): https://www.openttd.org/

# veeso/usem-500k-multilingual

## Resumen

µSEM-500K-multilingual es un modelo de embeddings estaticos multilingue desarrollado por veeso, pensado para funcionar en placas de un solo chip (Raspberry Pi y similares) y microcontroladores con recursos muy limitados, como un ESP32. No es un modelo generativo: convierte texto en vectores de 64 valores que permiten hacer busqueda semantica y enrutado de comandos de forma totalmente offline, sin dependencia de ningun runtime ni libreria en el dispositivo. Deriva del modelo base minishlab/potion-multilingual-128M mediante la tecnica model2vec, que destila un transformer en una tabla de embeddings estatica.

La relevancia del modelo esta en su huella: la tabla empaquetada ocupa 2.225.776 bytes (unos 2,2 MB) y contiene 1.709.696 pesos en INT8 con una escala por fila, lo que lo hace viable en flash de microcontrolador. Fusiona los vocabularios de las seis ediciones de 500K (ingles, italiano, frances, aleman, chino simplificado y espanol) en una unica tabla de 26.714 entradas por 64 dimensiones, de modo que una consulta en un idioma puede recuperar un pasaje en otro.

Su ambito de aplicacion declarado son cinco areas: domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos. Los resultados publicados son modestos en enrutado (en torno al 17-21 % de precision) pero razonables en recuperacion de pasajes (Hit@3 cercano al 60 % en el mismo idioma), lo que orienta su uso hacia busqueda y no hacia clasificacion autonoma de intenciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, destilado de un transformer) |
| Parametros totales | 1.709.696 (26.714 entradas x 64 valores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado propio) |
| Idiomas soportados | en, it, fr, de, zh, es |
| Licencia | MIT |
| Formato de pesos | safetensors; ademas `packed.bin` (2.225.776 bytes) |
| Modelo base | minishlab/potion-multilingual-128M |
| Dimension del embedding | 64 |
| Tamano del vocabulario | 26.714 entradas |
| Tamano del repositorio | 0.0 GB (segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma model2vec: en lugar de un transformer con atencion, emplea una unica tabla de embeddings estaticos en la que cada token del vocabulario tiene asociado un vector de 64 dimensiones. La representacion de una frase se obtiene combinando los vectores de sus tokens, sin calculo de atencion ni capas ocultas, lo que reduce la inferencia a operaciones de busqueda y media. El modelo se distribuye como pesos safetensors y como un fichero `packed.bin` que incluye el vocabulario y una escala por fila para la cuantizacion INT8.

El entrenamiento parte de minishlab/potion-multilingual-128M y se apoya en el dataset veeso/usem-corpus-multilingual, que contiene seis conjuntos de datos por idioma; cinco de ellos son traducciones del conjunto en ingles. El autor advierte que las particiones de test de las traducciones fueron revisadas unicamente por una IA (Claude Opus 5.5) y no por hablantes nativos, lo que afecta a la fiabilidad de las metricas en esos idiomas. El ajuste se selecciono sobre validacion y el test se puntuo una sola vez. No se detalla el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de texto multilingue en seis idiomas (en, it, fr, de, zh, es) con vectores de 64 dimensiones.
- Recuperacion semantica de pasajes entre idiomas: una consulta en italiano puede recuperar un pasaje en ingles (Hit@3 medio entre idiomas del 48,71 %).
- Enrutado de comandos hacia intenciones predefinidas mediante similitud de embeddings, con una politica de decision por defecto (esp-agent).
- Busqueda en manuales tecnicos y documentacion de dispositivos, con Hit@3 en torno al 60 % en el mismo idioma.
- Ejecucion totalmente offline, sin runtime ni libreria en el dispositivo de destino.
- Carga en ordenador mediante la libreria model2vec, ademas de en placas y microcontroladores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representacion, no generativo.
- No soporta vision, audio ni modo de razonamiento.

## Casos de uso

- Enrutado de comandos en domotica: el modelo convierte la frase del usuario en un vector y la compara con los ejemplos de cada intencion (encender luz, subir persiana). Adecuado porque cabe en 2,2 MB de flash de un microcontrolador y funciona sin conexion, aunque el autor exige anadir ejemplos propios por intencion y validarlos.
- Busqueda en manuales de mantenimiento industrial: un tecnico plantea una pregunta y el modelo recupera los tres pasajes mas cercanos del manual (Hit@3 cercano al 60 % en el mismo idioma), lo que sirve como primer filtro en un dispositivo de campo sin red.
- Diagnostico en el borde: un dispositivo embebido compara mensajes de error o sintomas con una base de casos conocidos y sugiere la causa probable, usando la recuperacion semantica en lugar de coincidencia exacta de cadenas.
- Configuracion de dispositivos por voz o texto: el modelo mapea la peticion del usuario a una opcion de configuracion concreta, con la advertencia de que toda accion debe confirmarse antes de ejecutarse.
- Robotica de bajo consumo: un robot con un microcontrolador identifica la tarea solicitada entre un conjunto cerrado de ordenes y la traduce a una rutina preprogramada, sin enviar datos a la nube.
- Recuperacion multilingue en documentacion: en un entorno con manuales en varios idiomas, el modelo permite que una consulta en espanol recupere pasajes en ingles o aleman, con un rendimiento entre idiomas en torno al 42-53 % de Hit@3 segun el par.
- Preprocesado en pipelines de datos en servidor: al cargarse con model2vec en un ordenador, puede generar embeddings de bajo coste para deduplicacion o clustering de textos multilingues antes de un modelo mayor.

## Benchmarks y rendimiento

Resultados sobre las particiones de test del dataset µSEM-Corpus-multilingual:

| Idioma | Precision de enrutado | Acciones erroneas | Hit@3 en manuales | Hit@3 ingles general |
|---|---:|---:|---:|---:|
| en | 21,00 % | 13 de 745 | 61,09 % | 43,26 % |
| it | 18,78 % | 8 de 741 | 60,86 % | 34,75 % |
| fr | 18,89 % | 16 de 741 | 59,95 % | 39,72 % |
| de | 17,20 % | 11 de 741 | 57,92 % | 31,21 % |
| zh | 19,26 % | 20 de 742 | 59,95 % | 39,01 % |
| es | 19,72 % | 18 de 740 | 59,05 % | 44,68 % |

Hit@3 entre idiomas (442 preguntas por direccion, media de las 30 direcciones: 48,71 %):

| Consulta \ pasaje | en | it | fr | de | zh | es |
|---|---:|---:|---:|---:|---:|---:|
| en | - | 52,49 % | 52,49 % | 50,45 % | 44,80 % | 52,49 % |
| it | 49,32 % | - | 52,71 % | 50,68 % | 45,70 % | 52,26 % |
| fr | 50,90 % | 50,00 % | - | 49,77 % | 45,02 % | 51,81 % |
| de | 47,29 % | 50,23 % | 48,64 % | - | 45,93 % | 48,42 % |
| zh | 43,44 % | 43,21 % | 44,80 % | 41,86 % | - | 42,53 % |
| es | 51,36 % | 51,81 % | 53,62 % | 50,45 % | 46,83 % | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa 2,2 MB en el fichero empaquetado y puede residir en RAM o flash del dispositivo.
- GPU recomendadas: no requiere GPU; la inferencia es una busqueda en tabla y no usa aceleracion grafica.
- Cabe en GPU de consumo (cualquiera), en Raspberry Pi y en microcontroladores con al menos unos 2,2 MB de flash libres, como el ESP32.
- Opciones de despliegue: libreria model2vec en ordenador; fichero `packed.bin` con implementacion propia en el dispositivo; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings estaticos.
- Latencia y throughput: no disponibles en la informacion proporcionada; al no haber atencion, el coste por consulta es proporcional al numero de tokens y al tamano de la tabla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| µSEM-500K-multilingual | 1.709.696 (64 dim) | 512 tokens | 6 | MIT | Hugging Face |
| minishlab/potion-multilingual-128M (base) | 128 M (transformer) | no disponible | multilingue | no disponible en esta ficha | Hugging Face |
| Ediciones µSEM-500K por idioma | mismas dimensiones, vocabulario de un solo idioma | 512 tokens | 1 | MIT | Hugging Face |

La comparacion con modelos generativos o de embeddings de mayor tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision de enrutado baja (17-21 % en test): no es fiable para clasificar comandos sin ejemplos adicionales por intencion y validacion propia.
- Registra acciones erroneas: entre 8 y 20 comandos negativos por idioma en test se enviaron a una intencion; el autor exige que ninguna accion se ejecute sin confirmacion.
- No debe usarse con idiomas distintos de los seis soportados ni con comandos que mezclen dos idiomas.
- Las particiones de test de las traducciones fueron revisadas solo por una IA, no por hablantes nativos, lo que reduce la fiabilidad de las metricas en it, fr, de, zh y es.
- El rendimiento entre idiomas cae de forma notable con el chino como consulta (41-46 % de Hit@3) y como pasaje.
- Es un modelo de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de recuperar pasajes irrelevantes cuando la similitud es baja.
- Licencia MIT: permite uso comercial con atribucion; conviene conservar el aviso de copyright.
- El tamano del repositorio figura como 0.0 GB en los metadatos del Hub, lo que puede indicar un empaquetado muy compacto o un dato incompleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-multilingual
- Dataset: https://huggingface.co/datasets/veeso/usem-corpus-multilingual
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Sitio del proyecto: https://usem.veeso.dev/
- Logotipo: https://usem.veeso.dev/logotype-200.png

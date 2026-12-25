# netprojects/Qwen4-35B-A3B-omp-adapted-GGUF

## Resumen

Qwen4-35B-A3B-omp-adapted-GGUF es la version cuantizada en formato GGUF de Qwen4-35B-A3B, un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, con cuantizaciones publicadas por el usuario netprojects y adaptado mediante el omp adapter de Harness Hub. El objetivo de la adaptacion es convertir el modelo base en el motor de razonamiento del agente de programacion oh-my-pi (`omp`), manteniendo su funcionamiento en los niveles de esfuerzo de razonamiento low, high y xhigh. El paquete permite ejecutar el modelo en llama.cpp y aplicaciones derivadas sin necesidad de aplicar un adaptador por separado, ya que los pesos ajustados estan fusionados en los archivos de cuantizacion.

El modelo es relevante porque combina una arquitectura MoE de 35B de parametros totales con imagenes como entrada (pipeline image-text-to-text) y una ventana de contexto de hasta 131072 tokens segun los ejemplos de arranque, lo que lo hace apto para tareas de agentes con historial largo y uso de herramientas. Al estar disponible en GGUF con cuantizaciones desde Q2_K (25,2 GB) hasta Q8_0 (60,0 GB), puede ejecutarse en equipos tipo Mac con 24-64 GB de memoria unificada y modelos de GPU de consumo de gran capacidad, algo especialmente util para entornos locales de desarrollo, agentes de codigo y despliegue sin dependencia de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Mixture-of-Experts (MoE), multimodal (texto e imagen); base Qwen4-35B-A3B con el omp adapter de Harness Hub fusionado |
| Parametros totales | 56.376.690.560 en los metadatos del Hub (modelo base etiquetado como 35B; discrepancia no aclarada en la model card) |
| Parametros activos | Aproximadamente 3B, segun la denominacion A3B del modelo base; el valor exacto no esta confirmado en la model card |
| Longitud de contexto | 131072 tokens en el ejemplo de servidor para omp; la prueba de memoria se realizo con 16K de contexto |
| Tipos de cuantizacion | Q2_K, Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K y Q8_0; proyector de vision mmproj en BF16 |
| Idiomas soportados | No disponible (no se especifican en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, compatible con llama.cpp; proyector de vision en un archivo mmproj GGUF separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de Qwen (Qwen4) con un codificador de vision para entradas de imagen; la model card no detalla el numero de capas, cabezas ni expertos, solo la denominacion 35B-A3B, que indica aproximadamente 35B de parametros con unos 3B activos por token. La cuantizacion se ha realizado con imatrix, segun las etiquetas del repositorio, y las variantes Q2_K_XL y LayerFit-Q3_K_XL siguen metodos mixtos o por capas. El modelo incorpora una tabla de n-gramas que puede mantenerse en SSD con `--lazy-mode on`, lo que reduce la memoria RAM necesaria frente al tamano del archivo. El razonamiento se controla por peticion con `reasoning_effort` (low, high, xhigh) y admite etiquetas think en la plantilla de chat.

El entrenamiento del adaptador lo realizo Harness Hub sobre el modelo base Qwen4-35B-A3B con datos de trazas del agente oh-my-pi; la model card no indica numero de tokens, composicion del dataset ni si se usaron tecnicas de RLHF o DPO especificas para el adaptador. Harness Hub reporta, medidos en el modelo sin cuantizar bajo omp 19.3.0, reducciones del 21 al 42 % en tokens de salida por intento resuelto en las 51 tareas mas dificiles de SWE-bench Pro, y del 39 % (low) y 49 % (high) en Terminal-Bench 2.1. La cuantizacion, segun el autor, verifico cada archivo con un servidor llama.cpp (b12974): respuesta normal, llamada a herramienta con ida y vuelta de resultado, respuestas en esfuerzo low y high y tres preguntas de prueba con imagen.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh) mediante `reasoning_effort`.
- Llamada a herramientas (tool calling) con plantilla Jinja (`--jinja`), verificada en las pruebas de subida.
- Uso como agente de programacion multi-paso mediante oh-my-pi (`omp`), con herramientas read, bash, edit, write, grep y glob evaluadas.
- Entrada de imagenes (image-text-to-text) con el archivo mmproj BF16 y la opcion `--mmproj` de llama-server.
- Repeticion del contenido de razonamiento entre turnos (`replayReasoningContent: true`) segun el flujo recomendado para omp.
- Compatibilidad con endpoints estilo OpenAI (`/v1`) provistos por llama-server.
- Capacidades multilingues: no disponibles en la documentacion proporcionada.

## Casos de uso

- Agente de programacion local con oh-my-pi: el modelo se sirve con llama-server y se registra como proveedor en `~/.omp/agent/models.yml`; la adaptacion reduce tokens de salida sin perder precision apreciable en cuatro de los seis ajustes evaluados.
- Asistentes de codigo con integracion de herramientas: al soportar tool calling y `--jinja`, puede ejecutar tareas de lectura, edicion y creacion de archivos en un bucle de agente con contexto de hasta 131K tokens.
- Analisis de capturas o diagramas de interfaz: el proyector de vision de 0,9 GB permite enviar imagenes junto con texto para generar codigo o explicaciones a partir de pantallas.
- Desarrollo en portatiles Apple Silicon: las variantes Q2_K (15 GB en prueba con 16K de contexto) y Q2_K_XL (17 GB) caben en Mac de 24 y 32 GB respectivamente, lo que permite trabajar sin GPU dedicada.
- Procesos de refactorizacion por lotes: en Terminal-Bench 2.1 el adaptador reduce un 39 % los tokens en esfuerzo low y un 49 % en high, lo que abarata ejecuciones largas de agentes sobre repositorios.
- Servicios de asistencia tecnica en local: llama-server expone una API compatible con OpenAI, de modo que se puede integrar como backend en aplicaciones existentes con contexto ampliado a 32K o mas.
- Evaluacion e investigacion de cuantizaciones: al existir ocho formatos desde Q2_K hasta Q8_0 con proyector de vision, es util para comparar calidad frente a memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de los archivos GGUF en la informacion disponible. Harness Hub publica las siguientes cifras para el modelo sin cuantizar bajo omp 19.3.0, que el autor cita como referencia, no como medicion de estas cuantizaciones:

| Evaluacion | Diferencia frente al modelo base | Observaciones |
|---|---|---|
| SWE-bench Pro (51 tareas mas dificiles) | 21-42 % menos tokens de salida por intento resuelto; -5,2 puntos de precision en esfuerzo xhigh (intervalo 95 %: -11,1 a 0,0) | En el resto de esfuerzos la precision esta dentro de 3 puntos |
| Terminal-Bench 2.1 | 39 % menos tokens en low, 49 % menos en high, aproximadamente igual en xhigh; -5,7 puntos de precision en high (intervalo 95 %: -11,0 a -0,2) | Precision dentro de 3 puntos en los otros ajustes |

## Requisitos de hardware

- Memoria para Q2_K: archivo de 25,2 GB y pico de 15 GB en la prueba del autor con contexto de 16K, apto para Mac de 24 GB.
- Q2_K_XL: 27,7 GB de archivo, 17 GB de pico, apto para Mac de 32 GB.
- LayerFit-Q3_K_XL: 30,9 GB de archivo, 20 GB de pico, Mac de 32 GB.
- Q4_K_M: 36,0 GB de archivo, 23 GB de pico, Mac de 48 GB.
- Q4_K_XL: 38,8 GB de archivo, 25 GB de pico, Mac de 48 GB; es la variante recomendada por el autor.
- Q5_K_M: 41,0 GB de archivo, 26 GB de pico, Mac de 48 GB.
- Q6_K: 51,3 GB de archivo, 27 GB de pico, Mac de 48 GB.
- Q8_0: 60,0 GB de archivo, 38 GB de pico, Mac de 64 GB.
- Proyector de vision: `mmproj-Qwen4-35B-A3B-BF16.gguf` de 0,9 GB, con unos 1 GB adicionales de memoria al activarlo con `--mmproj`.
- Despliegue: llama-server y llama.cpp (compilacion con soporte de Qwen4, probada en b12974); las opciones `--lazy-mode on` y `-ngl 99` se usan en los ejemplos del autor.
- Latencia y throughput: no disponibles; la model card solo indica que la tabla de n-gramas permanece en SSD con `--lazy-mode on`.
- GPU dedicadas recomendadas: no disponibles como lista especifica en la documentacion; las cifras proporcionadas son de pruebas en Mac con memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | No disponible | Pesos originales de Qwen | Apache 2.0 (no confirmado en la model card) | Sin adaptacion al agente omp; el adaptador reduce tokens de salida un 21-49 % |
| Qwen4-35B-A3B-omp-adapted (Harness Hub) | ~35B totales, ~3B activos | No disponible | Merged Q8_0 (60,0 GB) | Apache 2.0 | Repositorio original del adaptador, con la misma variante Q8_0 |
| Qwen4-35B-A3B-GGUF (netprojects) | ~35B totales, ~3B activos | No disponible | GGUF | Apache 2.0 | Sin adaptador omp; comparte el mmproj de vision BF16 |

Existen tambien variantes Q3 y Q5 adicionales del mismo modelo base en el repositorio de netprojects; no se han incluido en la comparativa al no aportar un caso de uso distinto.

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado en la model card; como cualquier modelo de codigo y agentes, requiere verificacion de resultados en entornos reales.
- La cuantizacion Q2_K tiene, segun el autor, claramente menos precision que Q2_K_XL; esta ultima deberia preferirse siempre que la memoria lo permita.
- La adaptacion empeora la precision frente al modelo base en dos de seis ajustes: Terminal-Bench 2.1 en high (-5,7 puntos) y SWE-bench Pro en xhigh (-5,2 puntos), con intervalos amplios que incluyen el cero.
- Las cifras de benchmarks provienen del modelo sin cuantizar y de una version concreta de omp (19.3.0); no estan verificadas para estos archivos GGUF.
- El proyector de vision no ha sido adaptado; usa los pesos originales de Qwen, por lo que el efecto del adaptador sobre tareas visuales no se ha medido.
- La model card no especifica los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El repositorio ocupa 311,8 GB en total por contener ocho cuantizaciones; conviene descargar solo el archivo necesario.
- Se requiere una compilacion reciente de llama.cpp con soporte de Qwen4 (probada en b12974); versiones antiguas pueden fallar.
- El contexto de 131K es el configurado en el ejemplo de servidor; las mediciones de memoria se hicieron con 16K y no hay datos de consumo a 131K.
- El uso de `--lazy-mode on` mantiene la tabla de n-gramas en SSD; el rendimiento y la latencia con esta opcion no se detallan.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen y del adaptador antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Repositorio GGUF del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF de Qwen4 de netprojects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Archivos: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF/blob/main/Qwen4-35B-A3B-omp-adapted-Q4_K_XL.gguf
- Proyector de vision: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf

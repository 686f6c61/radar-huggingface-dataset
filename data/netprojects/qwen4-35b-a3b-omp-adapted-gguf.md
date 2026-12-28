# netprojects/Qwen4-35B-A3B-omp-adapted-GGUF

## Resumen

Qwen4-35B-A3B-omp-adapted-GGUF es una colección de cuantizaciones GGUF publicada por netprojects (usuario de Hugging Face) el 25 de diciembre de 2026, orientada a su uso con llama.cpp y las aplicaciones construidas sobre él. El modelo de partida es harness-hub/Qwen4-35B-A3B-omp-adapted, una adaptación del Qwen4-35B-A3B original de Qwen en la que el adaptador omp del proyecto Harness Hub está ya fusionado (merged) en los pesos, de modo que no hace falta cargar un adaptador aparte.

Se trata de un modelo con arquitectura MoE (Mixture of Experts) de tipo transformer, con 56.376.690.560 parámetros totales según los metadatos del Hub y con el etiquetado "35B-A3B" para los parámetros activos. El adaptador omp afina el modelo para que funcione como el backend detrás del agente de programación oh-my-pi (`omp`), con esfuerzo de razonamiento configurable entre los niveles `low`, `high` y `xhigh`. El repositorio ofrece ocho archivos GGUF, desde 25,2 GB (Q2_K) hasta 60,0 GB (Q8_0), además de un archivo de proyección multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` de 0,9 GB que habilita entrada de imagen.

Su relevancia actual está en que combina tres piezas: un modelo MoE de gran tamaño con cuantizaciones diseñadas específicamente para encajar en memoria unificada de Mac de 24, 32, 48 y 64 GB, un esquema de memoria "lazy" para la tabla de n-gramas, y una adaptación orientada a agentes de programación que reduce el número de tokens de salida en cada intento resuelto. En la fecha de creación acumula 10.198 descargas y 0 "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), según el tag `moe` del repositorio |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | Alrededor de 3B (por el nombre A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 32768` (32.768 tokens) y las pruebas de memoria se hicieron con 16K de contexto |
| Tipos de cuantizacion | Q2_K, LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible; las pruebas de KL se hicieron con texto en cinco idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); archivo de proyección visual `mmproj` en BF16 |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen4-35B-A3B-omp-adapted, que a su vez parte de Qwen/Qwen4-35B-A3B. Los pesos son un modelo MoE fusionado con el adaptador omp de Harness Hub: el adaptador se ha integrado en los pesos del modelo, de manera que las cuantizaciones GGUF resultantes funcionan sin necesidad de cargar un archivo de adaptador adicional. La model card indica que la parte de visión no fue modificada por el adaptador, y que el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` es el mismo que el del repositorio netprojects/Qwen4-35B-A3B-GGUF, elaborado a partir de los pesos de visión originales de Qwen.

No hay información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre el proceso de adaptación (tipo de adapter, datos usados, hiperparámetros). Sí se indica que la adaptación está orientada a que el modelo actúe como backend del agente oh-my-pi en los tres niveles de esfuerzo de razonamiento. La model card menciona asimismo que el modelo emplea una tabla de n-gramas que permanece en SSD con `--lazy-mode on`, lo que reduce la memoria residente respecto al tamaño del archivo.

Las cuantizaciones con prefijo "LayerFit" (LayerFit-Q2_K_XL y LayerFit-Q3_K_XL) se presentan como alternativas con menor divergencia KL respecto al BF16 fusionado que la Q2_K convencional: 0,152 y 0,093 frente a 1,282 en el conjunto de prueba de ocho dominios en cinco idiomas (49 ventanas de 512 tokens).

## Capacidades

- Generación de texto conversacional (pipeline declarado: image-text-to-text) y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`) mediante `chat_template_kwargs`.
- Comprensión de imágenes mediante el archivo `mmproj` y el flag `--mmproj` de llama-server; la model card indica que la entrada de imagen añade aproximadamente 1 GB de memoria.
- Llamadas a herramientas: la model card menciona que cada archivo pasó una comprobación de llama-server que incluye una llamada a herramienta con el resultado devuelto.
- Ejecución dentro de un agente de programación (oh-my-pi / `omp`): la adaptación está entrenada para este escenario.
- Reducción del uso de tokens de salida en tareas agenticas: según Harness Hub, entre un 21 y un 42 % menos de tokens por intento resuelto en SWE-bench Pro.
- Capacidades multilingües: no descritas en la información disponible; las pruebas de KL usaron texto de cinco idiomas.
- Etiquetas de razonamiento: la model card del autor no menciona etiquetas think.

## Casos de uso

- Agente de programación en local: servir el modelo con llama-server y apuntar el agente oh-my-pi (`omp`) contra él, configurando el nivel de esfuerzo por petición. La adaptación omp está específicamente afinada para que el modelo reduzca tokens de salida en tareas de resolución de incidencias y de terminal, lo que abarata cada bucle del agente.
- Revisión y edición de código en máquinas de desarrollador con 24 o 32 GB de memoria: usar Q2_K (15 GB de memoria en las pruebas con 16K de contexto) o LayerFit-Q2_K_XL (18 GB) permite ejecutar un MoE de 56.000 millones de parámetros totales en un Mac de 24 o 32 GB sin depender de la nube.
- Automatización de terminal y tareas de línea de comandos: los datos de Harness Hub sobre Terminal-Bench 2.1 indican que el adaptador reduce los tokens de salida un 39 % en `low` y un 49 % en `high`, lo que resulta útil en bucles agenticos con muchas llamadas a herramientas.
- Atención a desarrolladores con capturas de pantalla: la combinación de archivo `mmproj` y entrada de imagen permite pasar diagramas, capturas de error o tablas de documentación como entrada además del texto del repositorio.
- Evaluación de cuantizaciones para un despliegue propio: el repositorio publica la divergencia KL de cada archivo PPE respecto al BF16 y una prueba de 50 preguntas de GSM8K (Q4_K_M: 47 de 50), lo que permite elegir el compromiso entre tamaño en disco (25,2 a 60,0 GB) y fidelidad al modelo original.
- Uso en macOS con memoria unificada: la tabla de la model card indica encaje para Mac de 24 GB (Q2_K), 32 GB (LayerFit-Q2_K_XL y LayerFit-Q3_K_XL), 48 GB (Q4_K_M, Q4_K_XL, Q6_K y Q5_K_M) y 64 GB (Q8_0), con `--lazy-mode on` para dejar la tabla de n-gramas en SSD.
- Despliegue con API compatible con endpoints: el repositorio está etiquetado como `endpoints_compatible`, por lo que puede servirse con llama-server y exponerse a un cliente compatible con la API de chat completions.

## Benchmarks y rendimiento

Los resultados siguientes provienen de Harness Hub sobre el modelo sin cuantizar con omp 19.3.0, y no son mediciones de los archivos GGUF de este repositorio. La model card lo advierte de forma explícita.

| Metrica | Adaptador omp frente al modelo base | Detalle |
|---|---|---|
| SWE-bench Pro (51 tareas mas dificiles) | 21-42 % menos tokens de salida por intento resuelto | Adaptador frente al base |
| Terminal-Bench 2.1 | 39 % menos tokens de salida en `low`; 49 % menos en `high`; aproximadamente igual en `xhigh` | Adaptador frente al base |
| Terminal-Bench 2.1 (`high`) | -5,7 puntos respecto al base | Intervalo de confianza del 95 %: -11,0 a -0,2 |
| SWE-bench Pro (`xhigh`) | -5,2 puntos respecto al base | Intervalo de confianza del 95 %: -11,1 a 0,0 |
| Otras cuatro configuraciones | Dentro de 3 puntos del modelo base | — |

Cuantizaciones (llama.cpp b12974; KL media respecto al BF16 fusionado en 49 ventanas de 512 tokens de texto de ocho dominios y cinco idiomas; aritmética = aciertos sobre 50 preguntas de GSM8K):

| Archivo | Tamano | KL | GSM8K (/50) | Memoria en las pruebas | Encaje |
|---|---|---|---|---|---|
| Q2_K | 25,2 GB | 1,282 | no disponible | 15 GB | Mac de 24 GB |
| LayerFit-Q2_K_XL | 28,0 GB | 0,152 | no disponible | 18 GB | Mac de 32 GB |
| LayerFit-Q3_K_XL | 30,9 GB | 0,093 | no disponible | 20 GB | Mac de 32 GB |
| Q4_K_M | 35,2 GB | 0,060 | 47 | 24 GB | Mac de 48 GB |
| Q4_K_XL | 38,8 GB | 0,053 | no disponible | 25 GB | Mac de 48 GB (recomendado) |
| Q5_K_M | 41,0 GB | 0,061 | no disponible | 26 GB | Mac de 48 GB |
| Q6_K | 51,3 GB | 0,042 | no disponible | 27 GB | Mac de 48 GB |
| Q8_0 | 60,0 GB | 0,029 | no disponible | 38 GB | Mac de 64 GB |

La memoria indicada es el pico medido con 16K de contexto. El tamaño total del repositorio es de 375,0 GB.

## Requisitos de hardware

- Memoria mínima en las pruebas del autor: 15 GB (Q2_K) y 18 GB (LayerFit-Q2_K_XL) con 16K de contexto; la opción recomendada (Q4_K_XL) ronda los 25 GB.
- Mac de memoria unificada: 24 GB (Q2_K), 32 GB (LayerFit-Q2_K_XL, LayerFit-Q3_K_XL), 48 GB (Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K) y 64 GB (Q8_0). El autor recomienda LayerFit-Q2_K_XL sobre Q2_K si la memoria del Mac lo permite, porque Q2_K es claramente menos preciso.
- El archivo de proyección visual añade aproximadamente 1 GB de memoria si se carga con `--mmproj`.
- El modelo puede reducir su memoria residente si se ejecuta con `--lazy-mode on`, que mantiene la tabla de n-gramas en el SSD.
- GPU: la model card no da recomendaciones de GPU discretas; cita Mac de 24 a 64 GB y el uso de `-ngl 99` en llama-server.
- Opciones de despliegue documentadas: llama.cpp y llama-server (build con soporte de Qwen4, probado con b12974), con `--jinja --lazy-mode on -ngl 99 -c 32768`. Los archivos están etiquetados como compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-omp-adapted-GGUF | 56.376.690.560 totales; ~3B activos (según el nombre) | No disponible; ejemplo con 32.768 tokens | Apache 2.0 | GGUF en Hugging Face; 10.198 descargas | KL y GSM8K por archivo; métricas del adaptador publicadas por Harness Hub |
| harness-hub/Qwen4-35B-A3B-omp-adapted (modelo base fusionado, repo GGUF propio) | Los mismos pesos sin cuantizar | No disponible | Apache 2.0 (según este repositorio) | Hugging Face; Q8_0 de 60,0 GB | Resultados de SWE-bench Pro y Terminal-Bench 2.1 del adaptador |
| netprojects/Qwen4-35B-A3B-GGUF (sin adaptador omp) | Mismos pesos base | No disponible | No disponible en la información | Hugging Face | No disponible; comparte el archivo `mmproj` |
| Qwen/Qwen4-35B-A3B (modelo original) | ~35B (A3B) | No disponible | No disponible | Hugging Face | Referencia frente a la que se mide el adaptador |

No se dispone de datos en la información proporcionada para comparar con modelos de otra familia o proveedor.

## Limitaciones y advertencias

- El adaptador está afinado para un agente concreto (oh-my-pi / `omp`) y unos mensajes de sistema y de herramientas determinados; fuera de ese entorno su comportamiento puede degradarse respecto al modelo base.
- El propio autor reporta caídas de precisión en dos de las seis configuraciones medidas: -5,7 puntos en Terminal-Bench 2.1 en `high` (-11,0 a -0,2) y -5,2 puntos en SWE-bench Pro en `xhigh` (-11,1 a 0,0).
- Los resultados de rendimiento publicados corresponden al modelo sin cuantizar, no a estos archivos GGUF.
- Q2_K pierde bastante fidelidad respecto al BF16 (KL de 1,282 frente a 0,152 en LayerFit-Q2_K_XL); solo se recomienda cuando la memoria es de 24 GB.
- La prueba de GSM8K (50 preguntas) es demasiado pequeña para extraer conclusiones de uno o dos puntos de diferencia.
- Riesgo de alucinación: no disponible en la información proporcionada; cabe aplicar las precauciones habituales de un modelo de 56.000 millones totales consultado sobre bases de código.
- Sesgos: no se documentan en la model card.
- Idiomas soportados y su calidad: no disponibles; las pruebas de KL solo cubren cinco idiomas sin especificarlos.
- Licencia Apache 2.0, sin restricciones adicionales descritas en la información proporcionada. La licencia del modelo Qwen original no se detalla en este repositorio.
- Tamaño del repositorio: 375,0 GB; el archivo recomendado ocupa 38,8 GB y el más grande 60,0 GB.
- Se requiere una versión de llama.cpp con soporte de Qwen4 (el autor usó la b12974); versiones anteriores probablmente no cargarán los archivos.
- La parte de visión no ha sido adaptada: los beneficios de la adaptación omp no se aplican a la entrada de imagen.

## Enlaces

- Repositorio HF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo base (adaptador fusionado): https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados de Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Repositorio GGUF de Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Repositorio GGUF sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Archivos antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF/tree/older-files

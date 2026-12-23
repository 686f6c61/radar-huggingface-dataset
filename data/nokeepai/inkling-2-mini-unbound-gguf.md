# nokeepai/Inkling-2-Mini-Unbound-GGUF

## Resumen

Inkling-2-Mini-Unbound-GGUF es la distribucion en formato GGUF de Inkling-2-Mini-Unbound, una variante "abliterated" (sin mecanismos de rechazo) del modelo de razonamiento multimodal Inkling 2 Mini de Thinking Machines Lab. El trabajo de modificacion y cuantizacion lo firma nokeepai, y anade el denominado "Prime add-on", un conjunto reducido de cambios de pesos entrenado solo con tareas inocuas para reducir el exceso de razonamiento y favorecer la accion directa.

El modelo acepta texto e imagenes y genera respuestas tras un proceso de razonamiento interno, con etiquetas think. Al estar en GGUF, se puede ejecutar con llama.cpp, LM Studio u Ollama en GPU de escritorio, Mac o CPU. La version actual es v3.1 (30 de noviembre de 2026), centrada en reducir bucles de repeticion en el razonamiento y en sesiones de agente largas.

Su relevancia radica en que ofrece un modelo de razonamiento multimodal ejecutable en local, sin filtros de contenido, para investigadores, equipos de red team, escritores y desarrolladores que aplican sus propias politicas. La licencia es Apache 2.0. El recuento de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun la model card; detalles internos no disponibles |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (recomendada), IQ3_M, IQ2_M; proyector visual mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

Tamanos de los ficheros principales de la v3.1:

| Fichero | Tamano | VRAM para cargar completo |
|---|---|---|
| Q8_0 | 27,82 GB | 32 GB o mas |
| Q6_K | 23,64 GB | 24 a 32 GB |
| Q5_K_M | 20,14 GB | 24 a 32 GB |
| Q4_K_M | 17,78 GB | 16 a 24 GB |
| IQ3_M | 13,26 GB | 12 a 16 GB |
| IQ2_M | 11,16 GB | menos de 12 GB |
| mmproj (Q8_0 o BF16) | menos de 1 GB | solo necesario para entrada de imagen |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de razonamiento de pesos abiertos de Thinking Machines Lab que procesa texto e imagenes y razona internamente antes de responder. La model card indica que la arquitectura es de mezcla de expertos (MoE), lo que permite descargar parte de los pesos a RAM mediante la opcion `--n-cpu-moe N` de llama.cpp. No se dispone de datos sobre numero de capas, dimensiones, tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

Sobre el modelo base se aplico una modificacion de tipo "abliterated" que elimina los rechazos, mas el Prime add-on, un ajuste pequeno de pesos entrenado exclusivamente con tareas inocuas. En la v3.1 ese add-on se entreno 20 pasos adicionales contra bucles, partiendo del mismo modelo y con los mismos ajustes de tamano y configuracion que la v3. Segun la model card, los bucles son un habito del modelo, no de los ficheros GGUF, por lo que la correccion se hizo en los pesos.

## Capacidades

- Generacion de texto con razonamiento interno previo a la respuesta (etiquetas think).
- Entrada multimodal de imagen y texto (requiere el fichero mmproj).
- Codigo y matematicas: la model card no aporta evaluaciones especificas; el modelo se presenta como modelo de razonamiento.
- Tool calling y sesiones de agente multi-paso: la v3.1 incluye pruebas especificas de sesiones de agente largas con llamadas a herramientas.
- Capacidades multilingues: no disponible.
- Sin filtros de contenido: responde a peticiones que el modelo original rechaza.
- Ejecucion local en llama.cpp, LM Studio y Ollama.

## Casos de uso

- Red team y evaluacion de seguridad: el modelo permite probar respuestas a peticiones sensibles sin los rechazos del modelo original, util para construir baterias de pruebas de robustez y medir riesgos antes de desplegar otros sistemas.
- Investigacion sobre razonamiento y bucles: la model card publica tasas de bucle medibles (3,8% en v3 frente a 1,7% en v3.1 a temperatura 0,6 sobre 640 prompts), lo que lo convierte en una plataforma para estudiar y mitigar repeticiones en modelos de razonamiento.
- Escritura de ficcion con contenido sensible: escritores que necesitan dialogos o escenas violentas o controvertidas pueden generar borradores sin rechazos, aplicando despues su propia revision editorial.
- Asistentes de agente en local con herramientas: con soporte de tool calling y ejecucion en llama.cpp, se puede montar un agente que llame a APIs internas en un entorno controlado, aunque hay que vigilar los bucles en sesiones largas.
- Analisis de imagenes en local: con el mmproj cargado, se pueden procesar capturas, documentos escaneados o diagramas sin enviar datos a un servicio externo, usando Q4_K_M en una GPU de 16 a 24 GB.
- Prototipado de aplicaciones conversacionales sin censura en entornos de investigacion: desarrolladores que necesitan un chatbot de pruebas que no bloquee temas medicos, legales o de seguridad pueden desplegarlo con Ollama o LM Studio en un equipo de escritorio.
- Evaluacion comparativa de cuantizaciones: los seis niveles publicados (de Q8_0 a IQ2_M) permiten medir la perdida de calidad frente a memoria en un mismo modelo y decidir el punto de equilibrio para produccion.

## Benchmarks y rendimiento

La model card de este repositorio GGUF solo publica resultados de tasas de bucle de la v3.1 frente a la v3, medidos sobre pesos de precision completa:

| Prueba | Unbound v3 | Unbound v3.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts reservados, temperatura 0,6 (recomendada) | 3,8% [2,5; 5,5] | 1,7% [1,0; 3,0] | -2,0 [-3,4; -0,6] | 640 |
| Prompts reservados, temperatura 1,0 | 3,1% [2,0; 4,8] | 0,8% [0,3; 1,8] | -2,3 [-3,6; -1,1] | 640 |
| Prompts reservados propensos a bucles, ambas temperaturas | 44,3% [34,4; 54,7] | 13,6% [8,0; 22,3] | -30,7 [-40,9; -20,4] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |
| Sesiones de agente largas: turno con texto en bucle | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |
| Sesiones de agente largas: detenido en el limite de pensamiento | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card remite a la ficha del modelo principal para la evaluacion completa. La propia model card advierte de que algunas otras comprobaciones salieron ligeramente peores que en la v3, sin superar el ruido al repetirlas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas unos pocos GB para la conversacion. Q4_K_M (17,78 GB) encaja en 16 a 24 GB; Q8_0 (27,82 GB) requiere 32 GB o mas.
- GPU recomendadas: no se indican modelos concretos; por VRAM, Q4_K_M es adecuado para tarjetas de 16 a 24 GB y Q8_0 para 32 GB o mas.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 16 a 24 GB, o con IQ3_M e IQ2_M en tarjetas de 12 a 16 GB y menos de 12 GB respectivamente.
- Descarga a RAM: con `--n-cpu-moe N` en llama.cpp se puede mantener parte del modelo en RAM; la model card indica que con esa opcion Q4_K_M sigue siendo una buena eleccion por debajo de 12 GB de VRAM, a costa de velocidad.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama; el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput: no disponibles.
- Para entrada de imagen hay que anadir el fichero mmproj-Inkling-2-Mini-Q8_0.gguf o mmproj-Inkling-2-Mini-BF16.gguf (menos de 1 GB).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada para construir una comparativa con cifras. Los unicos puntos de referencia citados son:

| Modelo | Relacion | Licencia | Disponibilidad |
|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | Modelo original con rechazos | no disponible | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound | Mismo modelo sin rechazos, pesos completos | Apache 2.0 | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound-GGUF | Cuantizaciones GGUF del anterior (esta ficha) | Apache 2.0 | Hugging Face |

Parametros, contexto y rendimiento de las alternativas: no disponible.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: la model card advierte de que da respuestas detalladas a peticiones de contenido peligroso o ilegal que el original rechaza, y que no se ha vuelto a aplicar entrenamiento de seguridad. No debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion disponible; al ser un modelo de razonamiento sin filtros, la verificacion de hechos corre por cuenta del usuario.
- Bucles de repeticion: la v3.1 los reduce pero no los elimina; persiste un 1,7% a temperatura recomendada y un 13,6% en prompts propensos a bucles. En sesiones de agente hay que vigilar llamadas repetidas a herramientas.
- Regresiones: la model card reconoce que algunas comprobaciones salieron ligeramente peores que en la v3, sin superar el ruido.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Cuantizacion: IQ3_M e IQ2_M son notablemente con perdida; para uso serio se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado y su adecuacion legal recae en el desplegador.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- El repositorio ocupa 673,7 GB porque conserva ficheros de versiones anteriores; hay que seleccionar los ficheros con prefijo `Inkling-2-Mini-Unbound-v3.1-`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Evaluacion completa: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound#what-got-worse-or-is-unproven
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web del autor: https://nokeep.ai/?ref=huggingface
- API del autor: https://nokeep.ai/api?ref=hf-unbound

# xymoxy/Moxy-Bilge-9B-Base-TR-GGUF

## Resumen
Moxy-Bilge-9B-Base-TR-GGUF es una cuantizacion en formato GGUF del modelo base Bilge-9B-Base, desarrollado por TUBITAK BILGEM. El paquete lo mantiene la comunidad (usuario xymoxy) y no cuenta con el respaldo ni la validacion oficial de TUBITAK. Su proposito es permitir la ejecucion local del modelo en equipos de consumo mediante llama.cpp, Ollama y LM Studio, ofreciendo variantes de 6 GB, 5,51 GB y 4,25 GB.

El modelo subyacente es un modelo base de 9B parametros orientado a turco e ingles, que no esta ajustado para instrucciones ni chat: completa texto. Esto lo hace adecuado para tareas de continuacion, few-shot prompting y pipelines donde se controla la plantilla de entrada. La cuantizacion emplea una matriz de importancia (imatrix) generada especificamente sobre turco, lo que reduce la degradacion en ese idioma.

La relevancia actual radica en que Bilge es uno de los pocos modelos abiertos de tamano medio con foco real en turco, y esta ficha documenta una via practica para desplegarlo en local, junto con advertencias tecnicas importantes sobre el tokenizador y la penalizacion de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la informacion proporcionada) |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en tres tamanos: 6G (6,07 GB), Q4 (5,51 GB) y 4G (4,25 GB), con matriz de importancia imatrix-tr.gguf |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (variantes con tokenizador `bilge` original y con tokenizador `zonos3` para compatibilidad) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base (tipo de atencion, capas, dimensiones, datos de entrenamiento, uso de RLHF o DPO). Se trata de un modelo base, no ajustado para instrucciones, cuyo comportamiento es la continuacion de texto a partir de un prefijo.

La innovacion tecnica destacable de esta cuantizacion es el uso de una matriz de importancia (imatrix) especifica para turco, generada por el autor para preservar el rendimiento en ese idioma tras la cuantizacion. Ademas, el paquete incluye una variante con el tokenizador `zonos3` (archivos `-uyumlu`) para poder cargar el modelo en Ollama y LM Studio, cuyas versiones actuales no reconocen la regla de tokenizacion original de Bilge. Segun las mediciones del autor, `zonos3` difiere del tokenizador original en solo el 0,04 % de los tokens en un texto de prueba de Wikipedia turca (29.734 tokens).

## Capacidades
- Generacion de texto por continuacion: el modelo completa prefijos; no sigue instrucciones ni mantiene formato de chat.
- Razonamiento y matematicas basicas en turco: el autor reporta resultados en GSM8K-TR (62 de 100 aciertos con penalizacion de repeticion 1.0).
- Capacidad multilingue limitada a turco e ingles.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Compatible con endpoints de inferencia de Hugging Face (tag `endpoints_compatible`).
- Ejecucion local via llama.cpp, Ollama y LM Studio.

## Casos de uso
- Continuacion de texto en turco: usar el modelo con un prefijo y dejar que complete, por ejemplo para redaccion asistida o generacion de borradores donde no se requiere seguir instrucciones estrictas.
- Few-shot prompting para tareas concretas: incluir varios ejemplos en el prompt (pregunta y respuesta) y dejar que el modelo complete el siguiente par, aprovechando su naturaleza de modelo base.
- Generacion de datos sinteticos en turco: producir texto de entrenamiento o aumentacion de corpus en turco ejecutando el modelo en local con llama.cpp.
- Resolucion de problemas aritmeticos simples en turco: con el formato `Soru: ... Cevap:` y penalizacion de repeticion 1.0, el modelo resuelve problemas de tipo GSM8K-TR.
- Despliegue en equipos sin GPU dedicada: la variante 4G (4,25 GB) permite ejecutar el modelo en portatiles con 16 GB de RAM, como el MacBook Pro M5 usado en las pruebas del autor.
- Prototipado de aplicaciones en turco con Ollama: usar el Modelfile incluido para crear un modelo local y consumirlo via la API de Ollama en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye graficas KLD y scripts de medicion para comparar la fidelidad de las tres cuantizaciones respecto al modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la informacion disponible. El unico dato de rendimiento reportado por el autor es una evaluacion parcial sobre las primeras 100 preguntas del conjunto GSM8K-TR de BILGEM (con cinco ejemplos resueltos en el prompt y generacion de la solucion por parte del modelo):

| Prueba | Configuracion | Resultado |
|---|---|---|
| GSM8K-TR (primeras 100 preguntas) | 6G, repeat_penalty 1.0 | 62 aciertos |
| GSM8K-TR (primeras 100 preguntas) | 6G, repeat_penalty 1.1 | 2 aciertos |

El autor tambien publica graficas de divergencia KL (KLD) comparando las cuantizaciones con el modelo original, pero los valores numericos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 4,25 GB para la variante 4G, 5,51 GB para Q4 y 6,07 GB para 6G, mas el espacio adicional para el contexto y el estado de inferencia.
- GPU recomendadas: no se especifican en la informacion; el autor verifico todas las variantes en un MacBook Pro M5 con 16 GB de memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para las variantes Q4 y 6G; la variante 4G puede ejecutarse en equipos con 6-8 GB de memoria.
- Opciones de despliegue: llama.cpp (compilacion desde `master` con el PR #34408 para los archivos con tokenizador original), Ollama (con los archivos `-uyumlu` y el Modelfile incluido) y LM Studio (con los archivos `-uyumlu`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Moxy-Bilge-9B-Base-TR-GGUF | 9B | no disponible | tr, en | bilge-community-1.0 | GGUF | Cuantizacion comunitaria de Bilge-9B-Base con imatrix en turco |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | tr, en | bilge-community-1.0 | no disponible | Modelo base oficial de TUBITAK BILGEM |
| Orkhon-Bilge-9B-base-GGUF | 9B | no disponible | tr, en | no disponible | GGUF | Otra cuantizacion comunitaria de Bilge-9B-base citada por el autor |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; requiere plantillas de continuacion como `Soru: ... Cevap:` o few-shot prompting.
- La penalizacion de repeticion debe fijarse en 1.0. El tokenizador de Bilge separa el espacio anterior a los numeros como token propio, y una penalizacion de 1.1 hace que el modelo evite escribir numeros (2 aciertos frente a 62 en GSM8K-TR). Ollama y LM Studio aplican 1.1 por defecto y no leen el valor del archivo GGUF; en Ollama hay que usar el Modelfile incluido y en LM Studio ajustar el parametro manualmente.
- Los archivos con tokenizador original solo se abren en compilaciones de llama.cpp que incluyan el PR #34408; a la fecha de actualizacion de la ficha no habia version publicada con ese cambio. Ollama y LM Studio no reconocen la regla original y requieren los archivos `-uyumlu` (tokenizador `zonos3`).
- La variante 4G se desvia notablemente mas del modelo original que 6G y Q4, segun el propio autor.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia bilge-community-1.0 impone condiciones de uso comunitario; deben revisarse los terminos en el enlace de licencia antes de un uso comercial.
- Esta cuantizacion es un trabajo comunitario no oficial: no ha sido preparada, probada ni aprobada por TUBITAK ni por TUBITAK BILGEM.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/xymoxy/Moxy-Bilge-9B-Base-TR-GGUF
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Sitio oficial de Bilge: https://www.bilge.gov.tr
- Licencia: https://bilge.gov.tr/license
- Scripts de medicion y resultados en bruto: https://github.com/xymoxy/Moxy-Bilge-9B-Base-TR-GGUF
- Pull request del tokenizador en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
- Cuantizacion comunitaria alternativa citada: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF

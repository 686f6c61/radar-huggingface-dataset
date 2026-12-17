# pirategamesdev/gvz-new

## Resumen

`gvz-new` es un modelo de lenguaje derivado de `google/gemma-3-4b-it` (Gemma 3, 4B, instruction tuned) y publicado por el usuario `pirategamesdev` en Hugging Face. Se distribuye en formato GGUF con cuantizacion Q4_K_M y un unico archivo de 2.498.097.376 bytes, pensado para ejecutarse localmente y sin conexion mediante Ollama dentro de la novela visual Nexus, desarrollada por Pirate Games.

El modelo no es un entrenamiento desde cero: es una modificacion de Gemma 3 4B IT en la que se ha eliminado el comportamiento de rechazo (variante descrita por el autor como "Heretic"), orientada a role-play e ficcion interactiva entre personajes adultos. Los metadatos del Hub indican 3.880.263.168 parametros de pesos completos, un tamano de repositorio de 2,5 GB y 376 descargas en el momento de la consulta.

Su relevancia es acotada pero clara: muestra un caso de uso de IA generativa embebida en un videojuego comercial, con despliegue 100% offline en la GPU del jugador y un modelo especifico para personajes adultos, separado de otro modelo distinto (`Llama-gvz-kids`) para personajes menores. La ficha se redacta a partir de la informacion publicada en el Hub; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B IT); no se detallan variantes en la model card |
| Parametros totales | 3.880.263.168 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 4B IT soporta ventanas largas, pero la model card no lo documenta) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Espanol (es) e ingles (en), segun los tags de la model card |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (`gvz-new.gguf`, 2.498.097.376 bytes, SHA-256 `bd651b93a6938dffaf6d6398fcf6b5d4713f37bcc900e847b380d74393ff025b`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-3-4b-it`, un transformer decoder-only de 4B parametros con ajuste por instrucciones. La model card no aporta detalles propios sobre la arquitectura interna (atencion, normalizacion, embeddings) ni sobre el proceso de entrenamiento original de Gemma 3, por lo que no se pueden confirmar datos como numero de tokens de entrenamiento, composicion del dataset o si hubo RLHF/DPO en la version base.

La modificacion declarada por el autor consiste en la eliminacion del comportamiento de rechazo ("refusal behaviour removed"), descrita como una variante "Heretic" de Gemma 3 4B IT. No se documenta la metodologia concreta de esa modificacion (por ejemplo, si fue fine-tuning con datos adversarios, ablacion de direcciones de rechazo o merging de pesos), ni se publican hiperparametros, conjuntos de datos o scripts de entrenamiento. Tampoco se documenta si se realizo ajuste adicional sobre el modelo base para adaptarlo al dominio de la novela visual Nexus, mas alla de la mencion a la eliminacion de rechazos.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, orientada a dialogo multi-turno de personajes.
- Role-play e ficcion interactiva: es el proposito declarado del modelo, usado para interpretar a los personajes adultos de la novela visual Nexus.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 3 4B IT, aunque no se documentan ni verifican en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a espanol e ingles segun los tags.
- Capacidades especiales: no se documentan modo thinking, vision ni audio en esta variante (aunque el modelo base Gemma 3 es multimodal, la model card no confirma que esta cuantizacion GGUF conserve dichas capacidades).
- Ejecucion local y offline: disenado para correr en la GPU del jugador mediante Ollama.

## Casos de uso

- Interpretacion de personajes adultos en la novela visual Nexus: el modelo genera las respuestas de los personajes adultos del juego en tiempo real, en local y sin conexion, usando Ollama como runtime. Es el caso de uso principal y el unico documentado oficialmente por el autor.
- Dialogo multi-turno con memoria de conversacion: al estar basado en Gemma 3 4B IT, puede mantener conversaciones encadenadas con contexto previo, adecuado para escenas de role-play con continuidad narrativa.
- Prototipado de ficcion interactiva en espanol: desarrolladores de visual novels o juegos narrativos pueden integrar el modelo como motor de dialogo para personajes no jugadores, aprovechando su formato GGUF y su despliegue via Ollama.
- Generacion de dialogo bilingue es/en: util para juegos con localizacion en ambos idiomas, ya que los tags declaran soporte para espanol e ingles.
- Evaluacion de tecnicas de eliminacion de rechazos: investigadores interesados en el estudio de refusal ablation pueden usar este modelo como referencia de una variante "Heretic" publicada, comparandola con el Gemma 3 4B IT original.
- Despliegue en equipos de consumo: al ocupar 2,5 GB en Q4_K_M, puede ejecutarse en GPUs de gama media y en portatiles con GPU dedicada, lo que facilita su integracion en juegos distribuidos a gran escala.
- Generacion de texto creativo con contenido para adultos: el modelo esta etiquetado como `not-for-all-audiences` y orientado a ficcion para adultos, por lo que puede emplearse en proyectos de narrativa interactiva con clasificacion de edad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se proporcionan comparativas con el modelo base Gemma 3 4B IT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo GGUF Q4_K_M, mas overhead de contexto y runtime (estimacion habitual de 3 a 4 GB en total, no confirmada por el autor).
- GPU recomendadas: no documentadas por el autor. Por el tamano del modelo, es compatible con GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien cabe en GPUs de datacenter como A100 o H100, aunque no se especifican.
- Cabe en GPU de consumo: si, en principio en cualquier GPU con al menos 4 GB de VRAM, dado el tamano del archivo (dato inferido, no confirmado en la model card).
- Opciones de despliegue: Ollama es el runtime declarado por el autor (la configuracion del juego lo descarga y ejecuta automaticamente). Al ser GGUF, es compatible en teoria con llama.cpp y otros runtimes GGUF, aunque no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `pirategamesdev/gvz-new` | 3.880.263.168 | No disponible | GGUF Q4_K_M | Gemma Terms of Use | Variante de Gemma 3 4B IT con rechazos eliminados, para role-play adulto en Nexus |
| `google/gemma-3-4b-it` | 4B | No disponible en esta ficha | Safetensors, GGUF (oficial) | Gemma Terms of Use | Modelo base oficial, con comportamiento de rechazo estandar |
| `pirategamesdev/Llama-gvz-kids` | No disponible | No disponible | No disponible | No disponible | Modelo hermano para personajes menores en Nexus, mencionado en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como `not-for-all-audiences` y disenado para ficcion entre adultos; no es apto para menores.
- Eliminacion de rechazos: al haberse retirado el comportamiento de rechazo, el modelo puede generar contenido inapropiado o danino sin las salvaguardas del Gemma 3 4B IT original. No se documenta que filtros de seguridad quedan activos.
- Riesgo de alucinacion: heredado del modelo base de 4B parametros; no se han publicado evaluaciones especificas de fidelidad o alucinacion.
- Limitaciones de idioma: solo se declaran espanol e ingles; el comportamiento en otros idiomas no esta verificado.
- Restricciones de licencia: sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy, que se aplican a cualquiera que use o redistribuya el modelo. Es necesario revisar ambas para uso comercial.
- Contexto no documentado: la model card no especifica la longitud de contexto efectiva de esta cuantizacion, lo que dificulta planificar escenas largas o conversaciones extensas.
- Metodologia no documentada: no se detalla como se elimino el comportamiento de rechazo ni si hubo ajuste adicional para el dominio de Nexus, lo que limita la reproducibilidad.
- Uso previsto restringido: el autor indica que el archivo se descarga automaticamente desde la herramienta de configuracion del juego y que no es necesario descargarlo manualmente, lo que sugiere que su uso fuera de Nexus no esta soportado oficialmente.
- Fecha de creacion en metadatos: el Hub registra 2026-12-14 como fecha de creacion y actualizacion; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pirategamesdev/gvz-new
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo hermano para personajes menores: https://huggingface.co/pirategamesdev/Llama-gvz-kids
- Sitio del desarrollador (Pirate Games): https://www.pirategames.dev/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: incluida en el repositorio como `GEMMA-PROHIBITED-USE-POLICY.txt` (enlace directo no disponible)

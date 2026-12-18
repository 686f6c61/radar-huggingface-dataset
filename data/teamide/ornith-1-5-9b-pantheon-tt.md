# TeamIDE/Ornith-1.5-9B-Pantheon-TT

## Resumen

Ornith-1.5-9B-Pantheon-TT es una distribucion de pesos del modelo Ornith-1.5-9B (desarrollado por ornith-ai) preparada por TeamIDE para su uso en hardware Tenstorrent Blackhole p150 mediante la pila de inferencia Moltra (anteriormente Pantheon). No se trata de un modelo nuevo, sino de una conversion de formato: incluye el GGUF Q8_0 original sin modificar, una conversion de esos pesos al formato de tiles Bfp8 propio de la tarjeta (`.fttw`) y una cabeza de prediccion multi-token (MTP) afinada por TeamIDE para decodificacion especulativa.

El modelo base tiene 9.197.093.888 parametros (aproximadamente 9,2B) y esta construido sobre Qwen3.5, segun la model card. Su relevancia es de nicho pero concreta: permite ejecutar un modelo de ~9B en aceleradores Tenstorrent sin paso de conversion por parte del usuario, con decodificacion especulativa activada y metricas medidas en hardware real (40,8 tok/s a 7,4k de contexto y 37,9 tok/s a 14,6k, en modo greedy con MTP activado sobre una p150).

La ficha se limita a lo documentado en la informacion disponible; muchos datos del modelo base (contexto nativo, idiomas, datos de entrenamiento) no estan publicados en la model card de esta distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base se declara construido sobre Qwen3.5) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como dato oficial; se reportan mediciones a 7,4k y 14,6k tokens |
| Tipos de cuantizacion | Q8_0 (GGUF); Bfp8 (formato de tiles `.fttw` para Tenstorrent) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, FTTW (Bfp8 tiles), MTP draft head en FTTW |

## Arquitectura y entrenamiento

La model card de esta distribucion no describe la arquitectura del modelo base: solo indica que Ornith-1.5-9B esta construido sobre Qwen3.5 (Apache-2.0, copyright del equipo Qwen) y que los pesos proceden de `ornith-ai/Ornith-1.5-9B-GGUF`. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

Lo especifico de esta build es el pipeline de conversion y el componente de decodificacion especulativa. El archivo `Ornith-1.5-9B-Q8_0.gguf` es el GGUF Q8_0 original sin modificar. A partir de el, Moltra/Foundry genera `Ornith-1.5-9B-Q8_0.bfp8.fttw`, que contiene los mismos pesos convertidos al formato de tiles Bfp8 de la tarjeta Blackhole p150, de modo que el dispositivo los carga directamente sin conversion en tiempo de ejecucion. El tercer archivo, `Ornith-1.5-9B-Q8_0.bfp8.mtp.fttw`, es una cabeza de prediccion multi-token (MTP) afinada por TeamIDE (proceso `ft_all2`) a partir de la cabeza MTP del modelo, pensada para la decodificacion especulativa de Moltra. Tanto el `.fttw` como el MTP estan marcados como modificados respecto al original.

## Capacidades

- Generacion de texto conversacional: el repo incluye la etiqueta `conversational` y `endpoints_compatible`, lo que indica compatibilidad con APIs de tipo endpoint de chat.
- Decodificacion especulativa: soportada mediante la cabeza MTP incluida, con ganancias de throughput medidas en hardware Tenstorrent.
- Ejecucion local en aceleradores Tenstorrent Blackhole p150 a traves de Moltra.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingue) no estan documentadas en esta model card; deben consultarse en la ficha de `ornith-ai/Ornith-1.5-9B`.
- No se menciona soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en servidores con Tenstorrent Blackhole p150: el caso principal de esta build. Los archivos `.fttw` permiten cargar los pesos directamente en la tarjeta sin conversion previa, lo que simplifica el despliegue en equipos con esta aceleradora.
- Servicio de chat conversacional autoalojado: con la etiqueta `endpoints_compatible` y el formato GGUF, el modelo puede exponerse detras de una API compatible con endpoints de chat para aplicaciones internas que requieran confidencialidad de datos.
- Decodificacion especulativa de alto throughput: la cabeza MTP afinada por TeamIDE permite activar speculative decoding en Moltra, util en escenarios de generacion larga donde el coste por token es critico (40,8 tok/s a 7,4k de contexto en una p150).
- Evaluacion de hardware Tenstorrent: esta build sirve como referencia reproducible para medir rendimiento de un modelo de ~9B en Blackhole p150 con y sin MTP, comparando latencias a distintos tamanos de contexto.
- Prototipado de pipelines de inferencia en formato GGUF: el archivo Q8_0 sin modificar puede usarse en llama.cpp u otros runners GGUF para validar calidad antes de portar la carga a la tarjeta Tenstorrent.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, la build puede integrarse en productos comerciales sin obligaciones de atribucion mas alla de las del propio MIT, siempre que se respete la licencia Apache-2.0 subyacente de Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de rendimiento de inferencia en hardware Tenstorrent Blackhole p150 (una tarjeta, modo greedy, MTP activado):

| Metrica | Valor |
|---|---|
| Throughput de decodificacion a 7,4k de contexto | 40,8 tok/s |
| Throughput de decodificacion a 14,6k de contexto | 37,9 tok/s |
| Hardware | 1x Tenstorrent Blackhole p150 |
| Configuracion | Greedy, MTP activado |

## Requisitos de hardware

- VRAM/VRAM equivalente: el repo ocupa 19,8 GB, lo que corresponde a los tres artefactos (GGUF Q8_0, FTTW Bfp8 y MTP). Los pesos Q8_0 de un modelo de ~9,2B ocupan aproximadamente 9-10 GB; el formato Bfp8 en la tarjeta tiene un tamano similar.
- GPU/acelerador recomendado: Tenstorrent Blackhole p150, unico hardware para el que se publican los archivos `.fttw` y las metricas.
- Compatibilidad con GPU consumer: no se documenta en esta build; el GGUF Q8_0 podria ejecutarse en GPUs con >=10-12 GB de VRAM mediante llama.cpp, pero no hay datos de rendimiento publicados para ese caso.
- Opciones de despliegue: Moltra (https://github.com/dcherrera/Moltra) para Tenstorrent; llama.cpp u otros runners GGUF para el archivo Q8_0 sin modificar.
- Latencia y throughput: 40,8 tok/s a 7,4k de contexto y 37,9 tok/s a 14,6k en una p150 con MTP activado (greedy).

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la informacion proporcionada no incluye benchmarks del modelo base ni de alternativas. Como referencia estructural, se puede comparar con el propio modelo base y con otros modelos de ~9B en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Pantheon-TT | ~9,2B | No disponible | MIT | GGUF, FTTW | Build para Tenstorrent Blackhole p150 con MTP |
| ornith-ai/Ornith-1.5-9B (base) | ~9,2B | No disponible | MIT | No disponible | Modelo original sobre Qwen3.5 |
| ornith-ai/Ornith-1.5-9B-GGUF | ~9,2B | No disponible | MIT | GGUF | Fuente del Q8_0 incluido aqui |
| Modelos Qwen3.5 de ~9B | No disponible | No disponible | Apache-2.0 | No disponible | Familia base sobre la que se construye Ornith |

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base; deben consultarse en la ficha de `ornith-ai/Ornith-1.5-9B`.
- La longitud de contexto nativa no se indica; las mediciones solo cubren hasta 14,6k tokens, por lo que no hay evidencia publicada de comportamiento con contextos mayores.
- Los archivos `.fttw` y la cabeza MTP estan modificados respecto al original; la calidad de la decodificacion especulativa depende del afinado `ft_all2` realizado por TeamIDE y no se han publicado evaluaciones de aceptacion de tokens.
- La licencia MIT se aplica segun la model card original, pero el autor advierte de que los repositorios upstream no incluyen archivo LICENSE ni titular de copyright; conviene verificar el cumplimiento en entornos comerciales. El modelo base Qwen3.5 es Apache-2.0.
- El soporte de hardware esta restringido a Tenstorrent Blackhole p150 para los archivos FTTW; fuera de ese hardware solo es utilizable el GGUF Q8_0.
- No hay informacion sobre tool calling, agentes o capacidades multimodales en esta build; no asumir su disponibilidad sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamIDE/Ornith-1.5-9B-Pantheon-TT
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio Moltra (antes Pantheon): https://github.com/dcherrera/Moltra

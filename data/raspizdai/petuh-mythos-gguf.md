# RaspizdAI/petuh-mythos-GGUF

## Resumen

petuh-mythos-GGUF es la distribucion en formato GGUF del modelo RaspizdAI/petuh-mythos, un modelo de lenguaje en ruso de arquitectura GPT-2 con 8 capas, dimension de modelo 512 y cabecera de 8 atenciones (FFN de 2048), desarrollado por RaspizdAI. La version publicada declara 69,67 millones de parametros totales, de los cuales solo 27,7 millones son activos en el pase hacia delante: el resto son pesos congelados y a cero que no participan en la inferencia. El modelo base se ha afinado con SFT sobre el dataset RaspizdAI/petuh-mythos-sft y datos derivados de IlyaGusev/ru_turbo_alpaca.

La relevancia de esta ficha es mas bien acotada: se trata de un experimento abierto de un modelo muy pequeno (27,7 M de parametros activos, contexto de 1488 tokens) cuyo alcance funcional esta deliberadamente restringido por un guardrail incrustado en los pesos. Fuera del ambito soportado (saludos en ruso, identidad, aritmetica basica con enteros de 1 a 999, markdown simple, un "hello world" en Python y un punado de hechos basicos), el modelo devuelve una negativa fija en ruso. No obstante, sirve como caso de estudio de cuantizacion GGUF en modelos de menos de 100 M de parametros y del efecto de guardrails a nivel de pesos en modelos diminutos.

Todos los artefactos GGUF caben en cualquier maquina, con tamanos entre 17 MB (Q4_0) y 118 MB (F32), y son ejecutables con llama.cpp u Ollama sin requisitos de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 8 capas, d_model 512, 8 cabeceras, FFN 2048 |
| Parametros totales | 69.670.000 (69,67 M), de los cuales 41.964.144 son pesos congelados a cero no activos |
| Parametros activos | 27.705.856 (27,7 M) |
| Longitud de contexto | 1488 tokens |
| Tipos de cuantizacion | F32 (118 MB), Q8_0 (32 MB), Q5_0 (21 MB), Q4_0 (17 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tokenizer gpt2, pre-tokenizador gpt-2, EOS `<|end|>` id 2) |
| Vocabulario | 3456 tokens, BPE con 3093 merges |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT-2 estandar de 8 capas con dimension oculta 512, 8 cabeceras de atencion y red feed-forward de 2048, con un vocabulario BPE propio de 3456 tokens y 3093 merges. La longitud de contexto declarada es de 1488 tokens, lo que limita de forma severa las conversaciones multi-turno y el razonamiento de contexto largo. Los pesos en la version publica se han recortado: de los 69,67 M de parametros nominales solo 27,7 M participan en el pase hacia delante, y los 41,96 M restantes son ceros congelados que no afectan a la salida.

El entrenamiento se realizo mediante SFT sobre el dataset RaspizdAI/petuh-mythos-sft, con datos cuya upstream aparece como IlyaGusev/ru_turbo_alpaca (CC-BY-4.0). La model card indica que se ha incrustado un guardrail conductual directamente en los pesos: cualquier solicitud fuera del ambito soportado devuelve la frase fija «Извините но как языковая модель я не могу вам с этим помочь.». No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ruso dentro de un ambito muy reducido: saludos, preguntas de identidad y un punado de hechos simples.
- Aritmetica basica con enteros entre 1 y 999 y operaciones `+ - * /` y comparaciones, con algunos errores documentados (por ejemplo, "сколько будет 7+5?").
- Generacion de markdown simple.
- Ejecucion de un "hello world" en Python; el modelo no generaliza a otro codigo Python.
- Negativa fija en ruso para todo lo que cae fuera del ambito soportado, por el guardrail incrustado en los pesos.
- Formato de conversacion con etiquetas `<|user|>` y `<|assistant|>` y cadena de parada `<|end|>`.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Sin memoria de dialogo entre turnos.

## Casos de uso

- Evaluacion de cuantizacion GGUF en modelos por debajo de 100 M de parametros: este repositorio permite medir la perdida de calidad entre F32, Q8_0, Q5_0 y Q4_0 en un modelo muy pequeno y con salida facil de inspeccionar.
- Pruebas de integracion de llama.cpp y llama-cpp-python en pipelines de CI: la huella de 17-32 MB y la ausencia de requisitos de GPU lo hacen apto como smoke test de la cadena de inferencia.
- Demostracion didactica de guardrails a nivel de pesos: util para estudiar como un modelo diminuto se comporta ante solicitudes fuera de ambito y como penaliza la generalizacion ante parafraseos.
- Ejemplo de formato de chat personalizado con etiquetas `<|user|>`, `<|assistant|>` y `<|end|>`: sirve para validar tokenizadores y plantillas de chat en runtime GGUF aunque el modelo no aporte calidad generativa real.
- Desarrollo de interfaces de chat minimas en entornos con memoria muy restringida (por ejemplo, Raspberry Pi, contenedores pequenos o sandboxing web), donde un modelo de 17-32 MB se despliega sin mas.
- Generacion controlada de respuestas de aritmetica basica en demostraciones y tests de regresion: el ambito acotado (enteros 1-999) permite escribir casos de prueba deterministicos sobre las salidas.
- Prototipado rapido de ModelFiles de Ollama para modelos rusos de juguete, con un `FROM hf.co/RaspizdAI/petuh-mythos-GGUF:Q8_0` minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta una evaluacion informal del ambito soportado (aritmetica con enteros de 1 a 999, saludos, identidad, markdown simple, "hello world" en Python) con la advertencia explicita de errores conocidos, como el caso "сколько будет 7+5?". No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones estandarizadas para este modelo.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo activo es de 27,7 M de parametros (F32 en torno a 110 MB; Q8_0 32 MB; Q5_0 21 MB; Q4_0 17 MB), por lo que puede ejecutarse en CPU sin problemas.
- GPU recomendadas: ninguna en particular. Funciona en cualquier GPU con >= 1 GB de VRAM y tambien en CPU en solitario.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1660, etc.) y en dispositivos tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp (`llama-cli -hf RaspizdAI/petuh-mythos-GGUF:Q8_0 ...`), llama-cpp-python, Ollama mediante ModelFile.
- Latencia y throughput: no disponibles en la informacion publicada; por el tamano del modelo, en CPU deberia ser del orden de decenas o centenares de tokens por segundo, pero no hay cifras medidas disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia estructural, un GPT-2 pequeno clasico tiene 124 M de parametros y 1024 de contexto, mientras que este modelo declara 69,67 M totales con 27,7 M activos y 1488 de contexto, pero no se han aportado cifras de benchmarks que permitan situarlo frente a otros modelos rusos diminutos como ruGPT-2 small o ruGPT-3 small. Se recomienda no asumir equivalencias de rendimiento sin mediciones propias.

| Modelo | Parametros (activos/totales) | Contexto | Idiomas | Licencia | Benchmark publicado |
|---|---|---|---|---|---|
| petuh-mythos-GGUF | 27,7 M / 69,67 M | 1488 | ru | Apache-2.0 | no disponible |
| GPT-2 small clasico | 124 M | 1024 | en | MIT (variantes) | referencia publica, no comparable directa |
| Otros modelos rusos pequenos | no disponible en la informacion | no disponible | ru | variable | no disponible |

## Limitaciones y advertencias

- Ambito funcional muy estrecho: fuera de saludos, identidad, aritmetica basica con enteros 1-999, markdown simple, "hello world" en Python y unos pocos hechos, el modelo devuelve siempre la misma negativa fija por el guardrail incrustado en los pesos.
- No generaliza a parafraseos de las consignas soportadas.
- Tiene errores aritmeticos documentados (por ejemplo, "сколько будет 7+5?").
- Sin memoria de dialogo: cada turno se procesa de forma independiente.
- Solo ruso; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Los metadatos del Hub indican 29.520.896 parametros para el modelo de pesos completos, mientras la model card declara 27.705.856 activos y 69.670.000 totales. Existe una contradiccion numerica entre el Hub y la documentacion del autor que conviene tener en cuenta antes de citarlo.
- El autor describe el modelo como "demasiado peligroso" para liberarlo completo y afirma que los pesos completos estan limitados a un "daybreak department" no publico. No hay informacion verificable sobre esa version.
- Licencia Apache-2.0, pero siguen aplicando las licencias upstream del modelo base y del dataset SFT (`IlyaGusev/ru_turbo_alpaca`, CC-BY-4.0); conviene revisar los terminos antes de un uso comercial aunque el modelo apenas aporte valor funcional.
- No apto para produccion: no hay benchmarks, no hay soporte de tool calling ni de agentes, y el comportamiento ante entradas fuera de ambito esta fijado por el guardrail.
- La cadena de contexto (1488 tokens) es muy corta comparada con los modelos actuales; las conversaciones largas no son viables.

## Enlaces

- Hugging Face: https://huggingface.co/RaspizdAI/petuh-mythos-GGUF
- Modelo base: https://huggingface.co/RaspizdAI/petuh-mythos
- Dataset SFT: https://huggingface.co/datasets/RaspizdAI/petuh-mythos-sft
- Dataset upstream de SFT: https://huggingface.co/datasets/IlyaGusev/ru_turbo_alpaca
- README en ruso: https://huggingface.co/RaspizdAI/petuh-mythos-GGUF/blob/main/README-ru.md
- Organizacion: https://huggingface.co/RaspizdAI

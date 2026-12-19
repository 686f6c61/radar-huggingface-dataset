# Yurup/kaeru-models

## Resumen

Kaeru Models es una familia de tres modelos de lenguaje compactos (kaeru-large de 97,7 M de parametros, kaeru-medium de 55,9 M y kaeru-small de 33,6 M) desarrollados por Yurup para su uso dentro de Kaeru IME, un motor de conversion de entrada japones. Su tarea principal es la conversion kana-kanji sensible al contexto y la correccion ortografica y prediccion de entrada en ingles, un problema especifico de los metodos de entrada (IME) que los modelos de lenguaje generalistas no resuelven con la latencia y el coste adecuados.

La familia se distribuye exclusivamente en formato GGUF para `llama.cpp`, con cuatro niveles de cuantizacion por tamano (F16, Q8_0, Q5_K_M y Q4_K_M), lo que permite ejecutar la inferencia en CPU sin GPU dedicada. Los pesos estan derivados de Qwen3 segun las etiquetas del repositorio, y el modelo soporta japones e ingles de forma bilingue.

Su relevancia practica reside en el compromiso entre calidad y coste: kaeru-large en Q4_K_M ocupa 58,2 MiB y alcanza un 85,5 % de Top-1 en AJIMEE-Bench con una latencia mediana de 44,8 ms en CPU de 4 hilos, lo que lo hace viable como componente embebido en un IME de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (detalles de capas no disponibles) |
| Parametros totales | 97,7 M (kaeru-large); 55,9 M (kaeru-medium); 33,6 M (kaeru-small) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (12 ficheros en total, 4 por tamano) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento. Las etiquetas del repositorio indican que los pesos derivan de Qwen3, lo que sugiere una arquitectura transformer con atencion por query/key/value agrupada, pero no se especifican numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

El diseno funcional si esta descrito: el modelo recibe texto de entrada en kana o en ingles junto con contexto circundante y produce la conversion kana-kanji o la correccion/prediccion correspondiente. La evaluacion se realiza en dos regimenes, decodificacion greedy sin restricciones de diccionario (`raw-greedy`) y busqueda beam con diccionario de restricciones de lectura (`beam`), lo que indica que el modelo se integra en un pipeline de decodificacion restringida propio del IME.

## Capacidades

- Conversion kana-kanji sensible al contexto previo y posterior de la frase.
- Correccion ortografica de texto en ingles.
- Prediccion de entrada en ingles.
- Procesamiento bilingue japones-ingles.
- Integracion en pipelines de decodificacion restringida por diccionario (modo beam del IME).
- Ejecucion en CPU mediante `llama.cpp` con pesos GGUF cuantizados.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Motor de conversion de un IME de escritorio: el modelo transforma la lectura en kana en kanji usando el contexto de la frase, con latencias de 15 a 88 ms segun tamano y cuantizacion en CPU de 4 hilos, compatible con la respuesta interactiva que exige la escritura.
- IME en equipos sin GPU: kaeru-small en Q4_K_M ocupa 21,2 MiB y responde en 15,2 ms de mediana, lo que permite desplegarlo en portatiles modestos o entornos de escritorio virtualizados.
- Correccion ortografica en ingles dentro de editores y formularios web: el modelo puede recibir la palabra o frase en curso y devolver la version corregida, con la ventaja de un peso de 21 a 58 MiB que cabe en cualquier cliente.
- Prediccion de siguiente palabra en barras de busqueda o campos de texto: al ser bilingue y ligero, puede ejecutarse en el cliente sin enviar pulsaciones a un servidor, lo que reduce la exposicion de datos del usuario.
- Servicio de conversion para aplicaciones de terceros: mediante un servidor `llama.cpp` o un endpoint compatible, se puede ofrecer conversion kana-kanji a editores y plataformas que no quieran integrar el motor completo.
- Evaluacion comparativa de decodificacion restringida: el modelo sirve como referencia reproducible en investigacion sobre IME, ya que el repositorio publica los 12 ficheros cuantizados y los scripts de evaluacion en GitHub.
- Prototipado de teclados y metodos de entrada para japones en dispositivos embebidos: el tamano minimo de 21,2 MiB y la ausencia de dependencia de GPU facilitan la integracion en firmware con recursos limitados.

## Benchmarks y rendimiento

Resultados en AJIMEE-Bench (200 preguntas) con decodificacion greedy sin diccionario (`raw-greedy`), medidos en CPU Core i5-12600 con 4 hilos:

| Modelo | Cuantizacion | Tamano | Top-1 | MinCER | Largo (>25) | p50 (4T) |
|---|---|---:|---:|---:|---:|---:|
| kaeru-large (97,7 M) | F16 | 186,9 MiB | 87,5 % | 1,20 % | 80,0 % | 88,0 ms |
| kaeru-large (97,7 M) | Q8_0 | 99,6 MiB | 87,5 % | 1,20 % | 80,0 % | 60,5 ms |
| kaeru-large (97,7 M) | Q5_K_M | 67,3 MiB | 85,5 % | 1,47 % | 77,7 % | 50,9 ms |
| kaeru-large (97,7 M) | Q4_K_M | 58,2 MiB | 85,5 % | 1,56 % | 77,7 % | 44,8 ms |
| kaeru-medium (55,9 M) | F16 | 107,0 MiB | 80,5 % | 2,54 % | 70,6 % | 48,9 ms |
| kaeru-medium (55,9 M) | Q8_0 | 57,1 MiB | 80,5 % | 2,59 % | 70,6 % | 49,0 ms |
| kaeru-medium (55,9 M) | Q5_K_M | 39,3 MiB | 80,5 % | 2,57 % | 71,8 % | 41,9 ms |
| kaeru-medium (55,9 M) | Q4_K_M | 34,7 MiB | 78,0 % | 2,83 % | 68,2 % | 27,3 ms |
| kaeru-small (33,6 M) | F16 | 64,5 MiB | 73,0 % | 3,88 % | 65,9 % | 30,2 ms |
| kaeru-small (33,6 M) | Q8_0 | 34,5 MiB | 71,5 % | 4,17 % | 63,5 % | 19,1 ms |
| kaeru-small (33,6 M) | Q5_K_M | 23,9 MiB | 73,5 % | 3,95 % | 67,1 % | 17,9 ms |
| kaeru-small (33,6 M) | Q4_K_M | 21,2 MiB | 71,0 % | 4,27 % | 65,9 % | 15,2 ms |

Referencias incluidas en la model card (valores publicados por sus autores o medidos por Yurup):

| Modelo de referencia | Cuantizacion | Top-1 | MinCER |
|---|---|---:|---:|
| sweet-zenz-v1.2-small (~90,5 M) | BF16 oficial | 89,0 % | 1,59 % |
| sweet-zenz-v1.2-small (~90,5 M) | Q8_0 oficial | 88,5 % | 1,60 % |
| sweet-zenz-v1.2-small (~90,5 M) | Q5_K_M oficial | 86,0 % | 1,89 % |
| zenz-v3.2-small (~95,1 M) | Q5_K_M (medicion propia) | 85,5 % | 2,57 % |
| zenz-v3.1-small (~90 M) | BF16 (segun sweet-zenz) | 87,0 % | 1,58 % |
| sweet-zenz-v1.2-xsmall (~22,5 M) | BF16 oficial | 72,5 % | 4,05 % |
| sweet-zenz-v1.2-xsmall (~22,5 M) | Q5_K_M oficial | 71,5 % | 4,30 % |
| zenz-v3.2-xsmall (~25,6 M) | Q5_K_M (medicion propia) | 69,0 % | 8,37 % |
| zenz-v3.1-xsmall (~23 M) | Q5_K_M (segun sweet-zenz) | 68,5 % | no disponible |

Nota de la model card: los valores de sweet-zenz y zenz-v3.1 provienen de sus distribuidores y pueden haberse medido en entornos distintos; los de zenz-v3.2 son mediciones propias en modo greedy sin restricciones, donde algunos casos no emiten token de fin y generan texto largo, lo que eleva el MinCER sin afectar al Top-1.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En CPU, el consumo de memoria es aproximadamente el tamano del fichero GGUF mas el contexto: de 21,2 MiB (kaeru-small Q4_K_M) a 186,9 MiB (kaeru-large F16).
- GPU recomendadas: no aplica; cualquier GPU con `llama.cpp` puede ejecutarlo, pero el modelo esta disenado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el limite practico es la memoria RAM disponible para el contexto.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), servidor `llama.cpp` con endpoint compatible con la API de OpenAI, y cualquier runtime que consuma GGUF.
- Latencia y throughput: en Core i5-12600 con 4 hilos, la mediana por consulta en AJIMEE-Bench va de 15,2 ms (kaeru-small Q4_K_M) a 88,0 ms (kaeru-large F16). No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 AJIMEE (greedy) | MinCER | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| kaeru-large Q8_0 | 97,7 M | 87,5 % | 1,20 % | CC-BY-SA-4.0 | GGUF en Hugging Face |
| kaeru-large Q4_K_M | 97,7 M | 85,5 % | 1,56 % | CC-BY-SA-4.0 | GGUF en Hugging Face |
| sweet-zenz-v1.2-small Q8_0 | ~90,5 M | 88,5 % | 1,60 % | no disponible | GGUF en Hugging Face |
| zenz-v3.2-small Q5_K_M | ~95,1 M | 85,5 % | 2,57 % | no disponible | GGUF en Hugging Face |
| kaeru-small Q4_K_M | 33,6 M | 71,0 % | 4,27 % | CC-BY-SA-4.0 | GGUF en Hugging Face |
| sweet-zenz-v1.2-xsmall Q5_K_M | ~22,5 M | 71,5 % | 4,30 % | no disponible | GGUF en Hugging Face |

kaeru-large en Q8_0 iguala en Top-1 a zenz-v3.2-small en Q5_K_M con un MinCER menor, y queda a 1,5 puntos de sweet-zenz-v1.2-small en Q8_0 con un MinCER ligeramente mejor. En el tramo pequeno, kaeru-small Q4_K_M ofrece un Top-1 y un MinCER muy proximos a sweet-zenz-v1.2-xsmall Q5_K_M con un fichero de 21,2 MiB frente a 17,6 MiB.

## Limitaciones y advertencias

- El modelo esta especializado en conversion kana-kanji y correccion en ingles; no es un modelo de proposito general y no debe usarse para generacion de texto libre, codigo o razonamiento.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de robustez fuera de AJIMEE-Bench.
- No se especifica la longitud de contexto soportada, por lo que el uso con frases muy largas requiere validacion propia.
- En modo greedy sin diccionario de restricciones, algunos casos no emiten token de fin y generan texto largo, lo que degrada el MinCER; en produccion conviene usar decodificacion restringida.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero exige atribucion y compartir las obras derivadas bajo la misma licencia; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- El repositorio tiene un historial muy reciente y pocas descargas (730) y likes (1); no hay evidencia de uso en produccion a gran escala.
- No se documentan capacidades de tool calling, agentes ni multilingue mas alla de japones e ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yurup/kaeru-models
- Proyecto Kaeru IME en GitHub: https://github.com/yuru-lab/kaeru-ime
- Benchmarks detallados: https://github.com/yuru-lab/kaeru-ime/blob/main/docs/BENCHMARKS.md
- AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Referencia sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf
- Referencia sweet-zenz-v1.2-xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-xsmall-gguf
- Referencia zenz-v3.2-small: https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- Referencia zenz-v3.2-xsmall: https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall-gguf

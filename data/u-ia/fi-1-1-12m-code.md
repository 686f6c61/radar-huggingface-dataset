# U-IA/fi-1.1-12m-code

## Resumen

Fi 1.1 12M code es un modelo de generacion de codigo de la familia Fi 1.1 desarrollado por U-IA, orientado especificamente a completar codigo Python y responder peticiones breves de codigo en portugues e ingles. Se trata de un modelo deliberadamente minusculo: aproximadamente 12 millones de parametros "que piensan" (6,6 M de red neuronal mas 5,0 M de tabla de n-gramas), con un total de 16,2 millones de parametros contando embeddings, lo que le permite ejecutarse en la CPU de cualquier ordenador.

El modelo emplea una arquitectura transformer con atencion local por ventanas (256, 512 y 1024 tokens) y capas globales cada 4, contexto de 2048 tokens, vocabulario BPE propio de 12.000 tokens (Python y portugues), RoPE, QK-norm, ReLU² y softcap. Ademas incorpora una tabla de n-gramas de 2 y 3-gramas consultada por hash. Su relevancia radica en ser un caso extremo de modelo de codigo de escala reducida, util para experimentacion, prototipado en entornos sin GPU y estudio de arquitecturas hibridas red + n-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion local por ventanas (256, 512, 1024) y capas globales cada 4, mas tabla de n-gramas (2 y 3-gramas) consultada por hash; RoPE, QK-norm, ReLU², softcap |
| Parametros totales | 16.208.974 (16,2 M): 6,6 M de red, 5,0 M de tabla de n-gramas, 4,6 M de embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; no se documentan cuantizaciones especificas) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red consta de 18 capas con dimension d=256, 4 cabezas de consulta y 1 de clave/valor, y FFN de 384. La atencion es local por ventanas de 256, 512 y 1024 tokens, con capas globales intercaladas cada 4. El vocabulario es un BPE propio de 12.000 tokens (Python + portugues), con embeddings de 12.000 x 256 amarrados con la salida, mas 2 "value embeddings". A esto se suma una tabla de n-gramas de 2 y 3-gramas por hash de 78.000 filas x 64, solo de consulta. El codigo del modelo (`model_vcode.py`, que usa `model_fi11.py` y `model_m3.py`) y la generacion con cache (`gera_vcode.py`) estan en el repositorio.

El entrenamiento se dividio en dos etapas: preentrenamiento con 280 M tokens (codigo Python con docstring, peticion → codigo, web en portugues; 17 minutos en una A100, ~0,07 USD) y ajuste final con 16 M tokens nunca vistos (codigo nuevo para completar, peticion → codigo en ingles, peticiones cortas en portugues con respuesta en codigo, identidad; 15 minutos en una RX 7600). El ajuste final corrigio un defecto de la version anterior que rechazaba peticiones en portugues (0 rechazos en 25 peticiones reales frente a 11 antes). Los datos se filtraron contra HumanEval y MBPP para evitar contaminacion (10 palabras seguidas iguales a un test = documento descartado).

## Capacidades

- Autocompletado de codigo Python: dada una firma o docstring, completa la funcion y se detiene al comenzar otra `def`/`class`.
- Generacion de codigo a partir de peticiones breves en portugues e ingles mediante el formato `<|user|>PEDIDO\n<|bot|>` hasta `<|fim|>`.
- Funciones cortas y comunes: inversion de cadenas, palindromos, suma de listas.
- Soporte de docstrings en ingles (mejora el autocompletado).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada a portugues e ingles, con mejor rendimiento cuando los nombres de funcion y docstrings estan en ingles.

## Casos de uso

- Autocompletado en editores ligeros y entornos sin GPU: el modelo cabe en CPU y completa funciones Python sencillas a partir de la firma, util para prototipos o entornos educativos con recursos minimos.
- Generacion de snippets en notebooks de investigacion: para peticiones cortas en portugues o ingles que requieran funciones de una o dos lineas (invertir cadenas, comprobar palindromos, sumar listas).
- Pruebas de infraestructura de inferencia: al ser tan pequeno (0,1 GB), sirve para validar pipelines de despliegue, tokenizacion y generacion con cache antes de pasar a modelos mayores.
- Investigacion sobre arquitecturas hibridas red + n-gramas: el modelo expone una implementacion concreta de tabla de n-gramas consultada por hash que puede reproducirse y analizarse.
- Educacion en modelos de lenguaje: permite mostrar en un aula el funcionamiento de un transformer con atencion local, RoPE, QK-norm y decodificacion con temperatura/top-k/top-p sin necesidad de hardware especializado.
- Generacion de ejemplos sinteticos de codigo Python simple: para construir datasets de funciones triviales con docstrings, siempre con revision posterior.

## Benchmarks y rendimiento

Resultados medidos por el autor en HumanEval (164 problemas, pass@1) y MBPP (500 problemas, pass@1), con la misma semilla:

| Configuracion | HumanEval (164) | MBPP (500) |
|---|---|---|
| Guloso (siempre el mas probable) | 3,0% | 2,0% |
| Temperatura 0,2 + top-k 40 + top-p 0,95 | 3,7% | 2,0% |
| Temperatura 0,4 + top-k 40 + top-p 0,95 | 3,0% | 2,0% |

Configuracion recomendada: temperatura 0,2, top-k 40, top-p 0,95, penalidad de repeticion 1,1 y maximo de 200 tokens. Una repeticion con otra semilla a temperatura 0,2 dio 3,0% / 2,2%; las diferencias son de una pregunta, por lo que 0,2 y guloso empatan.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo (0,1 GB en safetensors) cabe en memoria RAM y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; el autor menciona entrenamiento en A100 (preentrenamiento) y RX 7600 (ajuste final), pero la inferencia esta pensada para CPU.
- Cabe en cualquier GPU de consumo y en CPU de cualquier ordenador.
- Opciones de despliegue: el repositorio incluye `exemplo.py` y `gera_vcode.py` con generacion y cache; requiere `torch`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros "que piensan" | HumanEval (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny_starcoder_py | ~120 M | 9,1% (continuando el codigo) | no disponible en la informacion | Hugging Face |
| Fi 1.1 12M code | ~12 M | 3,7% | Apache 2.0 | Hugging Face |

tiny_starcoder_py es aproximadamente 10 veces mayor y notablemente mejor en codigo; Fi 1.1 12M code esta pensado para experimentar y completar cosas muy simples.

## Limitaciones y advertencias

- Logica debil: acierta funciones como invertir cadenas, palindromos y sumar listas, pero falla en muchas funciones de 3 o mas pasos (por ejemplo, una funcion `power` que multiplica en lugar de elevar).
- Inventa nombres y docstrings que no coinciden con el codigo.
- Las peticiones largas o fuera de Python (JavaScript, SQL, explicar conceptos) se convierten en una funcion Python cualquiera.
- Puede repetir lineas; se recomienda penalidad de repeticion y el corte del script de ejemplo.
- A veces indenta con tabulador.
- No ejecuta codigo ni verifica lo que escribe.
- El autor advierte explicitamente de que "no es un asistente de programacion confiable".
- Contexto limitado a 2048 tokens.
- Riesgo de alucinacion alto en nombres de funciones y APIs.
- Uso comercial permitido por la licencia Apache 2.0, pero los datos de entrenamiento provienen de codigo publico de GitHub con licencias variadas, lo que introduce incertidumbre sobre la procedencia de algunos fragmentos.

## Enlaces

- Hugging Face: https://huggingface.co/U-IA/fi-1.1-12m-code
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

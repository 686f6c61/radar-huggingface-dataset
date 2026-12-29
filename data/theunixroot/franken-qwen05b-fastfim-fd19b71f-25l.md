# Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L

## Resumen

`franken-qwen05b-fastfim-fd19b71f-25L` es un modelo de lenguaje de 0,5B de parámetros desarrollado por Theunixroot mediante un proceso de fusión evolutiva con gradiente cero (frankenmerge) a partir de dos modelos base: `Qwen/Qwen2.5-0.5B-Instruct` y `Qwen/Qwen2.5-Coder-0.5B-Instruct`. El resultado es un checkpoint de 25 capas orientado a autocompletado de código mediante FIM (fill-in-the-middle) y a inferencia local con requisitos de hardware muy reducidos.

El modelo resuelve el problema de disponer de un autocompletador de código especializado que quepa y funcione con baja latencia en GPU de gama de entrada (el autor lo valida en una GTX 1050 de 2 GB, arquitectura `sm_61`), manteniendo también capacidades conversacionales heredadas del modelo Instruct. Según las mediciones del autor, mejora a `Qwen2.5-Coder-0.5B-Instruct` en el conjunto de evaluación blind G3 FIM (9/18 frente a 8/18) y en el total G3 (43,2 % frente a 36,4 %).

Es relevante ahora porque se distribuye en el mismo repositorio en `safetensors` BF16 (para `transformers`) y en tres variantes GGUF (BF16, Q8_0 y Q4_K_M) listas para `llama.cpp`, LM Studio, Ollama y Continue.dev, lo que simplifica su integración en asistentes de editor y entornos de despliegue en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2 (25 capas lineales con fusión de capas e inclusión de un paso repetido) |
| Parámetros totales | 508.945.152 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de `llama-server` usa `-c 4096`) |
| Tipos de cuantización | BF16 (`safetensors` y GGUF), Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión evolutiva con gradiente cero (zero-gradient evolutionary frankenmerge) entre dos checkpoints de 24 capas (`Qwen2.5-0.5B-Instruct` y `Qwen2.5-Coder-0.5B-Instruct`) que da lugar a una pila de 25 pasos con `protected=[0, 1, 23]`. La disección por capas del genoma indica 21 capas puras del modelo Coder, ninguna capa pura del modelo Instruct, 4 fusiones lineales de tipo `LINEAR(Instruct, Coder, t=0.778)` en las capas L18–L21 (22,2 % Instruct + 77,8 % Coder) y un paso repetido (`loop_1` en `step[9]`). Además, una subcapa podada queda fijada a cero: `step[19].alpha_mlp=0.0` en `down_proj`. La definición completa se conserva en `genome.json` dentro del propio repositorio, con identificador de genoma `fd19b71f449c701d`.

No se detalla en la información disponible ningún entrenamiento adicional con datos nuevos, ni procesos RLHF o DPO posteriores a la fusión: el proceso es exclusivamente de combinación evolutiva de pesos de los modelos base. Tampoco se especifican el número de tokens de entrenamiento de los modelos originales ni la composición de sus datasets.

## Capacidades

- Autocompletado de código con formato FIM mediante los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generación de código en modo greedy determinista: el benchmark del autor se ejecuta con `temp=0`.
- Generación de texto conversacional básico, heredada de `Qwen2.5-0.5B-Instruct`.
- Manejo parcial de salida JSON estricta (3/12 en G3 JSON, 12/26 en Evo JSON), con fallos documentados por aparición de fences de Markdown.
- Razonamiento formal limitado: 7/14 en G3 Formal y 8/22 en Evo Formal.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Idiomas: no disponibles.

## Casos de uso

- Autocompletado en el editor con Continue.dev: configurar el modelo GGUF Q8_0 en `llama-server` y apuntar la sección `tabAutocompleteModel` a `http://127.0.0.1:8080/v1` con la plantilla FIM indicada en la model card. El modelo rinde a 81,64 tok/s en una GTX 1050 y supera al Coder base en el conjunto FIM ciego.
- Asistentes de código en equipos sin GPU dedicada adecuada: la variante Q8_0 ocupa 521,59 MiB y Q4_K_M 389,76 MiB, por lo que puede ejecutarse en GPU Pascal de 2 GB, portátiles modestos o incluso CPU con `llama.cpp`.
- Generación de código de relleno en pipelines de edición automática: utilizado como motor de "middle filling" entre un prefijo y un sufijo ya definidos, útil en tareas de reparación de fragmentos o expansión de esqueletos de funciones.
- Prototipado e investigación sobre fusiones de modelos: el repositorio incluye `genome.json` con la receta exacta y el código de `TheUnixRoot/franken-evo`, lo que permite reproducir o mutar la topología para estudiar el efecto de la fusión a escala 0,5B.
- Evaluación local de calidad FIM antes de escalar a modelos mayores: permite validar prompts, plantillas FIM y criterios de aceptación con un modelo pequeño, determinista y de coste cero.
- Despliegue en entornos de borde o aislados sin salida a Internet: al estar todo empaquetado en GGUF y correr en `llama.cpp`, es apto para estaciones de trabajo con conectividad restringida que requieran autocompletado sin dependencia de servicios en la nube.
- Generación de JSON en tareas simples: aunque el modelo falla en JSON estricto en varios casos (3/12 en G3 JSON), puede usarse en escenarios tolerantes a formato o combinado con limpieza posterior; el autor recomienda para JSON estricto el modelo hermano `Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L`.

## Benchmarks y rendimiento

Los datos publicados por el autor provienen de un conjunto de evaluación local con decodificación greedy (`temp=0`), compuesto por el conjunto de evolución (`N=84`) y un conjunto ciego G3 (`N=44`). En `N=44`, cada caso equivale a 2,27 puntos.

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 Blind (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) | Gap Evo→G3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen2.5-0.5B-Instruct` | 24 | 30/84 (35,7 %) | 0/36 (0,0 %) | 19/26 (73,1 %) | 11/22 (50,0 %) | 17/44 (38,6 %) | 2/18 (11,1 %) | 9/12 (75,0 %) | 6/14 (42,9 %) | +2,9 pts |
| `Qwen2.5-Coder-0.5B-Instruct` | 24 | 33/84 (39,3 %) | 23/36 (63,9 %) | 0/26 (0,0 %) | 10/22 (45,5 %) | 16/44 (36,4 %) | 8/18 (44,4 %) | 0/12 (0,0 %) | 8/14 (57,1 %) | -2,9 pts |
| Este modelo (`fd19b71f449c701d`) | 25 | 34/84 (40,5 %) | 14/36 (38,9 %) | 12/26 (46,2 %) | 8/22 (36,4 %) | 19/44 (43,2 %) | 9/18 (50,0 %) | 3/12 (25,0 %) | 7/14 (50,0 %) | +2,7 pts |

Métricas de rendimiento adicionales del autor en `llama.cpp` sobre GTX 1050 (`sm_61`):

| Variante | Tamaño (MiB) | pp512 (tok/s) | tg128 (tok/s) | Smoke FIM (`fibonacci`) | Smoke JSON estricto |
|---|---:|---:|---:|---|---|
| Q8_0 | 521,59 | 2845,88 ± 26,01 | 81,64 ± 0,40 | PASS | FAIL (`markdown_fence_forbidden`) |
| Q4_K_M | 389,76 | 2591,59 ± 22,69 | 102,65 ± 0,31 | FAIL (`AssertionError`, `range(2, n)`) | FAIL (`markdown_fence_forbidden`) |

Comparación de velocidad frente al modelo híbrido de 30L: 1,14× en `tg128` (81,64 vs 71,48 tok/s en Q8_0; 102,65 vs 90,34 tok/s en Q4_K_M) y 1,19× en `pp512`. En el modelo virtual (`VirtualFrankenModel`) la omisión de `step[19].alpha_mlp=0.0` supone 18,9 tok/s frente a 12,7 tok/s (1,49×), pero en `llama.cpp` estándar la `down_proj` puesta a cero se sigue ejecutando, por lo que la ganancia real es menor.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB con Q8_0 (521,59 MiB de pesos) y entorno a 0,5 GB con Q4_K_M (389,76 MiB); en BF16 (`model.safetensors` de 970,77 MiB) se acerca a 1 GB más el espacio de contexto.
- GPU validadas por el autor: NVIDIA GTX 1050 de 2 GB (`sm_61`) con `llama.cpp` y `-ngl 99`. Para la variante GGUF BF16, el autor indica que es apta para Ampere o superior (no se ejecutó en Pascal `sm_61`).
- GPUs recomendadas adicionales: no disponibles en la información proporcionada; por tamaño, cualquier GPU con 2 GB de VRAM o más debería poder alojar las variantes cuantizadas.
- Cabe en GPU de consumo: sí, en Q8_0 y Q4_K_M dentro de 1 GB de VRAM, incluyendo GPU Pascal de gama de entrada.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama y Continue.dev mediante GGUF; `transformers` en BF16 con `trust_remote_code=False`; etiquetas de compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput observados en GTX 1050: `tg128` de 81,64 tok/s con Q8_0 y 102,65 tok/s con Q4_K_M; `pp512` de 2845,88 tok/s y 2591,59 tok/s respectivamente. La latencia por token individual en el cliente no se detalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Licencia | Formato | FIM G3 (18) | G3 total (44) | Notas |
|---|---:|---:|---|---|---:|---:|---|
| Este modelo | 508,9 M | 25 | Apache 2.0 | safetensors + GGUF | 9/18 (50,0 %) | 19/44 (43,2 %) | Fusión evolutiva, Q8_0 recomendado para FIM |
| `Qwen2.5-Coder-0.5B-Instruct` | 0,5B | 24 | Apache 2.0 | safetensors, GGUF | 8/18 (44,4 %) | 16/44 (36,4 %) | Mejor Evo FIM (23/36) y G3 Formal (8/14), peor JSON (0/12) |
| `Qwen2.5-0.5B-Instruct` | 0,5B | 24 | Apache 2.0 | safetensors, GGUF | 2/18 (11,1 %) | 17/44 (38,6 %) | Mejor G3 JSON (9/12), peor en FIM |
| `Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L` | 0,5B (base) sobre 30 pasos | 30 | Apache 2.0 | safetensors + GGUF | no en tabla | no en tabla | Modelo hermano; recomendado por el autor para JSON estricto; tg128 71,48 tok/s en Q8_0 |

## Limitaciones y advertencias

- Escala de 0,5B: el autor advierte que la escala es pequeña y que el benchmark es finito, por lo que los resultados no deben extrapolarse a tareas complejas de codificación.
- Regresión de cuantización: en Q4_K_M, el test `fibonacci` falla con un error off-by-one (`range(2, n)`); el autor recomienda Q8_0 para autocompletado.
- Falla en JSON estricto: ambas cuantizaciones fallan (`markdown_fence_forbidden`) al generar JSON; para salida JSON sin fences se propone el híbrido de 30L.
- Rendimiento en fusión: la fusión obtenida no supera al Coder base en Evo FIM (14/36 frente a 23/36) ni en G3 Formal (7/14 frente a 8/14), por lo que solo conviene si se prioriza FIM ciego y velocidad en hardware reducido.
- La nota de velocidad honesta del autor matiza que la ganancia real frente al híbrido de 30L en `llama.cpp` estándar es de 1,14×–1,19×, no el 1,49× del modelo virtual, porque la `down_proj` a cero se sigue ejecutando.
- Riesgo de alucinación: no se documenta una evaluación específica de tasa de alucinación; el modelo se ha validado con tests deterministas (smoke FIM y JSON) sobre un conjunto finito.
- Idiomas soportados: no disponibles en la información; los benchmarks están orientados a código y las pruebas en castellano no se mencionan.
- Licencia: Apache 2.0, permitiendo uso comercial, siempre que se cumplan las condiciones de atribución y avisos que marque la licencia; ambos modelos base también son Apache 2.0.
- El procesado de FIM depende de plantillas concretas (`fim_prefix`, `fim_suffix`, `fim_middle`); un cliente que no inyecte esos tokens tendrá peor calidad en autocompletado.

## Enlaces

- Hugging Face: https://huggingface.co/Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L
- Repositorio de código y genoma reproducible: https://github.com/TheUnixRoot/franken-evo
- Modelo hermano híbrido FIM+JSON: https://huggingface.co/Theunixroot/Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Coder: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct

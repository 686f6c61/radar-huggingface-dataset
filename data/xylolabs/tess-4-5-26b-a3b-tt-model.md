# Xylolabs/Tess-4.5-26B-A3B-tt-model

## Resumen

Tess-4.5-26B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de lenguaje Tess-4.5-26B-A3B, desarrollado por migtissera, sobre hardware Tenstorrent Blackhole. No se trata de un modelo nuevo entrenado desde cero: es un bundle de inferencia (scripts, manifiesto y configuración) que acompaña a unos pesos cuantizados en bfp4 cargados desde el repositorio Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix.

El modelo base es un MoE de 26.000 millones de parámetros totales con 3.000 millones activos, orientado a generación de texto, y el bundle lo expone mediante un servidor HTTP compatible con la API de OpenAI usando los proyectos tensix-runner y tensix-kernels sobre ttnn 0.83.0. La relevancia actual es la portabilidad de modelos MoE de gran tamaño a aceleradores Tenstorrent con cuantización de 4 bits (bfp4) y un consumo medido de 43,1 W durante la generación.

La ficha debe leerse con cautela: el propio autor advierte en la model card que este bundle concreto no debe servirse todavía porque la versión fijada de tensix-runner intercambia las matrices gate y up de cada experto, provocando respuestas repetitivas, y que las instrucciones de arranque se repondrán cuando exista un bundle corregido que pase una prueba en chip.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, según el modelo base Tess-4.5-26B-A3B; 40 capas y bucle de decodificación de 4 iteraciones |
| Parámetros totales | 26B (modelo base) |
| Parámetros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | 1280 tokens en el servidor de este bundle (`max_model_len = 1280`) |
| Tipos de cuantización | bfp4 (block floating point de 4 bits); pesos en `bfp4/` de 52,16 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle y pesos del modelo base) |
| Formato de pesos | Pesos Tenstorrent Tensix cargados desde Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix (commit `2b944e84baa8`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos con 26B parámetros totales y 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. El bundle de Xylolabs describe un grafo de decodificación de 40 capas con un bucle de 4 iteraciones sobre los expertos y emplea un búfer de trazas en dispositivo de 256 MiB para dicho grafo.

No se proporciona información en la documentación disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones de entrenamiento específicas más allá de la propia arquitectura MoE y de la cuantización posterior a bfp4 para Tenstorrent.

## Capacidades

- Generación de texto en modo chat mediante un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling y de resultados de herramienta: según el changelog del 27 de diciembre de 2026, el bundle reconoce llamadas a herramientas, devuelve los resultados en el formato propio del modelo, conserva las etiquetas de herramienta en las respuestas y emite errores claros ante peticiones mal formadas.
- Inferencia de un solo usuario concurrente (`max_num_seqs = 1`).
- Capacidad multilingüe: no disponible.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información documentada.
- Ejecución sobre un único chip Tenstorrent Blackhole P150 con ttnn 0.83.0.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un MoE de 26B en una sola tarjeta Blackhole P150 con pesos bfp4, útil para entornos que quieren evaluar aceleradores alternativos a GPU con un presupuesto energético bajo (43,1 W medidos).
- Integración con clientes compatibles con OpenAI: al exponer una API HTTP con el formato de OpenAI, cualquier SDK o framework que apunte a esa interfaz puede enviar peticiones de generación de texto sin adaptadores propios.
- Pruebas de agentes con llamadas a herramientas: el soporte de tool calling y el tratamiento de resultados en formato propio permiten experimentar con flujos de un solo paso de herramienta, siempre respetando el límite de `max_num_seqs = 1`.
- Evaluación de calidad de cuantización bfp4: el repositorio de pesos publica datos de divergencia KL y precisión de comprobación de respuestas, por lo que el bundle sirve para reproducir esas medidas en local y compararlas con el modelo en precisión superior.
- Benchmarking de latencia en Tenstorrent: el perfil `p150` con ISL 512 y OSL 128 permite reproducir las cifras publicadas (TTFT 121904,8, 4,2 tokens/s de prefill y 4,83 tokens/s de generación) en un QuietBox 2.
- Experimentación en entornos de investigación sin GPU: para grupos que dispongan de hardware Blackhole y quieran probar atención y mezcla de expertos con contexto reducido en tareas de generación corta.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor para el perfil `p150` en un QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 121904,8 | 4,2 | 4,83 | 43,1 | 8,694 | 1 chip, bfp4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite al repositorio Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix para ver la divergencia KL y la precisión de comprobación de respuestas.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole P150, integrado en un QuietBox 2 (4x Blackhole `p300c`). El bundle está pensado para ejecutarse en un único chip.
- Pesos: 52,16 GB en formato bfp4, alojados en el repositorio Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix (commit `2b944e84baa8`).
- Memoria de dispositivo adicional: búfer de trazas de 256 MiB para el grafo de decodificación MoE.
- Consumo medido: 43,1 W en generación con el perfil p150.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; este bundle está empaquetado específicamente para Tenstorrent y no documenta rutas de ejecución en GPU.
- Opciones de despliegue: servidor HTTP compatible con OpenAI mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, pese a que la etiqueta `vllm` aparece en los metadatos del repositorio.
- Latencia y rendimiento: TTFT de 121904,8 ms y 4,83 tokens/s de generación con ISL 512 y OSL 128 en un solo usuario; el primer arranque empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt.
- Restricción de concurrencia: `max_num_seqs = 1` y `max_model_len = 1280`.

## Comparativa con modelos similares

No se dispone de datos de comparación publicados para este bundle. La alternativa natural es el propio modelo base en su formato original:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-tt-model (este bundle) | 26B totales, 3B activos (modelo base) | 1280 tokens en el servidor del bundle | 4,83 tokens/s tg, TTFT 121904,8 ms, 43,1 W en Blackhole P150 | Apache-2.0 | Hugging Face (Xylolabs) |
| migtissera/Tess-4.5-26B-A3B (modelo base) | 26B totales, 3B activos | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (migtissera) |
| Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix (pesos) | 26B totales, 3B activos | No disponible | Incluye divergencia KL y precisión de comprobación de respuestas (no tabuladas aquí) | Apache-2.0 | Hugging Face (Xylolabs) |

Otros modelos MoE de tamaño comparable: no disponible en la información proporcionada.

## Limitaciones y advertencias

- **Estado no operativo del bundle**: la model card indica explícitamente que no se sirva todavía, porque la versión fijada de tensix-runner intercambia las matrices gate y up de cada experto y las respuestas repiten una misma frase. Las instrucciones de arranque se republicarán cuando un bundle corregido pase una prueba en chip.
- **Concurrencia mínima**: el servidor admite una sola petición simultánea (`max_num_seqs = 1`), lo que lo descarta para cargas de producción con múltiples usuarios.
- **Ventana de contexto corta**: `max_model_len = 1280` tokens, muy por debajo de los contextos habituales en modelos de este tamaño; limita tareas de documento largo y conversaciones extensas.
- **Rendimiento bajo**: 4,83 tokens/s de generación y un TTFT superior a dos minutos con ISL 512, lo que restringe su uso a pruebas y evaluación, no a interacción en tiempo real.
- **Idiomas**: no se documenta la cobertura lingüística del modelo base; no hay garantía de calidad en castellano.
- **Sesgos y alucinación**: no se publica información sobre sesgos, filtrado de seguridad ni tasas de alucinación del modelo base ni de la cuantización bfp4.
- **Licencia**: scripts y manifiesto del bundle son Apache-2.0 (copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.); los pesos siguen la licencia Apache-2.0 de migtissera/Tess-4.5-26B-A3B, que permite uso comercial con las obligaciones de atribución habituales.
- **Trademarks**: proyecto comunitario independiente, sin afiliación, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- **Coste de arranque**: el primer lanzamiento empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt, lo que añade latencia inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-tt-model
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-9B-xtools-Q4_0-GGUF

## Resumen

`zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-9B-xtools-Q4_0-GGUF` es una cuantización pura en Q4_0, en formato GGUF, del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, un modelo de aproximadamente 9.197 millones de parámetros (9,2 B) publicado por el usuario xtools-at y reempaquetado por zelusmeetai. El nombre del modelo base sugiere una mezcla o destilación que combina nomenclatura de DeepSeek y de Qwen 3.5, pero la model card no documenta la arquitectura real, los datos de entrenamiento ni el procedimiento de ajuste.

La relevancia de este repositorio es práctica: el autor justifica la cuantización porque el backend Qualcomm Hexagon (NPU) de llama.cpp y su autotest de GPU exigen pesos en bloques Q4_0 homogéneos, y los GGUF publicados previamente mezclaban otros tipos de bloque. El resultado es un único archivo de 5.188.065.280 bytes (unos 5,2 GB) con todos los pesos en Q4_0, listo para ejecución en dispositivo con llama.cpp.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como conversacional y compatible con endpoints, con 543 descargas y 0 likes en el momento de la consulta. No hay información pública sobre longitud de contexto, idiomas soportados ni evaluación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere base tipo transformer Qwen/DeepSeek, sin confirmar) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques en Q4_0); existe versión f16 en el repo de mradermacher |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 5.188.065.280 bytes) |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura del modelo base. El identificador `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` apunta a un modelo de 9,2 B de parámetros con nomenclatura híbrida DeepSeek/Qwen, y el sufijo "UNCENSORED-heretic" indica que se trata de una variante con las restricciones de contenido relajadas respecto al modelo original. No se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan capas, cabezas de atención, tipo de atención (MHA/GQA/MLA) ni función de activación.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otros métodos de alineación. El único proceso documentado es el de cuantización: se partió del archivo `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.f16.gguf` de `mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` (commit `a713868aa6cd2df2225dee8f77d1b8b07414d742`, SHA-256 `2c0ab130b9c377056e5a4fd3653fce364de2ef9bb6defb6151dfe13b937b1b05`) y se ejecutó `llama-quantize --allow-requantize --pure ... Q4_0` con llama.cpp release b13368. El flag `--pure` fuerza que todos los bloques queden en Q4_0, sin capas mixtas.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y con `endpoints_compatible`, lo que indica que sigue el formato de chat esperado por servidores compatibles con la API de OpenAI.
- Ejecución en dispositivo: el tag `on-device` y la cuantización Q4_0 pura están orientados a inferencia local en CPU, GPU y NPU (Qualcomm Hexagon vía llama.cpp).
- Compatibilidad con llama.cpp: el archivo es cargable por llama.cpp y, por extensión, por los servidores y wrappers que lo integran (llama-server, Ollama, entre otros).
- Razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking y capacidades multilingües: no disponibles; la model card no documenta ninguna de estas capacidades y no se puede asumir su presencia a partir del nombre.

## Casos de uso

- Inferencia local en NPU Qualcomm: el motivo declarado de esta cuantización es que el backend Hexagon de llama.cpp requiere bloques Q4_0 homogéneos. Se usaría cargando el GGUF con llama.cpp compilado con soporte Hexagon en dispositivos con Snapdragon, aprovechando la NPU para reducir consumo energético frente a CPU o GPU.
- Despliegue en portátiles y equipos de sobremesa sin GPU dedicada: con 5,2 GB de pesos, el modelo cabe en RAM de sistemas con 8 GB o más y puede ejecutarse en CPU con llama.cpp para asistentes conversacionales locales.
- Autotest de GPU en llama.cpp: el autor menciona que su autotest de GPU necesita pesos Q4_0 puros, por lo que este archivo sirve como referencia reproducible para validar kernels y backends de llama.cpp.
- Chat conversacional sin conexión: el tag `conversational` y la licencia Apache 2.0 permiten integrarlo en aplicaciones de escritorio o móviles que requieran un asistente local sin dependencia de servicios en la nube.
- Prototipado de endpoints compatibles con OpenAI: al estar marcado como `endpoints_compatible`, puede servirse con llama-server y consumirse desde clientes que esperan la API de chat completions, útil para pruebas de integración en pipelines de desarrollo.
- Evaluación comparativa de cuantizaciones: al ser una cuantización Q4_0 pura de un modelo f16 conocido, permite medir la degradación de calidad y el impacto en velocidad frente a la versión f16 y frente a GGUF con tipos de bloque mixtos.
- Base para ajuste o experimentación con modelos sin censura: el sufijo "UNCENSORED-heretic" indica que el modelo base relaja las restricciones de contenido; puede emplearse en investigación sobre comportamiento de modelos sin alineación restrictiva, siempre bajo la responsabilidad del usuario y con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, y tampoco se han encontrado datos de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 5,2 GB; con overhead de contexto y buffers de llama.cpp, se recomienda un mínimo de 6-8 GB de memoria disponible. El tamaño exacto de la ventana de contexto es desconocido, por lo que el consumo adicional por KV cache no se puede calcular.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño, cabría en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema de memoria, aunque el modelo está orientado a dispositivo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 8 GB de VRAM, y también en CPU con 8 GB de RAM.
- NPU: el caso de uso declarado es el backend Qualcomm Hexagon de llama.cpp, por lo que se espera compatibilidad con NPUs de Snapdragon.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime que consuma GGUF. No se mencionan vLLM ni TGI, que no son compatibles con GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-9B-xtools-Q4_0-GGUF | 9,2 B | No disponible | GGUF Q4_0 puro | Apache 2.0 | Cuantización pura para NPU Hexagon y autotest GPU |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,2 B | No disponible | Pesos originales | Apache 2.0 | Modelo base sin cuantizar |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | 9,2 B | No disponible | GGUF con tipos mixtos (incluye f16) | Apache 2.0 | Fuente de la cuantización; bloques no homogéneos |

No se dispone de información sobre modelos comparables de otros autores con la misma arquitectura o tarea, ni de métricas que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del modelo base ni sobre el efecto del ajuste "UNCENSORED-heretic".
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni documentación de entrenamiento, no se puede estimar la fiabilidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados, por lo que no se debe asumir un contexto largo ni multilingüismo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. Sin embargo, el modelo base está marcado como "UNCENSORED-heretic", lo que puede implicar riesgos de contenido inapropiado y responsabilidad legal para el desplegador; la licencia no exime de cumplir la normativa aplicable.
- Cuantización Q4_0: la cuantización a 4 bits reduce la calidad respecto a f16; no hay evaluación publicada de la degradación. Además, Q4_0 es un formato antiguo y menos eficiente en calidad que Q4_K_M o Q5_K_M en llama.cpp, aunque se eligió por compatibilidad con el backend Hexagon.
- Procedencia y reproducibilidad: la cuantización se hizo con un release concreto de llama.cpp (b13368) y un commit concreto del repo de mradermacher; cambios en el modelo base o en la herramienta pueden alterar el resultado. El SHA-256 del archivo está publicado, lo que permite verificar integridad.
- Uso en producción: la ausencia de documentación de arquitectura, contexto y evaluación hace que este modelo no sea recomendable para producción sin una validación propia previa. El bajo número de descargas (543) y la ausencia de likes indican poca adopción y escrutinio de la comunidad.
- Etiquetas de razonamiento: la model card no menciona etiquetas think ni modo de razonamiento; no se debe asumir su existencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-9B-xtools-Q4_0-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- llama.cpp (herramienta de cuantización e inferencia): https://github.com/ggml-org/llama.cpp
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

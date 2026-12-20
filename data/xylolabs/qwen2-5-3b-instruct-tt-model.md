# Xylolabs/Qwen2.5-3B-Instruct-tt-model

## Resumen

Xylolabs/Qwen2.5-3B-Instruct-tt-model es un paquete de despliegue ("bundle") que permite ejecutar el modelo Qwen/Qwen2.5-3B-Instruct sobre hardware Tenstorrent Blackhole, concretamente en una tarjeta P150 y en configuraciones multi-chip P300 y P300x2. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de instalación, manifiesto y pesos cuantizados en formato bfp8-packed (4,20 GB) alojados en el repositorio Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix.

El problema que resuelve es la puesta en marcha de un LLM de 3B parámetros sobre aceleradores Tenstorrent mediante una pila software concreta: tensix-runner, tensix-kernels, ttnn 0.83.0 y el gestor tt-model de Tenstorrent, exponiendo un servidor HTTP compatible con la API de OpenAI. Es relevante para desarrolladores que trabajan con hardware alternativo a GPU y necesitan métricas de rendimiento reales (TTFT, tokens por segundo, vatios por token) en lugar de estimaciones.

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros con licencia Apache-2.0. El bundle añade cuantización bfp8 propia del formato Tensix y una limitación importante: el servidor atiende una sola petición simultánea (`max_num_seqs = 1`) con `max_model_len = 4224`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ejecutado sobre Tenstorrent Blackhole mediante tensix-runner y tensix-kernels |
| Parametros totales | 3B (modelo base Qwen/Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8-packed (formato Tensix); pesos en `bfp8-packed/` de 4,20 GB |
| Idiomas soportados | no disponible en la model card del bundle (heredados de Qwen2.5-3B-Instruct) |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos según Qwen/Qwen2.5-3B-Instruct) |
| Formato de pesos | bfp8-packed (repositorio Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix, revisión `3e7959ad5be0`) |

## Arquitectura y entrenamiento

El bundle no entrena ni modifica el modelo base: empaqueta Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros, para su ejecución sobre el acelerador Blackhole de Tenstorrent. La cuantización aplicada es bfp8-packed, un formato de bloque propietario del ecosistema Tensix que reduce el peso de los pesos a 4,20 GB. Los kernels de inferencia provienen de tensix-kernels y el runtime de tensix-runner, sobre ttnn 0.83.0.

El detalle de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no está disponible en la información proporcionada; habría que consultar la model card de Qwen/Qwen2.5-3B-Instruct. La innovación técnica del bundle es de despliegue, no de modelado: compilación de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque, pesos bfp8-packed optimizados para el chip y un servidor HTTP compatible con OpenAI.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Qwen2.5-3B-Instruct (la lista exacta de idiomas no está disponible en el bundle).
- Razonamiento, código y matemáticas propias del modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling: el quickstart incluye explícitamente `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI en el puerto 20000.
- Ejecución en configuraciones de 1, 2 y 4 chips Blackhole (perfiles p150, p300 y p300x2).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el bundle permite levantar Qwen2.5-3B-Instruct en una P150 o en un QuietBox 2 con cuatro chips p300c mediante `tt-model pull` y `tt-model serve`, sin configurar manualmente ttnn ni los kernels.
- Evaluación de rendimiento en aceleradores alternativos: las métricas publicadas (TTFT de 81,7 ms y 76,33 tokens/s en p150 con ISL 512 y OSL 128) permiten comparar Blackhole frente a GPU en tareas de generación de texto.
- Prototipado de asistentes conversacionales de un solo usuario: con `max_num_seqs = 1` y 4224 tokens de contexto, encaja en demos y entornos de desarrollo donde la concurrencia no es requisito.
- Integración en pipelines con API de OpenAI: al exponer un servidor compatible, se puede conectar a clientes y frameworks existentes que hablen el protocolo de OpenAI sin cambios de código.
- Pruebas de tool calling en entornos de borde: `tt-model check --tools` permite validar flujos de function calling sobre el chip antes de integrarlos en una aplicación.
- Investigación sobre cuantización bfp8: los pesos bfp8-packed y las métricas de divergencia KL publicadas en el repositorio de pesos permiten estudiar el impacto de la cuantización Tensix en la calidad de las respuestas.
- Generación de código y texto en entornos con restricciones de consumo: el perfil p150 reporta 63,7 W y 0,822 J/tok, datos útiles para dimensionar despliegues con límite energético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El bundle publica métricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 81,7 | 6.267,9 | 76,33 | 63,7 | 0,822 | 1 chip, bfp8-packed (d4096: 67,93) |
| p300 | 512 | 128 | 1 | 67,5 | 7.584,1 | 93,60 | 107,0 | 1,097 | 2 chips, bfp8-packed (d4096: 78,29) |
| p300x2 | 512 | 128 | 1 | 50,9 | 10.065,0 | 108,04 | 195,1 | 1,752 | 4 chips, bfp8-packed (d4096: 92,82) |

Las métricas de divergencia KL y precisión de verificación de respuestas se remiten al repositorio Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix y no se incluyen en la información proporcionada.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole P150 (1 chip) o configuraciones P300 (2 chips) y P300x2 (4 chips); el quickstart exige Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.
- Pesos: 4,20 GB en bfp8-packed, cargados desde Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix.
- No es compatible con GPU convencionales (NVIDIA, AMD) ni con CPU: el runtime es específico de Tenstorrent.
- Despliegue: `tt-model pull` con `--with-weights`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; el servidor expone la API de OpenAI.
- Dependencias software: ttnn 0.83.0, tensix-runner (revisión eabf478dc37db5707bebb437646cad58eba2d7b6), tensix-kernels (revisión be7b4e29f02362d2dd1900a6bf79036f4742c750) y SFPI 7.96.0, que `install.sh` instala en el venv del bundle si es necesario.
- Latencia y throughput: TTFT de 81,7 ms en p150 y 50,9 ms en p300x2 para ISL 512; 76,33 tokens/s en p150 y 108,04 tokens/s en p300x2 en generación.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de otros bundles de Qwen2.5-3B-Instruct sobre Tenstorrent ni de comparativas frente a GPU en la información proporcionada. La única comparativa interna disponible es entre perfiles de hardware del propio bundle:

| Perfil | Chips | TTFT (ms) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|
| p150 | 1 | 81,7 | 76,33 | 63,7 | 0,822 |
| p300 | 2 | 67,5 | 93,60 | 107,0 | 1,097 |
| p300x2 | 4 | 50,9 | 108,04 | 195,1 | 1,752 |

Frente a alternativas de la misma categoría (Qwen2.5-3B-Instruct en GPU con vLLM o llama.cpp), no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas con concurrencia sin modificar el servidor.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), por debajo de la ventana nativa de Qwen2.5-3B-Instruct.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste de tiempo inicial.
- Requiere hardware Tenstorrent Blackhole y Linux x86_64: no hay soporte para GPU o CPU en la información disponible.
- La cuantización bfp8-packed puede introducir degradación de calidad; las métricas de KL y precisión de respuesta no están incluidas en esta ficha.
- La lista de idiomas soportados no está documentada en el bundle; depende del modelo base.
- Licencia Apache-2.0 para scripts y manifiesto; los pesos siguen la licencia de Qwen/Qwen2.5-3B-Instruct (Apache-2.0), que permite uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de validación por terceros.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-tt-model
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq

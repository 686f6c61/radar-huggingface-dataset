# Xylolabs/Phi-4-mini-reasoning-tt-model

## Resumen

`Xylolabs/Phi-4-mini-reasoning-tt-model` es un bundle de despliegue de `microsoft/Phi-4-mini-reasoning` (modelo de razonamiento de aproximadamente 3.800 millones de parametros) adaptado para ejecutarse sobre hardware Tenstorrent Blackhole, concretamente en una sola chip `P150`. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de instalacion, manifiesto, kernels y un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad: permite lanzar un modelo de razonamiento en aceleradores Tensix mediante `tt-model` y los repositorios `tensix-runner` y `tensix-kernels`, con pesos precuantizados en `bfp8-packed`. Es relevante porque el ecosistema de Inferencia alternativo a GPU (NPU/AI ASIC) gana una ruta reproducible y de una sola orden (`tt-model pull` / `tt-model serve`) para un modelo abierto con licencia MIT y una ventana de contexto de 128.000 tokens en su version original.

No es un modelo entrenado desde cero: es un port con cuantizacion propia del modelo base de Microsoft, por lo que las capacidades, arquitectura y sesgos heredados son los de Phi-4-mini-reasoning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Phi-4-mini (modelo base `microsoft/Phi-4-mini-reasoning`); detalles finos no disponibles en la ficha |
| Parametros totales | No disponible en la informacion proporcionada (pesos bfp8-packed de 5,90 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; en este servidor `max_model_len = 4224`, `max_num_seqs = 1` |
| Tipos de cuantizacion | bfp8 (formato `bfp8-packed` de Tenstorrent, bloque de 8 bits de coma flotante) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos) y Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | `bfp8-packed` (5,90 GB) servido sobre `ttnn==0.83.0`; no se indica GGUF ni safetensors en esta ficha |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna ni el proceso de entrenamiento, porque este repositorio es un artefacto de despliegue, no un modelo nuevo. Se rige por el modelo base `microsoft/Phi-4-mini-reasoning`: un transformer decoder-only de la familia Phi-4-mini, orientado a razonamiento con cadenas de pensamiento. La innovacion aportada por Xylolabs se situa en la capa de ejecucion: cuantizacion `bfp8-packed` para Tensix, kernels compilados con `tensix-kernels` sobre `ttnn==0.83.0`, y un runner (`tensix-runner`) que expone una API compatible con OpenAI. La compilacion de kernels TT-NN es por longitud de prompt y se cachea en `.tt-cache`, lo que implica coste de arranque en el primer lanzamiento.

En cuanto a entrenamiento, datos, tokens y fases de RLHF/DPO, no hay informacion en esta ficha; corresponde al modelo base de Microsoft, cuyos detalles no se reproducen aqui. Tambien se referencia el repositorio `XylolabsInc/tensix-bfp-gptq`, lo que sugiere una recuperacion de cuantizacion basada en GPTQ para el formato bfp8, aunque la ficha no lo detalla.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante cadenas de pensamiento (herencia de Phi-4-mini-reasoning). La model card no detalla la sintaxis de etiquetas `think`, pero conviene verificar en el modelo base si el servidor las expone.
- Soporte de *tool calling* / function calling: el changelog de 2026-12-30 menciona que las llamadas a herramientas conservan los tipos de los argumentos.
- Soporte de *streaming*: el changelog indica que los streams conservan listas y ocultan cadenas de parada.
- Capacidades multilingues: no disponibles (el campo de idiomas viene vacio en esta ficha).
- Servidor HTTP compatible con OpenAI, con una sola secuencia concurrente (`max_num_seqs = 1`).
- Gestion de errores operativa: el codigo detecta un puerto ocupado antes de cargar los pesos.
- No se documentan capacidades de vision, audio ni *thinking mode* explicito en esta ficha.

## Casos de uso

- **Servicio de inferencia en hardware Tenstorrent**: desplegar Phi-4-mini-reasoning sobre una Blackhole `P150` con `tt-model serve` y consumirlo desde un cliente OpenAI. Encaja en entornos que quieren evitar dependencia de GPU NVIDIA.
- **POC de razonamiento local con cadenas de pensamiento**: evaluar el modelo en tareas de matematicas, logica o problemas multi-paso con ventana reducida (hasta 4.224 tokens en este servidor) para validar la calidad del modelo antes de pasar a un despliegue mayor.
- **Proxy interno de API compatible con OpenAI**: sustituir un endpoint de OpenAI por un servidor local con `max_num_seqs = 1` para cargas de baja concurrencia, pruebas de regresion o entornos aislados.
- **Automocion de herramientas sencilla**: con *tool calling* y tipos preservados en los argumentos, se puede integrar en scripts de agentes que invocan funciones locales en un escenario de una sola peticion a la vez.
- **Evaluacion de cuantizacion bfp8**: comparar respuestas del bundle con el modelo original para medir degradacion de calidad; la ficha del repo de pesos (`Tenstorrent-Tensix`) publica KL divergence y accuracy de respuesta.
- **Integracion en pipelines CI deterministas**: la cache de kernels por longitud de prompt (`.tt-cache`) permite repetir ejecuciones con la misma forma de prompt sin recompilar, util para tests de humo automatizados.
- **Docencia e investigacion sobre IA open source en aceleradores no-GPU**: uso de un pipeline completo `tt-model pull` / `serve` / `check` / `stop` como ejemplo reproducible de despliegue en ASICs Tensix.

## Benchmarks y rendimiento

Los unicos datos publicados en la ficha son de rendimiento de esta implementacion, medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 96,0 | 5.331,5 | 92,55 | 70,4 | 0,719 | 1-chip bfp8-packed; 97,94 tok/s sobre 512 tokens nuevos |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, HumanEval) en la informacion disponible. Para KL divergence y accuracy de respuesta se remite al repo de pesos `Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix`, no incluido en esta ficha.

## Requisitos de hardware

- **Hardware objetivo**: 1 chip Tenstorrent Blackhole `P150`, Linux x86_64, driver TT-KMD >= 2.11.
- **VRAM/DRAM**: no se especifica en la ficha; los pesos bfp8-packed ocupan 5,90 GB y viven en la memoria del chip, no en VRAM de GPU.
- **GPU**: no aplica; no puede ejecutarse en A100, H100 ni RTX 4090 a traves de este bundle (corresponde al modelo base con otros motores).
- **Despliegue**: `tt-model` (`tt-model-manager`) con `tt-model pull --with-weights` y `tt-model serve --port 20000`. `install.sh` provisiona SFPI `7.96.0` en el venv del bundle si falta. Tambien se menciona el entorno `vllm` en las etiquetas, pero no se detalla su uso.
- **Latencia y throughput**: TTFT 96,0 ms, 92,55 tok/s de generacion y 0,719 J/tok en el perfil documentado. El primer arranque compila kernels TT-NN por longitud de prompt y los guarda en `.tt-cache`.
- **Concurrencia**: limitada a una secuencia (`max_num_seqs = 1`), por lo que el motor no esta pensado para alto trafico paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad en Blackhole P150 |
|---|---|---|---|---|---|
| `Xylolabs/Phi-4-mini-reasoning-tt-model` | No disponible (pesos 5,90 GB bfp8) | 128.000 en base; 4.224 en este servidor | TTFT 96,0 ms, 92,55 tok/s, 0,719 J/tok (1 usuario) | MIT (pesos), Apache-2.0 (scripts) | Si, nativo |
| `microsoft/Phi-4-mini-reasoning` | No disponible en esta ficha | 128.000 | No disponible en esta ficha | MIT | No documentado |
| `Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix` (pesos) | No disponible (5,90 GB bfp8-packed) | No disponible | No disponible en esta ficha | MIT | Si (proporciona pesos) |
| Otros MoE de razonamiento (p. ej. familia Qwen) | No disponible | No disponible | No disponible | No disponible | No disponible en esta ficha |

La informacion disponible no permite comparar numeros de calidad con alternativas; solo se pueden contrastar parametros de despliegue.

## Limitaciones y advertencias

- **Sesgos**: no documentados aqui; son los heredados del modelo base `microsoft/Phi-4-mini-reasoning` y dependen de su dataset de entrenamiento.
- **Alucinacion**: no se aportan tasas; como modelo de razonamiento pequeno, la verificacion externa de hechos sigue siendo necesaria.
- **Ventana de contexto reducida en este servidor**: aunque el modelo base soporta 128.000 tokens, aqui `max_model_len = 4224`, lo que recorta drasticamente el contexto util.
- **Concurrencia limitada**: `max_num_seqs = 1`; no apto para cargas con multiples usuarios simultaneos.
- **Dependencia de compilacion en primer arranque**: los kernels TT-NN se compilan por longitud de prompt y se cachean en `.tt-cache`; cambios de forma provocan recompilacion.
- **Restricciones de hardware**: obligatorio Linux x86_64 y Blackhole `P150`; no funciona en GPU ni en otras arquitecturas sin reescritura del stack.
- **Licencia**: pesos MIT y scripts Apache-2.0; se debe conservar `LICENSE` y `NOTICE`.
- **Trademarks**: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; los nombres y marcas pertenecen a sus titulares.
- **Versionado movil**: el README apunta a commits fijados de `tensix-runner` y `tensix-kernels` via `install.sh`, y el changelog de 2026-12-30 recomienda volver a descargar el bundle para aplicar mejoras de tool calling y streaming.
- **Idiomas**: no se especifica la cobertura multilingue en esta ficha; no asumir calidad fuera del ingles sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tt-model/
- `tt-model-manager` (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq` (referenciado en assets): https://github.com/XylolabsInc/tensix-bfp-gptq

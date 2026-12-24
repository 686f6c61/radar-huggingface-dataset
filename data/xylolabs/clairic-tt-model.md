# Xylolabs/clairic-tt-model

## Resumen

`Xylolabs/clairic-tt-model` es un paquete de despliegue de inferencia, publicado por Xylolabs, que permite ejecutar el modelo de texto `Cloudflare/clairic` sobre hardware Tenstorrent Blackhole, en concreto sobre una chip P150. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de distribución (bundle) que fija commit, kernel, versión de runtime y pesos ya empaquetados en formato `bfp4-packed` para un servidor HTTP compatible con la API de OpenAI.

El bundle se apoya en `tensix-runner`, `tensix-kernels`, `ttnn==0.83.0` y `tt-model-manager` (TT-KMD >= 2.11), y carga los pesos desde el repositorio hermano `Xylolabs/clairic-Tenstorrent-Tensix` (revisión `2e2d3e22992f`, 22,45 GB en `bfp4-packed/`). La relevancia práctica es alta para quien quiera llevar un modelo de la familia Cloudflare a aceleradores no GPU con un flujo reproducible de `tt-model pull`/`serve`/`check`, evitando compilaciones manuales de kernels.

La model card no detalla hiperparámetros del modelo base (arquitectura, número de parámetros, contexto de entrenamiento ni idiomas). La información técnica disponible se centra en el perfil de ejecución: un servidor de una sola petición concurrente (`max_num_seqs = 1`), longitud máxima de modelo de 4224 tokens y compilación de kernels TT-NN por longitud de prompt en la primera ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `Cloudflare/clairic`; no se describe en la ficha) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | `bfp4` (empaquetado `bfp4-packed`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos según `Cloudflare/clairic`, Apache-2.0) |
| Formato de pesos | Directorio `bfp4-packed/` (22,45 GB, revisión `2e2d3e22992f`) |

Especificaciones de plataforma y ejecución del bundle:

| Parametro | Valor |
|---|---|
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip); perfiles adicionales p300 (2 chips) y p300x2 (4 chips) |
| Runtime | `ttnn==0.83.0` |
| Servidor | HTTP compatible OpenAI |
| Pruebas de hardware | QuietBox 2 (4x Blackhole `p300c`, 180 W TDP) |
| Concurrencia | `max_num_seqs = 1` (una petición por vez) |
| Requisitos de entorno | Linux x86_64, Blackhole P150, TT-KMD >= 2.11, `tt-model` (`tt-model-manager`) |
| Toolchain provisionado | SFPI 7.96.0 instalado por `install.sh` en el venv del bundle |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna ni el proceso de entrenamiento de `Cloudflare/clairic`; solo se declara que es el modelo base y que existe una variante afinada (`finetune`) referenciada en los metadatos de la ficha de Hugging Face. No hay información sobre número de tokens de entrenamiento, composición del corpus, uso de RLHF o DPO, ni innovaciones específicas de attention (por ejemplo, decodificación especulativa o atención lineal).

Lo que sí está documentado es la capa de compilación y ejecución: el bundle fija commits concretos de `tensix-runner` y `tensix-kernels` en `install.sh`, ejecuta sobre `ttnn==0.83.0` y expone un servidor HTTP compatible con OpenAI. Los pesos se almacenan en un formato propietario de empaquetado `bfp4-packed`, y la primera ejecución compila kernels TT-NN para cada longitud de prompt en el directorio `.tt-cache`. En términos de desempeño se ofrecen tres perfiles (p150, p300, p300x2) medidos con la configuración indicada.

## Capacidades

- Generación de texto (`pipeline_tag: text-generation`) mediante servidor HTTP compatible con OpenAI.
- Soporte de herramientas verificado en el flujo de arranque mediante el comando `tt-model check --tools`, lo que indica capacidad de tool calling.
- Ejecución sobre aceleradores Tenstorrent Blackhole P150 y configuraciones p300/p300x2.
- Gestión de instancia a través de `tt-model` (pull con pesos, serve, check, stop).
- No se declaran capacidades de visión, audio, matemáticas avanzadas, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.
- Rendimiento con carga concurrente: no disponible (`max_num_seqs = 1`).

## Casos de uso

- Reproducción de un despliegue de `Cloudflare/clairic` en silicio Tenstorrent: el bundle resuelve por sí solo la versión de `ttnn`, el toolchain SFPI y los kernels, por lo que un equipo con Blackhole P150 puede disponer de un endpoint compatible con OpenAI con solo ejecutar `tt-model pull Xylolabs/clairic-tt-model --with-weights` y `tt-model serve ... --port 20000`.
- Integración en herramientas compatibles con la API de OpenAI: al exponer un servidor con endpoint compatible, clientes existentes (SDK de OpenAI y similares) pueden apuntar al puerto 20000 sin adaptar el cliente; útil en pruebas de integración y prototipos rápidos sobre hardware no NVIDIA.
- Automatización y agentes con tool calling básico: `tt-model check --tools` valida que el endpoint resuelve llamadas a herramientas, lo que permite probar flujos de una sola consulta con fallos controlados, ajustados a la concurrencia de `max_num_seqs = 1`.
- Validación de modelos antes de escalado: en una máquina QuietBox 2 o similar, el perfil p300/p300x2 permite medir latencia y throughput (TTFT, tokens/s) con cargas sintéticas de ISL 512 y OSL 128 y comparar con el perfil p150 antes de comprometer recursos.
- Investigación sobre cuantización `bfp4` para aceleradores Tensix: el uso de `bfp4-packed/` y la referencia al repositorio `tensix-bfp-gptq` permiten evaluar efectos de cuantización en calidad (KL divergence y accuracy se documentan en el repositorio hermano de pesos), comparando frente a versiones sin cuantizar del modelo base.
- Laboratorio de inferencia en entornos de baja potencia: la ejecución sobre Blackhole `p300c` con TDP de 180 W y la lectura de potencia media en la propia tabla de rendimiento (77,5 W en p150, 144,9 W en p300) son útiles para estudios de consumo energético por token (J/tok).
- Servicio interno de generación de texto de larga duración: al permitir compilación persistente de kernels en `.tt-cache`, un caso de uso es un servicio interno con prompts repetidos y longitudes estables donde el coste de compilación inicial de kernels TT-NN se amortiza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica una tabla de rendimiento por perfil de ejecución, con la siguiente información:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 529.3 | 967.2 | 17.91 | 77.5 | 4.132 | 1 chip `bfp4-packed` (d4096: 17.64) |
| p300 | 512 | 128 | 1 | 360.4 | 1420.5 | 28.45 | 144.9 | 4.858 | 2 chips `bfp4-packed` (d4096: 28.08) |
| p300x2 | 512 | 128 | 1 | 244.4 | 2095.0 | 45.52 | 267.7 | 5.529 | 4 chips `bfp4-packed` (d4096: 44.99) |

Las mediciones se realizaron sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP) con `ttnn==0.83.0`. Los valores de divergencia KL y de exactitud en verificación de respuestas se remiten al repositorio `Xylolabs/clairic-Tenstorrent-Tensix`, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole P150 (1 chip) según el encabezado de la ficha; también se reportan perfiles para p300 (2 chips) y p300x2 (4 chips).
- Entorno: Linux x86_64, TT-KMD >= 2.11, herramienta `tt-model` (`tt-model-manager`) y provisión de SFPI 7.96.0 mediante `install.sh` en el entorno virtual del bundle.
- VRAM: no aplica en el mismo sentido que en GPUs; los pesos `bfp4-packed/` ocupan 22,45 GB. No se documenta la memoria HBM/DRAM del chip ni el consumo para el contexto completo.
- GPU recomendadas: ninguna. El bundle no está preparado para CUDA; está orientado a Tenstorrent Blackhole.
- ¿Cabe en GPU de consumo? No aplica: no se ofrecen pesos GGUF ni safetensors estándar para esta ficha; el formato es `bfp4-packed` específico para Tensix.
- Opciones de despliegue: `tt-model serve` (servidor HTTP compatible OpenAI) apoyado en `tensix-runner` y `tensix-kernels`; no se documentan otros despliegues (vLLM está etiquetado, pero en el flujo descrito la ejecución es con `tt-model`).
- Latencia y throughput: según la tabla de rendimiento anterior. En p150, TTFT de 529,3 ms, `pp` de 967,2 y `tg` de 17,91 tokens/s con 1 usuario. La compilación de kernels TT-NN por longitud de prompt en el primer arranque añade una latencia inicial no tabulada.

## Comparativa con modelos similares

No se han publicado en la información modelos comparables directos, ya que el objeto principal de esta ficha es un bundle de ejecución específico para Tenstorrent Blackhole y no un modelo genérico de cuantización. Como referencia mínima se ofrece la comparación entre perfiles del propio bundle y su modelo base.

| Modelo / perfil | Plataforma | Contexto | Pesos | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/clairic-tt-model` (p150) | 1x Blackhole P150 | 4224 | `bfp4-packed`, 22,45 GB | Apache-2.0 | tg 17,91 tok/s, 77,5 W |
| `Xylolabs/clairic-tt-model` (p300) | 2 chips | 4224 | `bfp4-packed`, 22,45 GB | Apache-2.0 | tg 28,45 tok/s, 144,9 W |
| `Xylolabs/clairic-tt-model` (p300x2) | 4 chips | 4224 | `bfp4-packed`, 22,45 GB | Apache-2.0 | tg 45,52 tok/s, 267,7 W |
| `Cloudflare/clairic` (modelo base) | No disponible | No disponible | No disponible | Apache-2.0 | Base de este bundle |
| `Xylolabs/clairic-Tenstorrent-Tensix` | Blackhole | No disponible | `bfp4-packed/` (misma revisión) | Apache-2.0 | Repositorio de pesos; métricas de calidad |

## Limitaciones y advertencias

- Concurrencia muy limitada: el servidor se documenta con `max_num_seqs = 1`, por lo que no es adecuado para servicios con múltiples usuarios simultáneos sin añadir cola o replicas.
- Longitud de contexto efectiva: `max_model_len = 4224` tokens, sensiblemente inferior a la de muchos modelos de propósito general.
- Latencia del primer arranque: la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` implica costes de inicialización y puede penalizar escenarios con longitudes de prompt muy dispares.
- Idiomas y datos del modelo base no documentados; no se puede asumir calidad razonable en castellano u otros idiomas más allá de lo que soporte `Cloudflare/clairic`.
- Riesgo de alucinación: inherente a un modelo de lenguaje de texto; no se publican tasas de alucinación ni evaluaciones de veracidad en la ficha.
- Sesgos: no se documentan análisis de sesgos ni de toxicidad.
- Licencia: el bundle es Apache-2.0 y los pesos siguen la licencia del modelo base `Cloudflare/clairic` (Apache-2.0). La licencia permite uso comercial según el texto de la ficha, pero conviene revisar los términos del modelo base y del hardware.
- Cumplimiento y marcas: proyecto comunitario, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Dependencias frágiles de versiones: el bundle fija commits de `tensix-runner` y `tensix-kernels`, `ttnn==0.83.0` y TT-KMD >= 2.11; desviarse de esas versiones puede romper la ejecución.
- No se publican métricas de calidad del modelo (MMLU, HumanEval, etc.) en esta ficha, por lo que no es posible valorar su rendimiento frente a alternativas.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/Xylolabs/clairic-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Pesos: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta `tt-model` (`tt-model-manager`): https://github.com/tenstorrent/tt-model-manager
- Recursos gráficos de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

# Xylolabs/phi-4-tt-model

## Resumen

`Xylolabs/phi-4-tt-model` es un paquete de despliegue que permite ejecutar el modelo `microsoft/phi-4` sobre hardware Tenstorrent Blackhole, en concreto sobre una o varias chips P150/P300, mediante el stack `ttnn==0.83.0` y un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en formato bfp8-packed (16,54 GB) que habilitan la inferencia de phi-4 en aceleradores Tensix.

El proyecto lo mantiene Xylolabs y se apoya en `tensix-runner` y `tensix-kernels`, además de la herramienta `tt-model` de Tenstorrent para descargar, servir y comprobar el modelo. Su relevancia radica en que demuestra que un transformer denso de la familia phi-4 puede ejecutarse en hardware no-GPU con un servidor compatible con OpenAI, algo útil para entornos con aceleradores Tenstorrent y requisitos de eficiencia energética (180 W TDP en QuietBox 2).

El bundle está pensado para Linux x86_64, requiere TT-KMD >= 2.11 y compila kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque. La licencia del modelo subyacente es MIT; los scripts y el manifiesto son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de `microsoft/phi-4`) |
| Parametros totales | No disponible en la informacion proporcionada (heredado de phi-4) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8-packed (block floating point de 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, heredada de `microsoft/phi-4`); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8-packed, 16,54 GB (`bfp8-packed/`, revision `5110f4be40b7`) |

## Arquitectura y entrenamiento

El modelo subyacente es `microsoft/phi-4`, un transformer denso de la familia phi. Este repositorio no aporta entrenamiento nuevo: es un bundle de despliegue que carga los pesos cuantizados en bfp8-packed desde `Xylolabs/phi-4-Tenstorrent-Tensix` y los ejecuta sobre chips Tenstorrent Blackhole mediante `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

La innovación técnica del bundle es la cadena de ejecución en hardware Tensix: kernels TT-NN compilados por longitud de prompt en `.tt-cache`, un servidor HTTP compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`, y soporte de comprobación con `tt-model check` (incluyendo `--tools`). El repositorio fuente de pesos indica que allí se publican métricas de divergencia KL y precisión de answer-check, pero no se detallan en la información disponible.

## Capacidades

- Generación de texto en inglés y otros idiomas (heredadas de phi-4; idiomas exactos no disponibles).
- Razonamiento y matemáticas (capacidades de phi-4; sin datos específicos en este bundle).
- Generación de código (heredada de phi-4).
- Soporte de tool calling / function calling: el bundle incluye `tt-model check --tools` para verificar esta capacidad.
- Servidor HTTP compatible con OpenAI, lo que permite integración con clientes y frameworks existentes.
- Ejecución en hardware Tenstorrent Blackhole P150/P300 con cuantización bfp8-packed.
- No se documentan capacidades de visión, audio ni modo thinking en este bundle.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: desplegar phi-4 en una chip P150 o en un QuietBox 2 (4x p300c) mediante `tt-model serve`, con servidor compatible con OpenAI para integrarlo con clientes existentes.
- Prototipado de aplicaciones LLM en entornos con eficiencia energética estricta: el perfil p150 consume 88,8 W y el p300x2 271,0 W, lo que permite evaluar cargas de texto con presupuesto térmico reducido.
- Integración en pipelines con tool calling: usar `tt-model check --tools` para validar el soporte de herramientas antes de conectar el modelo a agentes o flujos automatizados.
- Evaluación de cuantización bfp8: comparar la calidad frente a los pesos originales de phi-4 usando las métricas de divergencia KL publicadas en el repositorio de pesos.
- Servicio de generación de texto de un solo usuario: el servidor está limitado a `max_num_seqs = 1`, adecuado para asistentes personales o entornos de desarrollo individuales.
- Benchmarking de hardware: los perfiles p150, p300 y p300x2 permiten medir TTFT, throughput y consumo para comparar configuraciones de chips Blackhole.
- Investigación en ejecución de transformers en hardware no-GPU: el bundle sirve como referencia reproducible para portar modelos densos a Tensix.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`), con ISL 512 y OSL 128, un usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 267,1 | 1.917,0 | 30,12 | 88,8 | 3,007 | 1 chip bfp8-packed (d4096: 27,82) |
| p300 | 512 | 128 | 1 | 160,7 | 3.185,3 | 51,14 | 162,2 | 3,086 | 2 chips bfp8-packed (d4096: 47,16) |
| p300x2 | 512 | 128 | 1 | 126,0 | 4.063,3 | 65,97 | 271,0 | 3,884 | 4 chips bfp8-packed (d4096: 56,17) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; el repositorio de pesos remite a métricas de divergencia KL y answer-check accuracy que no se detallan aquí.

## Requisitos de hardware

- Hardware específico: chips Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o QuietBox 2 (4x p300c). No es ejecutable en GPU convencionales con este bundle.
- Memoria: pesos bfp8-packed de 16,54 GB; el perfil p150 usa 1 chip, p300 usa 2 y p300x2 usa 4.
- Consumo: 88,8 W (p150), 162,2 W (p300) y 271,0 W (p300x2) según las mediciones publicadas.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (el `install.sh` lo provisiona en el venv del bundle si es necesario).
- Despliegue: `tt-model pull Xylolabs/phi-4-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check` y `tt-model stop`. El servidor es compatible con OpenAI.
- Latencia y throughput: TTFT de 126,0 a 267,1 ms y tg de 30,12 a 65,97 tok/s según perfil (ISL 512, OSL 128, 1 usuario).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos o bundles. Como referencia estructural, el modelo base es `microsoft/phi-4` (licencia MIT), y este bundle se diferencia por su destino de ejecución (Tenstorrent Blackhole) y su cuantización bfp8-packed.

## Limitaciones y advertencias

- Servidor de una sola petición: `max_num_seqs = 1`, no apto para cargas concurrentes.
- Contexto limitado a 4.224 tokens (`max_model_len = 4224`), inferior al contexto nativo de phi-4.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.
- Requiere hardware Tenstorrent Blackhole y TT-KMD >= 2.11; no funciona en GPU ni CPU convencionales con este bundle.
- No se documentan sesgos, tasas de alucinación ni idiomas soportados en la información disponible.
- Licencia: pesos MIT (heredada de `microsoft/phi-4`); scripts y manifiesto Apache-2.0. Verificar las condiciones de uso comercial de phi-4 en su model card original.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las métricas de rendimiento se midieron en QuietBox 2 con `ttnn==0.83.0`; pueden variar con otras configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/phi-4-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq

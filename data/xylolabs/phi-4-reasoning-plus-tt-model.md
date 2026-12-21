# Xylolabs/Phi-4-reasoning-plus-tt-model

## Resumen

Phi-4-reasoning-plus-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de razonamiento microsoft/Phi-4-reasoning-plus sobre aceleradores Tenstorrent Blackhole. No es un modelo entrenado desde cero, sino un bundle de inferencia que combina scripts, manifiesto y kernels precompilados (tensix-runner, tensix-kernels, ttnn 0.83.0) para servir el modelo mediante un servidor HTTP compatible con la API de OpenAI.

El interés actual del paquete radica en que lleva un modelo de razonamiento de la familia Phi-4 a hardware no-GPU (Blackhole P150/P300), con cuantización bfp4-packed de 11,04 GB y métricas de rendimiento publicadas por chip. El modelo base Phi-4-reasoning-plus es un transformer denso de 14B parámetros orientado a razonamiento matemático y de código, con etiquetas think para el modo de razonamiento.

La ficha se centra en el paquete de despliegue y en las características heredadas del modelo base, ya que la model card proporcionada no detalla la arquitectura interna ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-reasoning-plus); no se detalla en la model card |
| Parametros totales | 14B (modelo base Phi-4-reasoning-plus); no confirmado en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | max_model_len = 4224 tokens en el servidor de inferencia del bundle |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent, 11,04 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp4-packed en el repositorio Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: empaqueta los pesos de microsoft/Phi-4-reasoning-plus cuantizados en bfp4-packed y los ejecuta sobre Blackhole mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0. El servidor expone una API HTTP compatible con OpenAI, con max_num_seqs = 1 y max_model_len = 4224. En el primer arranque se compilan kernels TT-NN por longitud de prompt en el directorio .tt-cache.

La arquitectura del modelo base (transformer denso, datos de entrenamiento, uso de RLHF/DPO, innovaciones como decodificacion especulativa) no se describe en la informacion proporcionada. La model card solo enlaza a la ficha original de microsoft/Phi-4-reasoning-plus para esos detalles.

## Capacidades

- Generacion de texto y razonamiento multi-paso (el modelo base es de la familia reasoning, con etiquetas think).
- Razonamiento matematico y de codigo (capacidades heredadas del modelo base Phi-4-reasoning-plus).
- Soporte de tool calling: el quickstart incluye el comando `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI para integracion con clientes existentes.
- Ejecucion sobre aceleradores Tenstorrent Blackhole (P150, P300, configuraciones multi-chip).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning-plus en una Blackhole P150 sin GPU, usando el servidor HTTP compatible con OpenAI para integrarlo en aplicaciones existentes.
- Evaluacion de cuantizacion bfp4: comparar la precision del modelo cuantizado frente al original usando las metricas de KL divergence y answer-check accuracy publicadas en el repositorio de pesos.
- Prototipado de agentes con tool calling: el bundle soporta verificacion de herramientas (`tt-model check --tools`), adecuado para probar flujos de funcion calling en un entorno controlado de un solo usuario.
- Investigacion en eficiencia energetica: las metricas publicadas (85,5 W en P150, 167,2 W en P300, 263,4 W en p300x2) permiten estudiar el consumo por token en cargas de razonamiento.
- Entornos de desarrollo con restricciones de GPU: servir el modelo en un QuietBox 2 con 4x Blackhole p300c para tareas de generacion de codigo o matematicas en un equipo de desarrollo.
- Benchmarking de kernels TT-NN: usar el bundle como referencia para medir TTFT, throughput (pp/tg) y J/tok en distintas configuraciones de chips.

## Benchmarks y rendimiento

Rendimiento del bundle en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), ISL 512, OSL 128, 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 216.9 | 2.360,4 | 41,10 | 85,5 | 1,951 | bfp4-packed (d4096: 38,03) |
| p300 | 2 | 145.7 | 3.514,1 | 68,55 | 167,2 | 2,331 | bfp4-packed (d4096: 61,74) |
| p300x2 | 4 | 121.6 | 4.210,7 | 79,44 | 263,4 | 3,122 | bfp4-packed (d4096: 65,80) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite al repositorio de pesos para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole: P150 (1 chip), P300 (2 chips) o configuracion p300x2 (4 chips, QuietBox 2).
- Pesos cuantizados bfp4-packed de 11,04 GB, cargados desde Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix.
- Sistema operativo Linux x86_64 y driver TT-KMD >= 2.11.
- SFPI 7.96.0 (el script install.sh lo provisiona en el venv del bundle si es necesario).
- Software: tt-model-manager, ttnn 0.83.0, tensix-runner y tensix-kernels.
- No es compatible con GPU NVIDIA/AMD ni con llama.cpp, vLLM estandar, Ollama o TGI; el despliegue se realiza con `tt-model serve` en el puerto 20000.
- Consumo medido: 85,5 W (P150), 167,2 W (P300), 263,4 W (p300x2).
- Latencia y throughput segun la tabla de benchmarks anterior (TTFT de 121,6 a 216,9 ms; tg de 41,10 a 79,44 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-tt-model | 14B (base) | 4224 en el bundle | Blackhole P150/P300 | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face |
| microsoft/Phi-4-reasoning-plus | 14B | No disponible en esta ficha | GPU NVIDIA/AMD | MIT | Hugging Face |
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | 14B (base) | No disponible | Blackhole | MIT (pesos) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Servidor de un solo request: max_num_seqs = 1, no apto para cargas concurrentes en produccion.
- Ventana de contexto limitada a 4224 tokens en el servidor del bundle, inferior a la del modelo base.
- El primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.
- Dependencia de hardware especifico (Blackhole) y de versiones concretas de software (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0).
- La cuantizacion bfp4-packed puede degradar la precision frente a los pesos originales; no se publican metricas de calidad en la model card.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (heredados del modelo base).
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Licencia MIT en pesos y Apache-2.0 en scripts: permite uso comercial, pero deben respetarse las condiciones de ambas.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model

## Resumen

Nemotron-3-Nano-30B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que ejecuta el modelo NVIDIA Nemotron-3 Nano 30B-A3B (arquitectura híbrida Mamba2 + MoE) sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150. No es un modelo entrenado desde cero: es una cuantización y empaquetado del checkpoint oficial `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` en formato `bfp4-packed`, orientada a inferencia en aceleradores Tensix mediante el servidor HTTP compatible con OpenAI de `tensix-runner` sobre `ttnn==0.83.0`.

El interés del paquete radica en que permite servir un modelo MoE de 30B parámetros totales con solo ~3B activos en un único chip Blackhole con 32 GB de GDDR6 y un consumo medido de 70,5 W, con un throughput de generación de 130,42 tokens/s a batch 1 y un TTFT de 598,8 ms para 512 tokens de entrada. Es relevante para quienes evalúan alternativas de hardware no NVIDIA para inferencia local de modelos abiertos de gran tamaño.

El repositorio incluye el bundle de scripts, kernels y configuración de servicio, mientras que los pesos se cargan desde un repositorio separado. La licencia del código es Apache-2.0 y la de los pesos es la NVIDIA Nemotron Open Model License.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + MoE (según tags del repositorio: `mamba2`, `moe`) |
| Parametros totales | 30B (según nombre del modelo base: 30B-A3B) |
| Parametros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | 4.224 tokens por defecto (`--max-seq` ajustable dentro del límite de 32 GB GDDR6) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits, específico de Tenstorrent); el checkpoint base está en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Código: Apache-2.0. Pesos: nvidia-nemotron-open-model-license |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`); checkpoint base en BF16 |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip) y p300x2 (4 chips, TP4) |
| Runtime | tensix-runner + tensix-kernels sobre ttnn 0.83.0, servidor HTTP compatible con OpenAI |
| Descargas / likes | 35 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Nemotron-3 Nano 30B-A3B, una arquitectura híbrida que combina capas Mamba2 (state space model) con capas de mezcla de expertos (MoE). El sufijo A3B indica que, de los 30B parámetros totales, solo ~3B están activos por token, lo que reduce el coste computacional por paso de decodificación. Los tags del repositorio confirman explícitamente `mamba2` y `moe`.

Este paquete no aporta entrenamiento nuevo: es una cuantización post-entrenamiento a bfp4 realizada por Xylolabs para el formato de bloque de Tenstorrent, junto con kernels compilados para Tensix. El proceso de compilación y repacking de expertos se ejecuta en el primer arranque (20 minutos en 4 núcleos de Ryzen 9 9950X) y se cachea; los arranques posteriores tardan 54 segundos. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y matemáticas, heredados del modelo base Nemotron-3 Nano.
- Generación de código, al ser un modelo de propósito general de 30B.
- Soporte de tool calling / function calling: el quickstart incluye `tt-model check --tools`, lo que confirma soporte de herramientas en el servidor.
- Servidor HTTP compatible con OpenAI, lo que facilita integración con clientes existentes.
- Decodificación greedy en dispositivo por defecto.
- Modo de decodificación trazada (traced decode) sin MTP (multi-token prediction) en las mediciones publicadas.
- Capacidades multimodales: no disponibles (pipeline `text-generation`).

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un modelo de 30B en un único chip Blackhole P150 con 70,5 W, útil para laboratorios que evalúan alternativas a GPU NVIDIA en entornos de bajo consumo.
- Servicio de generación de texto compatible con OpenAI: el servidor expone una API OpenAI-compatible en el puerto 20000, lo que permite sustituir directamente endpoints de OpenAI en aplicaciones existentes sin cambiar el código cliente.
- Agentes con tool calling: el soporte de `--tools` permite construir agentes que invocan funciones externas, aunque con la limitación de un solo usuario concurrente.
- Prototipado de aplicaciones con contexto moderado: la ventana por defecto de 4.224 tokens cubre tareas de resumen, extracción y QA sobre documentos cortos; puede ampliarse dentro del límite de 32 GB GDDR6.
- Evaluación comparativa de hardware: las métricas publicadas (TTFT 598,8 ms, 130,42 tokens/s, 0,503 J/token en P150) sirven para comparar eficiencia energética frente a GPU en cargas de batch 1.
- Despliegue en clúster pequeño con TP4: el perfil p300x2 con 4 chips en tensor parallel 4 alcanza 160,79 tokens/s y TTFT de 486,3 ms, adecuado para entornos con varios chips Blackhole.
- Investigación en arquitecturas híbridas SSM+MoE: permite experimentar con Mamba2 y MoE en hardware no convencional sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia en Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 598,8 | 855,1 | 130,42 | 70,5 | 0,503 | 1 chip bfp4-packed (d4096: 127,75) |
| p300x2 | 512 | 128 | 1 | 486,3 | 1.053,0 | 160,79 | 205,8 | 1,150 | 4 chips TP4 bfp4-packed (d4096: 157,06) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

## Requisitos de hardware

- VRAM: 32 GB GDDR6 en el chip Blackhole P150; el contexto máximo (`--max-seq`) está limitado por esos 32 GB.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 (1 chip) o p300x2 (4 chips en TP4, TT-QuietBox 2 con 180 W TDP).
- No cabe en GPU de consumo convencional: requiere hardware Tenstorrent Blackhole con TT-KMD >= 2.11 y Linux x86_64.
- Software: `tt-model-manager` (`tt-model`), `tensix-runner`, `tensix-kernels`, `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh`).
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`. Servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT 598,8 ms y 130,42 tokens/s en P150; TTFT 486,3 ms y 160,79 tokens/s en p300x2 (ISL 512, OSL 128, batch 1).
- Primer arranque: 20 minutos en 4 núcleos de Ryzen 9 9950X (repacking de expertos y compilación de kernels); arranques posteriores: 54 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B-tt-model (este) | 30B totales / 3B activos | 4.224 por defecto (ajustable) | Blackhole P150, p300x2 | Código Apache-2.0; pesos NVIDIA Nemotron Open Model License | Hugging Face (35 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible en esta ficha | GPU NVIDIA (BF16) | NVIDIA Nemotron Open Model License | Hugging Face (modelo base oficial) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | Blackhole P150 | NVIDIA Nemotron Open Model License | Hugging Face (repositorio de pesos) |

No se dispone de datos de benchmarks de calidad para comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): las peticiones HTTP concurrentes se serializan, lo que impide uso en producción multiusuario sin escalado horizontal.
- Ventana de contexto por defecto de 4.224 tokens: insuficiente para tareas de contexto largo; ampliable solo dentro del límite de 32 GB GDDR6.
- Decodificación greedy por defecto: sin muestreo configurable documentado en la información disponible.
- Primer arranque lento (20 minutos) por repacking de expertos y compilación de kernels TT-NN.
- Licencia de pesos NVIDIA Nemotron Open Model License: revisar restricciones de uso comercial antes de desplegar en producción.
- Hardware muy específico: requiere Blackhole P150, TT-KMD >= 2.11 y Linux x86_64; no es portable a GPU convencional.
- Riesgo de alucinación: no disponible (no hay evaluación publicada en la información proporcionada).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de pesos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Guía de ejecución: https://modelzoo.xylolabs.com/m/nemotron-3-nano-30b-a3b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE

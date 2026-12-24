# Xylolabs/Llama-3.1-8B-Instruct-tt-model

## Resumen

Llama-3.1-8B-Instruct-tt-model es un bundle de despliegue (modelo más scripts de instalación y servidor HTTP compatible con la API de OpenAI) que permite ejecutar el modelo meta-llama/Llama-3.1-8B-Instruct sobre un chip Tenstorrent Blackhole P150. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y empaqueta los pesos cuantizados en formato bfp8-packed alojados en un repositorio separado (Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix), con un total de 9,54 GB.

El interés de esta ficha no reside en un modelo nuevo, sino en la capa de ejecución: usa tensix-runner y tensix-kernels sobre ttnn 0.83.0 y se gestiona con la herramienta tt-model de Tenstorrent (tt-model pull / serve / check). Se trata, por tanto, de una alternativa de hardware a las GPU NVIDIA para servir un modelo de 8B en local, con consumo medido de 88,7 W en un solo chip P150.

La ficha se dirige a desarrolladores que evalúan despliegue en aceleradores no-GPU. El modelo subyacente es un transformer denso de 8.000 millones de parámetros con 128.000 tokens de contexto nominal en su versión original, aunque el bundle limita el servicio a un solo usuario y 4.224 tokens de contexto por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, decoder-only) |
| Parametros totales | 8.000 millones (según el modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle; 128.000 tokens en el modelo base |
| Tipos de cuantizacion | bfp8-packed (9,54 GB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.1 Community License (pesos); scripts y servidor bajo Apache-2.0 |
| Formato de pesos | bfp8-packed (Tenstorrent), cargados desde Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix |
| Hardware objetivo | 1 chip Tenstorrent Blackhole (32 GB GDDR6); escalable a 2 y 4 chips |
| Software requerido | ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0, Linux x86_64 |
| Interfaz de servicio | Servidor HTTP compatible con OpenAI vía tt-model serve |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct de Meta, un transformer decoder-only denso con atención de causalidad estándar y 8.000 millones de parámetros. No se ha realizado ningún entrenamiento adicional desde Xylolabs: la contribución es de conversión de pesos a bfp8-packed y de integración con el stack de ejecución de Tenstorrent (ttnn 0.83.0, tensix-runner, tensix-kernels), con commits fijados en el script install.sh. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no se documentan en la información disponible.

La innovación técnica del bundle es de sistema, no de modelo: kerneles compilados para el chip Blackhole, ejecución sin postprocesado de unidad de cálculo y servicio HTTP compatible con la API de OpenAI. El primer arranque compila los kerneles TT-NN y tarda unos 6 minutos en 4 núcleos de un Ryzen 9 9950X; los arranques posteriores bajan a 87 segundos. No se emplea decodificación especulativa (MTP) en las mediciones presentadas.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo Llama 3.1 8B Instruct.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Capacidad para agentes y razonamiento multi-turno, limitada a un único usuario simultáneo.
- Capacidades multilingües: no disponible (la model card no lista idiomas; el modelo base Llama 3.1 declara soporte oficial para inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Sin capacidades de visión ni audio.
- Servicio HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes y frameworks que ya hablan ese protocolo.

## Casos de uso

- Inferencia local sin GPU: despliegue de un asistente de texto en una estación de trabajo con un único chip Blackhole P150 (88,7 W), útil en entornos donde no se dispone de NVIDIA o donde la eficiencia energética es prioritaria.
- Desarrollo y evaluación de aplicaciones para la API de OpenAI: el servidor expone un endpoint compatible, por lo que se puede cambiar el backend de una aplicación existente sin modificarla y validar el modelo sobre hardware Tenstorrent.
- Prototipado de agentes con tool calling: el bundle incluye un check específico (`--tools`), lo que facilita comprobar el comportamiento de function calling antes de integrarlo en un agente.
- Escalado a cuatro chips: el perfil p300x2 alcanza 7.192,9 tokens/s de prefijo y 106,02 tokens/s de generación, adecuado para lotes de tamaño 1 con mayor cadencia y para pruebas de rendimiento multi-chip.
- Investigación sobre cuantización bfp8: el bundle permite medir el impacto de bfp8-packed frente a bf16 u otras cuantizaciones sobre la calidad del modelo base en tareas de texto.
- Servicio de demostración para entornos aislados: con TT-KMD >= 2.11 y Linux x86_64, se puede montar un endpoint HTTP interno sin salida a internet, usando el modelo descargado previamente.

## Benchmarks y rendimiento

Los únicos datos publicados son los de rendimiento del propio bundle (bs=1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz, medido en Blackhole p300c / TT-QuietBox 2, 180 W TDP):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 162,4 | 3.152,7 | 49,35 | 88,7 | 1,568 | 1 chip, d4096: 49,31 tok/s |
| p300 | 512 | 128 | 1 | 133,1 | 3.847,9 | 77,30 | 150,6 | 1,710 | 2 chips, d4096: 66,96 tok/s |
| p300x2 | 512 | 128 | 1 | 71,2 | 7.192,9 | 106,02 | 244,4 | 2,180 | 4 chips, d4096: 95,75 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los benchmarks del modelo base pueden consultarse en la model card de meta-llama/Llama-3.1-8B-Instruct.

## Requisitos de hardware

- VRAM/memoria: un chip Blackhole tiene 32 GB GDDR6; los pesos bfp8-packed ocupan 9,54 GB, por lo que el chip es la unidad mínima necesaria.
- GPU/acelerador recomendado: 1 chip Tenstorrent Blackhole P150 para el perfil p150; 2 chips para p300; 4 chips para p300x2 (TT-QuietBox 2).
- No cabe en GPUs de consumo NVIDIA: el bundle está compilado específicamente para Blackhole y ttnn, no se distribuye en GGUF ni safetensors estándar para CUDA.
- Sistemas operativos: Linux x86_64 exclusivamente, TT-KMD >= 2.11 y SFPI 7.96.0 (instalado por install.sh en el entorno virtual del bundle).
- Despliegue: tt-model pull / serve / check / stop (tt-model-manager); servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000).
- Latencia y throughput: TTFT de 162,4 ms con ISL 512 en p150; 49,35 tok/s de generación en p150 y hasta 106,02 tok/s en configuración de 4 chips.
- Restricción de servicio: `max_num_seqs: 1`, es decir, un solo usuario a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-tt-model (Xylolabs) | 8B denso | 4.224 tokens en este bundle | Llama 3.1 Community License | 1 chip Blackhole P150 | HF, proyecto comunitario |
| meta-llama/Llama-3.1-8B-Instruct | 8B denso | 128.000 tokens | Llama 3.1 Community License | GPU NVIDIA/AMD, CPU | HF, modelo oficial |
| Llama-3.1-8B-Instruct cuantizado en GGUF (llama.cpp) | 8B denso | Hasta 128.000 | Llama 3.1 Community License | CPU y GPU de consumo (Q4_K_M ~5 GB) | Amplia comunidad |

Las diferencias principales son de hardware y de servicios: el bundle de Xylolabs no reduce el modelo, sino que adapta el formato de pesos a bfp8-packed y los kerneles a Blackhole. Frente a llama.cpp en GPU de consumo, ofrece un consumo energético bajo y un endpoint compatible con OpenAI ya empaquetado, pero pierde portabilidad, contexto por defecto (4.224 frente a 128.000) y concurrencia (1 usuario frente a múltiples secuencias).

## Limitaciones y advertencias

- Servicio en modo mono-usuario: `max_num_seqs: 1`, inadecuado para producción con tráfico concurrente.
- Contexto reducido en el bundle: 4.224 tokens por defecto frente a los 128.000 del modelo base; no se documenta cómo ampliarlo.
- Hardware y sistema operativo muy específicos: un chip Blackhole, Linux x86_64, TT-KMD >= 2.11 y ttnn 0.83.0. No funciona en NVIDIA, AMD ni CPU.
- Primer arranque lento: ~6 minutos compilando kerneles TT-NN; los siguientes ~87 segundos. No apto para inicio rápido.
- Proyecto comunitario independiente: no está respaldado ni afiliado a Tenstorrent Inc.; su continuidad y soporte no están garantizados.
- Riesgo de alucinación propio de Llama 3.1 8B Instruct, agravado si la cuantización bfp8 degrada la calidad respecto a bf16 (no hay datos publicados que lo cuantifiquen).
- Idiomas soportados no documentados en este bundle; la calidad en español hereda la del modelo base y no se ha medido específicamente con los pesos cuantizados.
- Licencia de uso: Llama 3.1 Community License con Acceptable Use Policy; revisar las restricciones de uso comercial antes de desplegar en producción.
- Sesgos conocidos del modelo base no mitigados por la conversión de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización bfp8/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Licencia Llama 3.1: LLAMA_LICENSE.txt (en la model card del repositorio)
- AUP de Llama 3.1: USE_POLICY.md (en la model card del repositorio)
- Licencia de scripts y servidor: Apache-2.0 (LICENSE en la model card del repositorio)

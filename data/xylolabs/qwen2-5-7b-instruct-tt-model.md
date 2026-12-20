# Xylolabs/Qwen2.5-7B-Instruct-tt-model

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-tt-model es un paquete de despliegue que permite ejecutar el modelo Qwen/Qwen2.5-7B-Instruct sobre aceleradores Tenstorrent Blackhole, concretamente en una tarjeta P150 y en configuraciones multi-chip del QuietBox 2. No es un modelo entrenado desde cero: los pesos son los originales de Qwen2.5-7B-Instruct, cuantizados en formato bfp8-packed (9,12 GB) y empaquetados junto con scripts, manifiesto y kernels para el runtime tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El paquete expone un servidor HTTP compatible con la API de OpenAI, gestionado mediante la herramienta tt-model de Tenstorrent, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente. La relevancia actual radica en que ofrece una alternativa de inferencia sobre hardware no-GPU (ASIC Tensix), con métricas publicadas de latencia y consumo energético (por ejemplo, 131,2 ms de TTFT y 44,58 tokens/s en un solo chip P150 con 68 W).

Al tratarse de un artefacto de despliegue y no de un modelo nuevo, sus capacidades lingüísticas y de razonamiento son las heredadas de Qwen2.5-7B-Instruct, mientras que las especificaciones diferenciales son las del formato de pesos bfp8 y las restricciones del servidor (una sola petición simultánea y contexto máximo de 4224 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4224 tokens en el servidor desplegado (max_model_len) |
| Tipos de cuantizacion | bfp8-packed (block floating point 8 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos bajo licencia de Qwen2.5-7B-Instruct (Apache-2.0) |
| Formato de pesos | bfp8-packed (directorio bfp8-packed/, 9,12 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parámetros desarrollado por Alibaba Qwen, afinado para instrucciones. Este paquete no incluye entrenamiento adicional: reutiliza los pesos del modelo base y los transforma a un formato bfp8-packed optimizado para los núcleos Tensix de Tenstorrent, con kernels compilados para ttnn 0.83.0.

La innovación técnica del paquete es el pipeline de ejecución sobre Blackhole: tensix-runner y tensix-kernels ejecutan la inferencia en chips P150 o en configuraciones de 2 y 4 chips (p300 y p300x2), con compilación de kernels TT-NN por longitud de prompt en la caché .tt-cache. El servidor expone una API compatible con OpenAI, con max_num_seqs = 1 y max_model_len = 4224. No se documentan en la información disponible detalles sobre el dataset de entrenamiento de Qwen2.5-7B-Instruct ni sobre técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en formato chat/instrucciones, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas de nivel 7B, según las capacidades del modelo base.
- Generación de código y comprensión de lenguajes de programación, según el modelo base.
- Soporte de tool calling / function calling: el paquete incluye el comando `tt-model check --tools` para verificar esta capacidad.
- Servidor HTTP compatible con la API de OpenAI para integración directa con clientes existentes.
- Ejecución sobre hardware Tenstorrent Blackhole (P150, p300, p300x2) mediante tt-model-manager.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: despliegue de un asistente conversacional en un QuietBox 2 con 4 chips Blackhole p300c, aprovechando el servidor OpenAI-compatible para conectar clientes existentes sin modificar el código de aplicación.
- Prototipado de agentes con tool calling: el paquete incluye verificación de herramientas (`tt-model check --tools`), lo que permite validar flujos de function calling en un entorno de bajo consumo energético (68 W en un chip P150) antes de escalar a producción.
- Evaluación de hardware alternativo a GPU: equipos de infraestructura pueden medir throughput (44,58 tokens/s en P150, 86,60 tokens/s en p300x2) y consumo (1,542 J/token en P150) para decidir si Tenstorrent es viable frente a GPUs en sus cargas de trabajo.
- Generación de código en entornos con restricciones energéticas: el modelo base Qwen2.5-7B-Instruct es competente en código, y el despliegue en Blackhole ofrece un consumo por token medido y publicado, adecuado para entornos edge o de laboratorio.
- Servicio de chat de un solo usuario en laboratorio: con max_num_seqs = 1 y contexto de 4224 tokens, encaja en escenarios de investigación donde un investigador interactúa con el modelo de forma secuencial, con TTFT de 68-131 ms según la configuración.
- Benchmarking reproducible de kernels TT-NN: el paquete fija versiones concretas (ttnn 0.83.0, SFPI 7.96.0, commits de tensix-runner y tensix-kernels), lo que permite reproducir las métricas publicadas y comparar configuraciones de 1, 2 y 4 chips.
- Integración en pipelines de CI para validar cuantización bfp8: el formato bfp8-packed de 9,12 GB puede compararse frente a los pesos originales para medir divergencia KL y precisión de respuestas, según remite la model card al repositorio de pesos.

## Benchmarks y rendimiento

La model card publica métricas de rendimiento de inferencia (no benchmarks de calidad tipo MMLU o HumanEval):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 131,2 | 3.901,0 | 44,58 | 68,0 | 1,542 | 1 chip bfp8-packed (d4096: 41,66) |
| p300 | 512 | 128 | 1 | 83,5 | 6.129,5 | 62,56 | 132,7 | 2,019 | 2 chips bfp8-packed (d4096: 58,91) |
| p300x2 | 512 | 128 | 1 | 68,0 | 7.534,3 | 86,60 | 225,2 | 2,562 | 4 chips bfp8-packed (d4096: 76,21) |

Medidas realizadas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Para divergencia KL y precisión de respuestas, la model card remite al repositorio Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: los pesos bfp8-packed ocupan 9,12 GB; el requisito real es memoria del chip Blackhole, no VRAM de GPU.
- Hardware obligatorio: Linux x86_64, tarjeta Blackhole P150 (1 chip) o configuraciones p300 (2 chips) y p300x2 (4 chips) del QuietBox 2; TT-KMD >= 2.11.
- No cabe en GPU consumer: el paquete está compilado para núcleos Tensix y no se distribuye en formatos GGUF o safetensors para CUDA.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`), con servidor HTTP compatible con OpenAI en el puerto 20000; runtime ttnn 0.83.0 y SFPI 7.96.0 (instalado por install.sh en el venv del bundle).
- Latencia y throughput: TTFT de 68,0 a 131,2 ms y generación de 44,58 a 86,60 tokens/s según configuración, con ISL 512 y OSL 128.
- Compilación inicial: el primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, lo que añade latencia a la primera petición de cada longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-tt-model | 7B (bfp8) | 4224 tokens (servidor) | 44,58-86,60 tok/s según chips | Apache-2.0 | Paquete tt-model para Blackhole |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (modelo base) | No disponible en esta ficha | Apache-2.0 | Pesos safetensors en HF, ejecutable en GPU |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7B (bfp8) | No disponible | Métricas de KL y precisión referenciadas | Apache-2.0 | Pesos bfp8-packed (9,12 GB) en HF |

La diferencia clave frente al modelo base es el backend de ejecución (Tensix frente a CUDA/CPU) y la reducción de contexto efectivo a 4224 tokens en el servidor. Frente al repositorio de pesos Tenstorrent-Tensix, este paquete añade los scripts de despliegue, el manifiesto y la integración con tt-model-manager.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (max_num_seqs = 1): no apto para cargas concurrentes sin escalado horizontal.
- Contexto limitado a 4224 tokens (max_model_len), muy por debajo de los 32.768 tokens del Qwen2.5-7B-Instruct original.
- Primera ejecución lenta: compilación de kernels TT-NN por longitud de prompt en .tt-cache.
- Dependencia de versiones concretas: ttnn 0.83.0, SFPI 7.96.0, TT-KMD >= 2.11 y commits específicos de tensix-runner y tensix-kernels; actualizar cualquiera de ellas puede romper la compatibilidad.
- La cuantización bfp8 puede introducir divergencia respecto a los pesos originales; la model card remite a otro repositorio para consultar KL y precisión, sin publicar cifras aquí.
- Riesgo de alucinación y sesgos: los heredados de Qwen2.5-7B-Instruct; no se documentan en la información disponible.
- Idiomas soportados no documentados en esta ficha; dependen del modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 para scripts y manifiesto, y Apache-2.0 para los pesos según el modelo base; verificar NOTICE y LICENSE del bundle antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager

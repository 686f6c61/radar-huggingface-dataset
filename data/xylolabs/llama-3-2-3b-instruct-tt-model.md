# Xylolabs/Llama-3.2-3B-Instruct-tt-model

## Resumen

Llama-3.2-3B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.2-3B-Instruct sobre hardware Tenstorrent Blackhole, concretamente en una tarjeta P150 (un solo chip) o en configuraciones p300/p300x2. No se trata de un modelo entrenado desde cero, sino de una integración de inferencia que combina pesos cuantizados en BFP8 con el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la puesta en marcha reproducible de un LLM instruct de 3.000 millones de parámetros en aceleradores Tenstorrent: el repositorio incluye scripts de instalación, gestión de caché de modelos mediante tt-model y comprobaciones de herramientas (tool calling) con comandos concretos. Los pesos se cargan desde el repositorio hermano Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix en formato bfp8-packed (3,79 GB).

Su relevancia actual es limitada pero específica: usuarios con QuietBox 2 o tarjetas Blackhole p300c que quieran servir un modelo instruct pequeño con decodificación en hardware no NVIDIA y compatibilidad directa con clientes OpenAI. La documentación publica métricas de TTFT, throughput y consumo energético por token, lo que facilita evaluar el coste real de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, modelo base meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3B (3.000 millones, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens en el servidor incluido (max_model_len = 4224) |
| Tipos de cuantizacion | BFP8 con empaquetado (bfp8-packed); pesos de 3,79 GB |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License (pesos y uso sujetos a Acceptable Use Policy); scripts y servidor bajo Apache-2.0 |
| Formato de pesos | bfp8-packed (cargados desde Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix, commit fc5bb6f1af86) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-3B-Instruct, un transformer decoder-only de la familia Llama 3.2 de Meta, afinado para instrucciones. Este repositorio no entrena ni modifica el modelo en sí: empaqueta pesos ya cuantizados en BFP8 con empaquetado (bfp8-packed) para su ejecución sobre Tenstorrent Blackhole mediante tensix-runner y tensix-kernels, con ttnn 0.83.0 como capa de bajo nivel y un servidor HTTP compatible con OpenAI.

Los detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO) no están disponibles en la información proporcionada y dependen del modelo base de Meta, no de este repositorio. Como innovación técnica destacable, el paquete automatiza la provisión de SFPI 7.96.0 en un entorno virtual, gestiona caché de modelos con tt-model-manager y precompila los kernels TT-NN en el primer arranque; un segundo arranque tardó 42 segundos en 4 núcleos de un Ryzen 9 9950X.

## Capacidades

- Generación de texto en modo instruct (pipeline text-generation).
- Soporte de tool calling: el repositorio incorpora una comprobación específica (`tt-model check --tools`) y la actualización del 27 de diciembre de 2026 añade resultados de herramientas en el formato propio del modelo, errores claros para peticiones inválidas y conservación de etiquetas de herramienta en las respuestas.
- Compatibilidad con la API de OpenAI mediante el servidor HTTP incluido, con una sola petición concurrente (max_num_seqs = 1).
- Capacidades multilingües: no disponibles en la información proporcionada.
- En el contexto de Llama 3.2, el modelo base incorpora la etiqueta think (etiquetas think) para modos de razonamiento adicionales según la documentación de Meta; la model card de este paquete no lo detalla.
- No se documentan capacidades de visión ni de audio en este repositorio.

## Casos de uso

- Servicio local de completado de texto en entornos Tenstorrent: desplegar el modelo con `tt-model serve` en una P150 o p300 y consumirlo desde clientes compatibles con la API de OpenAI sin infraestructura NVIDIA.
- Asistentes con tool calling en flujos de desarrollo: usar `tt-model check --tools` para validar el formato de invocación de funciones antes de integrar el modelo en agentes de código.
- Evaluación de eficiencia energética por token: el repositorio ofrece cifras medidas de Julios por token (0,665 J/tok en P150 con 1 usuario), lo que permite comparar el coste de inferencia en Blackhole frente a GPU convencionales.
- Prototipado en QuietBox 2: aprovechar las cuatro tarjetas Blackhole p300c (180 W TDP) para experimentar con perfiles de 1, 2 y 4 chips y observar el escalado de TTFT, throughput y potencia.
- Automatización de pipelines internos de generación de texto de baja concurrencia: con ISL 512 y OSL 128 el perfil P150 alcanza 103,03 tokens/s y 87,6 ms de TTFT, suficiente para tareas por lotes secuenciales.
- Integración en entornos de CI para validación de respuestas: el comando `tt-model check "Say hello in one sentence."` sirve como prueba de humo reproducible tras cada compilación de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,6 | 5.845,9 | 103,03 | 76,2 | 0,665 | 1 chip bfp8-packed (d4096: 91,61) |
| p300 | 512 | 128 | 1 | 61,0 | 8.398,7 | 159,79 | 135,0 | 0,797 | 2 chips bfp8-packed (d4096: 136,20) |
| p300x2 | 512 | 128 | 1 | 50,4 | 10.168,0 | 165,14 | 221,5 | 1,232 | 4 chips bfp8-packed (d4096: 142,95) |

Para divergencia KL y precisión en comprobaciones de respuesta se remite a Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: tarjeta Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips); software Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.
- Memoria de pesos: 3,79 GB en bfp8-packed (sin cargar el modelo en VRAM convencional).
- No es compatible con GPU consumer NVIDIA ni con ejecución en CPU documentada en este repositorio.
- Despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`; el servidor es compatible con OpenAI y limita a max_num_seqs = 1 y max_model_len = 4224.
- Latencia y throughput: TTFT de 87,6 ms (P150) a 50,4 ms (p300x2); generación de 103,03 a 165,14 tokens/s; consumo de 0,665 a 1,232 J/tok.
- Primer arranque: compila kernels TT-NN; arranques posteriores ~42 s en 4 núcleos de Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-tt-model | 3B (BFP8) | 4.224 tokens en servidor | 103-165 tok/s single request (Blackhole) | Llama 3.2 Community + Apache-2.0 (scripts) | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K tokens (modelo base) | no disponible en esta informacion | Llama 3.2 Community License | Hugging Face (oficial) |
| Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix | 3B (BFP8) | no disponible | metricas KL y answer-check | Llama 3.2 Community License | Hugging Face |

La diferencia principal frente al modelo base de Meta es el límite de contexto efectivo (4.224 tokens frente a 128K) y el hardware objetivo (Blackhole frente a GPU). Las métricas de calidad comparativas no están disponibles.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (max_num_seqs = 1): no apto para producción con carga paralela alta.
- Contexto recortado a 4.224 tokens en el servidor incluido, muy inferior al del modelo base.
- Sin datos publicados de idiomas soportados ni de benchmarks de calidad; el rendimiento en tareas específicas no está validado en la model card.
- Riesgo de alucinación inherente al modelo base de 3B; no hay estudios de calibración publicados en este repositorio.
- La licencia Llama 3.2 Community impone restricciones y obligaciones (política de uso aceptable, atribución); verificar antes de uso comercial.
- Proyecto de comunidad independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Depende de versiones concretas de ttnn (0.83.0), TT-KMD (>= 2.11) y SFPI (7.96.0); actualizaciones del stack pueden romper la compatibilidad.
- Solo Linux x86_64; no hay soporte documentado para Windows, macOS o ARM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Herramienta de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq

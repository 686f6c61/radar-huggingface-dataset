# Xylolabs/Llama-3.2-1B-Instruct-tt-model

## Resumen

Llama-3.2-1B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.2-1B-Instruct sobre hardware Tenstorrent Blackhole (chip P150, y también sobre configuraciones p300 y p300x2). No se trata de un modelo entrenado desde cero, sino de un bundle de inferencia que combina pesos cuantizados en formato bfp8-packed con un servidor HTTP compatible con la API de OpenAI, gestionado mediante tt-model-manager y soportado por tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El modelo base es un transformer decoder-only de 1.240 millones de parámetros con una ventana de contexto de 128.000 tokens en su versión original, ajustado para instrucciones y con soporte multilingüe oficial de ocho idiomas. La relevancia de esta ficha radica en que demuestra la portabilidad de un modelo Llama 3.2 a aceleradores no-GPU (ASIC Tensix de Tenstorrent), con métricas de rendimiento publicadas en un QuietBox 2 con cuatro chips Blackhole p300c.

Al estar orientado a un nicho de hardware específico, el paquete incluye requisitos estrictos: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 y el chip Blackhole P150. El servidor es de petición única (max_num_seqs = 1) y la longitud máxima configurada es de 4.224 tokens, muy por debajo del contexto nativo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base meta-llama/Llama-3.2-1B-Instruct) |
| Parametros totales | 1.240 millones (1B, según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens en la configuración del servidor (contexto nativo del modelo base: 128.000 tokens) |
| Tipos de cuantizacion | bfp8-packed (formato BFP8 empaquetado para Tensix) |
| Idiomas soportados | No disponible en la ficha; el modelo base declara oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | llama3.2 (pesos); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 2,09 GB); pesos cargados desde Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix (commit `1fd9664a95ab`) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct, un transformer decoder-only con atención por grupos (GQA) y normalización RMSNorm, entrenado por Meta con ajuste supervisado y preferencia (RLHF/DPO) sobre el modelo base preentrenado. Xylolabs no ha reentrenado ni afinado los pesos: el trabajo consiste en cuantizar los pesos a bfp8-packed y compilar los kernels Tensix necesarios para ejecutar el grafo de inferencia en el ASIC Blackhole mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0.

La innovación técnica del bundle es la integración con tt-model-manager, que permite descargar, servir y comprobar el modelo con comandos (`tt-model pull`, `tt-model serve`, `tt-model check`) y expone un endpoint HTTP compatible con OpenAI. La primera ejecución compila kernels TT-NN por cada longitud de prompt en la caché `.tt-cache`, lo que introduce latencia de arranque adicional. No se documentan detalles sobre el dataset de entrenamiento del modelo base ni sobre el proceso de cuantización más allá del formato bfp8-packed.

## Capacidades

- Generación de texto en modo chat e instrucciones, heredadas del modelo base Llama 3.2 1B Instruct.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 1B parámetros.
- Generación de código y matemáticas elementales, con calidad propia de un modelo de 1B.
- Soporte de tool calling / function calling: el bundle incluye el comando `tt-model check --tools` para verificar esta capacidad.
- Capacidades multilingües según el modelo base (ocho idiomas oficiales), aunque la ficha del bundle no las declara explícitamente.
- Servidor HTTP compatible con OpenAI para integración con clientes estándar.
- No incluye visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Prototipado en hardware Tenstorrent: desarrolladores que quieran validar cargas de trabajo de LLM sobre Blackhole P150 o QuietBox 2 sin depender de GPU, usando el servidor OpenAI-compatible para conectar clientes existentes.
- Inferencia de baja potencia en el borde: el perfil p150 consume 67,5 W con 243,77 tokens/s de generación, adecuado para entornos con restricciones térmicas o de consumo donde una GPU no es viable.
- Asistentes conversacionales ligeros: con 4.224 tokens de contexto y 1B parámetros, el modelo puede gestionar diálogos cortos de atención al cliente o asistentes de documentación en entornos internos.
- Generación de código asistida en entornos de desarrollo locales: el soporte de tool calling permite integrarlo en flujos de autocompletado o agentes simples con llamadas a funciones.
- Evaluación comparativa de aceleradores: las métricas publicadas (TTFT, pp, tg, J/tok) permiten comparar configuraciones de 1, 2 y 4 chips Blackhole para dimensionar despliegues.
- Educación e investigación en arquitecturas no-GPU: útil para estudiar cómo se mapean operaciones de transformer a un ASIC Tensix y cómo afecta la cuantización bfp8 a la calidad de salida.
- Servicio de inferencia de petición única en laboratorio: con max_num_seqs = 1, encaja en escenarios de pruebas, demos o validación de prompts donde no se requiere concurrencia.

## Benchmarks y rendimiento

La model card publica métricas de rendimiento de inferencia (no benchmarks de calidad como MMLU o HumanEval) medidas en QuietBox 2 con cuatro chips Blackhole p300c a 180 W TDP y ttnn 0.83.0:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 38,5 | 13.300,6 | 243,77 | 67,5 | 0,255 | 1 chip bfp8-packed (d4096: 212,08) |
| p300 | 512 | 128 | 1 | 26,0 | 19.729,8 | 353,80 | 125,1 | 0,327 | 2 chips bfp8-packed (d4096: 300,50) |
| p300x2 | 512 | 128 | 1 | 27,4 | 18.677,6 | 350,56 | 190,6 | 0,499 | 4 chips bfp8-packed (d4096: 300,34) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix para datos de divergencia KL y precisión de verificación de respuestas.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole P150 (1 chip) o configuraciones p300 (2 chips) y p300x2 (4 chips) en QuietBox 2.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh` si es necesario), ttnn 0.83.0, tt-model-manager.
- VRAM: no aplica; los pesos bfp8-packed ocupan 2,09 GB en el dispositivo Tensix. No se especifica memoria on-chip requerida.
- GPU: no se usa GPU; el bundle está diseñado exclusivamente para aceleradores Tenstorrent.
- Consumo: 67,5 W en p150, 125,1 W en p300 y 190,6 W en p300x2 según la tabla de rendimiento.
- Despliegue: `tt-model pull Xylolabs/Llama-3.2-1B-Instruct-tt-model --with-weights`, `tt-model serve ... --port 20000`, con comprobación mediante `tt-model check` y `tt-model check --tools`.
- Latencia y throughput: TTFT de 26-38,5 ms para ISL 512 y OSL 128 con un usuario; generación de 243,77 tokens/s en p150 y 353,80 tokens/s en p300.
- Concurrencia: servidor de petición única (max_num_seqs = 1); no soporta batching concurrente.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-tt-model (Xylolabs) | 1,24B | 4.224 tokens en servidor (128K nativo) | llama3.2 (pesos) + Apache-2.0 (bundle) | Blackhole P150 / p300 (ASIC Tensix) | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | llama3.2 | GPU, CPU | Hugging Face, ampliamente usado |
| Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix | 1,24B | No disponible | llama3.2 | Blackhole (pesos bfp8-packed) | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del bundle frente a alternativas de la misma categoría. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Servidor de petición única: max_num_seqs = 1 impide atender varias solicitudes concurrentes, lo que limita su uso en producción con múltiples usuarios.
- Contexto efectivo reducido: max_model_len = 4.224 tokens frente a los 128.000 tokens nativos del modelo base; no se puede aprovechar el contexto largo.
- Compilación inicial de kernels: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, añadiendo latencia de arranque.
- Dependencia estricta de hardware: requiere Blackhole P150 o configuraciones p300/p300x2, TT-KMD >= 2.11, SFPI 7.96.0 y Linux x86_64; no funciona en GPU ni CPU convencionales.
- Calidad propia de un modelo de 1B parámetros: riesgo de alucinación y errores en razonamiento complejo, matemáticas avanzadas y código de producción.
- Idiomas: la ficha del bundle no declara idiomas soportados; el modelo base cubre ocho idiomas pero la calidad en idiomas distintos del inglés es limitada en un modelo de 1B.
- Licencia: los pesos siguen la licencia llama3.2 de Meta, con sus restricciones de uso comercial y atribución; los scripts del bundle son Apache-2.0.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin métricas de calidad publicadas: no hay datos de MMLU, HumanEval o GSM8K en la información disponible, por lo que la degradación por cuantización bfp8 no está cuantificada en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- tensix-runner (repositorio): https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels (repositorio): https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq (repositorio): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager

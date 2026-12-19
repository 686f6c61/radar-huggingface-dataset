# rickybrent/Spectre-37B-v1-HYPERFLARE

## Resumen

Spectre-37B-v1-HYPERFLARE es un paquete de inferencia firmado y multiarquitectura basado en Hyperflare v0.7.7, publicado por el usuario rickybrent. No es un modelo entrenado desde cero, sino un empaquetado optimizado del modelo base TheDrummer/Spectre-37B-v1 (un Gemma 4 BF16 con profundidad ampliada a 72 capas) combinado con la cabeza de borrador MTP de 4 capas TheDrummer/Artemis-31B-v1.2-MTP. El paquete incluye cache KV en BF16 sin cuantizar, ventana deslizante circular, visión con `AreaBudget` y soporte de tool calling.

Su relevancia radica en que ofrece ramas específicas por plataforma (`gb202` para RTX PRO 6000 Blackwell `sm_120` y `gb10` para NVIDIA DGX Spark `sm_121`) con un núcleo unificado TP1+TP2 de 139,08 GiB, de modo que el runtime `flare` selecciona automáticamente la rama adecuada y permite ejecutar en paralelo tensorial 1 o 2 desde la misma descarga. Está pensado para despliegues locales de alta gama con contexto de hasta 262.144 tokens y decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con profundidad ampliada a 72 capas (BF16), más cabeza MTP de 4 capas |
| Parametros totales | 37B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (límite de contexto configurado) |
| Tipos de cuantizacion | BF16 sin cuantizar (pesos y KV cache en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `license_name: apache-license-2.0` y enlace a términos de Google Gemma) |
| Formato de pesos | Formato propietario de Hyperflare (`flare`), con ramas `gb202` y `gb10`; tamaño de repo 149,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Gemma 4 de 72 capas con profundidad ampliada respecto al original, en precisión BF16. Sobre él se acopla una cabeza de borrador MTP (Multi-Token Prediction) de 4 capas en BF16 procedente de Artemis-31B-v1.2-MTP, que habilita decodificación especulativa con anchos de especulación de 1, 2, 4 y 6 tokens. El paquete incorpora además cache KV circular de ventana deslizante, visión con `AreaBudget` y exportación de metadatos de muestreo con `temperature = 1` fijada.

El empaquetado se realizó con Hyperflare v0.7.7 y las recetas `local-inference-lab/hyperflare-recipes` (commit `fcdc6a5c`), con flags como `--tp 1,2`, `--max-concurrency 1:1,2:4`, `--prefill-chunk-size 4096`, `--mtp-draft-tokens 5`, `--speculative-token-capacity 6` y `--kv-cache-dtype bf16`. No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modalidad image-text-to-text (entrada de imagen y texto).
- Razonamiento y conversación multi-turno con contexto largo de hasta 262.144 tokens.
- Soporte de tool calling / function calling (verificado con la herramienta `get_weather`).
- Capacidades de visión verificadas (prueba con imagen PNG sólida de 64×64).
- Decodificación especulativa mediante MTP con anchos de 1, 2, 4 y 6.
- Cache KV circular de ventana deslizante para gestionar contextos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local de alta gama: el modelo procesa imágenes y texto con un contexto de 262.144 tokens, adecuado para analizar documentos extensos con figuras o capturas en una única sesión.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y tool calling para consultar sistemas externos (por ejemplo, estado de pedidos) mediante function calling.
- Análisis de documentos técnicos con visión: interpreta diagramas, tablas e imágenes junto a texto largo, útil para revisión de informes o documentación de ingeniería.
- Generación y revisión de código asistida: el soporte de tool calling permite integrarlo en pipelines que invocan herramientas de compilación o pruebas, aunque no se detallan benchmarks de código.
- Despliegue en estación de trabajo con RTX PRO 6000 Blackwell: con TP1 en una sola GPU de 96 GB ofrece 38,2 tok/s y 262.144 tokens de KV, apto para prototipado e investigación local.
- Servicio de inferencia en clúster de dos DGX Spark: con TP2 vía RoCE-ring alcanza 1.048.576 tokens de KV y 10,4 tok/s, útil para entornos de laboratorio con memoria distribuida.
- Evaluación de decodificación especulativa: la cabeza MTP y los anchos de especulación configurables lo hacen adecuado para experimentar con aceptación especulativa (22,9–29,8 % en las pruebas publicadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen métricas de rendimiento de inferencia verificadas en vivo con `flare v0.7.7`:

| Plataforma / despliegue | KV pool (tokens) | Memoria | Wall tok/s | GPU decode tok/s | TPOT | Aceptación MTP | Tools | Vision |
|---|---:|---|---:|---:|---:|---:|---|---|
| `gb202-tp1` (1× RTX PRO 6000) | 262.144 | 97.210 MiB VRAM | 38,2 | 39,3 | 25,4 ms | 130/436 (29,8 %) | PASS | PASS |
| `gb202-tp2` (2× RTX PRO 6000) | 1.153.024 | 97.239 / 97.219 MiB VRAM | 60,8 | 62,5 | 16,0 ms | 117/422 (27,7 %) | PASS | PASS |
| `gb10-tp1` (1× DGX Spark) | 262.144 | 108 GiB / 123 GiB RAM | 6,1 | 6,22 | 160,9 ms | 134/584 (22,9 %) | PASS | PASS |
| `gb10-tp2-cluster` (2× DGX Spark) | 1.048.576 | 99 GiB / 123 GiB RAM (rank 0) | 10,4 | 10,54 | 95,0 ms | 117/505 (23,2 %) | PASS | PASS |

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 70,8 GiB de asignación fija por rango en TP1 y 38,98 GiB por rango en TP2 para `gb202`; en `gb10` TP1 usa 70,80 GiB y TP2 38,82 GiB por rango.
- GPU recomendadas: RTX PRO 6000 Blackwell (`sm_120`, 96 GB) y NVIDIA DGX Spark (`sm_121`, 128 GB). El paquete está específicamente preparado para estas plataformas.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamaño del modelo en BF16 y la asignación de memoria requerida.
- Opciones de despliegue: runtime oficial `flare v0.7.7` de NVIDIA/hyperflare-inference, con soporte TP1 y TP2 (PCIe en `gb202`, RoCE-ring en `gb10`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TPOT de 25,4 ms en `gb202-tp1`, 16,0 ms en `gb202-tp2`, 160,9 ms en `gb10-tp1` y 95,0 ms en `gb10-tp2-cluster`; throughput de 38,2 a 60,8 tok/s en `gb202` y de 6,1 a 10,4 tok/s en `gb10`.
- Concurrencia: 1/1 (texto/imagen) en TP1 y 4/4 en TP2; tamaño de chunk de prefill de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spectre-37B-v1-HYPERFLARE | 37B (Gemma 4, 72 capas) | 262.144 | Apache 2.0 | Paquete Hyperflare para `gb202`/`gb10` | Visión, MTP, KV BF16, tool calling |
| TheDrummer/Spectre-37B-v1 | 37B | No disponible | No disponible | Hugging Face | Modelo base sin empaquetado Hyperflare |
| TheDrummer/Artemis-31B-v1.2-MTP | 31B (cabeza MTP de 4 capas) | No disponible | No disponible | Hugging Face | Origen de la cabeza de borrador MTP |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La nota del autor advierte de que las cabezas de borrador MTP pueden afectar a las respuestas generadas.
- La temperatura está fijada a 1 en los metadatos exportados, lo que provoca fluctuación en la aceptación MTP entre muestras y reduce el control sobre la determinación de la salida.
- El paquete está restringido a plataformas `gb202` y `gb10`; no hay soporte documentado para otras GPU.
- La licencia se declara como Apache 2.0 pero enlaza a los términos de Google Gemma (`license: other` en metadatos), por lo que conviene revisar las condiciones de uso comercial antes de producción.
- Es un proyecto personal, no un producto de Google; no hay garantías de soporte ni mantenimiento.
- No se especifican sesgos conocidos, idiomas soportados ni riesgos de alucinación documentados.
- El tamaño del repositorio (149,5 GB) y la asignación de memoria (hasta ~97 GiB en `gb202-tp1`) implican requisitos de hardware muy elevados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rickybrent/Spectre-37B-v1-HYPERFLARE
- Modelo base Spectre-37B-v1: https://huggingface.co/TheDrummer/Spectre-37B-v1
- Modelo base Artemis-31B-v1.2-MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Runtime Hyperflare v0.7.7: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.7
- Licencia Apache 2.0 (términos Gemma): https://ai.google.dev/gemma/apache_2
- Recetas Hyperflare: `local-inference-lab/hyperflare-recipes` (commit `fcdc6a5c`)

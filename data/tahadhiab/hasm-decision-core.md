# tahadhiab/hasm-decision-core

## Resumen

Hasm-decision Core (v1.0.0) es un pack de decisión semántica y enrutamiento de herramientas calibrado, orientado prioritariamente al árabe (árabe estándar moderno y dialecto yemení), exportado a ONNX. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`) y toma como modelo base `oddadmix/laya-arabic`, cuantizado y convertido a ONNX. El problema que resuelve es la clasificación de intención y la selección de herramientas en flujos de agentes, con umbrales de decisión calibrados para reducir falsos positivos.

El artefacto principal es un `model_fp32.onnx` de 1227,87 MB en un repositorio de 1,4 GB, con una paridad de 0/300 cambios frente a la implementación en PyTorch, lo que indica que la exportación preserva el comportamiento del modelo original. Se distribuye junto a un servidor MCP y una CLI (`hasm_decision[core,server]`), y está pensado para su uso en entornos de agentes con computer-use.

Es relevante porque cubre un nicho poco atendido: enrutamiento de decisiones y herramientas en árabe, incluyendo dialecto yemení, con métricas de calibración publicadas (FAR, umbrales globales) y un paquete de despliegue reproducible. El proyecto está en estado incipiente (0 descargas y 0 likes en el momento de la ficha), por lo que la validación externa es todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `oddadmix/laya-arabic`, exportada a ONNX |
| Parametros totales | No disponible (el artefacto ONNX en fp32 pesa 1227,87 MB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el pack publicado usa fp32; el repositorio incluye soporte de cuantizacion via ONNX Runtime y Tencent NCNN) |
| Idiomas soportados | Árabe (estándar moderno y yemení) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`) |

## Arquitectura y entrenamiento

La arquitectura parte de `oddadmix/laya-arabic`, un modelo de lenguaje árabe, del que se deriva un clasificador semántico de decisión y enrutamiento de herramientas. El modelo base también aparece como modelo cuantizado (`base_model:quantized:oddadmix/laya-arabic`), y el README cita como base adicional `silma-ai/silma-embedding-matryoshka-v0.1`, aunque no detalla qué componente aporta cada uno. La exportación a ONNX se realizó manteniendo 0/300 discrepancias frente a PyTorch, lo que indica una conversión fiel.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El trabajo destacable es la calibración de umbrales de decisión: se pasa de un umbral global `T_global=3.4051` a `T_global=1.2933` con `min_T=1.0`, lo que reduce el ratio de falsos positivos en casos negativos. El proyecto se inspira en `nomeda-lab/arabic-decision-benchmark` y se evaluó sobre el dataset `tahadhiab/hasm-decision-eval-ar`.

## Capacidades

- Clasificación de texto y decisión semántica orientada a intención.
- Enrutamiento de herramientas para flujos de agentes.
- Calibración de umbrales para controlar falsos positivos (FAR).
- Soporte de árabe estándar moderno y dialecto yemení.
- Soporte de inglés como idioma secundario.
- Exportación a ONNX para inferencia en CPU con ONNX Runtime.
- Integración con servidor MCP mediante `hasm-decision serve`.
- Capacidad de computer-use declarada en las etiquetas del modelo.
- No se documentan capacidades de generación libre, visión, audio ni tool calling conversacional.

## Casos de uso

- Enrutamiento de herramientas en agentes árabes: el modelo clasifica la intención del usuario y selecciona la herramienta adecuada, usando los umbrales calibrados para evitar activaciones espurias en entradas negativas.
- Filtro previo de solicitudes en atención al cliente en árabe: decide si una consulta requiere escalar a una herramienta o a un operador humano, con control del ratio de falsos positivos.
- Modo thinking/computer-use en aplicaciones de escritorio: las etiquetas `computer-use` y `mcp` sugieren su uso para decidir si una acción debe ejecutarse sobre la interfaz, aunque la documentación no detalla el protocolo.
- Despliegue en servidor MCP: `hasm-decision serve --pack onnx --pack-dir ./models/core --port 8080` expone el clasificador como servicio para otros agentes.
- Evaluación de sistemas de decisión en árabe: el paquete se puede usar como referencia para medir FAR y precisión sobre el dataset `hasm-decision-eval-ar`.
- Inferencia en CPU sin GPU: el artefacto ONNX fp32 permite ejecutar el modelo en entornos Linux con 4 hilos y unos 2,3 GB de RSS, útil en entornos con recursos limitados.
- Normalización de dialecto yemení en pipelines de NLU: el modelo mantiene precisión específica para yemení (0.8857), lo que permite clasificar variantes dialectales que los modelos de árabe estándar suelen tratar con menos precisión.

## Benchmarks y rendimiento

| Metrica | Antes (`T_global=3.4051`) | Despues (`T_global=1.2933`, `min_T=1.0`) |
|---|---:|---:|
| MSA Accuracy (Suite A) | 0.9000 | 0.9083 |
| Yemeni Accuracy (Suite A) | 0.8857 | 0.8857 |
| `opt_10 FAR` | 0.4583 | 0.3750 |
| ONNX Parity Flips | 0 / 300 | 0 / 300 |
| Linux CPU limpio (`4 threads`, `n=50`) | p50 270.42 ms | p95 441.34 ms |
| `peak_rss_mb` | — | 2324.09 MB |

## Requisitos de hardware

- VRAM para inferencia: no se publica; el artefacto fp32 de 1227,87 MB sugiere un requisito de memoria aproximado de entre 1,5 y 2,5 GB en GPU o RAM.
- Memoria RAM medida en CPU: `peak_rss_mb` de 2324,09 MB en Linux con 4 hilos.
- GPU recomendadas: no disponible. El modelo está exportado a ONNX y la documentación recomienda ejecución en CPU.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del artefacto es compatible con GPUs de consumo de 4 GB o más en fp32, pero no hay datos publicados.
- Opciones de despliegue: ONNX Runtime, Tencent NCNN, servidor MCP propio (`hasm-decision serve`), CLI `hasm-decision pull`.
- Latencia: p50 de 270,42 ms y p95 de 441,34 ms en CPU Linux con 4 hilos sobre una muestra de 50 casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hasm-decision Core | No disponible (ONNX 1227,87 MB) | No disponible | MSA 0.9083, Yemeni 0.8857 | Apache-2.0 | ONNX, MCP, Hugging Face |
| `oddadmix/laya-arabic` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `silma-ai/silma-embedding-matryoshka-v0.1` | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `nomeda-lab/arabic-decision-benchmark` | No aplica (benchmark) | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos adicionales sobre modelos equivalentes de clasificación de decisión en árabe.

## Limitaciones y advertencias

- El proyecto tiene 0 descargas y 0 likes en el momento de la ficha; la validación comunitaria es nula.
- Los benchmarks publicados provienen del propio autor y se evalúan sobre su propio dataset (`hasm-decision-eval-ar`), sin comparación con modelos externos.
- El ratio de falsos positivos `opt_10 FAR` es aún de 0.3750, considerable en aplicaciones sensibles.
- La precisión en dialecto yemení (0.8857) es inferior a la de árabe estándar (0.9083).
- No se documenta el tamaño del modelo en parámetros ni la longitud de contexto, lo que dificulta planificar el despliegue.
- No hay información sobre sesgos, alucinación o comportamiento fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `oddadmix/laya-arabic` tiene términos propios que no se detallan en la model card y deben verificarse antes de producción.
- El README menciona `model_fp32.onnx` y un servidor MCP, pero no documenta la API del servidor ni el esquema de entrada/salida.
- La etapa de cuantización se menciona en los tags (`base_model:quantized`), pero no se publican artefactos cuantizados en el pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decision-core
- Repositorio GitHub: https://github.com/tahadeab-ai/Hasm-decision
- Space en vivo: https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Dataset de evaluación: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Benchmark de inspiración: `nomeda-lab/arabic-decision-benchmark` (referencia citada en la model card)

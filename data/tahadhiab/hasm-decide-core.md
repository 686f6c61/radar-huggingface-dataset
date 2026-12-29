# tahadhiab/hasm-decide-core

## Resumen

Hasm-decision Core (v1.0.0) es un modelo de clasificación de texto en ONNX, orientado a la toma de decisiones semántica calibrada y al enrutamiento de herramientas (tool routing) en árabe, con soporte de árabe estándar moderno (MSA) y árabe yemení, además de inglés. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (tahadhiab) y se publica bajo licencia Apache-2.0. Deriva del modelo base `oddadmix/laya-arabic` y se distribuye como empaquetado ONNX (`model_fp32.onnx`, 1227,87 MB) con paridad verificada frente a PyTorch.

El modelo aborda un problema concreto: decidir entre opciones o rutar llamadas a herramientas en entornos donde el árabe —y en particular las variantes dialectales como el yemení— suele estar mal cubierto por los clasificadores entrenados principalmente en inglés. Incorpora calibración de umbrales (con un `T_global` ajustado de 3,4051 a 1,2933 y un `min_T` de 1,0) para reducir falsos positivos en decisiones de baja confianza.

Es relevante ahora porque integra etiquetas y flujos propios de agentes (MCP, computer-use, decision-making) y expone una CLI y un servidor de inferencia (`hasm-decision serve`) pensados para desplegarse en CPU, lo que lo hace utilizable en pipelines de agentes con requisitos de privacidad o coste donde no se quiere depender de una API externa. El repositorio pesa 1,4 GB y fue creado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `oddadmix/laya-arabic`; exportado a ONNX Runtime |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se documentan cuantizaciones; se distribuye un artefacto `model_fp32.onnx` en FP32 |
| Idiomas soportados | Árabe (MSA y yemení) e inglés (`ar`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`); runtime también compatible con Tencent NCNN según los créditos |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX de un backbone de tipo transformer procedente de `oddadmix/laya-arabic`, adaptado a una tarea de clasificación de texto (`pipeline_tag: text-classification`). La model card indica que la exportación se validó contra la implementación original en PyTorch con `0 / 300` paridad flips, es decir, cero discrepancias en 300 casos de prueba entre ambas implementaciones. También se cita `silma-ai/silma-embedding-matryoshka-v0.1` como modelo base de créditos, lo que sugiere el uso de representaciones tipo embedding para la capa de decisión.

El entrenamiento se orienta a decisiones semánticas y enrutamiento de herramientas, con dos componentes destacados: un ajuste de calibración de umbrales (`T_global` de 3,4051 a 1,2933, con `min_T=1.0`) que reduce la tasa de falsos positivos (`opt_10 FAR`: de 0,4583 a 0,3750) manteniendo la precisión; y una evaluación específica en dos variantes de árabe. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Clasificación de texto y toma de decisiones semántica en árabe estándar moderno (MSA) y árabe yemení, con soporte adicional de inglés.
- Enrutamiento de herramientas (tool routing) y soporte del protocolo MCP, orientado a agentes que deben seleccionar acciones.
- Capacidades asociadas a computer-use, según las etiquetas declaradas por el autor.
- Salidas calibradas con umbral configurable, útil para decidir cuándo responder y cuándo abstenerse.
- Inferencia en CPU mediante ONNX Runtime, con CLI y servidor HTTP incluidos en el paquete `hasm_decision`.
- Compatibilidad con Tencent NCNN como runtime alternativo.
- No se documentan capacidades de generación libre, visión, audio ni razonamiento multi-paso autónomo más allá del enrutamiento.

## Casos de uso

- Atención al cliente en árabe yemení: el modelo permite clasificar la intención de la consulta y decidir la acción correcta (transferir a un agente, activar una herramienta) con calibración de umbral, reduciendo falsos positivos en mensajes ambiguos.
- Enrutamiento de herramientas en agentes MCP: dada una petición del usuario en árabe o inglés, el modelo selecciona la herramienta adecuada, integrándose en servidores basados en el estándar MCP.
- Automatización de flujos administrativos con variantes dialectales: sectores como banca o telecomunicaciones en Yemen pueden clasificar solicitudes en dialecto sin traducir previamente al inglés.
- Despliegue en CPU con requisitos de privacidad: la CLI `hasm-decision serve` y el formato ONNX permiten ejecutar inferencia local sin depender de APIs externas, con una latencia de referencia de ~270 ms en el percentil 50 en Linux CPU con 4 hilos (n=50).
- Filtrado y moderación de decisiones en pipelines de agentes: el modelo actúa como capa previa que determina si una acción propuesta cumple los criterios semánticos antes de ejecutarse.
- Búsqueda y triaje en corpus árabes multilingües: clasificación de textos en MSA e inglés en un único modelo, con 0,9083 de precisión en MSA según Suite A.
- Evaluación comparativa en investigación: el dataset `tahadhiab/hasm-decision-eval-ar` y los benchmarks publicados sirven como referencia para medir sistemas de decisión en árabe.

## Benchmarks y rendimiento

| Metric | Before (`T_global=3.4051`) | After (`T_global=1.2933`, `min_T=1.0`) |
| --- | ---: | ---: |
| MSA Accuracy (Suite A) | 0,9000 | 0,9083 |
| Yemeni Accuracy (Suite A) | 0,8857 | 0,8857 |
| `opt_10 FAR` | 0,4583 | 0,3750 |
| ONNX Parity Flips | 0 / 300 | 0 / 300 |
| Clean Linux CPU (`4 threads`, `n=50`) | p50 270,42 ms | p95 441,34 ms |
| `peak_rss_mb` | — | 2324,09 MB |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores (no hay MMLU, HumanEval ni GSM8K).

## Requisitos de hardware

- VRAM para inferencia: no se proporciona estimación de VRAM GPU; la model card reporta una memoria residente pico en CPU de 2324,09 MB (`peak_rss_mb`).
- GPU recomendadas: no disponible; la validación oficial se hizo en CPU Linux con 4 hilos.
- Cabida en GPU de consumo: no disponible para GPU; el modelo puede ejecutarse en CPU con ~2,3 GB de RAM.
- Opciones de despliegue: ONNX Runtime (servidor propio con `hasm-decision serve --pack onnx --pack-dir ./models/core --port 8080`), Tencent NCNN mencionado como runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 270,42 ms y p95 441,34 ms en CPU Linux con 4 hilos y n=50; el throughput no se indica.

## Comparativa con modelos similares

No disponible. La model card no ofrece comparaciones con modelos alternativos de clasificación de decisiones en árabe; los benchmarks publicados son internos (antes y después de la calibración) y no frente a terceros.

## Limitaciones y advertencias

- Modelo de clasificación y enrutamiento; no es un modelo generativo y no debe esperarse generación de texto libre.
- Cobertura lingüística declarada limitada a árabe (MSA y yemení) e inglés; no se garantiza calidad en otros dialectos árabes.
- La calibración de umbrales (`T_global`, `min_T`) es un parámetro crítico: usar el valor por defecto puede cambiar la tasa de falsos positivos (la tabulación muestra `opt_10 FAR` de 0,4583 antes y 0,3750 después).
- Riesgo de alucinación o falsos positivos en decisiones ambiguas: el modelo queda limitado por la calidad de la etiqueta de decisión buscada.
- Elementos de funcionalidad como MCP y computer-use aparecen como etiquetas; la documentación no detalla la extensión real de estas capacidades ni su validación.
- Licencia Apache-2.0: permite uso comercial con atribución; conviene revisar las licencias de los modelos base (`oddadmix/laya-arabic`, `silma-ai/silma-embedding-matryoshka-v0.1`) en caso de redistribución.
- El repositorio indica 0 descargas y 0 likes en el momento de la captura; el proyecto es reciente (creado el 24 de diciembre de 2026) y con escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decision-core
- Repositorio GitHub: https://github.com/tahadeab-ai/Hasm-decision
- Demo en Spaces: https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Dataset de evaluación: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Modelo base: https://huggingface.co/oddadmix/laya-arabic
- Modelo base de créditos: https://huggingface.co/silma-ai/silma-embedding-matryoshka-v0.1
- Benchmark de referencia: https://huggingface.co/nomeda-lab/arabic-decision-benchmark
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab

# shiqianyan/WebNovel-JEV-35B

## Resumen

WebNovel-JEV-35B es un modelo de evaluación y decisión para continuaciones de novelas web en chino, desarrollado por el usuario shiqianyan. Se construye mediante ajuste fino sobre Qwen/Qwen3.5-35B-A3B y autotrust/JEV-35B, una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, con atención lineal híbrida. Su propósito no es generar texto conversacional, sino actuar como juez: clasifica borradores de continuación en tres niveles (pass, revise, reject), detecta continuaciones degradadas, puntúa 12 dimensiones literarias y ordena candidatos por pares.

El modelo se entrenó con supervisión consciente del estado (contexto previo, resumen de personajes y trama, y borrador a evaluar) en dos etapas, seguido de una intervención quirúrgica de pesos espectrales y un entrenamiento con cuantización consciente (QAT) de doble precisión. La versión publicada es un maestro BF16 fusionado de 67,06 GiB que incluye 250 módulos LoRA y una cabeza de decisión de 264 posiciones ya integrados en los pesos, lo que permite servirlo con vLLM sin necesidad de habilitar LoRA. Existen además variantes NVFP4 (23,89 GiB) y GGUF Q4_K_M (20,78 GiB) para despliegues con menos memoria.

Su relevancia radica en que aborda un problema específico y poco cubierto: la evaluación automática de calidad en la generación de novelas web en chino, un dominio donde los modelos generalistas suelen fallar al juzgar coherencia narrativa, consistencia de personajes y ritmo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal híbrida (base Qwen3.5-35B-A3B) |
| Parametros totales | 35B (según model card; recuento no verificado) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (versión publicada); NVFP4 y GGUF Q4_K_M en repositorios derivados |
| Idiomas soportados | Chino (principal), inglés (compatible con instrucciones mixtas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (14 shards, BF16); GGUF disponible en repo separado |
| Pipeline | text-generation (con endpoint /v1/decide para decisión) |
| Tamaño del repositorio | 72,0 GB (pesos BF16 ≈ 67,06 GiB) |
| Modelo base | Qwen/Qwen3.5-35B-A3B y autotrust/JEV-35B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer MoE con atención lineal híbrida que activa 3.000 millones de parámetros por token sobre un total de 35.000 millones. Sobre esa base se aplicó un ajuste fino en dos etapas (Stage-1 y Stage-2) con supervisión consciente del estado: cada muestra incluye el contexto previo, un resumen de estado de personajes y trama, y el borrador de continuación a evaluar. El entrenamiento supervisa conjuntamente la decisión de tres niveles, la detección de degradación, las 12 puntuaciones literarias y la comparación por pares, con técnicas de aumento de datos como el barajado dinámico de opciones, el dropout de estado y la generación de negativos degradados emparejados por longitud para evitar atajos posicionales y de longitud.

Tras el ajuste fino se aplicó una "cirugía de pesos espectral" (Spectral Weight Surgery) para desacoplar el subespacio de la puerta de seguridad y calibración de las capas sobreajustadas, lo que mejoró el error de las 12 dimensiones, la calibración ECE y el rendimiento en ordenación por pares. Después se realizó un entrenamiento con cuantización consciente (QAT) de doble precisión sobre el backbone original sin fusionar (W0), combinando BF16 con cuantización asimétrica de 4 bits por bloques de 32 con estimador de gradiente recto (STE), cubriendo 250 capas lineales y los expertos de las 40 capas MoE, con destilación de objetivos suaves de doble profesor. Finalmente se congeló el LoRA y se recalibró la cabeza de decisión de 264 posiciones mediante borrado ortogonal L1 y validación cruzada de 5 pliegues. Los 250 módulos LoRA (W0 + 2BA) se fusionaron en FP32 sobre BF16 y se reemplazaron las 264 filas de lm_head, produciendo un modelo autónomo.

## Capacidades

- Evaluación de continuaciones de novelas web en chino con decisión de tres niveles (pass / revise / reject).
- Detección de borradores degradados, repetitivos o con relleno mediante una puerta de seguridad binaria (noul).
- Puntuación continua de 12 dimensiones literarias en escala 0–5: consistencia de personajes, carisma, distintividad del diálogo, coherencia argumental, consistencia de ambientación, ritmo, gancho de suspense, recompensa emocional, densidad informativa, detalle visual, naturalidad lingüística y adecuación al género.
- Ordenación por pares de continuaciones candidatas (pairwise ranking).
- Decisión en una sola pasada (System-1) mediante el endpoint /v1/decide, con soporte para elección entre 2 y 256 opciones.
- Compatibilidad con instrucciones mixtas chino-inglés.
- Capacidad de procesamiento de imagen y texto según el tag image-text-to-text, aunque la model card no detalla su uso en el flujo de evaluación.
- No soporta tool calling, agentes multi-paso ni generación conversacional abierta según la propia model card.

## Casos de uso

- Filtrado automático de continuaciones en plataformas de novelas web: el modelo clasifica cada borrador generado por un LLM en pass, revise o reject, permitiendo descartar automáticamente los que presentan problemas graves antes de la revisión humana.
- Interceptación de borradores degradados: la puerta noul detecta repeticiones, relleno y continuaciones incoherentes, reduciendo el coste de revisión manual en pipelines de generación masiva.
- Puntuación de calidad literaria para ranking de candidatos: las 12 dimensiones permiten ordenar múltiples continuaciones generadas para un mismo capítulo y seleccionar la mejor según criterios configurables por el editor.
- Ordenación por pares en sistemas de selección de best-of-N: dado un conjunto de continuaciones candidatas, el modelo compara pares y produce un ranking consistente, útil cuando la puntuación absoluta es menos fiable que la comparación relativa.
- Control de calidad en pipelines de generación aumentada: integrado como paso de verificación entre la generación de un capítulo y su publicación, el modelo actúa como juez automático que decide si el texto cumple los umbrales de calidad.
- Evaluación de modelos generadores de novelas: investigadores que desarrollan modelos de generación de ficción china pueden usar WebNovel-JEV-35B como evaluador automático en sus benchmarks, sustituyendo o complementando la evaluación humana.
- Recalibración de umbrales por género o editorial: la configuración de calibración por tipo de tarea (noul, score, choice) permite ajustar la sensibilidad de las decisiones según las necesidades de cada plataforma.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluación (22 libros no vistos en entrenamiento, 116 muestras individuales con 100 continuaciones normales y 16 degradadas, más 21 pares de comparación), pero la tabla de resultados aparece truncada en la información proporcionada. No se han publicado resultados numéricos completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para la versión BF16: aproximadamente 67 GiB de pesos más overhead de inferencia; se recomienda GPU de 80 GB o superior.
- GPU recomendadas para BF16: H100 80GB, A100 80GB, RTX PRO 6000 Blackwell 96GB (entorno de validación declarado).
- Versión NVFP4: 23,89 GiB, apta para GPU con 24 GB o más (por ejemplo RTX 4090).
- Versión GGUF Q4_K_M: 20,78 GiB de pesos principales, ejecutable con llama.cpp en GPU consumer de 24 GB o en CPU con suficiente RAM.
- Opciones de despliegue: vLLM con el script serve.sh incluido (sin necesidad de --enable-lora), llama.cpp para la versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WebNovel-JEV-35B | 35B totales (3B activos) | No disponible | Apache-2.0 | Hugging Face (BF16, NVFP4, GGUF) | Especializado en evaluación de novelas web chinas |
| Qwen3.5-35B-A3B (base) | 35B totales (3B activos) | No disponible | Apache-2.0 | Hugging Face | Modelo generalista; no especializado en juicio literario |
| JEV-35B (autotrust) | No disponible | No disponible | No disponible | Hugging Face | Base intermedia del ajuste fino; no disponible en detalle |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para evaluación de continuaciones de novelas web en chino; no es adecuado para conversación general, preguntas abiertas, generación de código ni evaluación literaria en otros idiomas.
- No genera opiniones de revisión en lenguaje natural: su salida es una decisión probabilística en una sola pasada, no un texto explicativo.
- El recuento de parámetros de 35B no está verificado y no debe usarse para inferir el tamaño real de los pesos.
- La model card está mayoritariamente en chino; la documentación en inglés es resumida.
- Riesgo de sesgo hacia los estilos y géneros presentes en los datos de entrenamiento (22 libros de validación no vistos, pero el corpus de entrenamiento no se detalla).
- Riesgo de alucinación en las puntuaciones: el modelo produce valores continuos que pueden no reflejar fielmente la calidad literaria real, especialmente en géneros poco representados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-35B-A3B y autotrust/JEV-35B pueden tener condiciones adicionales que deben verificarse antes de producción.
- El repositorio BF16 ocupa 72 GB; el despliegue en producción requiere hardware de gama alta o el uso de las variantes cuantizadas.
- El endpoint /v1/decide es una interfaz personalizada del autor, no un estándar de la comunidad; la integración requiere adaptar el cliente al formato específico.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Versión NVFP4: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4
- Versión GGUF Q4_K_M: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-GGUF
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base intermedio: https://huggingface.co/autotrust/JEV-35B

# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-s1235-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-Fall-s1235-epoch3 es un checkpoint de investigación exportado a Hugging Face de la ejecución `objrelfailall_s1235` (época 3), correspondiente a una política PEAR ajustada para la tarea LIBERO. Según la model card, se trata de un ajuste fino de un modelo base de la familia Qwen 3.5 con pérdidas de predicción de observación y rejection sampling, orientado a control robótico en el entorno de benchmark LIBERO. El autor recomienda evaluarlo con el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus y LIBERO-PRO (ext3500_p3k).

El repositorio contiene únicamente pesos (sin estado del optimizador) en formato safetensors, suma 54,7 GB y declara 27.356.728.560 parámetros según los metadatos del Hub. No es un modelo de propósito general: es un artefacto intermedio de investigación, con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día (31 de diciembre de 2026).

Su relevancia es acotada a la comunidad de robótica y agentes encarnados que experimenta con LIBERO: aporta reproducibilidad de un punto concreto del entrenamiento, pero carece de licencia declarada, idiomas documentados, pipeline asignado y datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags del Hub) |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (no se publica GGUF ni otros formatos) |

Datos adicionales del repositorio: tamaño de 54,7 GB, ejecución `objrelfailall_s1235`, época 3, checkpoint de investigación sin estado del optimizador.

## Arquitectura y entrenamiento

La model card identifica el artefacto como una política PEAR para LIBERO, ajustada mediante pérdidas de predicción de observación y rejection sampling. El tag `qwen3_5` sugiere como punto de partida un modelo de la familia Qwen 3.5 (transformer denso o MoE, no especificado), pero la información disponible no detalla la arquitectura interna, el número de capas, la dimensión oculta ni si se trata de una variante con mezcla de expertos. El sufijo `L48` podría referirse a 48 capas, aunque esto no está documentado explícitamente y no debe tomarse como dato confirmado.

Tampoco se han publicado el número de tokens de entrenamiento, la composición del dataset más allá de la tarea LIBERO, ni si hubo fases de RLHF o DPO. Las innovaciones técnicas documentadas se limitan a las ya citadas: objecivo de predicción de observación, rejection sampling y la recomendación de evaluar con el arnés PEAR a esfuerzo de razonamiento bajo en LIBERO-Plus/PRO.

## Capacidades

- Control robótico / manejo de tareas en el benchmark LIBERO (manipulación, según el nombre `LIBERO`).
- Predicción de observaciones como parte del entrenamiento PEAR.
- Generación textual y razonamiento heredados del modelo base Qwen 3.5 (no verificados ni documentados en la model card).
- Capacidad de ejecución en modo de bajo esfuerzo de razonamiento, según la recomendación del autor.
- Capacidades de visión (el tag `objrel` sugiere relaciones entre objetos), no documentadas.
- Soporte de tool calling, agentes, multilingüismo y capacidades multimodales: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos en LIBERO: permite reconstruir la época 3 de la ejecución `objrelfailall_s1235` para comparar curvas de aprendizaje y validar resultados del arnés PEAR.
- Evaluación comparativa en LIBERO-Plus y LIBERO-PRO (ext3500_p3k): sirve como punto de referencia frente a otros checkpoints PEAR o políticas base.
- Investigación sobre pérdidas de predicción de observación: base para estudiar el efecto del objeto de entrenamiento en políticas robóticas.
- Estudio de rejection sampling en ajuste fino de agentes encarnados: permite analizar el impacto de esta estrategia en el rendimiento final.
- Punto de partida para continuar el entrenamiento con más épocas o con datos adicionales de LIBERO.
- Análisis de escalado en modelos base de 27 000 millones de parámetros para tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica cómo evaluar (arnés PEAR, bajo esfuerzo de razonamiento, LIBERO-Plus/PRO con `ext3500_p3k`), sin presentar tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- Con 27,36 mil millones de parámetros, la inferencia en precisión completa (bf16/fp16) requiere aproximadamente 55 GB de VRAM, más activaciones y memoria de contexto.
- En cuantización a 8 bits, el requisito ronda los 27-30 GB de VRAM; en 4 bits, entorno a 15-18 GB, aunque el autor no publica pesos cuantizados.
- GPU de centro de datos recomendadas: A100 80 GB, H100/H200 80 GB; también viable en A100 40 GB con cuantización.
- En GPU de consumo: una RTX 4090 (24 GB) solo es viable con cuantizaciones de 4-8 bits; en configuraciones de 16 GB (RTX 4080, RTX 5080) sería necesario bajar a 4 bits o recurrir a offloading.
- Opciones de despliegue: vLLM o TGI para inferencia en servidor, llama.cpp/Ollama si se generan cuantizaciones GGUF a partir de los safetensors; el arnés PEAR sería el entorno de evaluación indicado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos de rendimiento ni documentación suficiente para comparar con alternativas como políticas LIBERO de código abierto (por ejemplo, OpenVLA u otros agentes robóticos) o checkpoints base de la familia Qwen 3.5.

## Limitaciones y advertencias

- Licencia no declarada: ante la ausencia de licencia explícita, no debe asumirse permiso de uso comercial.
- Modelo de investigación, no de producción: el autor lo describe como checkpoint de una ejecución concreta, no como versión final.
- Sin estado del optimizador: imposible reanudar el entrenamiento tal cual sin reinicializar el estado.
- Sin datos de idiomas, contexto, cuantización ni benchmarks publicados.
- Riesgo de alucinación y sesgos propios del modelo base: no documentados.
- 0 descargas y 0 likes en el Hub: sin validación externa conocida.
- Recomendación de uso bajo esfuerzo de razonamiento y con el arnés PEAR, lo que sugiere que fuera de ese contexto el rendimiento no esté garantizado.
- Tamaño de 54,7 GB: requiere infraestructura de almacenamiento y transporte considerable.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-s1235-epoch3
- Repositorio de PEAR: no disponible
- Paper de PEAR: no disponible
- Paper de LIBERO: no disponible
- Demo: no disponible

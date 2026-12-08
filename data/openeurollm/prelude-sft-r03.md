# openeurollm/prelude-sft-r03

## Resumen

prelude-sft-r03 es un checkpoint de investigación publicado por OpenEuroLLM, el consorcio europeo cofinanciado por la Unión Europea que desarrolla una familia de modelos fundacionales abiertos. Concretamente, se trata del modelo Prelude-base de 9B parámetros tras un ajuste supervisado (SFT) sobre la mezcla de datos `r03`, en el marco de un barrido de hiperparámetros centrado en el schedule de learning rate. El repositorio no contiene pesos en la rama `main`: cada ejecución del barrido vive en una rama independiente, con dos variantes disponibles (`sft-r03-hp1-linear-to-0` y `sft-r03-hp3-cosine-to-0`) que solo difieren en la decadencia del learning rate.

El modelo resuelve el problema de comparar empíricamente dos schedules de LR sobre un mismo conjunto de datos y una misma configuración de entrenamiento, sirviendo como material de estudio para el equipo de post-entrenamiento de OpenEuroLLM. No es un modelo de producto ni un modelo final: son checkpoints intermedios de una etapa de entrenamiento, sin preference tuning ni safety tuning posterior al SFT.

La relevancia actual radica en su carácter abierto (licencia Apache 2.0), su enfoque multilingüe (datos sintéticos en 35 lenguas combinados con Dolci en inglés) y su integración en el ecosistema transformers con plantilla de chat en formato Qwen3 y modo de razonamiento seleccionable mediante instrucción en el system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles; modelo base Prelude-base 9B) |
| Parametros totales | 9B (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (longitud de empaquetado de secuencias en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | Entrenado con datos en inglés (Dolci, 75%) y datos sintéticos en 35 lenguas; lista explícita no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un `model.safetensors` de ~18 GB por rama, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-base` (commit `4eafcf9`), un modelo de 9B parámetros, y aplica SFT sobre todos los pesos. La arquitectura concreta del base no se detalla en la información disponible; por la nomenclatura y el uso de transformers se trata de un transformer decoder-only, pero no se confirman detalles como tipo de atención, positional encoding o posibles innovaciones estructurales.

El entrenamiento usa la mezcla `r03` del dataset `openeurollm/Prelude-SFT-ratio-study-mixes`: un 75% de datos Dolci en inglés y un 25% de datos sintéticos en 35 lenguas (`r03_prelude20m-sft_en-dolci-75pct_eu-synthetic-35lang.parquet`). Se realizan 2 épocas (2564 pasos) con batches de 32 secuencias empaquetadas de hasta 32.768 tokens, AdamW (beta1 0.9, beta2 0.95, epsilon 1e-8, sin weight decay), precisión bfloat16 y semilla 42. El learning rate tiene pico 2e-5 con warmup del 3% de los pasos; a partir de ahí, la rama `hp1` decae linealmente a 0 y la rama `hp3` decae con coseno a 0. El hardware fueron 8 nodos con 4 NVIDIA H100 cada uno en MareNostrum 5. La plantilla de chat es la de Qwen3 y el modo de razonamiento se controla con `/think` o `/no_think` al final del system prompt; en entrenamiento, las muestras con razonamiento llevaban `/think` en la mitad de los casos y ninguna instrucción en la otra mitad, mientras que las muestras sin razonamiento llevaban `/no_think`.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat en formato Qwen3.
- Modo de razonamiento seleccionable: `/think` activa razonamiento explícito y `/no_think` lo desactiva, según la instrucción incluida en el system prompt.
- Capacidades multilingües derivadas del entrenamiento con datos sintéticos en 35 lenguas, aunque sin evaluación publicada.
- Seguimiento de instrucciones básico adquirido por SFT sobre datos Dolci.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá del modo de razonamiento.
- Capacidades de visión o audio: no disponibles.
- Tokens de parada configurables: `<|im_end|>` (id 4) y `<eos>` (id 2).

## Casos de uso

- Estudio de schedules de learning rate: comparar directamente las ramas `hp1` (lineal) y `hp3` (coseno) sobre el mismo dataset y configuración para decidir qué schedule adoptar en el entrenamiento final de la familia Prelude.
- Investigación sobre mezclas de datos multilingües: analizar el efecto de una proporción 75/25 entre Dolci en inglés y datos sintéticos en 35 lenguas en el comportamiento del modelo.
- Base para experimentos de post-entrenamiento: al ser un checkpoint SFT sin preference tuning, sirve como punto de partida para probar DPO, RLHF u otras técnicas y medir su impacto respecto a este estado intermedio.
- Evaluación de modos de razonamiento: comparar cualitativamente las respuestas con `/think` y `/no_think` para estudiar cómo el SFT con instrucción explícita afecta al comportamiento de razonamiento.
- Reproducibilidad de entrenamiento: las configuraciones YAML públicas en el repositorio `OpenEuroLLM/post-training` permiten replicar los runs y verificar resultados en infraestructura propia.
- Desarrollo de pipelines de inferencia: validar la integración con transformers, la plantilla de chat Qwen3 y los tokens de parada antes de trasladar el flujo a los modelos finales de la familia.
- Análisis de calidad multilingüe preliminar: probar el modelo en las 35 lenguas de los datos sintéticos para detectar problemas antes de las etapas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no incluye resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 24 GB para contextos moderados y bastante más para contextos cercanos a 32.768 tokens.
- GPU recomendadas: H100 (usadas en entrenamiento), A100 80 GB, o GPUs consumer de gama alta con 24 GB o más (RTX 4090, RTX 3090) para cuantización o contextos reducidos.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con precisión reducida o cuantización y contextos moderados; en bfloat16 completo requeriría al menos 24 GB y margen para la caché KV.
- Opciones de despliegue: transformers (soporte nativo documentado), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos en formatos compatibles, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| openeurollm/prelude-sft-r03 | 9B | 32.768 | Apache 2.0 | Checkpoint de investigación (SFT) | Dos ramas de schedule de LR; sin evaluación publicada |
| openeurollm/prelude-base | 9B | no disponible | Apache 2.0 (presumible) | Modelo base pre-SFT | Punto de partida de este checkpoint |
| Qwen3 (familia, referencia de plantilla) | variable (incluye 8B) | no disponible aquí | Apache 2.0 en varios tamaños | Modelo final | La plantilla de chat de prelude-sft-r03 sigue el formato Qwen3 |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Son brazos de un barrido de hiperparámetros: se entrenaron para comparar schedules, no como producto final.
- No tienen preference tuning ni safety tuning después del SFT, por lo que pueden generar contenido inapropiado o no alineado.
- No se han publicado resultados de evaluación, por lo que no hay evidencia cuantitativa de su calidad.
- La rama `main` del repositorio no contiene pesos; es necesario especificar la revisión (`sft-r03-hp1-linear-to-0` o `sft-r03-hp3-cosine-to-0`).
- Riesgo de alucinación inherente a un modelo SFT sin alineación adicional; no cuantificado.
- Sesgos conocidos: no documentados, pero previsibles por la composición del dataset (Dolci en inglés y datos sintéticos multilingües).
- Cobertura idiomática real no evaluada; el entrenamiento incluye 35 lenguas en datos sintéticos, pero no hay métricas por idioma.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el estado de investigación y la ausencia de safety tuning desaconsejan su uso en producción sin evaluación y salvaguardas adicionales.
- El contexto de 32.768 tokens corresponde a la longitud de empaquetado en entrenamiento; el comportamiento en contextos largos no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-sft-r03
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset de mezclas SFT: https://huggingface.co/datasets/openeurollm/Prelude-SFT-ratio-study-mixes
- Repositorio de post-entrenamiento: https://github.com/OpenEuroLLM/post-training
- Organización en Hugging Face: https://huggingface.co/openeurollm
- Organización en GitHub: https://github.com/OpenEuroLLM
- Sitio web de OpenEuroLLM: https://www.openeurollm.eu/
- Nota de prensa de lanzamiento: https://openeurollm.eu/launch-press-release
- Ficha en la Plataforma STEP: https://strategic-technologies.europa.eu/step-results/step-stories/openeurollm_en

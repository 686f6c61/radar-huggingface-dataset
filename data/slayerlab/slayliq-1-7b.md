# SlayerLab/SlayLiq-1.7B

## Resumen

SlayLiq 1.7B es un modelo de lenguaje causal de tipo base, solo texto, desarrollado por SlayerLab como experimento independiente de Fabryka AI. Se entrena desde inicialización aleatoria sobre un corpus propio (Fabryka AI / Slayer1B Dataset) utilizando la arquitectura y el tokenizador públicos de Liquid AI LFM3, sin partir de los pesos del checkpoint público de Liquid. El entrenamiento de preentrenamiento comenzó el 4 de diciembre de 2026 y, en el momento de redactar esta ficha, sigue en curso: no se han publicado pesos, resultados de evaluación ni licencia de los pesos.

El modelo cuenta con 1.728.801.536 parámetros entrenables y hereda la configuración de referencia de LFM3-1.7B-Base: 24 capas (13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global), 16 cabezas de consulta y 4 cabezas de clave/valor. El tokenizador de referencia define 125.033 identificadores de token, con una matriz de embedding y salida compartida de 128.000 filas. La configuración de referencia declara un contexto máximo de 262.144 tokens, aunque eso no establece una longitud de contexto entrenada ni validada para SlayLiq.

Su relevancia actual es metodológica: documenta de forma abierta un preentrenamiento reproducible con seguimiento público de métricas cada 10 actualizaciones, incluyendo un error de orden de datos en el primer shard (actualizaciones 1–3.197, solo inglés) y los ajustes de intervalo de checkpoints por preempciones de GPU spot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo LFM3: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global), 16 cabezas de consulta y 4 de clave/valor |
| Parametros totales | 1.728.801.536 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en la primera fase de preentrenamiento; la configuración de referencia declara 262.144 como máximo, no validado para este modelo |
| Tipos de cuantizacion | No disponible (no se han publicado pesos) |
| Idiomas soportados | No disponibles oficialmente; el corpus incluye documentos en inglés y polaco |
| Licencia | No disponible (el autor indica que no se ha liberado licencia de pesos) |
| Formato de pesos | No disponible (sin pesos publicados; el runner es `train_lfm3.py`) |

## Arquitectura y entrenamiento

La arquitectura sigue la referencia LiquidAI/LFM3-1.7B-Base en la revisión `7bca5038`: un transformer híbrido que combina convoluciones cortas con compuerta y capas de atención (ventana deslizante y global) en lugar de atención completa en todas las capas. El tokenizador de referencia tiene 125.033 identificadores y la matriz de embedding/salida compartida tiene 128.000 filas. El runner de entrenamiento verificó 1.728.801.536 parámetros entrenables.

El preentrenamiento arrancó el 4 de diciembre de 2026 a las 00:41 UTC sobre ocho GPU NVIDIA B300 spot, con 262.080 tokens de entrenamiento por actualización (64 filas × 4.096 tokens, microbatch de 8 filas por GPU con acumulación de gradiente). Se usa AdamW con β = (0,9; 0,95), weight decay 0,1 y fused, clipping de norma global 1,0, learning rate de 3 × 10⁻⁴ con warmup lineal de 200 actualizaciones y después constante, PyTorch DDP en bf16 autocast y semilla 20261203. La validación se ejecuta cada 250 actualizaciones sobre filas predeclaradas.

El alcance de datos planificado son los documentos de Slayer1B 1.09, chunks c01–c10 (re-codificados con el tokenizador LFM3), con unos 52.700 millones de tokens estimados y un final previsto alrededor de la actualización 201.200; los chunks c11–c16 no se usan. El primer shard está empaquetado por fuente (inglés antes que polaco), por lo que las actualizaciones 1–3.197 (837.869.760 tokens) vieron solo inglés: en la actualización 2.000, bits por byte era 1,16 en inglés y 3,68 en polaco. Desde el checkpoint de la actualización 3.197 el resto del shard y los shards posteriores se leen en orden aleatorio fijo. Los checkpoints se escriben cada 1.000 actualizaciones (500 o 200 según la frecuencia de preempciones) y cada checkpoint tarda unos 2,5–3 minutos; los pesos publicados son cada 2.000 actualizaciones en el archivo de checkpoints.

## Capacidades

- Generación de texto autoregresiva en modo base (sin ajuste de instrucciones documentado).
- Modelado de lenguaje y continuación de texto; no hay evidencia publicada de capacidades de razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el corpus incluye inglés y polaco, pero no hay evaluación multilingüe publicada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.
- Seguimiento público de métricas de entrenamiento y validación en Fabryka Track cada 10 actualizaciones.

## Casos de uso

- Investigación reproducible de preentrenamiento: el modelo sirve como caso de estudio documentado de un preentrenamiento desde cero sobre arquitectura LFM3, con métricas públicas y registro de incidentes (error de orden de datos, preempciones spot), útil para quienes diseñan pipelines de entrenamiento.
- Validación de implementaciones de la arquitectura LFM3: al compartir configuración y tokenizador con la referencia, permite comprobar runners, kernels de convolución con compuerta y atención de ventana deslizante frente al checkpoint público de Liquid.
- Experimentos de tokenización y re-codificación de corpus: el autor advierte que un corpus codificado para el tokenizador de Slayer no se puede usar directamente como IDs LFM3, por lo que el modelo sirve para estudiar el impacto de re-codificar un dataset entre tokenizadores.
- Estudio del efecto del orden de datos: la comparación entre las actualizaciones 1–3.197 (solo inglés) y las posteriores con orden aleatorio permite analizar cómo afecta la mezcla de idiomas al loss y a bits por byte.
- Base para ajuste fino futuro: si se publican los pesos, el modelo podría servir como punto de partida para fine-tuning en tareas de texto en inglés o polaco, aunque sin evaluación publicada no hay garantías de calidad.
- Monitorización de entrenamientos distribuidos: los datos de intervalo de checkpoints y tasa de actualizaciones en GPU spot son un ejemplo práctico para dimensionar el coste de escritura de checkpoints (hasta un 60 % del tiempo de reloj estimado en el intervalo inicial de 100 actualizaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han liberado resultados de evaluación; solo hay métricas de entrenamiento y validación (loss y bits por byte) en Fabryka Track, con valores puntuales como 1,16 en inglés y 3,68 en polaco en la actualización 2.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados). Para un modelo de 1,7B parámetros en bf16 se situaría en torno a 3,4 GB de pesos más overhead de activaciones y KV cache, pero es una estimación general, no un dato del autor.
- GPU recomendadas: el entrenamiento usa ocho NVIDIA B300 spot; para inferencia no hay recomendaciones publicadas.
- ¿Cabe en GPU consumer? No confirmado; por tamaño sería plausible en tarjetas con 8–12 GB en bf16 o cuantizado, pero no hay pesos ni cuantizaciones publicadas.
- Opciones de despliegue: no disponibles; no hay pesos en safetensors, GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SlayLiq 1.7B | 1.728.801.536 | 4.096 en entrenamiento (262.144 en config de referencia) | No disponible | No (entrenamiento en curso) |
| LiquidAI/LFM3-1.7B-Base | 1,7B (referencia) | 262.144 según config de referencia | No disponible en esta ficha | Sí, checkpoint público en Hugging Face |
| Slayer1B | No disponible en esta ficha | No disponible | No disponible | Dataset Slayer1B publicado; pesos no confirmados |

La comparación directa con LFM3-1.7B-Base es la más pertinente porque SlayLiq reutiliza su arquitectura y tokenizador, pero difiere en datos de entrenamiento, receta de optimización y estado de publicación. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Entrenamiento en curso: no existen pesos, evaluación ni licencia de pesos; el modelo no es utilizable en producción.
- Sesgos conocidos: no documentados, pero el arranque solo en inglés (actualizaciones 1–3.197) puede sesgar el comportamiento hacia ese idioma.
- Riesgo de alucinación: no evaluado; al ser un modelo base sin ajuste de instrucciones, no se recomienda su uso conversacional.
- Limitaciones de contexto: la longitud entrenada en la primera fase es de 4.096 tokens; el máximo de 262.144 de la configuración de referencia no está validado para este modelo.
- Restricciones de licencia: la licencia de los pesos no se ha liberado; no se puede asumir uso comercial.
- Caveat de producción: el corpus no reproduce el historial completo de Slayer (solo chunks c01–c10 de la etapa 1.09), y las ventanas de tokens de Slayer no son transferibles a otro tokenizador.
- El intervalo de checkpoints variable por preempciones spot no afecta al orden de datos ni a la receta de optimización, pero sí a la granularidad de la recuperación tras preempción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/SlayLiq-1.7B
- Archivo de checkpoints: https://huggingface.co/SlayerLab/SlayLiq-1.7B-checkpoints
- Seguimiento de entrenamiento (Fabryka Track): https://track.fabryka.ai/run/cae2b994-bb3f-52bb-9bf4-d5d5ae5e16f8
- Ejecución anterior de Track: https://track.fabryka.ai/run/6987cf22-d57b-5566-8642-f2567f1c56ac
- Referencia LFM3-1.7B-Base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/tree/7bca5038823c0d0f14efe06439109354a10e014c
- Configuración de referencia: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/7bca5038823c0d0f14efe06439109354a10e014c/config.json
- Informe técnico LFM3: https://arxiv.org/html/2612.00514v1#S5
- Dataset Slayer1B: https://huggingface.co/datasets/SlayerLab/Slayer1B-Dataset/tree/6f90973073ff56281df0859a263d01469a6bd484/manifest
- Runner de entrenamiento: `train_lfm3.py` (SHA-256 `78d732e6…` desde la actualización 108.000; anterior `c404b584…`)

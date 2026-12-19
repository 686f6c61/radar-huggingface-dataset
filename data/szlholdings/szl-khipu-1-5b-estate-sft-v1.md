# SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1

## Resumen

SZL-Khipu-1.5B-estate-sft-v1 es un adaptador LoRA (no un modelo completo) publicado por SZLHOLDINGS sobre un modelo base identificado en la ficha como SZLHOLDINGS/SZL-Khipu-1.5B, aunque la propia model card marca el campo base como "UNKNOWN" y describe el origen como una ruta local de un volumen de entrenamiento ("local estate copy, not an HF id"). Se distribuye con la librería `peft` y el pipeline `text-generation`, bajo licencia Apache 2.0.

El adaptador corresponde a un ajuste supervisado (SFT) de una "estate training volume harvest" (oleada w33, reanudación con rango r16) publicado el 26 de noviembre de 2026. El nombre del repositorio sugiere una escala de 1.5B parámetros, pero el autor no verifica el recuento de parámetros y la propia tarjeta declara explícitamente que no formula ninguna afirmación de calidad. El recibo de entrenamiento registra 200 pasos, una pérdida inicial de 13,65 y final de 13,01 (ratio 0,95), es decir, una variación mínima de la pérdida durante el run.

Su relevancia es limitada y de carácter experimental: se trata de un artefacto de gobernanza interna de SZLHOLDINGS con 52 descargas y 0 likes, sin benchmarks publicados, sin datos de arquitectura y con un estado de promoción explícitamente no confirmado ("Khipu stays gated and unpromoted while its restricted abstention condition is unresolved").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre modelo base no especificado) |
| Parametros totales | No disponible (el nombre del repo indica 1.5B, sin verificar; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base: la model card marca el campo `base` como "UNKNOWN" y el campo `relation` como "UNKNOWN", y el origen se describe como una copia local en un volumen de entrenamiento ("estate volume path"), no como un identificador de Hugging Face. El artefacto publicado es un adaptador LoRA con rango r16 (según la nota "w33 wave, r16 resume"), entrenado mediante SFT sobre ese volumen.

El recibo `model_receipt.json` registra el estado del entrenamiento: `state=ok`, 200 pasos, `loss_first=13.652318954467773`, `loss_min=12.926498413085938`, `loss_last=13.008705139160156`, tiempo de ejecución de 155,1 s y `gpu=0`. La relación pérdida final / pérdida inicial es de 0,95, lo que indica que la pérdida apenas se movió durante el run. No se documentan datos de entrenamiento (número de tokens, composición del dataset), ni uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés, según el pipeline declarado (`text-generation`) y el idioma listado (`en`).
- Ajuste mediante adaptador LoRA sobre un modelo base no identificado; las capacidades efectivas dependen por completo de dicho modelo base, que no está documentado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta ninguna capacidad especial (modo de razonamiento con etiquetas think, visión, audio, etc.).
- La model card declara explícitamente que no se formulan afirmaciones de calidad sobre el adaptador.

## Casos de uso

- Evaluación experimental de adaptadores LoRA: el artefacto puede cargarse con la librería `peft` sobre el modelo base correspondiente para inspeccionar el efecto del ajuste SFT, aunque la pérdida registrada (ratio 0,95) sugiere un efecto muy limitado.
- Reproducción de pipelines de entrenamiento internos: el recibo `model_receipt.json` permite auditar los parámetros del run (200 pasos, 155,1 s, GPU 0) como referencia de trazabilidad en un entorno de gobernanza de activos.
- Estudio de gobernanza de modelos: la ficha documenta un caso de artefacto con estado de promoción no confirmado ("gated and unpromoted") y condición de abstención restringida sin resolver, útil como ejemplo de control de publicación.
- Pruebas de integración de PEFT en infraestructura propia: sirve para validar la carga de adaptadores safetensors con `library_name: peft` en un pipeline de generación de texto.
- Análisis de dominio "estate": el nombre del adaptador sugiere un ajuste orientado a un dominio inmobiliario o de patrimonio ("estate"), aunque no se documenta el dataset ni se aportan métricas que lo confirmen.
- Banco de pruebas de robustez ante modelos de baja madurez: con 52 descargas y 0 likes, es un candidato para estudiar el comportamiento de adaptadores con entrenamiento incompleto o pérdida estancada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de pesos no se puede inferir del recuento de parámetros sin verificar (1.5B según el nombre del repositorio) y el tamaño del repositorio figura como 0.0 GB, lo que impide estimar el peso del adaptador.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no hay datos de cuantización ni de tamaño real de pesos.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base (no identificado); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El único dato temporal es el del entrenamiento (155,1 s para 200 pasos en `gpu=0`), que no es una medida de inferencia.

## Comparativa con modelos similares

No disponible. No se identifican alternativas comparables en la información proporcionada, dado que el modelo base no está especificado y no hay benchmarks ni especificaciones de arquitectura que permitan establecer una comparación con otros adaptadores o modelos de escala similar.

## Limitaciones y advertencias

- El modelo base está marcado como "UNKNOWN" en la propia model card; sin él, el adaptador no es funcional ni evaluable.
- La pérdida apenas varió durante el entrenamiento (13,65 → 13,01; ratio 0,95), lo que sugiere un ajuste efectivo muy limitado.
- El autor declara explícitamente que no formula afirmaciones de calidad sobre el artefacto.
- Estado de gobernanza: "Khipu stays gated and unpromoted while its restricted abstention condition is unresolved"; el nombre "Amawta" es solo una propuesta de registro, no una promoción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del repositorio.
- Idioma limitado al inglés; no hay evidencia de capacidades multilingües.
- Sin benchmarks publicados, sin documentación de dataset de entrenamiento y sin datos de arquitectura o contexto.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero la ausencia de documentación técnica impide garantizar su idoneidad en producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El repositorio tiene un tamaño declarado de 0.0 GB y solo 52 descargas, lo que apunta a un artefacto de baja madurez y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1/blob/0c6bb7c18f8234b3dd6063ce5f6cb38e4a3376a1/model_receipt.json
- Modelo base referenciado en la ficha: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1/resolve/main/assets/banner.svg

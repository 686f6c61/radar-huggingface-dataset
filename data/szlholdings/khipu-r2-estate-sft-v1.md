# SZLHOLDINGS/KHIPU-R2-estate-sft-v1

## Resumen

KHIPU-R2-estate-sft-v1 (nombre de visualización propuesto: Amawta R2-estate-sft-v1) es un adaptador LoRA publicado por SZLHOLDINGS bajo la familia Amawta, línea C. Se trata de un adapter PEFT para generación de texto, entrenado sobre un modelo base identificado en la model card como `SZLHOLDINGS/KHIPU-R2`, aunque la propia tarjeta declara el campo `base` como `UNKNOWN` y la procedencia apunta a una ruta local del volumen de entrenamiento, no a un identificador de Hugging Face.

El adaptador corresponde a una cosecha de volumen de entrenamiento "estate" (oleada w33, reanudación r16) y se publicó el 26 de noviembre de 2026. La model card no hace ninguna afirmación de calidad: se limita a documentar el estado medido del entrenamiento mediante un recibo (`model_receipt.json`). Todos los parámetros de arquitectura, tamaño y contexto del modelo base quedan sin especificar.

Su relevancia es limitada y de carácter experimental: con 52 descargas, cero likes y una pérdida registrada que apenas se movió durante el entrenamiento (13,59 → 13,05 en 200 pasos), debe tratarse como un artefacto de trazabilidad de entrenamiento más que como un modelo listo para producción. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre modelo base no especificado) |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se debe inferir tamaño) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto PEFT/LoRA en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (biblioteca `peft`) pensado para aplicarse sobre el modelo base `SZLHOLDINGS/KHIPU-R2`. La model card no describe la arquitectura del modelo base (transformer, MoE, híbrida, etc.), ni su número de parámetros, ni la composición de los datos de entrenamiento. Tampoco se documenta el uso de RLHF, DPO u otras técnicas de alineación.

Los únicos datos medidos disponibles provienen de `model_receipt.json`: 200 pasos de entrenamiento, `loss_first` = 13,591026, `loss_min` = 12,983318, `loss_last` = 13,053357, tiempo de ejecución de 159 s y 1 GPU. La relación `loss_last / loss_first` es 0,96, es decir, la pérdida apenas varió durante el run. La procedencia del modelo base se registra como una ruta local del volumen de entrenamiento ("local estate copy"), no como un identificador público de Hugging Face. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés, según el pipeline declarado (`text-generation`).
- No se documentan capacidades específicas de razonamiento, código, matemáticas o visión.
- No se indica soporte de tool calling o function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el único idioma declarado es inglés.
- No se mencionan capacidades especiales (modo de pensamiento, visión, audio ni etiquetas think).
- La model card declara explícitamente que no emite afirmaciones de calidad sobre el adaptador.

## Casos de uso

- Evaluación de artefactos PEFT: cargar el adaptador con la biblioteca `peft` sobre el modelo base correspondiente para inspeccionar su configuración LoRA y reproducir el estado de entrenamiento registrado en `model_receipt.json`.
- Trazabilidad y auditoría de entrenamiento: usar el recibo y los campos medidos (pasos, pérdida, tiempo, GPU) como ejemplo de registro reproducible en pipelines internos de gobernanza de modelos.
- Experimentación interna de ajuste fino: emplear el adaptador como punto de partida para continuar el entrenamiento (reanudación r16) en un volumen de datos propio, siempre que se disponga del modelo base original.
- Pruebas de integración de PEFT en infraestructura: validar la carga de adaptadores safetensors en servidores de inferencia compatibles con PEFT antes de desplegar adaptadores más maduros.
- Investigación sobre protocolos de publicación: estudiar el formato de model card con secciones de recibos y auditoría como plantilla para documentar modelos experimentales.
- Docencia y formación: ilustrar en talleres cómo se estructura un adaptador LoRA, qué metadatos debe incluir y cómo interpretar una pérdida que apenas desciende como señal de entrenamiento insuficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se emiten afirmaciones de calidad y solo aporta métricas de entrenamiento (pérdida inicial 13,591026, mínima 12,983318, final 13,053357 en 200 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del modelo base no está especificado y el recuento de parámetros del Hub no está verificado.
- GPU recomendadas: no disponibles. El recibo registra que el entrenamiento se ejecutó en 1 GPU durante 159 s, sin identificar el modelo de GPU.
- Compatibilidad con GPU de consumo: no se puede determinar sin conocer el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto con el modelo base mediante la biblioteca `peft`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- La pérdida registrada apenas descendió durante el entrenamiento (ratio 0,96), lo que sugiere un ajuste muy limitado o ineficaz; no debe asumirse ninguna mejora sobre el modelo base.
- El modelo base figura como `UNKNOWN` en la propia model card y su procedencia es una ruta local, lo que dificulta la reproducibilidad y el uso fuera del entorno del autor.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción.
- El único idioma declarado es inglés; no hay evidencia de capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero la licencia y disponibilidad del modelo base no están verificadas y condicionan cualquier despliegue.
- La model card señala que el nombre "Amawta" es solo una propuesta de registro y que Khipu permanece "gated and unpromoted" mientras no se resuelva una condición de abstención restringida; el repositorio no debe considerarse promovido ni validado.
- El recuento de parámetros del Hub no está verificado; no se deben inferir tamaño de pesos ni requisitos de VRAM a partir de él.
- El tamaño del repositorio se lista como 0,0 GB, lo que refuerza que se trata de un adaptador pequeño y no de un modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1/blob/ddf2d0d3903d0e7e054b47ec5ce64e39751f7fb1/model_receipt.json
- Modelo base declarado: https://huggingface.co/SZLHOLDINGS/KHIPU-R2

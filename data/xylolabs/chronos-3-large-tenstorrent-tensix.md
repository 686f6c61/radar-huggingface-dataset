# Xylolabs/chronos-3-large-Tenstorrent-Tensix

## Resumen

Chronos-3-large-Tenstorrent-Tensix es una versión cuantizada del modelo de series temporales amazon/chronos-3-large, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent con arquitectura Tensix (NPUs Blackhole). El modelo base resuelve el problema de la predicción de series temporales zero-shot mediante un transformer preentrenado sobre grandes volúmenes de series, y esta variante traduce sus pesos a los formatos de coma flotante por bloques (BFP4 y BFP8) que consumen los núcleos Tensix a través de la pila tt-metal, ttNN y tt-forge.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de hardware no-GPU (Tenstorrent) para inferencia de modelos de forecasting; por otro, muestra una técnica de cuantización específica de acelerador (BFP4/BFP8 con calibración GPTQ sintética) en lugar de las cuantizaciones habituales INT4/INT8/GGUF orientadas a GPU y CPU. El repositorio ocupa 5,7 GB y contiene dos carpetas independientes, `bfp4/` y `bfp8/`, cada una de 2875,49 MiB.

No se dispone de información pública en la model card sobre el número de parámetros, la longitud de contexto ni los idiomas del modelo base; los datos disponibles se limitan a la conversión de pesos y a su validación numérica en hardware Tenstorrent simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales (modelo base amazon/chronos-3-large); pesos adaptados a Tensix con formatos BFP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) por bloques; cabezal de cuantiles y resto en bf16 |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tensores en rejilla BFP4/BFP8 almacenados como bf16; estructura por carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base es un transformer diseñado para forecasting de series temporales, no un modelo de lenguaje. La model card no detalla la arquitectura interna del base (número de capas, dimensión, mecanismo de atención), pero sí revela que la conversión afecta a las proyecciones de atención del encoder y a las proyecciones feed-forward, además de un cabezal de cuantiles que produce 103 cuantiles por predicción. La validación menciona explícitamente los bloques de encoder 0 y 35, lo que confirma una pila de encoder con al menos 36 bloques.

El proceso de cuantización es propio de Xylolabs: los pesos se almacenan como valores bf16 sobre rejillas de coma flotante por bloques (BFP4 o BFP8), y las matrices listadas en `quant4.json` se calibran con GPTQ usando series sintéticas generadas por el exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). En la carpeta `bfp4/`, las proyecciones de atención usan bfloat8_b y las feed-forward bfloat4_b; en `bfp8/`, ambas usan bfloat8_b. El resto de tensores se convierte de FP16 a bf16. No se documentan detalles sobre el preentrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Predicción de series temporales univariantes y multivariantes (la entrada CSV admite columna `value` y `series_id` opcional).
- Forecasting zero-shot sobre horizontes configurables mediante el parámetro `--horizon`.
- Generación de distribución predictiva completa: 103 cuantiles por paso, lo que permite intervalos de confianza y estimación de riesgo.
- Ejecución sobre NPUs Tenstorrent Tensix (Blackhole) mediante `tensix-runner`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo especializado en series temporales.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Previsión de demanda en retail: el modelo genera cuantiles de demanda futura por SKU a partir de históricos CSV, y los cuantiles permiten dimensionar stock de seguridad con niveles de servicio explícitos.
- Planificación de capacidad en infraestructura: forecasting de métricas de CPU, memoria o tráfico de red con horizontes cortos para alimentar autoescalado, aprovechando la inferencia en NPU para liberar GPU.
- Predicción de consumo energético: estimación de carga eléctrica horaria con intervalos de confianza para gestión de compra de energía o ajuste de baterías.
- Detección de anomalías en series industriales: comparación de la distribución predicha con el valor observado; desviaciones fuera de los cuantiles extremos señalan anomalías en sensores.
- Forecasting financiero de alta frecuencia: predicción de retornos o volatilidad con cuantiles para gestión de riesgo, ejecutando en hardware Tenstorrent dedicado junto al resto del pipeline.
- Evaluación de hardware alternativo: banco de pruebas para equipos que valoran NPUs Tenstorrent frente a GPU en cargas de forecasting, comparando PCC y latencia con la referencia en CPU.
- Investigación en cuantización específica de acelerador: estudio de cómo BFP4/BFP8 afecta a la calidad de predicción en modelos de series temporales, con puntos de control numéricos ya publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje. La model card sí reporta métricas de validación numérica de la cuantización:

| Prueba | Formato | Resultado |
|---|---|---|
| Coincidencia de rejilla (lectura en host y DRAM del dispositivo) | bfp4 y bfp8 | Exacta en todas las matrices |
| PCC encoder bloque 0 frente a base en CPU | bfp4 | 0,999983 |
| PCC encoder bloque 35 frente a base en CPU | bfp4 | 0,999994 |
| PCC de los 103 cuantiles y la mediana del forecast | bfp4 | > 0,99 |
| Comprobación de rejilla | bfp8 | Solo verificación de rejilla, sin comparación de capas |

Estas cifras miden fidelidad de la cuantización, no calidad de forecasting frente a otros modelos.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (Blackhole). La validación se realizó con el simulador ttsim v1.16.0, no en silicio físico según la model card.
- No se especifica VRAM ni memoria de dispositivo requerida; el tamaño de cada carpeta es de 2875,49 MiB, por lo que se necesita al menos esa capacidad en DRAM del dispositivo más overhead de ejecución.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU con las herramientas documentadas: requiere la pila tt-metal/ttNN/tt-forge y el runner `tensix-runner`.
- Despliegue: descarga con `hf download` y ejecución con `tensix-runner forecast <carpeta> --input FILE.csv --horizon H`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-large-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix (BFP4/BFP8) | Apache 2.0 | Hugging Face, 0 descargas |
| amazon/chronos-3-large (base) | no disponible | no disponible | GPU/CPU (FP16) | Apache 2.0 | Hugging Face |
| Versiones GGUF/ONNX de Chronos | no disponible | no disponible | CPU/GPU genérica | Apache 2.0 | Comunidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en series temporales: no genera texto, código ni mantiene conversaciones; no debe evaluarse con benchmarks de LLM.
- La validación de capas en `bfp4/` se hizo sobre hardware simulado (ttsim), no en silicio Blackhole físico; el comportamiento real puede diferir.
- La carpeta `bfp8/` solo pasó comprobación de rejilla, sin comparación de capas frente al base: su fidelidad numérica no está verificada al mismo nivel que `bfp4/`.
- La calibración GPTQ usa series sintéticas, no datos reales; el sesgo de calibración puede afectar a dominios con distribuciones muy distintas.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: los cuantiles no garantizan calibración en datos fuera de distribución.
- No se documentan sesgos, cobertura idiomática ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE que deben respetarse; el modelo base conserva su licencia original.
- Dependencia fuerte de la pila Tenstorrent: sin soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en infraestructuras GPU convencionales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-large-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-large
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/4316383
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com

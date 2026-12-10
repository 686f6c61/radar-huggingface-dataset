# Wareeday/fin-sentiment-slm-gguf

## Resumen

fin-sentiment-slm-gguf es un ajuste fino (fine-tuning) del modelo Llama-3.2-3B-Instruct de Meta, orientado a análisis de sentimiento en el dominio financiero. Lo publica el usuario Wareeday en Hugging Face y se distribuye exclusivamente en formato GGUF, cuantizado en Q4_K_M, lo que lo hace directamente desplegable con llama.cpp, Ollama y entornos compatibles con endpoints. El proceso de ajuste fino y la conversión a GGUF se realizaron con Unsloth, según indica el autor.

El modelo cuenta con 3.212.749.888 parámetros (aproximadamente 3,2 mil millones), lo que lo sitúa en la gama de modelos pequeños (SLM, small language model) aptos para ejecución local en hardware de consumo. Su propósito declarado es la clasificación de sentimiento sobre texto financiero, aunque la model card no detalla el dataset de entrenamiento ni los resultados obtenidos.

La relevancia de esta ficha es limitada: el repositorio no incluye información sobre licencia, idiomas soportados, benchmarks ni composición del dataset de ajuste. Se trata de un modelo recién publicado (diciembre de 2026) con cero descargas en el momento de la consulta, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.888 (~3,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Llama-3.2 soporta 128K, no confirmado en este ajuste) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors solo como referencia de parametros) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de Meta con atención por grupos (GQA) y tokenizador BPE de 128K entradas. Sobre esa base, el autor aplicó un ajuste fino supervisado orientado a sentimiento financiero, empleando Unsloth para acelerar el entrenamiento (el autor afirma que fue "2x más rápido"). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO posteriores al ajuste supervisado.

La única innovación técnica documentada es la conversión a GGUF y el ajuste del comportamiento del token BOS para compatibilidad con llama.cpp. Se incluye un Modelfile de Ollama para despliegue directo. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional, heredada de Llama-3.2-3B-Instruct.
- Clasificación de sentimiento en texto financiero (propósito declarado del ajuste fino); no se documenta el esquema de etiquetas ni el formato de salida esperado.
- Soporte de plantilla de chat Jinja (`--jinja` en llama-cli), lo que permite conversaciones multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios HTTP.
- Capacidades multilingües: no confirmadas para este ajuste; la base Llama-3.2 soporta oficialmente ocho idiomas, pero el ajuste fino puede haber reducido ese alcance.
- Tool calling y razonamiento multi-paso: no documentados; la base Llama-3.2-3B-Instruct tiene soporte limitado, pero no hay evidencia de que se haya preservado tras el ajuste.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Análisis de sentimiento de noticias financieras: el modelo puede clasificar titulares y comunicados de prensa como positivos, negativos o neutros, aprovechando su ajuste específico de dominio y su reducido tamaño para procesar lotes grandes en local.
- Monitorización de redes sociales financieras: integrado en un pipeline que recoja menciones de tickers en X o foros, el modelo puede etiquetar el tono de cada mensaje en tiempo casi real con una sola GPU de consumo.
- Filtrado previo en sistemas de alertas de trading: usar el sentimiento como señal auxiliar (no como única fuente) para priorizar revisiones humanas de eventos de mercado.
- Procesamiento de informes trimestrales: extraer el tono de secciones concretas de 10-K o informes de resultados, con la ventana de contexto de la base Llama-3.2 (hasta 128K en teoría, no confirmado aquí).
- Chatbot de atención al cliente en banca: desplegado vía Ollama o llama.cpp, puede mantener conversaciones multi-turno y derivar consultas sensibles; su tamaño permite ejecución en portátiles con GPU modesta.
- Prototipado rápido de clasificadores financieros: al ser un GGUF Q4_K_M de ~2 GB, sirve para validar ideas de producto antes de invertir en modelos mayores o en APIs de pago.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,0 GB (tamaño del repo), por lo que la inferencia cabe en GPUs con 4 GB o más de VRAM, dejando margen para el contexto.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; en A100 o H100 se puede servir con lotes grandes y contexto extendido.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs discretas modernas e incluso en CPU (con menor throughput).
- Opciones de despliegue: llama.cpp (`llama-cli -hf Wareeday/fin-sentiment-slm-gguf --jinja`), Ollama (Modelfile incluido), y cualquier servidor compatible con endpoints que acepte GGUF.
- Latencia y throughput: no disponibles; para un modelo de 3,2 B en Q4_K_M se puede esperar un throughput de decenas de tokens por segundo en GPUs consumer, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fin-sentiment-slm-gguf | ~3,2 B | no disponible | no disponible | GGUF Q4_K_M | Ajuste fino financiero, sin benchmarks |
| Llama-3.2-3B-Instruct (base) | ~3,2 B | 128K | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista con benchmarks públicos |
| FinBERT | ~110 M | 512 tokens | Apache 2.0 (variantes) | safetensors | Clasificador específico financiero, mucho menor |
| Qwen2.5-3B-Instruct | ~3,1 B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa generalista con licencia permisiva |

La comparación con la base Llama-3.2-3B-Instruct es la más directa: este ajuste hereda su arquitectura pero no publica métricas que permitan afirmar una mejora en sentimiento financiero. Frente a FinBERT, el modelo de Wareeday ofrece generación libre y contexto mucho mayor, pero carece de validación pública.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste fino mejore el rendimiento de la base en clasificación de sentimiento financiero.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; la licencia de la base Llama-3.2 impone restricciones adicionales que el autor no aclara.
- Idiomas no documentados: el ajuste fino puede haber degradado el multilingüismo de la base; no se garantiza un rendimiento correcto fuera del inglés financiero.
- Riesgo de alucinación: como todo modelo generativo de 3,2 B, puede inventar etiquetas o justificaciones; no debe usarse como única fuente en decisiones de inversión.
- Sesgos: el dataset de ajuste no se describe, por lo que se desconocen sesgos de dominio, geográficos o de mercado.
- Contexto no confirmado: aunque la base soporta 128K, el ajuste y la cuantización Q4_K_M pueden degradar el rendimiento en contextos largos; no hay pruebas publicadas.
- Madurez: cero descargas y un solo like en el momento de la consulta; sin comunidad que valide su comportamiento en producción.
- El ajuste del token BOS para GGUF puede introducir diferencias de comportamiento respecto al modelo original si se usa con otras herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Wareeday/fin-sentiment-slm-gguf
- Unsloth (herramienta de ajuste y conversión): https://github.com/unslothai/unsloth
- Llama-3.2-3B-Instruct (modelo base): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

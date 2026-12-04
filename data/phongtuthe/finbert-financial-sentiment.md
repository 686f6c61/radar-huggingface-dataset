# PhongTuThe/finbert-financial-sentiment

## Resumen
FinBERT-financial-sentiment es un modelo de clasificación de sentimiento financiero en inglés desarrollado por el usuario de Hugging Face PhongTuThe. Se trata de un BERT afinado a partir de `yiyanghkust/finbert-pretrain`, un checkpoint de FinBERT que únicamente ha recibido preentrenamiento en dominio financiero, sin el ajuste fino previo sobre Financial PhraseBank. Sobre esa base, el autor ha aplicado un ajuste fino supervisado con la partición de entrenamiento en inglés de su propio dataset bilingüe `PhongTuThe/bilingual-financial-sentiment`.

El modelo resuelve una tarea concreta y acotada: clasificar un texto financiero (titulares, notas de prensa, fragmentos de informes) en tres clases de sentimiento (negativo, neutro, positivo). Con 109.754.115 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo ligero que puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para pipelines de procesamiento masivo de noticias financieras.

Su relevancia actual es limitada pero clara: ofrece una alternativa reproducible y de licencia MIT para tareas de análisis de sentimiento en inglés, con control explícito de fuga de datos entre particiones (hashes SHA-256 de los splits y selección de checkpoint por macro-F1 de validación). No obstante, el número de descargas (31) y la ausencia de likes indican que es un modelo de nicho, recién publicado y sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), inicializado desde `yiyanghkust/finbert-pretrain` |
| Parametros totales | 109.754.115 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; típica de BERT: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer encoder tipo BERT, con 109,75 millones de parámetros, inicializado desde el checkpoint de preentrenamiento financiero `yiyanghkust/finbert-pretrain`. La diferencia clave respecto al FinBERT original es que este modelo parte únicamente del preentrenamiento de dominio, sin el ajuste fino previo sobre Financial PhraseBank, y se afina directamente sobre la partición de entrenamiento del dataset del autor.

El ajuste fino se realizó exclusivamente sobre la partición `train` (3.842 ejemplos) del dataset `PhongTuThe/bilingual-financial-sentiment`, con selección de checkpoint sobre la partición `validation` (479 ejemplos) mediante macro-F1, y una partición `test` reservada que nunca se cargó durante el entrenamiento ni la selección. El mapeo de etiquetas es `0: negative`, `1: neutral`, `2: positive`. La model card documenta hashes SHA-256 de los splits y remite a `training_manifest.json` para hiperparámetros exactos, lo que facilita la reproducibilidad. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste fino supervisado estándar de clasificación.

## Capacidades
- Clasificación de sentimiento financiero en tres clases (negativo, neutro, positivo) sobre texto en inglés.
- Procesamiento de titulares, notas de prensa, fragmentos de informes y comunicados financieros.
- Inferencia ligera apta para CPU y GPU de gama baja por su tamaño reducido.
- No soporta tool calling ni function calling (es un modelo de clasificación, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés; el dataset de origen es bilingüe, pero el modelo se entrenó solo con la partición inglesa.
- No dispone de modo thinking, visión ni audio.

## Casos de uso
- Análisis de sentimiento de noticias financieras en tiempo real: el modelo clasifica titulares y cuerpos de noticias en negativo, neutro o positivo, integrándose en un pipeline de ingesta que alimente un indicador de sentimiento de mercado.
- Monitorización de comunicados de resultados: procesar notas de prensa corporativas para detectar tono negativo o positivo y generar alertas tempranas para analistas.
- Filtrado y priorización de documentos: en un corpus grande de informes, clasificar automáticamente el sentimiento para que los analistas revisen primero los fragmentos negativos.
- Señales auxiliares para modelos cuantitativos: usar la salida de sentimiento como feature adicional en estrategias de trading o en modelos de riesgo, dado su bajo coste de inferencia.
- Enriquecimiento de bases de datos de noticias: etiquetar retrospectivamente grandes volúmenes de texto financiero en inglés para construir datasets de investigación.
- Moderación y control de calidad de contenidos financieros: detectar automáticamente el tono de textos generados o publicados antes de su difusión.
- Prototipado rápido en entornos con recursos limitados: al caber en CPU y tener licencia MIT, es adecuado para pruebas de concepto sin infraestructura GPU.

## Benchmarks y rendimiento
Los únicos datos publicados son las métricas de validación del mejor checkpoint:

| Metrica | Valor |
|---|---:|
| Macro-F1 de validación | 0,8372 |
| Exactitud de validación | 0,8664 |
| Pérdida de validación | 0,3889 |

No se han publicado resultados sobre la partición de test ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (109,75 M de parámetros) y en torno a 0,25 GB en FP16; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo y también en CPU, con latencias de milisegundos por lote en hardware moderno (no se publican cifras exactas).
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), ONNX Runtime, TorchScript; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PhongTuThe/finbert-financial-sentiment | 109,75 M | no disponible | MIT | FinBERT afinado desde preentrenamiento financiero, sin ajuste previo en PhraseBank |
| ProsusAI/finbert | ~110 M | 512 tokens | Apache 2.0 | FinBERT de referencia, afinado sobre Financial PhraseBank; ampliamente validado |
| yiyanghkust/finbert-tone | ~110 M | 512 tokens | no disponible | FinBERT afinado sobre datos de tono financiero; base del preentrenamiento usado aquí |

La comparación cuantitativa de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Modelo de nicho con muy poca validación comunitaria (31 descargas, 0 likes); no hay evidencia independiente de su robustez.
- Solo soporta inglés; no debe usarse con texto en castellano u otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o con jerga financiera no representada en el dataset de entrenamiento.
- El dataset de ajuste es pequeño (3.842 ejemplos de entrenamiento), lo que puede limitar la generalización a dominios financieros distintos (por ejemplo, criptoactivos o derivados complejos).
- No se han publicado métricas sobre la partición de test, por lo que el rendimiento real fuera de validación es desconocido.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento y del preentrenamiento financiero original; no documentados explícitamente.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es un modelo generativo: no puede usarse para resumen, extracción ni diálogo.

## Enlaces
- Hugging Face: https://huggingface.co/PhongTuThe/finbert-financial-sentiment
- Dataset: https://huggingface.co/datasets/PhongTuThe/bilingual-financial-sentiment
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain

# yojun313/korean-name-pattern-qwen3-0.6b

## Resumen

Korean name-pattern classifier es un modelo de clasificación de texto desarrollado por el usuario yojun313, construido mediante ajuste fino con LoRA sobre Qwen/Qwen3-0.6B-Base. Su tarea es concreta y bien delimitada: recibe un nombre personal romanizado y asigna una de tres etiquetas según el patrón de denominación que sigue (no coreano, coreano o nombre de pila occidental con apellido coreano). No pretende determinar la nacionalidad ni la etnia de ninguna persona, sino únicamente describir cómo está escrito el nombre.

El modelo resuelve un problema acotado dentro de pipelines de datos: la desambiguación de nombres romanizados en contextos donde conviven convenciones coreanas y occidentales. La separación de la clase 2 (nombre de pila occidental + apellido coreano, con el apellido al final) permite al llamador aplicar dos políticas distintas de inclusión o exclusión según sus necesidades, algo que un clasificador binario no ofrecería.

Técnicamente es un transformer de 596 millones de parámetros con una ventana de contexto heredada de Qwen3-0.6B-Base, adaptado como clasificador de secuencias con una cabeza lineal de tres clases sobre el último token. El repositorio publica tanto el adaptador LoRA original como los pesos fusionados en bf16, con licencia Apache 2.0 y soporte para inglés y coreano en la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de clasificación lineal de 3 clases sobre el último token |
| Parametros totales | 596.052.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B-Base; la model card no la especifica) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizaciones adicionales) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en bf16) + adaptador LoRA en subcarpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base congelado y aplica un adaptador LoRA de rango 16 y alpha 32 con dropout 0.05 sobre las proyecciones q, k, v y o, más una cabeza lineal de tres clases que lee el último token no de padding de la secuencia. La inferencia requiere pasar `add_special_tokens=False` y mantener padding a la derecha, detalles que la model card señala como críticos para reproducir los resultados.

El conjunto de entrenamiento contiene 3.883.091 nombres (2.210.152 de clase 0, 1.543.719 de clase 1 y 129.220 de clase 2), procedentes de Wikidata, listas oficiales de deportistas, personas sintéticas, nombres coreanos romanizados sintéticos y combinaciones sintetizadas de nombre occidental con apellido coreano. Solo el 7,8 % de los nombres corresponden a personas reales y las etiquetas provienen de la fuente y de reglas de diccionario, no de un modelo. El entrenamiento se realizó durante 3 épocas con AdamW, learning rate 1e-4, schedule coseno, batch 64 por GPU en 2 GPU y bf16, con una duración total de 4 h 09 min; se liberó el checkpoint de la época 2, el de mejor macro F1 en validación.

## Capacidades

- Clasificación de nombres romanizados en tres clases: 0 (no coreano), 1 (coreano) y 2 (nombre de pila occidental con apellido coreano al final).
- Salida de probabilidades por clase mediante softmax, lo que permite aplicar umbrales y políticas de inclusión o exclusión configurables por el llamador.
- Política include (`P(1) + P(2) >= 0.5`) y política exclude (`P(1) >= 0.5`) documentadas y evaluadas por separado.
- Procesamiento por lotes de listas de nombres, con salida en texto tabulado o JSON lines.
- Interfaz de línea de comandos (`predict.py`) con modo interactivo, lectura desde fichero y salida JSON.
- Integración con la librería transformers mediante `AutoModelForSequenceClassification`.
- Compatibilidad con text-embeddings-inference y endpoints según los tags del repositorio.
- Soporte de entrada en inglés y coreano (nombres romanizados).

## Casos de uso

- Limpieza y enriquecimiento de bases de datos de contactos: clasificar lotes de nombres romanizados para separar registros con convención coreana de los puramente occidentales antes de aplicar reglas de normalización o deduplicación.
- Segmentación de audiencias en marketing: aplicar la política include o exclude según el criterio del negocio para dirigir campañas a nombres de estilo coreano sin confundirlos con nombres occidentales que comparten apellido.
- Preprocesamiento en pipelines de RR. HH.: detectar patrones de denominación para ordenar campos de nombre y apellido en sistemas de gestión de personal que reciben datos de múltiples países.
- Investigación demográfica y sociolingüística: analizar la distribución de patrones de nombres en un corpus romanizado, con la advertencia de que la etiqueta describe la escritura y no la identidad de la persona.
- Moderación y anonimización: identificar nombres con estructura coreana para aplicar reglas específicas de enmascaramiento o tokenización en conjuntos de datos sensibles.
- Enrutamiento en asistentes conversacionales: decidir si un nombre de usuario requiere tratamiento formal coreano (orden apellido-nombre) o formato occidental, usando la clase 2 para distinguir los casos mixtos.
- Validación de formularios: comprobar que el orden de los campos nombre y apellido introducido por el usuario es coherente con el patrón detectado y emitir avisos de corrección.

## Benchmarks y rendimiento

Resultados sobre un conjunto de test compartido de 30.000 nombres (10.000 por clase, sin solapamiento de nombres ni grupos de nombres con el entrenamiento):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,9959 |
| Macro F1 | 0,9959 |
| F1 clase 0 | 0,9964 |
| F1 clase 1 | 0,9965 |
| F1 clase 2 | 0,9950 |
| Politica include: precision / recall / F1 | 0,9993 / 0,9972 / 0,9982 |
| Politica exclude: precision / recall / F1 | 0,9943 / 0,9988 / 0,9966 |

Matriz de confusión (filas: clase real, columnas: clase predicha):

| | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 9.986 | 12 | 2 |
| 1 | 10 | 9.988 | 2 |
| 2 | 49 | 47 | 9.904 |

Los pesos fusionados en bf16 difieren del adaptador original en un solo nombre sobre los mismos 30.000 (123 errores frente a 122); el fichero `release_check.json` documenta esa comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16 (596 M de parámetros), con margen adicional para el tokenizador y los tensores de activación; cómodo en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe holgadamente en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (vía `AutoModelForSequenceClassification`), text-embeddings-inference y endpoints compatibles según los tags del repositorio; no se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño del modelo y el entrenamiento en 2 GPU durante 4 h 09 min sugieren inferencia en milisegundos por lote pequeño, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación de patrones de nombres romanizados en la documentación proporcionada. Como referencia del modelo base sobre el que se construye:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Korean name-pattern classifier (este) | 596 M | no disponible | Clasificación de patrones de nombres (3 clases) | Apache 2.0 |
| Qwen/Qwen3-0.6B-Base | 596 M | no disponible | Modelo base de lenguaje | Apache 2.0 |
| Clasificadores de nombres genéricos | no disponible | no disponible | Detección de origen o etnia | no disponible |

No se han identificado alternativas públicas directamente comparables en la información disponible.

## Limitaciones y advertencias

- El 79 % del conjunto de test es sintético y sus etiquetas siguen las mismas reglas que los datos de entrenamiento, por lo que las métricas no reflejan el rendimiento esperable sobre nombres de otra fuente.
- El test está balanceado 1:1:1; en entornos donde predominan los nombres no coreanos, la precisión será inferior a la reportada.
- Solo 11 personas reales aparecen en la clase 2 del test, por lo que el rendimiento sobre nombres reales de coreanos en el extranjero es desconocido.
- La clase 2 cubre únicamente el orden nombre de pila + apellido; un nombre escrito con el apellido primero y nombre de pila occidental ("Lee Vicki") queda fuera de los datos de entrenamiento.
- Los errores se concentran en nombres de pila occidentales que se parecen a sílabas coreanas (Mirna, Mirta) y en apellidos cortos compartidos entre culturas.
- La etiqueta describe cómo está escrito el nombre, no la nacionalidad ni la etnia de la persona; no debe usarse para tomar decisiones sobre individuos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B-Base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yojun313/korean-name-pattern-qwen3-0.6b
- Repositorio de código, descripción de datos e informes de evaluación: https://github.com/yojun313/NameClassfier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base

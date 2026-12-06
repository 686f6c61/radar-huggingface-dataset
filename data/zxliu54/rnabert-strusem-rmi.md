# zxliu54/RNABERT-StruSem-RMI

## Resumen

RNABERT-StruSem-RMI es un checkpoint adaptado de RNABERT, un codificador de secuencias de ARN basado en la arquitectura BERT, publicado por el usuario zxliu54 como componente del marco StruSem-RMI, un sistema multimodal con conocimiento integrado para la predicción de interacciones entre ARN y moléculas pequeñas. El repositorio no contiene el modelo completo de predicción de interacciones, sino únicamente el codificador de secuencias de ARN empaquetado en formato compatible con Transformers (`BertModel`), pensado para reproducir las características descritas en el método suplementario S6 del manuscrito asociado.

El modelo es extremadamente compacto: 480.840 parámetros totales, 6 capas transformer, tamaño oculto de 120, 12 cabezas de atención y un vocabulario de solo 26 tokens. Su capacidad posicional máxima es de 440 tokens, aunque en el flujo de StruSem-RMI se emplea con una longitud máxima de entrada de 267 tokens (incluyendo tokens de frontera). La representación de características se obtiene del `pooler_output`, con dimensión de embedding de 120.

Es relevante ahora porque ejemplifica el uso de codificadores ligeros especializados en biología computacional, donde el coste computacional y la reproducibilidad son prioritarios frente al tamaño del modelo. RNABERT fue desarrollado originalmente por Manato Akiyama y Yasubumi Sakakibara, y este checkpoint concreto se distribuye bajo licencia AGPL-3.0 para facilitar la reproducción de experimentos de interacción ARN-molécula pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (`BertModel`), transformer encoder |
| Parametros totales | 480.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 440 tokens de capacidad posicional; 267 tokens de entrada máxima en StruSem-RMI |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo de secuencias de ARN, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors`), tambien `pytorch_model.bin` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT estándar con 6 capas transformer, tamaño oculto de 120, 12 cabezas de atención e intermediate size de 40. El vocabulario es de 26 tokens, correspondiente al alfabeto de nucleótidos de ARN y tokens especiales. La representación de salida usada por StruSem-RMI es el `pooler_output` de 120 dimensiones. Los pesos se distribuyen en float32.

El checkpoint deriva de RNABERT, desarrollado originalmente por Akiyama y Sakakibara, cuyo entrenamiento se basa en modelado de lenguaje enmascarado sobre secuencias de ARN. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, por lo que estos datos se consideran no disponibles. La adaptación concreta en este repositorio consiste en el empaquetado del checkpoint en formato Transformers y su integración con el tokenizador `SimpleRnaTokenizer` de StruSem-RMI, que realiza codificación a nivel de carácter, conversión a mayúsculas y una tabla de tokens especiales propia (padding=0, desconocido=1, frontera inicial=2, frontera final=3). El codificador se usa en modo evaluación, sin cálculo de gradientes, y las características se cachean antes del entrenamiento del modelo downstream, de modo que los parámetros del codificador no se actualizan.

## Capacidades

- Extracción de características de secuencias de ARN: genera embeddings de 120 dimensiones a partir de secuencias de nucleótidos mediante el `pooler_output`.
- Codificación a nivel de carácter con vocabulario reducido (26 tokens) adaptado al alfabeto de ARN.
- Procesamiento de secuencias de hasta 267 tokens de entrada en el flujo de StruSem-RMI, con padding a longitud máxima y truncación activada.
- Integración con Transformers mediante `AutoModel` y pesos en safetensors.
- Uso como componente de un pipeline de predicción de interacciones ARN-molécula pequeña (StruSem-RMI), no como modelo autónomo de predicción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de StruSem-RMI: el checkpoint permite regenerar exactamente las características de secuencias de ARN descritas en el método suplementario S6, con checksums SHA-256 verificables para `model.safetensors`, `config.json` y `vocab.txt`.
- Extracción por lotes de embeddings de ARN: se puede ejecutar en modo evaluación sin gradientes para cachear representaciones de 120 dimensiones de grandes conjuntos de secuencias, gracias a su tamaño reducido (480.840 parámetros).
- Predicción de interacciones ARN-molécula pequeña: integrado en el marco StruSem-RMI junto con el resto de componentes multimodales, sirve como codificador de la rama de secuencia.
- Investigación en biología computacional: útil como baseline ligero para comparar codificadores de ARN en tareas de clasificación o regresión sobre secuencias.
- Integración en pipelines de Python con Transformers: el ejemplo de la model card muestra cómo cargar el modelo con `AutoModel.from_pretrained` y obtener un tensor de forma `(1, 120)` a partir de una secuencia como "ACGUN".
- Despliegue en entornos con recursos limitados: al ocupar menos de 2 MB en float32, puede ejecutarse en CPU sin GPU dedicada, lo que facilita la reproducibilidad en portátiles y contenedores.
- Validación de integridad de checkpoints: los checksums publicados permiten verificar que los pesos descargados coinciden con los usados en el manuscrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (480.840 parámetros × 4 bytes ≈ 1,9 MB de pesos, más activaciones y overhead del runtime).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también funciona en CPU.
- Opciones de despliegue: Transformers (`AutoModel`), con soporte de safetensors; el tokenizador requiere `SimpleRnaTokenizer` del repositorio StruSem-RMI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RNABERT-StruSem-RMI | 480.840 | 440 posicional / 267 en StruSem-RMI | Extracción de características de ARN | AGPL-3.0 | Hugging Face (zxliu54) |
| RNABERT original (mana438) | no disponible | no disponible | Codificador de ARN | no disponible | GitHub |
| RNABERT (multimolecule) | no disponible | no disponible | Codificador de ARN | no disponible | Hugging Face |
| RNABERT (yangheng) | no disponible | no disponible | Codificador de ARN | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el codificador de secuencias de ARN, no el modelo completo de predicción de interacciones StruSem-RMI; no debe usarse como predictor autónomo.
- La revisión del checkpoint upstream de RNABERT no quedó registrada en el inventario local, por lo que la trazabilidad respecto al modelo original es parcial (solo se garantiza mediante checksums de los archivos locales).
- Los IDs de tokens especiales efectivos del proyecto (padding=0, desconocido=1, frontera inicial=2, frontera final=3) difieren de algunos IDs declarados en el vocabulario o en la configuración del modelo; es imprescindible preservar el comportamiento del tokenizador original para reproducir las características.
- El modelo está diseñado para secuencias de ARN, no para lenguaje natural; no tiene capacidades multilingües ni de generación de texto.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas en la información disponible.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y distribución; debe revisarse antes de un uso comercial.
- Los pesos están en float32 y no se documentan cuantizaciones oficiales; cualquier cuantización sería responsabilidad del usuario.
- El modelo se usa en modo evaluación sin gradientes y con características cacheadas; modificar ese flujo puede alterar la reproducibilidad de los resultados del manuscrito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zxliu54/RNABERT-StruSem-RMI
- Archivos y versiones: https://huggingface.co/zxliu54/RNABERT-StruSem-RMI/tree/main
- Código fuente de StruSem-RMI: https://github.com/54Xander/StruSem-RMI
- Tokenizador en StruSem-RMI: https://github.com/54Xander/StruSem-RMI/blob/main/create_data.py
- Base de datos RSID: http://rsid.hzau.edu.cn
- Implementación original de RNABERT: https://github.com/mana438/RNABERT
- Implementación de RNABERT en MultiMolecule: https://huggingface.co/multimolecule/rnabert
- Repositorio RNABERT enlazado previamente: https://huggingface.co/yangheng/rnabert
- Publicación original de RNABERT: https://doi.org/10.1093/nargab/lqac012

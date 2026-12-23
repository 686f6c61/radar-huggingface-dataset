# SceneWorks/muse-glimmer-1.5-30b-candle-q8

## Resumen

Muse Glimmer 1.5 30B (candle Q8) es una conversión cuantizada a 8 bits del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por SceneWorks. El repositorio contiene los pesos en formato safetensors cuantizados con el esquema Q8_0 propio de la librería Candle (Rust), pensado para inferencia en CPU. El modelo base fue publicado por Meta en BF16 y este snapshot es un derivado de un fine-tune sobre esa misma referencia.

La ficha técnica del autor indica que se requiere un lector compatible con "candle Glimmer Q8" y que la cualificación en tiempo de ejecución se realiza por separado, es decir, el repositorio no garantiza por sí mismo que el modelo funcione en todos los entornos. El esquema de cuantización agrupa bloques de 32 valores: cada bloque almacena una escala FP16 en little-endian seguida de 32 bytes con signo, con un cálculo de escala d = max(abs(x))/127 en FP32 y redondeo al más cercano con empates hacia fuera.

El interés de esta publicación es acotado: no es un modelo nuevo ni un fine-tune con datos propios, sino un artefacto de conversión para ejecutar un modelo de 31.632.970.752 parámetros (aproximadamente 31,6 mil millones) en CPU con Candle. La licencia declarada es Apache 2.0, heredada del modelo base, y el repositorio ocupa 31,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la información proporcionada) |
| Parametros totales | 31.632.970.752 (aproximadamente 31,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (bloques de 32 valores: escala FP16 + 32 bytes con signo); el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización Candle Q8) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base más allá de su identificador (Muse-Glimmer-1.5-30B) y del hecho de que Meta lo publicó en BF16. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada en este repositorio es el esquema de cuantización Q8_0 para Candle: cada bloque de 32 valores almacena una escala FP16 en little-endian seguida de 32 bytes con signo; el cálculo de la escala es d = max(abs(x))/127 en FP32, con redondeo al más cercano y empates hacia fuera, y se usa el inverso de cero cuando d = 0. El repositorio incluye PRECISION.json, que lista cada matriz modificada y cada tensor que se mantiene en BF16, y SOURCE_REVISION.json, con las revisiones de origen y de producción. Este snapshot requiere un lector compatible con "candle Glimmer Q8" y la cualificación en tiempo de ejecución se realiza por separado.

## Capacidades

- Generación de texto: capacidad esperable por ser un modelo de lenguaje de 30B, aunque no se documenta explícitamente en la información disponible.
- Razonamiento, código y matemáticas: no disponible; no hay documentación de capacidades específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.
- Ejecución en CPU mediante Candle con cuantización Q8: es la capacidad diferencial de este artefacto frente al release BF16 de Meta.

## Casos de uso

- Inferencia local en CPU sin GPU: el formato Q8_0 de Candle está diseñado para ejecutar el modelo en CPU, lo que permite desplegar un modelo de 31,6B en servidores sin acelerador siempre que se disponga de un lector compatible con "candle Glimmer Q8".
- Integración en aplicaciones escritas en Rust: Candle es la librería de inferencia en Rust del ecosistema Hugging Face, por lo que este snapshot encaja en servicios y herramientas nativas en Rust que necesiten un modelo grande embebido.
- Entornos con restricciones de memoria: la cuantización a 8 bits reduce el espacio de pesos respecto al BF16 del modelo base (31,7 GB en el repositorio), lo que facilita el despliegue en máquinas con RAM limitada.
- Evaluación y reproducción de conversiones: los ficheros PRECISION.json y SOURCE_REVISION.json permiten auditar qué matrices se cuantizaron y qué tensores se mantuvieron en BF16, útil para validar pipelines de cuantización propios.
- Prototipado de aplicaciones de lenguaje en estaciones de trabajo: al no requerir GPU, sirve para pruebas de integración y desarrollo de prompts antes de pasar a un despliegue con acelerador.
- Uso como base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede servir de punto de partida para ajustes, aunque la cuantización Q8 no es el formato ideal para entrenar y habría que partir del BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente, ya que el artefacto está orientado a CPU con Candle Q8. Como referencia de memoria, el repositorio ocupa 31,7 GB, por lo que se necesita RAM suficiente para cargar los pesos más el espacio de trabajo de la inferencia.
- GPU recomendadas: no disponible; el autor no documenta requisitos de GPU para este snapshot.
- Cabe en GPU de consumo: no disponible; no hay datos sobre ejecución en GPU con este formato.
- Opciones de despliegue: Candle (Rust) con lector compatible con "candle Glimmer Q8". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-candle-q8 | 31,6B | no disponible | safetensors Q8_0 (Candle) | Apache 2.0 | Conversión para CPU; requiere lector Candle Glimmer Q8 |
| meta-models/Muse-Glimmer-1.5-30B | 31,6B (según metadatos del derivado) | no disponible | BF16 | Apache 2.0 (según el derivado) | Modelo base original de Meta |
| Otras alternativas de 30B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base ni de la conversión.
- Riesgo de alucinación: no evaluado en la información disponible; el autor recomienda verificar calidad y seguridad para cada aplicación.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0, pero el autor remite además a la política de uso de Meta (USAGE_POLICY.md), que puede imponer condiciones adicionales al uso del modelo base.
- Cualificación de runtime: el snapshot requiere un lector compatible con "candle Glimmer Q8" y la cualificación en tiempo de ejecución se realiza por separado; no hay garantía de funcionamiento en todos los entornos.
- Formato no estándar: la cuantización Q8_0 de Candle no es compatible con lectores GGUF ni con otras herramientas de inferencia habituales.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No es un fine-tune con datos propios: es una conversión del release BF16 de Meta; las capacidades y limitaciones son las del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión del modelo base referenciada en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Ficheros del repositorio: PRECISION.json, SOURCE_REVISION.json, LICENSE y USAGE_POLICY.md (disponibles en el propio repositorio de Hugging Face)

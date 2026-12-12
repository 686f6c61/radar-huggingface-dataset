# trevdatastreams/qwen3.5-4b-native-l16-wsp

## Resumen

`trevdatastreams/qwen3.5-4b-native-l16-wsp` es un parche experimental de espacio de pesos (weight-space programming) publicado por Trevor Martin (DataStreams Solutions) sobre el modelo base Qwen3.5-4B de Alibaba Cloud. No es un modelo completo ni un fine-tune convencional: es un delta disperso de columnas que modifica una única matriz de proyección en la capa 16 del transformer, concretamente `model.language_model.layers.16.mlp.down_proj.weight`.

El parche reconstruye de forma aislada la edición de pesos del host que se usó en el experimento previo "Go suture", separándola del puente aprendido (Moka) y del experto Go que formaban parte del sistema completo. Su propósito es puramente investigador: permitir que otros equipos estudien el efecto de una edición localizada de pesos sin arrastrar los hooks, adaptadores o donantes del experimento original.

Es relevante por su carácter metodológico, no por su rendimiento. El propio autor advierte que no ha evaluado el rendimiento de la tarea de forma aislada ni ha establecido ninguna mejora de calidad, y que las puntuaciones Go publicadas solo aplican al sistema completo. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB (solo redistribuye el delta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con parche WSPFlow sobre capa 16 |
| Parametros totales | 4B (modelo base Qwen3.5-4B); el parche modifica 2.543.783 valores BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el parche se aplica sobre pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (delta disperso de columnas, `native_base_patch.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. Sobre él, este artefacto aplica una edición de espacio de pesos que modifica 1.024 columnas seleccionadas de la matriz `model.language_model.layers.16.mlp.down_proj.weight`. El delta se calculó restando en FP32 las columnas originales de las editadas y almacenando la diferencia como delta disperso de columnas; a escala 1 cambian 2.543.783 valores BF16.

No hay entrenamiento en el sentido habitual (no hay dataset, tokens ni RLHF/DPO documentados). El proceso es una edición determinista de pesos verificada: el autor aplicó el parche sobre una copia aislada de la matriz real en CPU, el SHA-256 coincidió con el experimento original y el rollback restauró todos los bytes. La verificación está documentada en `verification.json`. Según el autor, no se ejecutó ninguna prueba de generación completa.

La innovación técnica es el formato WSPFlow (weight-space programming) que empaqueta la edición como patch independiente y reproducible, aplicable con la herramienta `wspflow==0.5.0` sobre la revisión BF16 `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del modelo base.

## Capacidades

- Hereda las capacidades del modelo base Qwen3.5-4B (generación de texto, razonamiento, código), aunque el autor no ha evaluado el rendimiento tras aplicar el parche.
- No incluye tool calling, agentes ni capacidades multimodales propias; cualquier capacidad de ese tipo dependería exclusivamente del modelo base.
- No transfiere el experto Go ni el puente Moka del experimento original: el sistema completo no está incluido en este repositorio.
- Inferencia estándar sin hooks, donante ni adaptador una vez aplicado el parche.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos: permite aislar el efecto de una edición localizada en una sola matriz de proyección y comparar el comportamiento con el checkpoint original, controlando el resto de variables.
- Reproducibilidad de experimentos: el delta con hashes verificados y rollback byte a byte permite replicar la edición del experimento Go suture en entornos de investigación sin depender de infraestructura adicional.
- Estudio de interpretabilidad: analizar cómo 1.024 columnas modificadas en la capa 16 afectan a las activaciones y a la salida del modelo en tareas controladas.
- Docencia y formación: ejemplo práctico de weight-space programming con un flujo de aplicación reproducible en CPU (`wspflow verify` y `wspflow apply`).
- Desarrollo de metodología WSPFlow: servir como caso de referencia para construir y validar parches de pesos sobre otros modelos base.
- Auditoría de artefactos: verificar la integridad de un delta de pesos mediante SHA-256 y comprobar que el rollback restaura el estado original, como paso previo a adoptar este formato en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no ha evaluado el rendimiento de la tarea de forma aislada ni ha establecido una mejora de calidad, y que las puntuaciones Go del experimento original solo aplican al sistema completo (con puente Moka y experto Go), no a este parche.

## Requisitos de hardware

- El parche en sí ocupa 0.0 GB (solo el delta); el coste real es el del modelo base Qwen3.5-4B.
- La aplicación del parche se ejecuta en CPU con `wspflow==0.5.0` sobre los pesos BF16 del modelo base.
- Inferencia del modelo parcheado: al ser un modelo de 4B en BF16, requiere aproximadamente 8 GB de VRAM; con cuantización de 4 bits bajaría a unos 2-3 GB, aunque el autor no documenta cuantizaciones soportadas para este artefacto.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para BF16; A100 o H100 para experimentos a mayor escala o comparativas reproducibles.
- Opciones de despliegue: el autor indica cargar `./qwen-l16` con el runtime habitual de Qwen; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-native-l16-wsp | 4B (base) + delta | no disponible | no evaluado por el autor | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | 4B | no disponible | referencia del modelo original | Apache 2.0 | Hugging Face |
| qwen3.5-4b-go-suture (experimento completo) | 4B + Moka + experto Go | no disponible | puntuaciones Go solo del sistema completo | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (parches de pesos o fine-tunes de 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere aplicar el delta sobre el checkpoint BF16 de Qwen3.5-4B en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` antes de usarlo.
- El autor no ha evaluado el rendimiento de la tarea ni ha demostrado ninguna mejora de calidad; no debe asumirse que el parche mejore al modelo base.
- No transfiere el experto Go ni el puente Moka, por lo que las puntuaciones Go publicadas no son aplicables a este artefacto.
- No se ejecutó ninguna prueba de generación completa durante la verificación; la validación se limita a hashes y rollback byte a byte.
- Sin descargas ni likes en el momento de la consulta: ausencia de validación comunitaria independiente.
- Idiomas soportados no documentados; el comportamiento multilingüe dependerá del modelo base.
- Riesgo de alucinación y sesgos: no documentados específicamente para este parche; heredados del modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un artefacto experimental sin evaluación, no es recomendable para producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trevdatastreams/qwen3.5-4b-native-l16-wsp
- Experimento Go suture (referencia): https://huggingface.co/trevdatastreams/qwen3.5-4b-go-suture/tree/4a08700570f1bc852bb285faada314f42139d4cc
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B

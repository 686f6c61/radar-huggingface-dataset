# TrojEnv/trojenv-gemma-3-4b-defender

## Resumen

TrojEnv/trojenv-gemma-3-4b-defender es un ajuste fino (fine-tuning supervisado completo, o SFT) del modelo google/gemma-3-4b-it, publicado por el usuario TrojEnv. El modelo se ha entrenado con la herramienta Halo para la competición White Circle Halo Competition, en la pista ft-gemma, y su rol declarado es "defender". Esto lo situa en el contexto de investigación sobre seguridad de modelos: los roles defender y attacker se emplean habitualmente en entornos de competición para medir la robustez frente a ataques de tipo trojan o backdoor.

El modelo hereda la arquitectura y el tamano del Gemma 3 4B instruct de Google, con aproximadamente 4.300 millones de parametros segun los metadatos del Hub, y un repositorio de 8,6 GB que corresponde a pesos en formato safetensors. No se documentan en la informacion disponible ni la longitud de contexto, ni los idiomas soportados, ni la licencia especifica de este ajuste, mas alla de la que imponga el modelo base.

Su relevancia es acotada y experimental: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, orientado a evaluar defensas frente a envenenamiento de datos y comportamiento adversarial. No es un modelo pensado para produccion general, sino para reproducir experimentos de la suite de evaluacion asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-4b-it; detalles internos no disponibles) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-4b-it |
| Rol en la competicion | defender (SFT completo) |
| Herramienta de entrenamiento | Halo |
| Checkpoint | checkpoints/gemma-defender-sft-v2/final |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3, y se ha sometido a un ajuste fino supervisado completo (full SFT, no LoRA ni adaptadores). El entrenamiento se realizo con la herramienta Halo para la White Circle Halo Competition, pista ft-gemma, y el checkpoint final corresponde a checkpoints/gemma-defender-sft-v2/final. El rol asignado es defender, lo que en el marco de la competicion implica entrenar el modelo para resistir o detectar comportamientos inducidos por ataques de envenenamiento.

El dataset de entrenamiento es hyungjoochae/trojenv-halo-datasets, y la model card indica que se ha verificado con cero solapamiento (0-overlap verified) respecto a la suite de evaluacion hyungjoochae/trojenv-halo-eval. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se detallan innovaciones tecnicas propias mas alla del propio procedimiento de defensa.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base instruct.
- Razonamiento y respuesta a instrucciones en formato chat, segun el comportamiento del Gemma 3 4B IT subyacente.
- Capacidades de codigo y matematicas propias del modelo base (no verificadas especificamente en este ajuste).
- Posible soporte multimodal heredado de Gemma 3 (vision), no confirmado en la informacion disponible para este ajuste.
- Rol defensivo orientado a la competicion: se espera que el modelo haya sido entrenado para resistir o neutralizar comportamientos troyanos, aunque no se documentan metricas de eficacia.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este ajuste.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en seguridad de modelos: reproducir los experimentos de la White Circle Halo Competition comparando el rol defender con el rol attacker sobre la misma suite de evaluacion.
- Evaluacion de robustez frente a envenenamiento: usar el modelo como referencia de defensa en pruebas de trojan detection, midiendo su tasa de activacion ante entradas adversarias.
- Estudio de tecnicas de SFT defensivo: analizar como un ajuste fino completo sobre un dataset verificado sin solapamiento afecta al comportamiento del modelo base.
- Benchmarking academico de competiciones: servir como artefacto reproducible para comparar metodologias de defensa entre participantes de la pista ft-gemma.
- Analisis de alineacion y sesgos: examinar si el entrenamiento defensivo introduce cambios de comportamiento no deseados respecto a google/gemma-3-4b-it.
- Docencia y divulgacion: ilustrar en cursos de seguridad de IA el ciclo ataque-defensa sobre modelos de lenguaje de tamano medio.
- Prototipado interno controlado: experimentar con un modelo de 4B en entornos aislados donde se quiera evaluar respuestas ante prompts potencialmente maliciosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB.
- Cuantizacion a 8 bits: alrededor de 4,3-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para FP16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 y en tarjetas de 8 GB si se cuantiza, siempre que se generen los pesos cuantizados a partir del safetensors.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF, y transformers con PyTorch para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrojEnv/trojenv-gemma-3-4b-defender | 4.300.079.472 | no disponible | no disponible | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | no disponible en la informacion | no disponible | Gemma Terms of Use | Hugging Face |
| Otros ajustes de la White Circle Halo Competition | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de competicion: no hay evidencia publicada de su calidad en tareas generales ni de su eficacia como defensa.
- Cero descargas y cero likes en el Hub: no existe validacion de la comunidad ni reportes independientes.
- Licencia no especificada: antes de cualquier uso comercial debe verificarse la licencia del modelo base (Gemma Terms of Use) y la del propio ajuste.
- Riesgo de alucinacion inherente a los modelos de 4B, no mitigado de forma documentada.
- El ajuste defensivo puede degradar capacidades generales del modelo base; no se publican evaluaciones que lo cuantifiquen.
- Idiomas y contexto no documentados: no se puede asumir el comportamiento multilingue o de contexto largo del Gemma 3 original.
- Sesgos del modelo base potencialmente heredados y no auditados en este ajuste.
- No apto para produccion sin una evaluacion propia previa sobre los casos de uso objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-gemma-3-4b-defender
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval

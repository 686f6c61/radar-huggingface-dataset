# SZLHOLDINGS/salad-ring-v2

## Resumen

salad-ring-v2 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado a generacion de texto. El repositorio contiene los pesos del adaptador en formato safetensors y esta etiquetado con la licencia Apache 2.0. Segun la model card, se trata de un artefacto interno del denominado "SZL Holdings estate", marcado como historico y reemplazado por una linea posterior del mismo autor.

El adaptador se carga sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros con soporte de modo de razonamiento mediante etiquetas think. La model card documenta una verificacion de carga y generacion ejecutada en CPU el 8 de diciembre de 2026, con la salida literal `operational` tras las etiquetas think.

Su relevancia practica es limitada: no hay descargas publicas, no se documentan datos de entrenamiento, benchmarks ni idiomas soportados, y el propio autor lo declara superseded. Resulta util unicamente como referencia de linaje interno o como ejemplo de adaptador PEFT sobre Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, carpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se aplica sobre Qwen/Qwen3-1.7B. No se especifica el rango, el modulo objetivo ni la configuracion LoRA en la informacion disponible. El modelo base es un transformer decoder-only de 1.700 millones de parametros con atencion causal estandar y soporte de modo de razonamiento mediante etiquetas think.

No se documentan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste supervisado. La model card solo indica que el adaptador fue verificado operacionalmente en CPU (carga y generacion) el 8 de diciembre de 2026, con auditoria en el repositorio SZLHOLDINGS/wave-logs (lap108). El repositorio tiene 147 ficheros y 41 ficheros de pesos segun la auditoria de lap105.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3-1.7B.
- Modo de razonamiento mediante etiquetas think, heredado del modelo base (la generacion de ejemplo muestra las etiquetas think vacias seguidas de la palabra `operational`).
- Capacidades de codigo, matematicas y tool calling: no documentadas de forma especifica para este adaptador; dependen del modelo base.
- Soporte multilingue: no disponible.
- Capacidades de agente o multi-step reasoning: no documentadas.
- Vision o audio: no disponibles.

## Casos de uso

- Evaluacion de adaptadores PEFT sobre Qwen3-1.7B: el repositorio sirve como ejemplo reproducible de carga de un adaptador LoRA con `PeftModel.from_pretrained` sobre la carpeta `final/`, util para validar pipelines de carga en CPU.
- Referencia de linaje interno: el autor lo mantiene como artefacto historico para trazabilidad de su "estate", por lo que puede consultarse para auditar versiones previas de su linea de modelos.
- Pruebas de integracion de transformers y peft: el quickstart documentado permite comprobar en un entorno de CI que las versiones de transformers y peft cargan correctamente un adaptador y generan texto.
- Prototipado de generacion de texto en CPU: al ser un adaptador sobre un modelo de 1.700 millones de parametros, puede ejecutarse en CPU para pruebas de humo sin GPU.
- Base para experimentos de ajuste adicional: un desarrollador podria partir de este adaptador como punto de partida para sus propios fine-tunings sobre Qwen3-1.7B, siempre que acepte la licencia Apache 2.0.
- Docencia sobre PEFT: sirve para ilustrar la estructura de un repositorio de adaptador (carpeta `final/`, tokenizer incluido, configuracion PEFT) en materiales formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. El modelo base Qwen3-1.7B en bfloat16 requiere aproximadamente 3,4 GB de pesos mas overhead de activaciones y KV cache; el adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en bfloat16 o cuantizado; el adaptador en si no impone requisitos adicionales.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y tambien en CPU segun la verificacion del autor.
- Opciones de despliegue: transformers con peft (documentado en el quickstart); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador. Para llama.cpp seria necesario fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| salad-ring-v2 (adaptador sobre Qwen3-1.7B) | Adaptador PEFT; base 1.700 M | No disponible | Apache 2.0 | Publico en HF, 0 descargas |
| Qwen/Qwen3-1.7B (modelo base) | 1.700 M | No disponible en la informacion proporcionada | Apache 2.0 | Publico en HF |
| Adaptadores LoRA genericos sobre Qwen3-1.7B | Variable | Heredado del base | Variable | Depende del autor |

No se dispone de datos de rendimiento comparativo para salad-ring-v2. Frente al modelo base, el adaptador no aporta capacidades documentadas adicionales; frente a otros adaptadores LoRA de la comunidad, la diferencia principal es que este no tiene descargas ni evaluacion publica.

## Limitaciones y advertencias

- El autor declara el modelo como historico y reemplazado ("superseded") por una linea posterior; no se recomienda su uso en produccion.
- Cero descargas publicas y cero likes en el momento de la consulta; es un artefacto interno sin validacion externa.
- No hay datos de entrenamiento, evaluacion ni benchmarks, por lo que no puede estimarse su calidad ni su riesgo de alucinacion.
- No se documentan sesgos conocidos ni idiomas soportados; cualquier sesgo del modelo base Qwen3-1.7B se hereda.
- La generacion de ejemplo es trivial (`operational`), lo que sugiere un adaptador de proposito muy limitado o de prueba.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el proceso de entrenamiento impide verificar el cumplimiento de requisitos de atribucion o de datos.
- El nombre del modelo ("salad-ring-v2") no describe una tarea concreta; no hay evidencia de que sea adecuado para ningun caso de uso especifico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Registros de auditoria: https://huggingface.co/SZLHOLDINGS/wave-logs

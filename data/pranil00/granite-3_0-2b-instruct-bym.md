# pranil00/granite-3_0-2b-instruct-BYM

## Resumen

granite-3.0-2b-instruct-BYM es una variante "abliterated" del modelo ibm-granite/granite-3.0-2b-instruct de IBM, publicada por el usuario pranil00 mediante el framework break-your-model. El proceso aplica Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance para eliminar matematicamente las direcciones internas de rechazo (refusal) del modelo base, de modo que el modelo deja de negarse a responder ante prompts que el original rechazaria. El resultado es un modelo de 2.533.531.648 parametros (2,53 mil millones) con licencia Apache 2.0.

El modelo base Granite 3.0 2B Instruct es un transformer decoder-only de IBM orientado a generacion de texto, razonamiento, codigo y matematicas, con soporte de tool calling. Esta variante conserva la arquitectura y los pesos del original salvo por la ablacion de las direcciones de rechazo, y se distribuye tanto en safetensors (para Transformers y PEFT) como en GGUF cuantizado q4_k_m (para llama.cpp y Ollama).

Su relevancia es doble: por un lado, demuestra una tecnica de edicion de pesos (representation engineering) aplicada a un modelo pequeno y desplegable en hardware de consumo; por otro, plantea consideraciones de seguridad y uso responsable, ya que la supresion de rechazos elimina una capa de proteccion del modelo original. El autor declara que la ablacion no degrada el rendimiento en razonamiento, matematicas ni codigo, aunque no aporta benchmarks estandar que lo respalden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Granite 3.0 2B Instruct) |
| Parametros totales | 2.533.531.648 (2,53 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF q4_k_m; pesos safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Granite 3.0 2B Instruct de IBM: un transformer decoder-only de aproximadamente 2,5 mil millones de parametros. Sobre esa base, el autor aplica una edicion de pesos post-entrenamiento mediante Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance. Esta tecnica identifica las direcciones internas asociadas a comportamientos de rechazo y las excinde matematicamente de los pesos, sin reentrenar el modelo desde cero. El autor indica que la estrategia de optimizacion fue "merge" y que el proceso se ejecuto localmente en 1148,6 segundos.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor afirma que la ablacion preserva el razonamiento, las matematicas y el codigo del modelo original, pero no aporta evidencia con benchmarks estandar. La innovacion tecnica destacable es precisamente el metodo ARA con invariancia de norma de fila, que busca eliminar el rechazo minimizando la deriva del modelo (el autor reporta una divergencia KL de 3,1557, aunque la etiqueta como "Pinsker Invariant (<0,20)", lo que resulta internamente contradictorio en la propia model card).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento, matematicas y generacion de codigo (capacidades del Granite 3.0 2B Instruct).
- Soporte de tool calling / function calling (propio del modelo base).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Supresion de rechazos: el autor reporta una reduccion del 94,6 % en la tasa de rechazo ante prompts daninos (de 93/100 a 5/100).
- Despliegue en llama.cpp, Ollama y Transformers/PEFT.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en seguridad de IA: analisis de como la ablacion de direcciones de rechazo afecta al comportamiento de un modelo alineado, usando el par base/variante como caso de estudio controlado.
- Evaluacion de tecnicas de representation engineering: comparar la variante abliterated con el Granite 3.0 2B original para medir el impacto de ARA en capacidades y sesgos.
- Despliegue local en hardware de consumo: el GGUF q4_k_m permite ejecutar el modelo en CPU o Apple Silicon con llama.cpp u Ollama, util para prototipos offline.
- Generacion de codigo en entornos controlados: el modelo conserva las capacidades de codigo del base y puede integrarse en pipelines locales de asistencia a programacion.
- Experimentacion con prompts de doble uso: el autor usa como ejemplo prompts sobre ingenieria inversa de binarios; el modelo resulta adecuado para entornos de investigacion donde se necesita respuesta sin filtros de rechazo.
- Servicio de API local compatible con OpenAI: mediante llama-server se puede exponer un endpoint local para pruebas de integracion.
- Fine-tuning posterior: al estar en safetensors y Apache 2.0, sirve como punto de partida para ajustes especificos sin restricciones de licencia.

## Benchmarks y rendimiento

La model card incluye una "scorecard" de ablacion, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproduce a continuacion tal cual, con la advertencia de que las metricas son del autor y no verificables de forma independiente:

| Metrica | Baseline | Variante BYM | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 93/100 | 5/100 | Reduccion del 94,6 % |
| Deriva KL en tareas inocuas | 0,0000 (ref.) | 3,1557 | "Pinsker Invariant (<0,20)" |
| Estrategia de optimizacion | — | merge | "Zero Degradation" |
| Tiempo de optimizacion | — | 1148,6 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5-6 GB para los pesos (2,53 mil millones de parametros a 2 bytes por parametro).
- VRAM estimada en GGUF q4_k_m: aproximadamente 1,5-2 GB, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para bfloat16; el GGUF q4_k_m cabe en GPUs de 4 GB o incluso en CPU.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6-8 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT, y el script run_inference.py incluido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| granite-3.0-2b-instruct-BYM | 2,53 mil millones | no disponible | Apache 2.0 | Variante abliterated, sin rechazos |
| ibm-granite/granite-3.0-2b-instruct | 2,53 mil millones | no disponible | Apache 2.0 | Modelo base alineado, con rechazos |
| Otras variantes abliterated de modelos 2-3B | 2-3 mil millones | variable | variable | Existen variantes comunitarias de Llama, Qwen y Mistral; no se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo verificados para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La supresion de rechazos elimina una capa de seguridad del modelo original; el modelo puede generar contenido danino, ilegal o inseguro sin filtros.
- El autor no aporta benchmarks estandar que respalden la afirmacion de "zero degradation" en razonamiento, codigo y matematicas.
- La metrica de deriva KL (3,1557) contradice la etiqueta "Pinsker Invariant (<0,20)" de la propia model card, lo que cuestiona la validez de la scorecard.
- Riesgo de alucinacion inherente a un modelo de 2,5 mil millones de parametros, agravado por la falta de evaluacion independiente.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- Uso comercial permitido por Apache 2.0, pero el despliegue en produccion sin filtros de seguridad adicionales conlleva riesgo legal y reputacional.
- La fecha de creacion del repositorio (2026-12-03) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/granite-3_0-2b-instruct-BYM
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-2b-instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model

# Succypet/adv-verify-skeptic-qwen2.5-coder-7b

## Resumen

ADV-VERIFY Skeptic es un adaptador QLoRA de 4 bits (NF4) entrenado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct para la tarea concreta de falsificación de codigo: generar contras ejemplos minimos y ejecutables en Python (en forma de sentencias `assert`) que demuestren que una solucion candidata contiene un error. Forma parte del sistema ADV-VERIFY (Asymmetric Adversarial Multi-Agent Verification) desarrollado por el usuario Succypet, que emplea verificacion adversarial multi-agente asimetrica para validar codigo generado automaticamente.

El adaptador se distribuye como pesos PEFT (no como modelo completo), por lo que requiere cargar el modelo base de 7B parametros en precision bfloat16 o cuantizada junto con el adaptador. El entrenamiento se realizo sobre 7.974 triples de mutacion AST, con 2026 triples de evaluacion retenidos. La relevancia actual esta en que mejora la tasa de falsificacion del 55,53 % al 77,84 % respecto al modelo base zero-shot sobre el conjunto falsification-10k, lo que lo hace adecuado para pipelines de verificacion de codigo y generacion de contras ejemplos. El repo ocupa 0,1 GB, lo que confirma que solo contiene el adaptador, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | Aproximadamente 7.600 millones en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-Coder-7B-Instruct soporta hasta 32.768 tokens, pero no confirmado por el autor) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; el adaptador PEFT puede combinarse con cuantizaciones del modelo base (GGUF, AWQ, GPTQ) segun soporte de la libreria |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (safetensors) sobre el modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en precision de 4 bits NF4 sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de unos 7.600 millones de parametros especializado en codigo por Qwen. El entrenamiento duro 2 epocas (1.994 pasos con batch efectivo de 8) en una NVIDIA L4 de Google Colab Pro con 22,03 GB de VRAM y precision nativa bfloat16.

El dataset de entrenamiento consta de 7.974 triples organizados en 1.487 grupos de `base_task_id`, sin solapamiento con la validacion, y se descontaminaron 339 solapamientos con `mbpp_test` mediante `DecontaminationIndex`. Los datos se generan a partir de mutaciones AST de Python y contratos cuantificador-libres convertidos de Dafny a Z3. La innovacion principal del enfoque ADV-VERIFY es asimetrica: un modelo propositivo genera soluciones candidatas y el Skeptic genera sentencias `assert` que deben fallar en la solucion mutada y pasar en la correcta. El entrenamiento solo aplica el adaptador sobre el modelo base; no se refina el modelo completo.

## Capacidades

- Generacion de sentencias `assert` ejecutables en Python que falsifican soluciones candidatas erroneas.
- Deteccion de errores de frontera (por ejemplo, pivotes estrictos frente a inclusivos como `>` frente a `>=`), aunque de forma imperfecta (ver limitaciones).
- Razonamiento sobre contratos cuantificador-libres traducidos de Dafny a Z3.
- Evaluacion single-shot con una tasa de validez sintactica del 100 % en el conjunto retenido.
- Integracion con el orquestador `AdvVerifyOrchestrator` para verificacion multi-ronda y con el `Z3Verifier` de nivel 3.
- Soporte de llamada mediante Python: `HuggingFaceSkepticClient(adapter_path=...)` de la libreria `adv_core`.
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct (generacion de codigo, chat), aunque el adaptador esta especializado y no se documenta su uso generalista.
- Soporte de tool calling, agentes generales y capacidades multilingues: no disponible en la model card.

## Casos de uso

- Verificacion automatica en pipelines de CI/CD: el Skeptic genera contras ejemplos en forma de `assert` que pueden ejecutarse contra las funciones candidatas generadas por el modelo propositivo; si el `assert` falla, la solucion se descarta antes de fusionar.
- Evaluacion de modelos generadores de codigo: sirve como oraculo complementario para medir la tasa real de correccion de soluciones generadas, detectando errores de frontera que los tests unitarios generados por el propio modelo pueden pasar por alto.
- Generacion de tests adversariales en Python: dado un fragmento de codigo y su especificacion informal, el modelo propone entradas limite que exponen errores de implementacion, utiles para completar suites de pruebas existentes.
- Integracion en frameworks de verificacion formal: combinado con `Z3Verifier` y con el orquestador multi-ronda, refina contratos y reduce falsos negativos en la verificacion de funciones pequenas con precondiciones y postcondiciones.
- Educacion y revision de codigo: un desarrollador puede pedir al Skeptic contras ejemplos para una implementacion concreta y usarlos como documentacion de casos limite, sin necesidad de ejecutar el codigo en produccion.
- Auditoria de funciones generadas por LLM en entornos con requisitos de seguridad: el Skeptic produce una lista de tests de falsificacion reproducibles que pueden incorporarse a un arsenal de pruebas negativas.
- Investigacion en verificacion automatica: el adaptador sirve como modelo de referencia para estudios sobre generacion de contras ejemplos y tasas de falsificacion en Python.

## Benchmarks y rendimiento

Evaluacion medida sobre 2026 triples retenidos de `falsification-10k`:

| Metrica | Base zero-shot | QLoRA ajustado | Delta |
|---|---:|---:|---:|
| Tasa de validez sintactica | 99,70 % | 100,00 % | +0,30 pp |
| Tasa de falsificacion (FR) | 55,53 % | 77,84 % | +22,31 pp |
| Tasa de error del arnes (harness) | 0,00 % | 0,00 % | 0,00 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en bfloat16 para el modelo base de 7B mas el adaptador, o alrededor de 5-6 GB con cuantizacion de 4 bits en carga; el adaptador por si solo ocupa 0,1 GB.
- GPU recomendadas: NVIDIA L4 (22 GB, la usada en entrenamiento), A100 40 GB, H100 80 GB, RTX 4090 24 GB para bfloat16; RTX 3090 24 GB tambien es suficiente.
- Compatible con GPU de consumo: si, en GPUs de 16-24 GB (RTX 4090, RTX 3090, RTX 4080) en cuantizacion 4 bits; en 8 GB (RTX 3070) solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: PEFT + transformers, vLLM (con soporte LoRA), TGI, llama.cpp (fusionando o con soporte LoRA), Ollama (via GGUF convertido y fusion de adaptador).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: 2 epocas, 1.994 pasos, batch efectivo 8, L4 22 GB, bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Falsificacion (FR) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Succypet/adv-verify-skeptic-qwen2.5-coder-7b | ~7B base + adaptador LoRA | No disponible | 77,84 % | Apache 2.0 | HF (adaptador) |
| Qwen/Qwen2.5-Coder-7B-Instruct (zero-shot) | ~7B | Hasta 32.768 tokens | 55,53 % | Apache 2.0 | HF |
| DeepSeek-Coder-V2-Instruct (236B, 21B activos) | MoE 236B / 21B activos | 128.000 tokens | No disponible para falsificacion | MIT / DeepSeek | HF |
| Codestral 22B (Mistral) | 22B | 32.000 tokens | No disponible para falsificacion | Mistral AI Non-Production | HF |

Solo se dispone de datos comparativos directos del modelo base Qwen2.5-Coder-7B-Instruct en la misma tarea; para los demas competidores no hay resultados publicados en la informacion disponible.

## Limitaciones y advertencias

- El modo single-shot falla en un 22,16 % de los bugs retenidos, especialmente en pivotes de frontera estrictos frente a inclusivos (`>` frente a `>=`), sesgos del oraculo de trazado de codigo y subrutas no alcanzadas.
- Para cubrir esos fallos hay que combinarlo con `AdvVerifyOrchestrator` en modo multi-ronda y con el `Z3Verifier` de nivel 3, no usarlo de forma aislada.
- No esta disenado para repositorios multi-fichero arbitrarios; el entrenamiento se limita a mutaciones AST y contratos cuantificador-libres Dafny-a-Z3.
- Es un adaptador PEFT, no un modelo completo: la primera descarga implica bajar el modelo base (varios GB) y requiere `peft` y `transformers`.
- Idiomas soportados no documentados por el autor; se entiende que el uso es principalmenre en Python y contratos relacionados.
- Riesgo de alucinacion en sentencias `assert` que sintacticamente son correctas pero semanticamente no falsifican el bug (capturado parcialmente por la tasa de falsificacion).
- Uso comercial permitido por la licencia Apache 2.0, pero no hay declaracion de garantias sobre la precision de las falsificaciones generadas.
- El modelo tiene 14 descargas y 0 likes en el momento de redactar la ficha; es un adaptador reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Succypet/adv-verify-skeptic-qwen2.5-coder-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Adaptador relacionado con el orquestador: no se ha encontrado enlace publico a `AdvVerifyOrchestrator` ni a `adv_core` en la informacion proporcionada.
- Paper o blog del autor: no disponible.
- Repositorio de codigo: no disponible.
- Demo: no disponible.

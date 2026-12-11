# Tonic/halo-ws-f-demo-ckpt100

## Resumen

`halo-ws-f-demo-ckpt100` es un checkpoint de demostración publicado por el usuario Tonic, derivado del modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo entrenado de forma convencional, sino de un artefacto generado por un pipeline de ensamblaje de pesos ("weightspace assembly"): se sustituyen bloques retenidos del modelo original por cargas (payloads) emitidas por un adaptador denominado F (checkpoint 100). El propio autor indica que el checkpoint demuestra el funcionamiento del pipeline de ensamblaje, no un modelo reducido realmente utilizable.

Según la model card, la tasa de payloads válidos del adaptador es del 0,0 (error relativo 0,0), de modo que los bloques sustituidos revierten al comportamiento por defecto y la perplejidad sobre una porción de WikiText-2 con semilla fija se mantiene idéntica (2,2779 antes y después). Es decir, el modelo resultante es funcionalmente equivalente al Qwen3-4B-Instruct-2507 original en la evaluación realizada.

El contexto de publicación es la White Circle Halo Competition (pista `ft-hf`, modelo Qwen/Qwen3-4B-Instruct-2507, fecha límite el 10 de diciembre de 2026), con @Josephrp como líder de equipo. Su relevancia es, por tanto, metodológica y de investigación: documenta un experimento de manipulación y ensamblaje de pesos sobre un transformer de 4.022 millones de parámetros, no una mejora de capacidades sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); checkpoint ensamblado por sustitucion de bloques de pesos |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card no la declara; heredada del modelo base, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (los terminos del modelo base aplican a los pesos base) |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. Sobre esa base, este checkpoint aplica un procedimiento de ensamblaje: se reemplazan bloques retenidos (held-out blocks) por payloads generados por el adaptador F en su checkpoint 100. No se documenta un entrenamiento convencional con corpus de texto; los datos de entrenamiento del pipeline se describen como generados de forma procedural para la competicion, sin dataset de terceros (el dataset asociado es Tonic/halo-ws-data-ws3).

La innovacion tecnica destacable es el propio mecanismo de weightspace assembly, no una mejora arquitectonica. El resultado reportado es que el adaptador no produjo payloads validos (tasa de validez 0,0), por lo que los bloques sustituidos revirtieron al comportamiento original y la perplejidad se mantuvo en 2,2779 sobre la porcion de WikiText-2 con semilla. No se detalla la composicion del dataset, el numero de tokens ni si hubo RLHF o DPO; el autor indica que el artefacto demuestra el pipeline, no un modelo utilizable mas pequeno.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas de forma independiente en este checkpoint.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles (en).
- Capacidad especial: el checkpoint funciona como demostracion del pipeline de ensamblaje de pesos; no incorpora modos especiales (vision, audio, thinking) documentados.
- Al no haberse aplicado payloads validos, las capacidades efectivas coinciden con las del modelo base en la evaluacion reportada.

## Casos de uso

- Investigacion en manipulacion de pesos: el checkpoint sirve como referencia reproducible para estudiar pipelines de sustitucion de bloques en transformers, ya que documenta commit, script generador y resultados de perplejidad.
- Validacion de infraestructura de ensamblaje: permite comprobar que un pipeline de carga y reemplazo de tensores safetensors funciona de extremo a extremo antes de aplicarlo a experimentos con payloads validos.
- Reproduccion de la competicion White Circle Halo: util para participantes que necesiten comparar su propio ensamblaje contra un checkpoint de referencia con perplejidad conocida (2,2779 sobre WikiText-2 con semilla).
- Pruebas de regresion de inferencia: al ser funcionalmente equivalente al modelo base en la evaluacion, puede usarse para verificar que una infraestructura de despliegue (transformers, TGI) carga correctamente un checkpoint de 4.000 millones de parametros.
- Docencia y divulgacion tecnica: ejemplo concreto de como se estructura un checkpoint ensamblado y de por que una tasa de payloads validos nula implica reversión al comportamiento por defecto.
- Generacion de texto en ingles de proposito general: solo en la medida en que herede las capacidades del Qwen3-4B-Instruct-2507, sin garantias adicionales por parte de este artefacto.
- No se recomienda su uso en produccion orientada a usuario final: el autor lo describe explicitamente como demostracion del pipeline.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad sobre una porcion de WikiText-2 con semilla fija, que se mantiene sin cambios tras el ensamblaje:

| Metrica | Antes del ensamblaje | Despues del ensamblaje |
|---|---|---|
| Perplejidad (WikiText-2, semilla fija) | 2,2779 | 2,2779 |
| Tasa de payloads validos del adaptador F (ckpt100) | no aplica | 0,0 |
| Error relativo del adaptador | no aplica | 0,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Los resultados "live" de la competicion aparecen como "training/eval in progress" en el momento de la ultima actualizacion (2026-12-11 00:55 UTC).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,1 GB en safetensors (presumiblemente precision de 16 bits para 4.022 millones de parametros); en FP16 se necesitan aproximadamente 8 GB solo para pesos, mas memoria para el contexto y el runtime.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en FP16 (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090); con cuantizacion de 8 bits o 4 bits cabria en GPUs de 8 GB o menos, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: RTX 4090 o A100/H100 para despliegue sin cuantizar con contextos largos; A100 40 GB o superior para servir varias instancias.
- Opciones de despliegue: transformers (metodo indicado en la model card: `AutoModelForCausalLM.from_pretrained`), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), y en principio vLLM o llama.cpp si se generan pesos GGUF, aunque no se documenta ningun artefacto GGUF para este checkpoint.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ws-f-demo-ckpt100 (este) | 4,02 mil millones | no disponible | PPL WikiText-2 2,2779 (sin cambio respecto a la base) | Apache-2.0 | Hugging Face, 76 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 mil millones | no disponible en esta ficha | no disponible en esta ficha | licencia del modelo base | Hugging Face |
| Alternativas de ~4B (p. ej. Llama 3.2 3B, Phi-3.5-mini) | 3-4 mil millones | no disponible en esta ficha | no disponible en esta ficha | varian por modelo | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad. No se han verificado cifras de rendimiento de las alternativas en esta ficha.

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto demuestra el pipeline de ensamblaje y no es un modelo mas pequeno realmente utilizable.
- La tasa de payloads validos del adaptador es 0,0: los bloques sustituidos revierten al comportamiento original, por lo que no hay mejora ni cambio funcional medido.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues en este checkpoint.
- La longitud de contexto no se documenta en la model card; debe consultarse la del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: los heredados del Qwen3-4B-Instruct-2507; no se han evaluado de forma independiente para este checkpoint.
- Licencia: Apache-2.0 para este checkpoint, pero los terminos del modelo base (Qwen/Qwen3-4B-Instruct-2507) siguen aplicando a los pesos base; conviene revisarlos antes de un uso comercial.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput; no apto para decisiones de produccion basadas en rendimiento.
- Los resultados de la competicion estaban "en progreso" en la ultima actualizacion; las cifras pueden cambiar.
- No se documentan cuantizaciones publicadas (GGUF, AWQ, GPTQ) para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-demo-ckpt100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset asociado: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Repositorio del pipeline (referenciado en la model card): `Josephrp/halo-1`, rama `submission`, script `competition/modal_f_ab.py` (no se proporciona URL directa en la informacion disponible)
- Resultados de la competicion (referenciado): `Tonic/halo-demo-v1` (no se proporciona URL directa en la informacion disponible)
- Commit del repo: `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`

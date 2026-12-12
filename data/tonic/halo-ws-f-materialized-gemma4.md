# Tonic/halo-ws-f-materialized-gemma4

## Resumen

`halo-ws-f-materialized-gemma4` es un artefacto experimental publicado por el usuario Tonic en Hugging Face, no un modelo entrenado de forma convencional. Se trata de una reconstruccion completa de Qwen/Qwen3-4B-Instruct-2507 en la que 24 bloques de pesos muestreados (256 valores float32 cada uno, codificados en payloads de 4 bits) fueron emitidos por un modelo escritor de bits denominado "F" y posteriormente decodificados y reinsertados en los pesos. El resto de los pesos permanece intacto respecto al modelo base.

El modelo se produce en el marco de la White Circle Halo Competition (pista `ft-hf`, modelo Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. La motivacion es evaluar si un modelo puede emitir representaciones comprimidas de pesos que, al materializarse, reproduzcan el comportamiento del modelo original con una perplejidad comparable.

El checkpoint declarado contiene 25.805.936.206 parametros segun safetensors (un valor muy superior a los aproximadamente 4.000 millones del modelo base Qwen3-4B, lo que sugiere pesos almacenados en mayor precision o componentes adicionales), con un tamano de repositorio de 51,6 GB. La model card reporta una perplejidad base de 1,2579 frente a 1,2533 del modelo materializado, aunque las metricas de error relativo aparecen como infinito y `pass_5pct` en 0,0, lo que indica que la validacion por bloques no supero el umbral del 5 por ciento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B-Instruct-2507); artefacto de space de pesos |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Payloads de pesos muestreados en 4 bits; el resto de pesos sin cuantizar declarada |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de los pesos completos de Qwen3-4B-Instruct-2507 y sustituye 24 bloques de pesos muestreados por valores reconstruidos. Cada bloque contiene 256 valores float32 que fueron emitidos por el modelo "F" como payloads cuantizados a 4 bits y posteriormente decodificados mediante el script `competition/daytona_materialize.py materialize`, ejecutado en una Daytona RTX 4090 a partir de las filas fuente de `ab_f_v2_gemma4_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`. La variante declarada es `with_scale`, lo que implica que la reconstruccion incorpora un factor de escala por bloque.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el artefacto no es fruto de un preentrenamiento. La innovacion tecnica reside en el propio protocolo de competicion: medir la fidelidad de una representacion comprimida de pesos emitida por un modelo generativo y comparar la perplejidad del modelo reconstruido frente al base. La model card reporta `sanity_generation_ok: true`, es decir, el modelo materializado genera texto coherente, pero el error relativo medio y maximo por bloque es infinito y ningun bloque supera el criterio del 5 por ciento.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas, segun las capacidades del base (no verificadas de forma independiente en este artefacto).
- Generacion de codigo, heredada del base.
- Pipeline declarado `image-text-to-text`, aunque no se documenta en la model card ningun modulo de vision especifico ni pesos multimodales adicionales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre compresion de pesos: el artefacto sirve para estudiar si un modelo generativo puede emitir representaciones de pesos que, al materializarse, preserven el comportamiento funcional del modelo original, comparando perplejidad base frente a materializada.
- Reproducibilidad de experimentos de weight space: permite replicar el pipeline `competition/daytona_materialize.py materialize` sobre las filas de `ab_f_v2_gemma4_emitted.jsonl` y verificar las metricas reportadas.
- Evaluacion de protocolos de competicion: util como caso de prueba para disenar criterios de aceptacion (error relativo por bloque, umbral del 5 por ciento, perplejidad head-to-head) en competiciones de modelos.
- Analisis de robustez ante perturbaciones de pesos: al sustituir unicamente 24 bloques muestreados, permite medir la sensibilidad del modelo base a perturbaciones localizadas.
- Docencia y divulgacion: ejemplo didactico de como se materializan payloads cuantizados a 4 bits en tensores float32 dentro de un transformer.
- Baseline para tecnicas de cuantizacion: punto de comparacion frente a metodos estandar de cuantizacion post-entrenamiento, ya que aqui la perturbacion es selectiva y controlada.
- Validacion de pipelines de inferencia: comprobar que un checkpoint con pesos parcialmente reconstruidos carga y genera correctamente en transformers.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Perplejidad modelo base (`ppl_base`) | 1,257867765970231 |
| Perplejidad modelo materializado (`ppl_materialized`) | 1,2532871407451172 |
| Error relativo medio (`mean_rel_err`) | Infinity |
| Error relativo maximo (`max_rel_err`) | Infinity |
| `pass_5pct` | 0,0 |
| `n_blocks` | 3 |
| `sanity_generation_ok` | true |
| Variante | with_scale |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estan en curso y que los resultados se actualizaran automaticamente desde `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 51,6 GB en safetensors; en float16 se requieren aproximadamente 51,6 GB de VRAM, y en cuantizacion a 8 bits en torno a 26 GB. En 4 bits, alrededor de 13-15 GB.
- GPU recomendadas: A100 80 GB o H100 para cargar el checkpoint completo en precision nativa; A100 40 GB o L40S para variantes en 8 bits.
- GPU de consumo: una RTX 4090 (24 GB) no puede cargar el checkpoint completo en float16, pero si una cuantizacion a 8 o 4 bits; una RTX 3090 (24 GB) queda en el mismo escenario.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-materialized-gemma4 | 25.805.936.206 (safetensors) | no disponible | apache-2.0 | Hugging Face | Artefacto de competicion, pesos parcialmente reconstruidos |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 millones | no disponible | apache-2.0 | Hugging Face | Modelo base original, pesos intactos |
| Otros artefactos de la White Circle Halo Competition | no disponible | no disponible | no disponible | Hugging Face | No se dispone de datos comparativos |

La comparativa con alternativas de la misma categoria (artefactos de weight space) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El error relativo medio y maximo por bloque es infinito y `pass_5pct` es 0,0: la reconstruccion no cumple el criterio de fidelidad del 5 por ciento por bloque.
- Solo se sustituyeron 24 bloques muestreados; el resto de pesos es el base sin modificar, por lo que el comportamiento global puede enmascarar errores locales.
- La diferencia de perplejidad reportada (1,2579 frente a 1,2533) es marginal y podria no ser estadisticamente significativa; no se documenta metodologia de medicion.
- El recuento de parametros en safetensors (25.805.936.206) no coincide con el tamano esperado de Qwen3-4B (~4.000 millones), lo que sugiere pesos almacenados en mayor precision o componentes adicionales no documentados.
- El pipeline declarado es `image-text-to-text`, pero no se documentan pesos ni modulo de vision; posible inconsistencia en los metadatos.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma especificas de este artefacto; deben asumirse las del modelo base Qwen3-4B-Instruct-2507.
- Licencia apache-2.0 permite uso comercial, pero al ser un artefacto experimental sin validacion estandar, no se recomienda su uso en produccion.
- La model card indica que los resultados de evaluacion estan en curso y pueden cambiar; las metricas actuales no deben considerarse definitivas.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gemma4
- Repositorio de filas fuente: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo y resultados en vivo: https://huggingface.co/Tonic/halo-demo-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

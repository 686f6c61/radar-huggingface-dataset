# sitdownkevin/IS-CORE-Qwen3.5-9B-FC

## Resumen

IS-CORE-Qwen3.5-9B-FC es un conjunto de adaptadores PEFT de tipo LoRA, publicados por el usuario sitdownkevin, que convierten el modelo base Qwen/Qwen3.5-9B en un sistema de evaluacion de articulos de investigacion en sistemas de informacion. Concretamente, puntua dos dimensiones teoricas en una escala de nueve niveles: extension de teoria (TE) y aplicacion de teoria (TA). Cada dimension cuenta con cinco adaptadores (uno por pliegue de validacion cruzada), sumando diez adaptadores en total.

El problema que resuelve es la evaluacion estandarizada y reproducible de la contribucion teorica de articulos cientificos, una tarea tradicionalmente dependiente de revision humana y de bajo acuerdo entre evaluadores. El modelo recibe el texto completo del articulo por ventanas de hasta 8.192 tokens y emite una distribucion de probabilidad sobre nueve candidatos (A-I, que mapean a puntuaciones de 1,0 a 5,0 en pasos de 0,5), combinando luego los cinco pliegues.

Es relevante ahora porque demuestra un caso realista de adaptacion LoRA para una tarea de clasificacion altamente especializada de dominio, con evaluacion publicada sobre 988 articulos y consenso humano. Su tamano de repositorio de 0,6 GB refleja que solo contiene los adaptadores, no los pesos del modelo base. El acuerdo reportado es moderado (QWK de 0,436 en TE y 0,578 en TA), por lo que debe tratarse como una medicion aproximada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B en bfloat16 |
| Parametros totales | No disponible para los adaptadores; modelo base Qwen3.5-9B (tamano del repo de adaptadores: 0,6 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Ventanas de hasta 8.192 tokens (particion recursiva por saltos de linea, sin solapamiento, cobertura completa) |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan sobre el modelo base en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other: uso solo de investigacion para los adaptadores; el modelo base se rige por su propia licencia |
| Formato de pesos | safetensors (adaptadores LoRA para PEFT) |

## Arquitectura y entrenamiento

La arquitectura consiste en adaptadores LoRA de libreria PEFT montados sobre Qwen/Qwen3.5-9B. El modelo no es un clasificador clasico con cabeza de clasificacion, sino que utiliza el modelo generativo como puntuador: se construye un prompt de rubrica con mensaje de sistema, un JSON de contexto/esquema, el campo solicitado "decision" y nueve candidatos A-I descritos en `rubric.json`. Tras la generacion, se leen los logits de la ultima posicion correspondientes a los nueve tokens candidatos, se agrupan por recuento de caracteres y se aplica softmax para obtener un vector de 9 probabilidades.

El procedimiento de entrenamiento y evaluacion emplea validacion cruzada estricta de cinco pliegues: cinco adaptadores para TE (`F_f0`..`F_f4`) y cinco para TA (`C_f0`..`C_f4`). En inferencia, los vectores de probabilidad de los cinco pliegues se promedian y se reportan metricas como `hard` (argmax), `expected` (media posterior), `probs`, `entropy`, `prob_ge4` y `fold_sd`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni el uso de RLHF o DPO. El corpus de articulos usado para entrenar y evaluar no se incluye.

## Capacidades

- Puntuacion de articulos cientificos en dos dimisiones de nueve niveles: extension de teoria (TE) y aplicacion de teoria (TA).
- Clasificacion de texto de dominio con salida probabilistica calibrada sobre nueve candidatos (A-I = puntuaciones de 1,0 a 5,0 en pasos de 0,5).
- Manejo de textos largos mediante segmentacion en ventanas de hasta 8.192 tokens con cobertura completa.
- Agregacion por pliegues (ensemble de cinco adaptadores) con desviacion tipica por pliegue (`fold_sd`).
- Extraccion de logits de tokens candidatos con pooling por recuento de caracteres.
- Salida estructurada con decisiones duras y esperadas, entropia y probabilidad de superar umbral (`prob_ge4`).
- No dispone de capacidades de vision ni audio segun la informacion disponible.
- No es un asistente general conversacional ni un generador libre: su uso esta orientado a la tarea de clasificacion/puntuacion descrita.

## Casos de uso

- Revision sistematica de literatura: alimentar el corpus con articulos de sistemas de informacion y obtener puntuaciones TE/TA reproducibles para triar lecturas antes de una revision humana.
- Triaje de envios a conferencias y revistas: aplicar los adaptadores como primera criba sobre contribuciones teoricas, usando `prob_ge4` y `expected` para priorizar articulos que requieren atencion.
- Analisis bibliometrico a escala: procesar cientos de articulos en lotes y generar series temporales de extension/aplicacion teorica por revista o periodo, teniendo en cuenta el sesgo conocido entre periodos y revistas.
- Analisis de gaps teoricos: identificar articulos con puntuaciones bajas en TE para localizar areas donde la literatura aplica teorias existentes sin extenderlas.
- Estudios meta-cientificos sobre acuerdo interjuez: comparar las puntuaciones del modelo con las de revisores humanos y medir la variabilidad, usando `fold_sd` y `entropy` como indicadores de incertidumbre.
- Deteccion de casos ambiguos: filtrar articulos con alta entropia o baja probabilidad respecto al umbral para derivarlos a revision humana prioritaria.
- Experimentos de replicacion academica: el repositorio incluye sumas SHA256 y un procedimiento de decodificacion documentado, lo que facilita reproducir exactamente las metricas publicadas.

## Benchmarks y rendimiento

Evaluacion en validacion cruzada estricta de cinco pliegues sobre 988 articulos con consenso humano (decodificacion `expected_halfstep`):

| Dimension | QWK (IC 95%) | Exacto | Err<=0,5 | Err<=1 | Err<=1,5 | Err<=2 |
|---|---:|---:|---:|---:|---:|---:|
| TE | 0,4362 [0,384; 0,485] | 25,6% | 65,8% | 84,2% | 92,7% | 96,4% |
| TA | 0,5778 [0,530; 0,623] | 25,7% | 57,8% | 74,7% | 89,0% | 94,2% |

Con decodificacion argmax los resultados son menores: TE QWK 0,3742 y TA QWK 0,5363. No hay resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al usar un modelo base de 9B en bfloat16, se requiere al menos cargar el modelo base completo en memoria; los adaptadores anaden un coste reducido sobre el repositorio de 0,6 GB.
- GPUs recomendadas: no especificadas en la informacion. La carga en el ejemplo de uso se realiza con `device_map="cuda"` y dtype bfloat16, por lo que se precisa una GPU con memoria suficiente para un modelo de 9B en bfloat16.
- Compatibilidad con GPU de consumo: no confirmada en la informacion.
- Opciones de despliegue: Transformers + PEFT (ejemplo oficial con `AutoModelForCausalLM` y `PeftModel.from_pretrained`, `subfolder="adapters/F_f0"`). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El codigo de inferencia esta en el repositorio `sitdownkevin/is-core-model` (`src/score.py`).

## Comparativa con modelos similares

No se indican modelos comparables en la informacion disponible. Como referencia estructural, se puede situar frente al propio modelo base sin adaptar (Qwen/Qwen3.5-9B), aunque no se aportan metricas de una version sin adaptadores para TE/TA.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IS-CORE-Qwen3.5-9B-FC | Adaptadores LoRA sobre 9B | Ventanas de 8.192 tokens | Clasificacion TE/TA en sistemas de informacion | Other (solo investigacion) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generacion de proposito general | Licencia propia de Qwen | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Acuerdo moderado con el consenso humano: QWK por debajo de 0,6 en ambas dimensiones (0,436 en TE y 0,578 en TA), con exactitud de solo ~25% en coincidencia exacta.
- Sesgos conocidos entre periodos y entre revistas, reconocidos explicitamente por el autor.
- El rendimiento mejora con decodificacion `expected_halfstep` frente a argmax, por lo que una configuracion incorrecta degrada claramente los resultados.
- Licencia `other`: adaptadores liberados solo para investigacion. Verificar el modelo base Qwen3.5-9B, que se rige por su propia licencia, antes de cualquier uso comercial.
- Idioma limitado a ingles; no hay evaluacion multilingue.
- Contexto fragmentado en ventanas de 8.192 tokens con pooling; textos muy largos requieren agregacion manual y pueden perder relaciones entre secciones.
- El corpus de articulos de entrenamiento/evaluacion no se incluye, lo que limita la auditoria de datos y posibles sesgos de dominio.
- El campo `base_model_name_or_path` presente en `adapter_config.json` es una ruta historica de entrenamiento (`/root/qwen9b`) y debe ignorarse; hay que pasar el modelo base explicitamente.
- No se han publicado datos de cuantizacion, latencias ni opciones de despliegue optimizadas.
- Riesgo de alucinacion inherente al uso de un modelo generativo como puntuador, mitigado solo parcialmente por la restriccion a nove tokens candidatos.
- Recomendacion explicita del autor: usar las puntuaciones como mediciones aproximadas y recurrir a revision humana en decisiones de alto impacto.

## Enlaces

- Hugging Face: https://huggingface.co/sitdownkevin/IS-CORE-Qwen3.5-9B-FC
- Repositorio de codigo (entrenamiento e inferencia): https://github.com/sitdownkevin/is-core-model (referenciado como `sitdownkevin/is-core-model`, archivo `src/score.py`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Rubrica y checksums: `rubric.json` y `SHA256SUMS` dentro del repositorio de adaptadores

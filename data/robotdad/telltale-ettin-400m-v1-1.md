# robotdad/telltale-ettin-400m-v1.1

## Resumen

Telltale v1.1 es un detector experimental de texto generado por IA para escritura en ingles, desarrollado por el autor independiente robotdad. Se construye sobre el encoder Ettin de 400M parametros (jhu-clsp/ettin-encoder-400m) y anade una cabeza lineal de clasificacion a nivel de palabra y subword que produce evidencias por token, agregadas despues en puntuaciones a nivel de documento y resaltados de texto. El modelo resuelve la tarea de token-classification orientada a detectar evidencia de generacion automatica en documentos, no a emitir un veredicto binario de autoria.

La version 1.1 es la segunda ejecucion "expanded ordinary-control" (epoca 3) y sucede a Telltale v1.0, con un umbral de corte bloqueado de 0,9998977001452742. Incorpora pesos en FP32 en formato seguro, tokenizer, configuracion, codigo de inferencia y checksums en un bundle autocontenido de aproximadamente 1,58 GB. El analisis por defecto usa ventanas de prosa solapadas de 200 palabras con normalizacion NFKC y de espacios, promediando la evidencia por token y palabra.

Es relevante ahora porque la deteccion de texto IA afronta problemas de calibracion y falsos positivos en generos formales (articulos de revista contemporaneos y correspondencia empresarial), y este modelo documenta explicitamente esas limitaciones. La licencia es MIT para las contribuciones originales, con aviso MIT upstream de Ettin. El autor lo restringe a investigacion y educacion, y prohibe su uso para calificaciones, disciplina, decisiones de mala conducta, procedencia literaria o juicios formales sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Ettin (transformer) con cabeza lineal directa de dos clases a nivel de palabra/subword |
| Parametros totales | 394.783.746 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (analisis por ventanas solapadas de 200 palabras) |
| Tipos de cuantizacion | no disponible (el bundle distribuye FP32; se menciona BF16 en forward cualificado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (contribuciones originales de Telltale) con aviso MIT upstream de Ettin en LICENSE-ETTIN.txt |
| Formato de pesos | safetensors (FP32), con tokenizer, config, runtime y cutoff incluidos |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de aproximadamente 395M parametros y anade una cabeza lineal directa de dos clases que emite evidencia a nivel de palabra y subword. La etiqueta 0 corresponde a HUMAN y la etiqueta 1 a AI. El checkpoint fuente tiene SHA-256 24fdb6433d6776b5634788f8f7022488c018dcfa4a6e7ad121a5e42d49eaf846 y la revision base es 7662476d60abb071a5bd319c9f3074f3072c062d; el ID interno del modelo es encoder-ettin-expanded-control-epoch-3.

El entrenamiento uso escritura en ingles humana, generada y mixta. Esta release es la segunda ejecucion "expanded ordinary-control", epoca 3. Los datos externos de EditLens/Human Detectors se emplearon unicamente para evaluacion, no para entrenamiento, y no se incluyen. Los textos humanos privados y los documentos mixtos no se distribuyen. El pipeline de inferencia aplica normalizacion NFKC y de espacios, ventanas de prosa solapadas de 200 palabras, promedio de evidencia por token y palabra, y evidencia maxima de palabras cubiertas para el flag de "cualquier evidencia". La paridad numerica exacta solo aplica a la geometria de ejecucion registrada (DGX Spark / GB10, BF16 en forward con parametros FP32 y softmax en float64 sobre CPU), no a hardware o batching arbitrarios.

## Capacidades

- Deteccion de evidencia de texto generado por IA en documentos en ingles, a nivel de palabra y subword.
- Generacion de puntuaciones de evidencia por documento y resaltados de texto (highlights) sobre fragmentos concretos.
- Flag de "cualquier evidencia" basado en la evidencia maxima de palabras cubiertas.
- Analisis por ventanas solapadas de 200 palabras para documentos largos.
- Clasificacion binaria con etiquetas explicitas: 0 = HUMAN, 1 = AI.
- Inferencia local mediante app/API incluida en el bundle, sin claves de proveedor ni adquisicion de corpus.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking; es un modelo de token-classification.

## Casos de uso

- Investigacion academica sobre deteccion de texto IA: el modelo permite estudiar la calibracion de evidencias por token y su agregacion a nivel de documento, con poblaciones de evaluacion nombradas y denominadores de soporte documentados en evaluation.json.
- Analisis forense exploratorio de documentos: los resaltados por palabra permiten localizar pasajes con mayor evidencia y revisarlos manualmente, sin tratarlos como probabilidad de autoria.
- Auditoria de pipelines de generacion: integrado en un flujo de publicacion, puede marcar fragmentos sospechosos para revision humana antes de su difusion, usando el umbral bloqueado como referencia.
- Educacion y divulgacion: sirve para demostrar de forma practica como funcionan los detectores basados en encoders y por que sus puntuaciones no equivalen a porcentajes de autoria IA.
- Evaluacion comparativa de detectores: al estar disponible junto a v1.0, permite contrastar el efecto de la segunda ejecucion "expanded ordinary-control" sobre los mismos generos y poblaciones.
- Investigacion sobre falsos positivos en generos formales: el modelo documenta explicitamente falsos resaltados largos en articulos de revista y correspondencia empresarial, lo que lo hace util para estudiar ese sesgo de dominio.
- Despliegue local reproducible: el bundle con checksums, runtime y cutoff permite ejecutar y verificar el detector en un entorno controlado sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a evaluation.json para poblaciones nombradas y denominadores de soporte, e indica que algunos resultados de AI/mixto son subconjuntos diagnosticos previamente inspeccionados y que las entradas no soportadas se mantienen separadas. La confirmacion del cutoff seleccionada por blog no constituye una garantia para todos los generos.

## Requisitos de hardware

- VRAM estimada: 6-8 GB de GPU y 16 GB de RAM de sistema como estimaciones de planificacion no validadas por el autor.
- GPU cualificada: NVIDIA DGX Spark / GB10 con 128 GB de memoria unificada, Linux y CUDA, forward BF16 con parametros FP32 y softmax float64 en CPU.
- Cabe en GPU de consumo: no confirmado; las cifras de 6-8 GB son estimaciones no validadas.
- Opciones de despliegue: app/API local incluida en el bundle del proyecto Telltale; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que padding, batching y contexto de cache pueden afectar a la evidencia, y que la paridad exacta solo aplica a la geometria de ejecucion registrada.
- Tamano de descarga: aproximadamente 1,58 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telltale v1.1 (este modelo) | 394.783.746 | no disponible (ventanas de 200 palabras) | Deteccion de evidencia de texto IA (token-classification) | MIT | Hugging Face, 0 descargas, 0 likes |
| Telltale v1.0 | no disponible | no disponible | Deteccion de evidencia de texto IA | MIT | Hugging Face (modelo previo enlazado) |
| jhu-clsp/ettin-encoder-400m | ~400M | no disponible | Encoder base (modelo de origen) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Restringido por el autor a investigacion y educacion; no debe usarse para calificaciones, disciplina, decisiones de mala conducta, procedencia literaria, empleo ni otros juicios formales sobre personas o su escritura.
- Las puntuaciones y la cobertura resaltada miden evidencia del modelo, no probabilidades de autoria ni porcentaje de autoria IA.
- Falsos positivos documentados: articulos de revista contemporaneos y correspondencia empresarial pueden producir resaltados largos erroneos.
- Las ediciones de estilo compresion de IA se detectan con menos frecuencia que en v1.0.
- Entradas cortas no soportadas no constituyen veredictos de humanidad.
- La evaluacion es de alcance limitado y el entrenamiento y la evaluacion usaron datos limitados; algunos resultados de AI/mixto son subconjuntos diagnosticos previamente inspeccionados.
- Solo soporta ingles; no hay informacion sobre otros idiomas.
- La paridad numerica exacta solo aplica a la geometria de ejecucion registrada; otras opciones de hardware o precision requieren cualificacion.
- El archivo de pesos por si solo no define el detector: hay que conservar tokenizer, config, runtime y cutoff juntos.
- La arquitectura personalizada y el runtime incluido son codigo ejecutable; debe usarse la release revisada y verificar su manifiesto.
- La licencia MIT no redistribuye ni relicencia el corpus humano de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robotdad/telltale-ettin-400m-v1.1
- Modelo previo (v1.0): https://huggingface.co/robotdad/telltale-ettin-400m-v1
- Repositorio y app: https://github.com/robotdad/telltale
- Guia de instalacion y ejecucion: https://github.com/robotdad/telltale/blob/main/docs/QUICKSTART.md
- Versiones y resultados: https://github.com/robotdad/telltale/blob/main/docs/MODEL-VERSIONS.md
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m

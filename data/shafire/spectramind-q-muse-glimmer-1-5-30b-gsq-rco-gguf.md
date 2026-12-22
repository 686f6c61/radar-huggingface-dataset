# shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

SpectraMind Q Muse Glimmer 1.5 30B GSQ-RCO GGUF es una coleccion de cuatro fine-tunes independientes del modelo Muse Glimmer 1.5 30B, publicados en formato GGUF para inferencia local con llama.cpp. El autor, Shafaet Brady Hussain (shafire), parte de los pesos del repositorio ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF, que a su vez aplica las tecnicas GSQ y RCO para distribuir la precision de forma heterogenea entre tensores.

El modelo base cuenta con aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B) y esta orientado a generacion de texto conversacional y asistencia de investigacion sin conexion. Cada variante se distribuye con cuantizaciones de muy bajo bit (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S) que comprimen el modelo a entre 10,99 GB y 13,44 GB, permitiendo ejecutarlo en hardware de consumo.

La relevancia de esta ficha radica en que documenta una practica creciente: fine-tuning ligero sobre pesos ya cuantizados, entrenando solo 322.560 parametros de normalizacion mientras el resto de tensores permanece congelado en su representacion de baja precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion y capas no disponibles) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 2048` |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S (mixed-precision GSQ-RCO) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27.850 millones de parametros cuyo parent integra las tecnicas GSQ (arXiv:2604.18556) y RCO (arXiv:2605.00649), que asignan presupuestos de precision distintos a cada tensor en lugar de una cuantizacion uniforme. Cada etiqueta IQ (IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S) describe una asignacion mixta concreta de bits por tensor.

El fine-tuning se realizo sobre dos GPU Kaggle T4. Los pesos congelados se decodificaron para computo y se entrenaron 322.560 parametros de normalizacion en los bloques 40 a 51. Cada ejecucion empleo 406 ejemplos privados de SpectraMind Q, una epoca, 150 pasos de AdamW y una tasa de aprendizaje maxima de 0,0012. Se evaluo la perdida de desarrollo cuatro veces y se escribieron los 72 tensores FP32 resultantes en el GGUF correspondiente; los 659 tensores restantes conservan sus bytes originales. La plantilla de chat incrustada anade definiciones de referencia para terminos seleccionados de SpectraMind, que deben tratarse como marco de investigacion del autor.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia de investigacion.
- Chat de texto sin adaptador externo: cada GGUF incluye pesos, tokenizador y plantilla de chat.
- Modo de razonamiento configurable mediante el parametro `--reasoning-effort` de llama-server (el ejemplo usa `low`).
- Soporte de cuantizacion mixta de muy bajo bit (IQ2/IQ3) para inferencia offline.
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Asistencia de investigacion offline: el modelo puede ejecutarse en un portatil o estacion sin conexion gracias a los GGUF de 10,99-13,44 GB, util en entornos con requisitos de privacidad o sin acceso a red.
- Chat local con llama.cpp: la plantilla incrustada y el ejemplo de `llama-server` permiten levantar una interfaz web en `http://127.0.0.1:8080` con un solo comando.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes IQ permiten medir el compromiso entre tamano en disco, perdida de desarrollo y tasa de acierto en un banco de 50 preguntas.
- Experimentacion con fine-tuning de bajo coste: el metodo de entrenar solo parametros de normalizacion sobre pesos cuantizados congelados sirve como referencia para reproducir ajustes con dos T4.
- Despliegue en hardware de consumo: las variantes IQ2 caben en GPU de 12-16 GB de VRAM y permiten inferencia local sin servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: el modelo responde en modo chat directo y puede integrarse en aplicaciones locales mediante la API compatible de llama-server.

## Benchmarks y rendimiento

El autor publica una evaluacion exploratoria de 50 preguntas (10 por tema en cinco temas) y la perdida de desarrollo sobre 28 ejemplos. No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Variante | Tamano | Perdida parent | Perdida tuned | Paso | Aciertos (de 50) |
|---|---:|---:|---:|---:|---:|
| IQ2_XS | 10,99 GB | 2,2169 | 1,8830 | 150 | no disponible |
| IQ2_S | 11,81 GB | 2,1866 | 1,8531 | 150 | no disponible |
| IQ3_XXS | 12,63 GB | 2,2842 | 1,9010 | 150 | 35/50 |
| IQ3_S | 13,44 GB | 2,1170 | 1,7898 | 150 | no disponible |

Notas del autor: IQ3_XXS igualo a dos modelos previos SpectraMind Q4 con un 30% menos de espacio en disco que el Q4 de 17,93 GB; el Q4 respondio mas rapido en su equipo (6,12 s frente a 10,81 s de mediana). Los modelos se puntuaron en las primeras diez preguntas de cada uno de cinco temas, y el autor advierte que las diferencias en una muestra tan pequena pueden cambiar con otras preguntas. La perdida se midio sobre los mismos 28 ejemplos usados para seleccionar checkpoints, por lo que no establece rendimiento en tareas nuevas.

## Requisitos de hardware

- VRAM estimada: el archivo pesa entre 10,99 y 13,44 GB; hay que sumar memoria para contexto y buffers de ejecucion. La tabla de embeddings ocupa por si sola unos 2,69 GB.
- GPU recomendadas: el autor entreno en dos Kaggle T4; para inferencia, las variantes IQ2 caben en GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y las IQ3 en GPU de 16-24 GB (RTX 4090, A10, L4). No se publican mediciones en A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con las variantes IQ2 y reduciendo capas en GPU si la memoria es ajustada.
- Opciones de despliegue: llama.cpp (probado con build b12969) mediante `llama-server`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: el autor reporta una mediana de 10,81 s para IQ3_XXS frente a 6,12 s para un Q4 de 17,93 GB en su equipo, con transferencias en segundo plano solapando algunas pruebas, por lo que las cifras de tiempo deben tomarse con cautela.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind Q Muse Glimmer 1.5 30B IQ3_XXS | ~27,85 B | no disponible | 35/50 en muestra propia | Apache 2.0 | GGUF, 12,63 GB |
| SpectraMind Q AtomicChat Q4 (modelo previo del autor) | no disponible | no disponible | no disponible | no disponible | GGUF, 17,93 GB |
| SpectraMind Q AtomicChat Q5 (modelo previo del autor) | no disponible | no disponible | 38/50 en muestra propia | no disponible | GGUF |
| Meta Muse Glimmer 1.5 30B (base original) | ~27,85 B | no disponible | no disponible | no disponible en la informacion | pesos originales |

El parent ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF no tiene resultados de benchmark publicados en la informacion disponible.

## Limitaciones y advertencias

- El ajuste se realizo con 406 ejemplos privados y 150 pasos; el riesgo de sobreajuste a ese dominio y de alucinacion en temas ajenos es alto.
- La evaluacion de 50 preguntas es exploratoria y el autor advierte que las diferencias pequenas pueden no mantenerse con otras preguntas.
- La perdida se midio sobre los mismos 28 ejemplos usados para seleccionar checkpoints, por lo que no es una medida valida de generalizacion.
- Solo se declara soporte de ingles; no hay datos de rendimiento en otros idiomas.
- La plantilla incrustada introduce definiciones de terminos SpectraMind; el autor recomienda verificar de forma independiente calculos, afirmaciones y citas.
- Las cuantizaciones IQ2 e IQ3 implican perdida de precision frente al modelo original; IQ3_S conserva el mayor presupuesto de precision upstream.
- Las mediciones de latencia pueden estar sesgadas por transferencias en segundo plano solapadas.
- La licencia Apache 2.0 permite uso comercial, pero existe una politica de uso adicional en USAGE_POLICY.md que debe revisarse.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/50d3ef7c9a9df569ab7ada95cb9bd816bb9279e1
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Comparativa detallada: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/Comparison.md
- Puntuaciones por pregunta: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/Muse-comparison.json
- Checks de respuesta: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/checks.json
- Historial de entrenamiento: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/training-results.json
- Manifiesto de build: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/builds.json
- Checksums SHA-256: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/LICENSE
- Politica de uso: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/USAGE_POLICY.md
- Creditos y modificaciones: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/NOTICE.txt

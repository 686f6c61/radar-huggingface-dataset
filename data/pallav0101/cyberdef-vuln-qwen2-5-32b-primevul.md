# pallav0101/cyberdef-vuln-qwen2.5-32b-primevul

## Resumen

cyberdef-vuln-qwen2.5-32b-primevul es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-32B-Instruct para una tarea de seguridad defensiva: clasificar fragmentos de codigo C/C++ como vulnerables o seguros. El adaptador emite una de dos etiquetas, `VERDICT: VULNERABLE` o `VERDICT: SAFE`, y fue entrenado con QLoRA de 4 bits sobre el split de entrenamiento de PrimeVul. Lo desarrolla Pallav Pokhriyal y se publico bajo licencia MIT.

El repositorio tiene una relevancia limitada en el momento actual: el propio autor lo marca como **superseded** y retira sus resultados principales en la version 5 de su articulo (diciembre de 2026). La correccion afecta a la afirmacion de escalado del proyecto: en una muestra de 1.000 casos del mismo pool de PrimeVul, el adaptador de 7B entrenado con la misma receta obtiene AUROC 0,7664, mientras que una puntuacion basada unicamente en la longitud de la funcion alcanza 0,8205; en 537 pares emparejados por longitud (diferencia inferior al 3 %), el adaptador de 7B cae a AUROC 0,5318 (error estandar 0,0176). Este adaptador de 32B no fue controlado por longitud y la version 5 del articulo no ofrece cifras vigentes para el.

Se conserva por reproducibilidad, no como detector recomendado. El modelo actual del proyecto es pallav0101/cyberdef-advisory-verify-qwen3.8-27b, con una tarea distinta (verificacion de presencia condicionada por aviso de seguridad) y un modelo base diferente (Qwen3.8-27B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-32B-Instruct |
| Parametros totales | No disponible (adaptador; el modelo base tiene 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit nf4; el adaptador se aplica sobre el base en safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); Apache-2.0 (modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de 4 bits (nf4), rango r=16 y alpha=32, sobre el split de entrenamiento de PrimeVul. La tarea es de clasificacion binaria a nivel de funcion: dada una funcion C/C++, el modelo debe emitir `VERDICT: VULNERABLE` o `VERDICT: SAFE`. No se usaron salidas generadas por modelos ni de APIs comerciales como datos de entrenamiento.

El adaptador forma parte de una comparacion de escalado (1,5B, 7B, 14B y 32B) cuyos resultados principales han sido retirados. La receta de entrenamiento es la misma que la del adaptador de 7B, cuyos resultados fueron invalidados por un confundidor de longitud: la puntuacion del modelo correlaciona con la longitud de la funcion y cae cerca del azar cuando se emparejan funciones vulnerables y seguras por longitud. Este adaptador de 32B no fue controlado por longitud, por lo que el autor advierte que podria estar usando la longitud de la funcion en lugar del comportamiento del codigo.

## Capacidades

- Clasificacion binaria de codigo C/C++ como vulnerable o seguro mediante una etiqueta de veredicto.
- Generacion de texto conversacional (heredada del modelo base Qwen2.5-32B-Instruct).
- Uso como senal asistiva para revision humana en triaje de seguridad.
- No genera exploits ni parchea codigo.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento especificas del adaptador.
- Capacidades multilingues: no disponibles (el adaptador esta orientado a codigo C/C++).

## Casos de uso

- Triaje asistido de funciones C/C++ en revisiones de seguridad: el adaptador puede emitir un veredicto preliminar sobre una funcion candidata, que un revisor humano debe confirmar. Es adecuado unicamente como senal asistiva, nunca como compuerta autonoma.
- Estudio academico de confundidores en clasificacion de vulnerabilidades: el adaptador sirve como punto de reproducibilidad para analizar el efecto de la longitud de la funcion en la puntuacion de modelos entrenados con esta receta.
- Analisis de regresion en pipelines de investigacion: se puede usar para comparar el comportamiento de distintas escalas (1,5B, 7B, 14B, 32B) con la misma receta QLoRA sobre PrimeVul.
- Revision de codigo en entornos controlados: como segunda opinion en revisiones de codigo donde ya existe un analisis estatico y se quiere una senal adicional, siempre con revision humana obligatoria.
- Docencia y formacion en seguridad defensiva: ilustra el uso de adaptadores LoRA para tareas de clasificacion de codigo y las limitaciones de las metricas de evaluacion.
- Reproduccion de resultados publicados: el repositorio se conserva para que enlaces anteriores sigan funcionando y para reproducir la comparacion de escalado retirada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks vigentes en la informacion disponible para este adaptador. Los resultados anteriores del proyecto fueron retirados en la version 5 del articulo. A modo de contexto de la correccion (correspondiente al adaptador de 7B, no a este de 32B):

| Medicion (adaptador 7B, misma receta) | Resultado |
|---|---|
| AUROC en muestra de 200 casos (retirado) | 0,786 |
| AUROC en muestra de 1.000 casos | 0,7664 |
| AUROC de puntuacion solo por longitud (1.000 casos) | 0,8205 |
| AUROC en 537 pares emparejados por longitud | 0,5318 (SE 0,0176) |
| AUROC de longitud en pares emparejados | 0,4998 |

Para este adaptador de 32B no hay cifras vigentes ni control de longitud en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,5 GB en el repositorio, pero requiere cargar el modelo base Qwen2.5-32B-Instruct. En precision completa (bf16/fp16) se estiman del orden de 64 GB de VRAM; con cuantizacion de 4 bits se reduce aproximadamente a 18-20 GB, aunque no se documentan cifras oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o varias GPU para el modelo base en precision completa; una RTX 4090 (24 GB) puede alojar el modelo base cuantizado a 4 bits, pero no se documenta soporte oficial.
- Cabe en GPU de consumo: posiblemente en RTX 4090 o similar con cuantizacion de 4 bits, no confirmado en la informacion disponible.
- Opciones de despliegue: transformers con peft (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| cyberdef-vuln-qwen2.5-32b-primevul | Adaptador sobre 32B | No disponible | Clasificacion de vulnerabilidades C/C++ | MIT (adaptador) / Apache-2.0 (base) | Superseded, resultados retirados |
| cyberdef-vuln 7B (misma receta, retirado) | Adaptador sobre 7B | No disponible | Clasificacion de vulnerabilidades C/C++ | MIT | Resultados retirados por confundidor de longitud |
| cyberdef-advisory-verify-qwen3.8-27b | Adaptador sobre 27B | No disponible | Verificacion condicionada por aviso de seguridad | No disponible | Modelo actual del proyecto |
| Qwen/Qwen2.5-32B-Instruct | 32B | No disponible | Generacion de texto general | Apache-2.0 | Modelo base |

No se dispone de datos comparativos con otros detectores especializados de vulnerabilidades en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados retirados: el autor retira las afirmaciones de ganancia de este adaptador y de la comparacion de escalado; no deben citarse.
- Confundidor de longitud: el adaptador de 7B con la misma receta pierde frente a una puntuacion basada solo en longitud y cae cerca del azar en pares emparejados por longitud; este adaptador de 32B no fue controlado por longitud.
- Modo de fallo peligroso: un veredicto `SAFE` falso. Debe interpretarse como "no se ha encontrado vulnerabilidad por este modelo", nunca como garantia.
- Uso previsto: solo investigacion y estudio, como maximo senal asistiva para un revisor humano.
- No usar para compuertas autonomas, generacion de exploits ni correccion automatica de codigo.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: adaptador MIT; el modelo base Qwen2.5-32B-Instruct es Apache-2.0 y debe usarse conforme a sus terminos.
- Repositorio superseded: el modelo actual del proyecto es pallav0101/cyberdef-advisory-verify-qwen3.8-27b, con otra tarea y otro modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/pallav0101/cyberdef-vuln-qwen2.5-32b-primevul
- Modelo actual del proyecto: https://huggingface.co/pallav0101/cyberdef-advisory-verify-qwen3.8-27b
- Articulo (version 5, diciembre de 2026): https://doi.org/10.5281/zenodo.24206850
- Codigo, resultados por caso y notas de correccion: https://github.com/pallav0107/cyberdef-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- ORCID del autor: https://orcid.org/0009-0001-5356-7663

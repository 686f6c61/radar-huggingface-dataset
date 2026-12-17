# pallav0101/cyberdef-vuln-qwen2.5-1.5b-primevul

## Resumen

`cyberdef-vuln-qwen2.5-1.5b-primevul` es un adaptador LoRA (PEFT) desarrollado por Pallav Pokhriyal sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su tarea es la deteccion defensiva de vulnerabilidades en codigo: dado un fragmento de codigo, emite una de dos salidas, `VERDICT: VULNERABLE` o `VERDICT: SAFE`. Fue entrenado con QLoRA (4-bit nf4, r=16, alpha=32) sobre el split de entrenamiento de PrimeVul, un corpus de pares de funciones C/C++ etiquetadas como vulnerables o seguras.

El repositorio esta marcado por su propio autor como **superseded**: los resultados que se publicitaron originalmente (ganancia de AUROC sobre el modelo base, error de calibracion ajustado, y una comparacion de escalado entre 1.5B, 7B, 14B y 32B) han sido **retirados** en la version 5 del paper asociado (diciembre de 2026). La razon principal es que el resultado principal del proyecto (un adaptador de 7B entrenado con la misma receta, con AUROC 0.786 sobre 200 casos) no se sostuvo al ampliar la muestra a 1.000 casos (AUROC 0.7664), y quedaba por debajo de una puntuacion que solo usa la longitud de la funcion (AUROC 0.8205). En pares emparejados por longitud, el adaptador de 7B cae cerca del azar (AUROC 0.5318). Este adaptador de 1.5B se conserva por reproducibilidad, no como detector recomendado.

El modelo actual que sustituye a este es `pallav0101/cyberdef-advisory-verify-qwen3.8-27b`, con una tarea distinta (verificacion de presencia condicionada por un advisory publicado) y un modelo base diferente (Qwen3.8-27B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit nf4; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en precision 4-bit nf4, con rango r=16 y alpha=32, sobre el split de entrenamiento de PrimeVul. La receta es la misma que la empleada en el adaptador de 7B cuyo resultado principal fue retirado. No se usaron salidas generadas por modelos ni por APIs comerciales como datos de entrenamiento.

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros de la familia Qwen2.5. El adaptador anade matrices LoRA de bajo rango sobre las capas del base para especializarlo en la tarea de clasificacion binaria de vulnerabilidad (VULNERABLE / SAFE). La model card no detalla hiperparametros adicionales (learning rate, epocas, batch size, composicion exacta del dataset) ni innovaciones tecnicas mas alla del esquema QLoRA estandar.

## Capacidades

- Clasificacion binaria de vulnerabilidad en fragmentos de codigo: emite `VERDICT: VULNERABLE` o `VERDICT: SAFE`.
- Tarea estrictamente defensiva (blue-team): no genera exploits ni parchea codigo.
- Hereda las capacidades conversacionales y de generacion de texto del base Qwen2.5-1.5B-Instruct, aunque el adaptador esta especializado en la tarea de veredicto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el uso previsto es un unico veredicto por fragmento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.
- Vision / audio: no disponible.

## Casos de uso

- **Triage asistido en revision de codigo:** el modelo puede emitir un veredicto preliminar sobre funciones C/C++ para priorizar la revision humana. Su uso previsto es como senal asistiva, nunca como compuerta autonoma.
- **Estudio e investigacion de deteccion de vulnerabilidades:** util como punto de partida reproducible para comparar recetas de QLoRA sobre PrimeVul y para reproducir los experimentos del paper.
- **Analisis de falsos negativos en pipelines de seguridad:** al estar documentado el modo de fallo peligroso (un `SAFE` falso), puede usarse para estudiar como se comportan los clasificadores basados en LLM ante ejemplos emparejados por longitud.
- **Prototipado de asistentes de revision de codigo:** integrable en un flujo donde un revisor humano recibe una sugerencia de `VULNERABLE`/`SAFE` y decide, gracias a su bajo coste de inferencia (1.5B).
- **Evaluacion de sesgos de longitud en clasificadores de seguridad:** el propio autor documenta el confound de longitud; el adaptador sirve como caso de estudio para disenar controles de longitud en benchmarks.
- **Docencia y formacion en seguridad defensiva:** por su tamano reducido y su licencia MIT, es adecuado para demostraciones en aula o laboratorio sobre clasificacion de vulnerabilidades con LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks vigentes para este adaptador de 1.5B en la informacion disponible. La model card indica explicitamente que los numeros anteriores (ganancia de AUROC selectivo, error de calibracion ajustado, comparacion de escalado) estan **retirados** y no deben citarse, y que la version 5 del paper no da una cifra actual para este adaptador de 1.5B.

Como contexto sobre el adaptador de 7B entrenado con la misma receta (cifras que el autor reporta como parte de la correccion, no como resultado de este modelo):

| Medicion (adaptador 7B, misma receta) | Valor |
|---|---|
| AUROC en muestra de 200 casos (retirado) | 0.786 |
| AUROC en muestra de 1.000 casos | 0.7664 |
| AUROC de una puntuacion solo por longitud en 1.000 casos | 0.8205 |
| AUROC en 537 pares emparejados por longitud (3%) | 0.5318 (SE 0.0176) |
| AUROC de longitud sola en pares emparejados | 0.4998 |

## Requisitos de hardware

- **VRAM estimada:** el adaptador LoRA es de ~0.1 GB en disco; el base Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB de VRAM, y en cuantizacion 4-bit alrededor de 1-1.5 GB. El adaptador anade un consumo minimo.
- **GPU recomendadas:** cualquier GPU con >=4 GB de VRAM para fp16; >=2 GB en 4-bit. Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090; tambien en A100/H100 sin aprovechar su capacidad.
- **Cabe en consumer GPU:** si, en practicamente cualquier GPU moderna con >=4 GB de VRAM, y en CPU con llama.cpp/Ollama si se fusiona el adaptador con el base.
- **Opciones de despliegue:** transformers + peft (metodo documentado en la model card), vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- **Latencia y throughput estimados:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| cyberdef-vuln-qwen2.5-1.5b-primevul | 1.5B (LoRA) | No disponible | Deteccion de vulnerabilidad (VULNERABLE/SAFE) | MIT (adaptador) / Apache-2.0 (base) | Superseded, resultados retirados |
| cyberdef-advisory-verify-qwen3.8-27b | 27B (LoRA) | No disponible | Verificacion de presencia condicionada por advisory | No disponible | Modelo actual recomendado por el autor |
| Adaptador 7B misma receta (retirado) | 7B (LoRA) | No disponible | Deteccion de vulnerabilidad | No disponible | Resultado principal retirado |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en la informacion | Generacion de texto conversacional | Apache-2.0 | Disponible |

No se dispone de comparativas con modelos especializados de deteccion de vulnerabilidades (por ejemplo, clasificadores tipo CodeBERT o sistemas SAST) en la informacion proporcionada.

## Limitaciones y advertencias

- **Resultados retirados:** los numeros de rendimiento publicados originalmente estan retirados en la version 5 del paper y no deben citarse.
- **Confound de longitud:** para el adaptador de 7B entrenado con la misma receta, una puntuacion que solo usa la longitud de la funcion supera al modelo, y el modelo cae cerca del azar en pares emparejados por longitud. Este adaptador de 1.5B no fue controlado por longitud, por lo que podria estar usando la longitud como atajo en lugar del comportamiento del codigo.
- **Modo de fallo peligroso:** un veredicto `SAFE` falso. Debe interpretarse como "no se ha encontrado vulnerabilidad por este modelo", nunca como garantia.
- **Uso previsto restringido:** solo investigacion y estudio; como mucho, senal asistiva para un revisor humano. No apto para compuertas autonomas, generacion de exploits ni "arreglo" de codigo.
- **Sesgos conocidos:** no disponibles en la informacion proporcionada, mas alla del sesgo de longitud documentado.
- **Riesgo de alucinacion:** inherente a los modelos de lenguaje; el veredicto binario puede ser incorrecto tanto en falsos positivos como en falsos negativos.
- **Idiomas:** no disponibles en la informacion proporcionada.
- **Licencia:** el adaptador es MIT y el base Apache-2.0; el uso comercial del adaptador esta permitido por la licencia MIT, pero el autor restringe el uso previsto a investigacion y asistencia a revision humana.
- **Repositorio superseded:** el autor recomienda usar `pallav0101/cyberdef-advisory-verify-qwen3.8-27b` como modelo actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pallav0101/cyberdef-vuln-qwen2.5-1.5b-primevul
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo sustituto: https://huggingface.co/pallav0101/cyberdef-advisory-verify-qwen3.8-27b
- Paper (version 5, concept DOI): https://doi.org/10.5281/zenodo.24206850
- Codigo, resultados por caso y notas de correccion: https://github.com/pallav0107/cyberdef-llm
- ORCID del autor: https://orcid.org/0009-0001-5356-7663

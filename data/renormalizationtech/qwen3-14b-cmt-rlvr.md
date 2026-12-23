# RenormalizationTech/Qwen3-14B-CMT-RLVR

## Resumen

Qwen3-14B-CMT-RLVR es un adaptador LoRA publicado por RenormalizationTech sobre el modelo base Qwen/Qwen3-14B. Su proposito concreto es aprender a reordenar operadores bosonicos en orden normal (normal ordering) mediante aprendizaje por refuerzo con recompensas verificables (RLVR, reinforcement learning with verifiable rewards). El adaptador se aplica unicamente a las proyecciones de query, key, value y output de la atencion, con rango 32, alpha 64 y dropout 0, mientras el modelo base permanece congelado en BF16.

El interes de esta ficha es metodologico mas que de producto: demuestra un flujo completo de RLVR aplicado a un dominio cientifico con verificador simbolico determinista, y publica tanto el adaptador como el codigo de inferencia, el benchmark interno y el linaje de checkpoints. No es un modelo generalista nuevo, sino un ajuste especializado de 0,2 GB de pesos LoRA que requiere descargar aparte el base de 14B parametros.

La relevancia actual radica en que ejemplifica como se puede mejorar una capacidad matematica concreta de un LLM mediante recompensas binarias verificables, sin anotacion humana, y con un analisis estadistico honesto de la significancia de la mejora obtenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-14B; LoRA en proyecciones q, k, v y o |
| Parametros totales | Modelo base Qwen3-14B (14B); el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | No es MoE; no disponible el desglose exacto de parametros del adaptador |
| Longitud de contexto | No disponible de forma explicita; el benchmark interno uso un limite de generacion de 4.096 tokens |
| Tipos de cuantizacion | No disponible; el autor usa base BF16 y pesos LoRA en FP32 |
| Idiomas soportados | No disponible en la model card (heredados del base Qwen3-14B) |
| Licencia | Apache 2.0 (sujeta tambien a la licencia upstream de Qwen) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-14B en BF16 |

Otros datos tecnicos: rango LoRA 32, alpha 64, dropout 0; libreria `peft`; pipeline `text-generation`; revision de base fijada en `40c069824f4251a91eefaf281ebe4c544efd3e18`.

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-14B, un transformer denso de 14.000 millones de parametros. La intervencion es minima: LoRA de rango 32 y alpha 64 sobre las cuatro proyecciones de autoatencion (query, key, value y output), con dropout 0. El modelo base se carga congelado en BF16 y los pesos LoRA se aplican en FP32. No hay cambios en el tokenizador ni en la plantilla de chat.

El entrenamiento uso RLVR con un verificador simbolico: se partio de 96 problemas de ordenacion normal de operadores bosonicos, con cinco pasadas y 120 actualizaciones AdamW a una tasa de aprendizaje de 0,00001. En cada actualizacion se muestreaban cuatro respuestas para cada uno de cuatro problemas. El verificador comprobaba cada polinomio de referencia aplicando los operadores a cinco estados numericos; una coincidencia exacta del polinomio final parseado otorgaba recompensa 1, y las respuestas incorrectas, malformadas o truncadas recibian 0. Las recompensas se normalizaron dentro de cada problema y se aplico una penalizacion KL frente al base congelado. El muestreo uso temperatura 0,6, top-k 20 y top-p 0,95. El objetivo de politica recortado calculo las razones de verosimilitud sobre el vocabulario completo con probabilidades escaladas por temperatura, sin corregir por el filtrado top-k/top-p aplicado durante el muestreo.

## Capacidades

- Generacion de texto con el modelo base Qwen3-14B, incluyendo razonamiento y matematicas generales.
- Ordenacion normal de operadores bosonicos con relacion de conmutacion `[a, a†] = 1`, devolviendo el polinomio normal-ordenado en JSON estructurado cuando se le pide.
- Respuesta directa con pasos de conmutador explicitos cuando se solicita.
- Capacidad de seguir instrucciones en formato JSON con bloques finales parseables.
- Capacidad multilingue heredada del base Qwen3-14B (no detallada en la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en este adaptador.

## Casos de uso

- Reordenacion simbolica asistida en fisica teorica: el adaptador puede reescribir expresiones de operadores de creacion y aniquilacion en orden normal, util como primer paso en calculos de algebra de operadores antes de validar con un CAS.
- Generacion de borradores para pipelines de algebra computacional: el modelo produce el polinomio final en JSON, que despues se verifica de forma determinista aplicando los operadores a estados numericos, tal como hace el verificador del entrenamiento.
- Investigacion en RLVR: sirve como caso reproducible de entrenamiento con recompensas verificables en un dominio cientifico, con codigo, hashes y linaje de checkpoints publicados.
- Evaluacion de tecnicas de ajuste eficiente: al ser un LoRA de rango 32 sobre un base de 14B, permite estudiar el efecto del rango (8 frente a 32) en una tarea con verificador exacto.
- Prototipado docente: ejemplo practico para explicar normal ordering y conmutadores con un LLM que muestra los pasos intermedios.
- Banco de pruebas de verificacion automatica: util para disenar y depurar verificadores simbolicos y metricas de parseo de salidas JSON en tareas matematicas.

## Benchmarks y rendimiento

El autor publica un benchmark interno de ordenacion normal bosonica: 32 problemas no vistos, ocho muestras emparejadas por problema, respuesta directa con limite de 4.096 tokens y credito solo si el polinomio final JSON era exacto.

| Politica | Respuestas exactas | Finales parseables |
|---|---:|---:|
| Baseline sin actualizacion (comportamiento del base) | 8/256 (3,1 %) | 105/256 |
| Rango 8 | 21/256 (8,2 %) | 202/256 |
| Rango 32 (esta release) | 31/256 (12,1 %) | 214/256 |

El rango 32 gano diez respuestas exactas sobre el rango 8 en cuatro problemas. Con tests de signos emparejados bilaterales agrupados por problema y p-valores ajustados por Holm, se obtuvo 0,09375 para rango 32 frente al baseline y 0,25 para las otras dos comparaciones. Ninguna mejora alcanza el umbral de significancia del 5 %, y con una sola ejecucion de entrenamiento por rango la evidencia sobre el efecto del rango es incierta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor probo en una unica RTX A6000 de 48 GB con el base en BF16 y LoRA en FP32; no se publican estimaciones para cuantizaciones del base.
- GPU recomendadas: RTX A6000 de 48 GB (configuracion validada); por tamano del base, cabria esperar GPUs de 40-80 GB como A100/H100, aunque no se documenta.
- GPU de consumo: no se documenta; un base de 14B en BF16 no cabe en GPUs consumer de 24 GB sin cuantizar, y no se han publicado pesos cuantizados del adaptador.
- Despliegue: script de inferencia propio con `huggingface_hub==0.36.2`, `torch==2.9.1+cu128` y PEFT; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo incluido usa un limite de 128 tokens y el benchmark interno 4.096 tokens, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CMT-RLVR (este) | 14B base + LoRA rango 32 | No disponible (limite de generacion 4.096 en benchmark) | 31/256 exactas (12,1 %) en el benchmark interno | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen/Qwen3-14B (base) | 14B | No disponible en esta ficha | 8/256 exactas (3,1 %) en el mismo benchmark | Apache 2.0 | Hugging Face |
| Variante rango 8 del mismo estudio | 14B base + LoRA rango 8 | No disponible | 21/256 exactas (8,2 %) | Apache 2.0 | No publicada como release independiente |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre el baseline no alcanza significancia estadistica al 5 % (p ajustado 0,09375), y solo hay una ejecucion de entrenamiento por rango.
- El adaptador esta especializado en una tarea muy estrecha (ordenacion normal bosonica); no debe esperarse mejora general en matematicas o razonamiento fuera de ese dominio.
- El ejemplo incluido en el repositorio es solo una comprobacion de carga de 128 tokens y alcanzo el limite; no reproduce el benchmark, que uso 4.096 tokens, respuesta directa y JSON estructurado.
- El objetivo de politica no corrige por el filtrado top-k/top-p del muestreo, lo que introduce un sesgo conocido en la estimacion de razones de verosimilitud.
- Riesgo de alucinacion en pasos intermedios de conmutacion: el propio diseno del entrenamiento solo premia el polinomio final exacto, no la correccion de los pasos mostrados.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero sujeta tambien a la licencia upstream de Qwen3-14B, que debe revisarse para uso comercial.
- Requiere descargar el base Qwen3-14B en BF16 ademas del adaptador, con el coste de VRAM y almacenamiento asociado.
- Idiomas soportados no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Revision fijada del adaptador: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/tree/3a1692bfbd5ecf4096ff17db498d6f7304dda814
- Script de inferencia: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/inference.py
- Prompt de ejemplo y semillas: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/fixture.json
- Versiones de runtime: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/requirements.txt
- Linaje de checkpoints y hashes: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/provenance.json
- Estudio y limitaciones: https://renormalizationtech.github.io/RL_LLM/rlvr_experiments.html#final-rank-comparison
- Informe ilustrado: https://renormalizationtech.github.io/RL_LLM/
- Explicacion del verificador: https://renormalizationtech.github.io/RL_LLM/physics.html#why-five-number-states-suffice
- Codigo fuente: https://github.com/RenormalizationTech/RL_LLM

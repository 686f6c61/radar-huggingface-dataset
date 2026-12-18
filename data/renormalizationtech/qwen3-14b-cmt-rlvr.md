# RenormalizationTech/Qwen3-14B-CMT-RLVR

## Resumen

Qwen3-14B-CMT-RLVR es un adaptador LoRA publicado por RenormalizationTech sobre el modelo base Qwen/Qwen3-14B. Su proposito es ensenar al modelo a reordenar operadores bosonicos en forma normal (normal ordering), una tarea de algebra de operadores de creacion y aniquilacion tipica de fisica cuantica, usando aprendizaje por refuerzo con recompensas verificables (RLVR). El adaptador se aplica sobre las proyecciones de atencion query, key, value y output del transformer con rango 32 y alpha 64.

El modelo no es un modelo fundacional nuevo: es un adaptador PEFT de aproximadamente 0,2 GB que requiere cargar el base Qwen3-14B en BF16 por separado y aplicar los pesos LoRA en FP32. La relevancia es metodologica: demuestra que RLVR con un verificador exacto puede mejorar una tarea simbolica estrecha (de 8/256 a 31/256 respuestas exactas en un holdout interno de 32 problemas), aunque las mejoras no alcanzan significacion estadistica al 5% con una sola ejecucion de entrenamiento.

Es un artefacto de investigacion, no un modelo de proposito general: la model card advierte explicitamente que los modos incluidos en el paquete no reproducen el benchmark y que la generacion debe hacerse en modo de respuesta directa con un limite de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA sobre proyecciones de atencion (q, k, v, o) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA ocupa ~0,2 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark uso un limite de generacion de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (la model card indica base en BF16 y LoRA en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con atribucion de Alibaba Cloud en la licencia upstream de Qwen) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. Los pesos LoRA tienen rango 32, alpha 64 y dropout 0, y se aplican en FP32 sobre las proyecciones query, key, value y output de la atencion, mientras el base permanece congelado en BF16.

El entrenamiento uso RLVR sobre 96 problemas durante cinco pasadas, con 120 actualizaciones AdamW a una tasa de aprendizaje de 0,00001. En cada actualizacion se muestreaban cuatro respuestas para cada uno de cuatro problemas. Un verificador exacto asignaba recompensa 1 solo si el polinomio normal-ordenado completo era correcto y 0 en caso contrario. Las recompensas se normalizaron por problema y se aplico una penalizacion KL frente al base congelado. El muestreo uso temperatura 0,6, top-k 20 y top-p 0,95. La perdida empleo probabilidades escaladas por temperatura sobre el vocabulario completo sin correccion por importancia. Se compararon rangos 8 y 32; el rango 32 es el publicado.

## Capacidades

- Generacion de texto en modo respuesta directa, orientada a la manipulacion simbolica de operadores bosonicos.
- Reordenacion de operadores de creacion y aniquilacion usando relaciones de conmutacion como `[a, a†] = 1`, con salida en JSON estructurado en el protocolo del benchmark.
- Razonamiento paso a paso de conmutadores cuando se solicita ("Show the commutator steps").
- Capacidades generales heredadas de Qwen3-14B (generacion, codigo, matematicas, multilingue), aunque no evaluadas ni garantizadas por el autor del adaptador.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente especifico para este adaptador.
- No se documenta modo thinking: el ejemplo de la model card usa `thinking=False`.

## Casos de uso

- Reordenacion simbolica de operadores en fisica cuantica: el adaptador puede reescribir productos como `a a a†` en forma normal con pasos de conmutador, util como asistente para comprobar calculos manuales de algebra de operadores.
- Generacion de datos etiquetados para entrenamiento: el modelo puede producir candidatos de polinomios normal-ordenados que luego se filtran con un verificador exacto, alimentando pipelines de RLVR o de destilacion.
- Prototipado de investigacion en RLVR: sirve como referencia reproducible de un pipeline de refuerzo con recompensa verificable sobre una tarea simbolica con verificador determinista.
- Evaluacion de tecnicas de adaptacion LoRA: el par de adaptadores de rango 8 y rango 32 permite estudiar el efecto del rango en tareas de razonamiento simbolico.
- Educacion y demostraciones: con el script `inference.py --mode direct` se puede ilustrar como un LLM aborda un calculo de conmutadores paso a paso en un entorno controlado.
- Base para experimentos de extension a otras algebras: el mismo esquema (verificador exacto + LoRA + KL) es trasladable a tareas como algebra de Clifford o de Lie, partiendo de este codigo fuente.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre 32 problemas no vistos, ocho muestras emparejadas por problema, respuesta directa con limite de 4.096 tokens. Solo se acredita una respuesta si el bloque JSON final es parseable y el polinomio normal-ordenado completo es exacto.

| Politica | Respuestas exactas | Finales parseables |
|---|---:|---:|
| Baseline sin actualizacion (comportamiento del base) | 8/256 (3,1%) | 105/256 |
| Rango 8 | 21/256 (8,2%) | 202/256 |
| Rango 32 (esta release) | 31/256 (12,1%) | 214/256 |

Significacion estadistica segun el autor: pruebas pareadas de signo agrupadas por problema con ajuste de Holm; p = 0,09375 para rango 32 frente a baseline y p = 0,25 para las otras dos comparaciones. Ninguna mejora alcanza el umbral del 5%. Con una sola ejecucion de entrenamiento por rango, el efecto del rango queda incierto.

## Requisitos de hardware

- VRAM estimada: el autor probo en una RTX A6000 de 48 GB con el base en BF16; no se publica una estimacion de VRAM minima ni de cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 48 GB para BF16 sin cuantizar (A6000, A100 80 GB, H100). No se documenta comportamiento en GPUs consumer.
- Cabe en GPU consumer: no disponible; con 14B en BF16 no es viable en GPUs de 24 GB sin cuantizacion, y el adaptador no documenta soporte para cuantizacion.
- Opciones de despliegue: el paquete incluye `inference.py` con cargador PEFT propio; requiere Python 3.13, `torch==2.9.1+cu128` y `huggingface_hub==0.36.2`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo menciona que el ejemplo incluido de 128 tokens alcanzo el limite de generacion en sus pruebas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el adaptador se compara internamente con su propio baseline (Qwen3-14B sin actualizacion) y con una variante de rango 8, segun la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| Qwen3-14B (base, baseline) | 14B | no disponible | 8/256 exactas (3,1%) | Apache 2.0 con atribucion Alibaba Cloud |
| Qwen3-14B-CMT-RLVR rango 8 | 14B + LoRA rango 8 | no disponible | 21/256 exactas (8,2%) | Apache 2.0 |
| Qwen3-14B-CMT-RLVR rango 32 (esta release) | 14B + LoRA rango 32 | no disponible | 31/256 exactas (12,1%) | Apache 2.0 |

## Limitaciones y advertencias

- Las mejoras sobre el baseline no son estadisticamente significativas al 5% (p = 0,09375 con ajuste de Holm) y solo hay una ejecucion de entrenamiento por rango.
- El adaptador esta especializado en una tarea muy estrecha (normal ordering de operadores bosonicos); no hay evidencia de que preserve o mejore las capacidades generales de Qwen3-14B.
- Los modos incluidos en el paquete no reproducen el benchmark: el ejemplo de 128 tokens alcanzo el limite de generacion y el benchmark requeria un techo de 4.096 tokens y JSON estructurado.
- El ejemplo de generacion larga omite el muestreo en dos etapas y la calificacion del estudio, por lo que los resultados locales pueden diferir.
- Riesgo de alucinacion en pasos intermedios de conmutadores: el verificador del benchmark solo premia el polinomio final exacto, no la correccion de los pasos mostrados.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero la licencia upstream de Qwen exige atribucion a Alibaba Cloud; revisar antes de uso comercial.
- Requiere cargar el base Qwen3-14B en BF16 y aplicar el LoRA en FP32; no hay soporte documentado de cuantizacion para reducir requisitos de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Revision fijada del adaptador: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/tree/3a1692bfbd5ecf4096ff17db498d6f7304dda814
- Estudio y limitaciones: https://renormalizationtech.github.io/RL_LLM/rlvr_experiments.html#final-rank-comparison
- Informe ilustrado: https://renormalizationtech.github.io/RL_LLM/
- Codigo fuente: https://github.com/RenormalizationTech/RL_LLM
- Prompt de ejemplo y semillas: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/fixture.json
- Codigo de inferencia: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/inference.py
- Versiones del entorno: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/requirements.txt
- Linaje de checkpoints y hashes: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/provenance.json
- Licencia del adaptador: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLVR/blob/3a1692bfbd5ecf4096ff17db498d6f7304dda814/LICENSE
- Licencia upstream de Qwen: https://huggingface.co/Qwen/Qwen3-14B/blob/40c069824f4251a91eefaf281ebe4c544efd3e18/LICENSE

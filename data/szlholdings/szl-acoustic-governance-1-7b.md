# SZLHOLDINGS/SZL-Acoustic-Governance-1.7B

## Resumen
SZL-Acoustic-Governance-1.7B es un adaptador LoRA (QLoRA con rsLoRA) publicado por la organizacion SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto con el modelo base para funcionar. Se enmarca en la campana interna "W28T9 estate resurrection" de la organizacion y lleva el nombre de presentacion "Uyariq Acoustic-Governance-1.7B", un nombre en quechua que significa "el que oye".

El adaptador se ha entrenado mediante SFT supervisado sobre un dataset propio y reducido (SZLHOLDINGS/acoustic-governance-sft-v1) de solo 26 filas, con 120 pasos de entrenamiento y 30 epocas sobre una unica GPU NVIDIA RTX A6000, con una perdida de entrenamiento final de 0,51. Se trata por tanto de un ajuste muy ligero, orientado a un dominio acustico y de gobernanza interno, no de un modelo de proposito general.

Su relevancia practica es limitada: el repositorio tiene un tamano de 0,0 GB (solo pesos del adaptador), 217 descargas y 1 like en el momento de la consulta. La model card esta dominada por artefactos de presentacion (banners, manifiestos holograficos, recibos de auditoria) y no documenta idiomas, benchmarks ni detalles de arquitectura mas alla de la relacion con Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA con rsLoRA) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3-1.7B tiene 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B, no confirmada en la card) |
| Tipos de cuantizacion | QLoRA (cuantizacion del base durante entrenamiento); no se documentan cuantizaciones de inferencia |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento
El adaptador se entrena sobre el transformer Qwen3-1.7B mediante QLoRA con rango r=8 y rsLoRA (rank-stabilized LoRA), segun la etiqueta de clase "QLoRA_r8_rsLoRA" de la card. El entrenamiento se realizo con la libreria Unsloth (existe un recibo training_receipt.unsloth.json) sobre una NVIDIA RTX A6000 con 49.140 MiB de VRAM y driver 595.91.07.

Los datos de entrenamiento provienen del dataset SZLHOLDINGS/acoustic-governance-sft-v1, con solo 26 filas, 120 pasos y 30 epocas, en 99,69 segundos de ejecucion y con train_loss final de 0,5109. No se documenta composicion del dataset, numero de tokens, ni si hubo RLHF o DPO. La unica evaluacion registrada es una "estate-battery-6probe" con resultado 3/6 (3 aprobados de 6) sobre el mismo hardware. No se describen innovaciones tecnicas mas alla del uso de rsLoRA.

## Capacidades
- Generacion de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Ajuste especifico de dominio "acustico/gobernanza" segun la nomenclatura del autor; el alcance real no esta documentado.
- Soporte de tool calling / function calling: no confirmado en la card (el base Qwen3 lo soporta, pero no se verifica para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; la card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no documentadas para el adaptador.

## Casos de uso
- Prototipado de dominio acustico interno: cargar el adaptador sobre Qwen3-1.7B para experimentar con respuestas especializadas en el dominio que el autor denomina "acoustic-governance", siempre validando la calidad dado el reducido dataset de entrenamiento.
- Investigacion sobre adaptadores PEFT: usar el repositorio como ejemplo reproducible de QLoRA r=8 con rsLoRA y recibos de entrenamiento auditables en una sola GPU de 48 GB.
- Pruebas de pipelines de evaluacion tipo "battery": reutilizar el esquema estate-battery-6probe como plantilla para comparar adaptadores sobre el mismo base.
- Generacion de texto ligera en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,7B, puede desplegarse en GPUs de consumo tras cuantizar el base (aunque la card no documenta cuantizaciones de inferencia).
- Experimentos de gobernanza de modelos: el enfasis del autor en recibos, hashes sha256 y auditoria de afirmaciones puede servir como referencia para documentar trazabilidad de entrenamientos.
- Fine-tuning educativo: ejemplo de flujo Unsloth + PEFT para demostrar el ciclo completo de entrenamiento y publicacion de un adaptador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica registrada es la evaluacion interna:

| Evaluacion | Resultado | Hardware | Notas |
|---|---|---|---|
| estate-battery-6probe | 3/6 (3 aprobados) | NVIDIA RTX A6000 | Esquema szl.estate-battery/mass-training, estado MEASURED |
| Entrenamiento SFT | train_loss 0,5109 | NVIDIA RTX A6000 | 26 filas, 120 pasos, 30 epocas, 99,69 s |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la card. Como referencia, el base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB de pesos mas overhead; en 4 bits, en torno a 1-2 GB. El adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en cuantizacion ligera; el entrenamiento se realizo en una RTX A6000 (48 GB), sobredimensionada para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 y superiores tras cuantizar el base, aunque no esta verificado por el autor.
- Opciones de despliegue: PEFT (carga del adaptador), vLLM o TGI con soporte LoRA, llama.cpp/Ollama si se fusiona y convierte el adaptador; no se documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Acoustic-Governance-1.7B | Adaptador sobre 1,7B | No disponible | Apache-2.0 | Hugging Face | SFT de 26 filas, 3/6 en bateria interna |
| Qwen/Qwen3-1.7B (base) | 1,7B | Documentado por Qwen (no en esta card) | Apache-2.0 | Hugging Face | Modelo completo, proposito general |
| Adaptadores LoRA genericos sobre Qwen3-1.7B | Adaptador sobre 1,7B | Heredado del base | Variable | Hugging Face | Depende del dataset y del autor |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador se entrena con solo 26 filas y 30 epocas, lo que implica un riesgo alto de sobreajuste y de generalizacion muy limitada fuera del dominio previsto.
- Resultado de 3/6 en la evaluacion interna: la mitad de las pruebas de la bateria no se superan.
- No se documentan idiomas soportados ni evaluaciones multilingues; no debe asumirse un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion elevado por el reducido volumen de datos de ajuste y por el tamano del modelo base.
- No hay benchmarks estandar publicados; cualquier afirmacion de rendimiento mas alla de la bateria interna carece de respaldo.
- La model card contiene principalmente artefactos de presentacion y recibos; la documentacion tecnica real (dataset, hiperparametros completos, limitaciones) es escasa.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion de sesgos y de calidad hace desaconsejable su uso en produccion sin validacion propia.
- El campo "deploy" en los recibos de entrenamiento figura como "NOT", lo que sugiere que el autor no lo declara listo para despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/acoustic-governance-sft-v1
- GitHub de la organizacion: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B/blob/b8dce43a8c8ab49393a5c1a5810daf67db866ba1/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B/blob/b8dce43a8c8ab49393a5c1a5810daf67db866ba1/training_receipt.json

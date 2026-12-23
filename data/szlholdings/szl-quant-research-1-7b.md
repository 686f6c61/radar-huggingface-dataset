# SZLHOLDINGS/SZL-Quant-Research-1.7B

## Resumen

SZL-Quant-Research-1.7B (nombre de visualizacion: Yupana Quant-Research-1.7B) es un adaptador LoRA/QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse sobre el checkpoint base de Qwen3-1.7B. La ficha del autor lo enmarca en la campana interna "W28T9 resurrection" y en la linea "F-quant" de la familia Yupana.

El adaptador se entreno con QLoRA usando rsLoRA (r=8, alpha=16) sobre las proyecciones q/k/v/o y gate/up/down, con un curriculum propio denominado quant-curriculum-v1 (1000 filas, 120 pasos, lr 1e-4, batch 2x4, max_seq 1536). Segun los recibos incluidos en el repositorio, el entrenamiento se ejecuto en una NVIDIA RTX A6000 con una perdida final de 0,6108 y una duracion de 122,8 segundos, y una bateria de seis pruebas registro 3 aciertos sobre 6.

Su relevancia es limitada y de nicho: se trata de un experimento reproducible con trazabilidad de recibos (auditoria de 2026-12-21), orientado a tareas de investigacion cuantitativa, y no de un modelo de proposito general. El propio autor indica explicitamente que el estado es "MEASURED" y "NOT DEP" (no desplegado), y que la finalizacion del entrenamiento no equivale a aprobacion para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/rsLoRA) sobre transformer Qwen/Qwen3-1.7B |
| Parametros totales | No disponible (el modelo base Qwen3-1.7B tiene 1,7 mil millones; el adaptador no declara su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; la longitud maxima de secuencia durante el entrenamiento fue 1536 tokens |
| Tipos de cuantizacion | Entrenado con QLoRA (carga en 4 bits del base); no se declaran otros formatos de cuantizacion del adaptador |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. El metodo de ajuste es QLoRA (base cargada en 4 bits) con rsLoRA de rango 8 y alpha 16, aplicado a las proyecciones de atencion q/k/v/o y a las proyecciones del bloque MLP gate/up/down. La semilla utilizada fue 20260721.

El entrenamiento se realizo sobre el dataset SZLHOLDINGS/quant-curriculum-v1 (fichero data/train.json, sha256 39ebf3ccf491e06b...), con 1000 filas, 120 pasos, tasa de aprendizaje 1e-4, batch efectivo 2x4 y longitud maxima de secuencia 1536. Los recibos registran una perdida final de 0,6108049184083939, una duracion de 122,8351 segundos y 0,96 epocas en una NVIDIA RTX A6000 (49140 MiB, driver 595.91.07). No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Especializacion declarada en investigacion cuantitativa ("quant-research"), segun el nombre del repositorio y el curriculum de entrenamiento.
- Herencia de las capacidades del modelo base Qwen3-1.7B, incluidas las etiquetas think del modelo original (no verificadas especificamente en este adaptador).
- Soporte de tool calling / function calling: no disponible (no declarado en la ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentacion academica reproducible en investigacion cuantitativa: el adaptador sirve como punto de partida para reproducir el curriculum quant-curriculum-v1 y comparar variantes de ajuste LoRA sobre Qwen3-1.7B, gracias a los recibos de entrenamiento y evaluacion incluidos en el repositorio.
- Prototipado de asistentes de analisis financiero en entornos de laboratorio: al estar ajustado sobre un curriculum de tematica cuantitativa, puede emplearse para generar borradores de explicaciones o resumenes de conceptos financieros, siempre con revision humana por el riesgo de alucinacion.
- Evaluacion de pipelines PEFT/QLoRA: el repositorio documenta configuracion (r=8, alpha=16, seed, pasos, lr) y recibos verificables, lo que lo convierte en un caso de estudio util para validar herramientas de entrenamiento como Unsloth (existe un recibo `training_receipt.unsloth.json`).
- Pruebas de integracion de adaptadores en servidores de inferencia: puede cargarse sobre Qwen3-1.7B en vLLM o TGI con soporte LoRA para medir latencia y throughput en hardware consumer antes de escalar a modelos mayores.
- Generacion de texto conversacional de bajo coste: al apoyarse en un modelo de 1,7B, es viable ejecutarlo en GPU consumer para tareas de chat simples en entornos de desarrollo o demos internas.
- Banco de pruebas de auditoria de modelos: la estructura de recibos y la seccion "Claim check" del repositorio permiten usar este adaptador como ejemplo de trazabilidad y verificacion de afirmaciones en publicaciones de modelos.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles provienen de la bateria interna "estate-battery-6probe" del autor, no de benchmarks estandar:

| Prueba | Resultado | Notas |
|---|---|---|
| Estate battery (6 probes) | 3/6 aciertos (pass=3, n=6) | Medido en NVIDIA RTX A6000; schema szl.estate-battery/mass-training; estado MEASURED |
| Perdida de entrenamiento | 0,6108 | 120 pasos, 0,96 epocas, 1000 filas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen3-1.7B en precision completa (bf16) requiere aproximadamente 3,4 GB solo para pesos, mas memoria para el contexto y el adaptador; en cuantizacion de 4 bits el consumo baja a alrededor de 1-2 GB, aunque estos valores no estan confirmados en la ficha.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX A6000 (48 GB). Para inferencia, el tamano del modelo base sugiere que cabe en GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, dado el tamano del base (no confirmado por el autor).
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-1.7B, puede servirse con vLLM (soporte LoRA), TGI, llama.cpp (tras fusionar el adaptador y convertir a GGUF) u Ollama. El autor no documenta ninguna opcion de despliegue y marca el estado como "NOT DEP".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandar del adaptador, por lo que la comparativa se limita a caracteristicas estructurales frente al modelo base y a otros adaptadores de la misma familia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Quant-Research-1.7B | Adaptador sobre base de 1,7B | No disponible (max_seq de entrenamiento: 1536) | 3/6 en bateria interna; sin benchmarks estandar | apache-2.0 | Hugging Face, 169 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-1.7B | Variable | Depende del base | No disponible | Variable | Hugging Face |

No se conocen modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente el estado "NOT DEP" (no desplegado) y advierte de que completar el entrenamiento no equivale a aprobacion para despliegue.
- El adaptador se entreno con solo 1000 filas y 120 pasos (0,96 epocas), lo que sugiere un ajuste muy limitado y un riesgo alto de sobreajuste o de comportamiento inestable fuera del dominio del curriculum.
- La bateria de evaluacion interna solo supera 3 de 6 pruebas, lo que indica un rendimiento moderado incluso en las pruebas del propio autor.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; al ser un modelo de 1,7B ajustado con pocos datos, el riesgo es previsiblemente alto.
- Idiomas soportados: no disponibles; el curriculum de entrenamiento no declara composicion linguistica.
- Sesgos conocidos: no documentados por el autor.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero el uso comercial debe verificar tambien las condiciones del modelo base Qwen/Qwen3-1.7B.
- La ficha contiene etiquetas y recibos internos de la organizacion (w28t9-resurrection, szl-audit, etc.) cuyo significado no esta documentado publicamente; la terminologia "publication_eligible: UNKNOWN" sugiere que la idoneidad para publicacion no esta confirmada.
- El campo de idiomas figura como no disponible en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/quant-curriculum-v1
- Recibo de evaluacion (estate-battery-6probe.json): https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento (training_receipt.json): https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/training_receipt.json
- Recibo de entrenamiento Unsloth (training_receipt.unsloth.json): https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/training_receipt.unsloth.json
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organizacion en GitHub: https://github.com/szl-holdings

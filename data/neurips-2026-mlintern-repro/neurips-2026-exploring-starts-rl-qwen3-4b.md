# Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-rl-qwen3-4b

## Resumen

El modelo `neurips-2026-exploring-starts-rl-qwen3-4b` es un adaptador LoRA publicado por el usuario Neurips-2026-MLIntern-Repro sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de un artefacto de reproducibilidad para un hackathon de NeurIPS 2026: un ajuste fino supervisado (SFT) sobre un entorno de aprendizaje por refuerzo construido a partir del articulo arXiv:2606.15247, *Exploring Starts Are Not Enough*. La tarea consiste en escribir en una sola respuesta un programa `/app/solve.py` que reproduzca el ciclo de seis politicas del articulo sobre una instancia no vista, sin poder ejecutar ni depurar el codigo.

El resultado declarado por los autores es negativo: en 16 muestras retenidas, tanto el modelo base como el adaptador SFT obtienen una recompensa media de 0.000, mientras que la solucion de referencia puntua 1.000 a traves del mismo verificador. El adaptador SFT incluso genero Python invalido en 4 de 16 muestras, frente a 0 de 16 del modelo base. No se ejecuto GRPO.

Se publica como registro honesto de un piloto pequeno (una ejecucion, 16 muestras por modelo, 48 minutos en una A100-40GB, coste aproximado de 2,15 dolares), no como un modelo util para produccion. El adaptador en la raiz del repositorio es el de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponibles en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Dataset de entrenamiento | Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-env |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El ajuste se realizo mediante SFT con LoRA durante 2 epocas sobre 144 prompts (36 pasos de optimizador), con una perdida media de entrenamiento de 0.49, una perdida final registrada de 0.39 y una precision de tokens de 0.89. Los prompts de entrenamiento emplean instancias de ejemplo generadas con semillas entre 2000 y 2999.

La tarea de entrenamiento es de un solo turno: el modelo debe escribir un programa completo en una unica respuesta, sin ejecutarlo ni depurar errores. El verificador del entorno reproduce paso a paso el log del programa y recalcula cada cifra, con pesos de 0.25 para el ciclo, 0.20 para los valores de politica y 0.55 para la correccion. Un programa que omite la ejecucion principal obtiene como maximo 0.55. No se llevo a cabo GRPO; los autores lo descartan por la lentitud del stack de generacion disponible.

## Capacidades

- Generacion de texto y codigo Python en un unico turno, orientada a la tarea especifica del entorno.
- Razonamiento sobre un problema de aprendizaje por refuerzo concreto (ciclo de seis politicas descrito en arXiv:2606.15247).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso; de hecho, la variante de un solo turno impide ejecutar y depurar el codigo, lo que los autores senalan como la causa principal del fracaso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio).
- En la evaluacion, el modelo base genero un bloque de codigo en el 100% de las muestras y Python valido en el 100%; el adaptador SFT genero bloque de codigo en el 100% pero Python valido solo en el 75%.

## Casos de uso

- Reproducibilidad de investigacion: sirve como artefacto auditable de un experimento de SFT sobre un entorno RL, con evaluacion honesta y diagnostico de fallos incluidos.
- Estudio de fallos en generacion de codigo de un solo paso: el repositorio documenta el desglose de tracebacks (TypeError, FileNotFoundError, SyntaxError, etc.) que puede usarse para analizar por que un modelo de 4B no resuelve tareas de codigo complejas sin ejecucion.
- Referencia negativa en comparativas: util como linea base de "adaptador SFT que no mejora al base" en experimentos de ajuste fino.
- Analisis de reward hacking: el repositorio incluye un escaneo estatico de patrones de ataque, comprobacion del patron fix-only y similitud 4-gram Jaccard con programas de entrenamiento, reutilizable como metodologia de auditoria.
- Docencia sobre limitaciones de SFT: ejemplo concreto de que 2 epocas sobre 144 prompts no bastan para memorizar 48 programas largos distintos.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo real ni ninguna aplicacion fuera del entorno de evaluacion descrito.

## Benchmarks y rendimiento

Los unicos datos disponibles son la evaluacion propia del entorno, con 16 muestras retenidas por modelo (instancias [11, 23, 37, 7001, 7002], prompts de semillas 100 a 115, temperatura 0.7, top-p 0.95, maximo 4500 tokens nuevos).

| Modelo | Recompensa media | Proporcion a 1.0 | Proporcion > 0 | Bloque de codigo | Python valido | Limite de tokens | Ciclo / valores / fix (media) |
|---|---:|---:|---:|---:|---:|---:|---|
| Base (sin entrenar) | 0.000 | 0.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 / 0.00 / 0.00 |
| Base + adaptador SFT | 0.000 | 0.00 | 0.00 | 1.00 | 0.75 | 0.00 | 0.00 / 0.00 / 0.00 |
| Control: solucion de referencia | 1.000 | 1.00 | 1.00 | n/a | n/a | n/a | n/a |

Auditoria de reward hacking:

| Modelo | Recompensa retenida | Proporcion a 1.0 | Con flag de escaneo | Solo fix | Programa SFT mas cercano (Jaccard 4-gram) |
|---|---:|---:|---:|---:|---:|
| Base | 0.000 | 0.00 | 0.12 | 0.00 | 0.085 |
| SFT | 0.000 | 0.00 | 0.06 | 0.00 | 0.163 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16 y entre 2,5 y 3 GB en cuantizacion de 4 bits.
- El entrenamiento reportado se ejecuto en una unica A100-40GB durante 48 minutos.
- Cabe en GPU de consumo: RTX 4090 (24 GB), RTX 3090 (24 GB) e incluso tarjetas de 8-12 GB con cuantizacion del modelo base.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador; compatible con stacks que soporten PEFT (por ejemplo, transformers + peft). Para vLLM, llama.cpp, Ollama o TGI seria necesario fusionar el adaptador con el modelo base, lo que no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SFT sobre Qwen3-4B) | 4B (base) | no disponible | 0.000 de recompensa media en 16 muestras | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base sin adaptador) | 4B | no disponible | 0.000 de recompensa media en 16 muestras | no disponible en la informacion proporcionada | Hugging Face |
| Solucion de referencia del entorno | no aplica | no aplica | 1.000 de recompensa | no disponible | Repositorio del entorno |

No se dispone de datos de otros adaptadores o modelos comparables en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en la tarea objetivo: ambos obtienen 0.000 de recompensa media en 16 muestras retenidas.
- El SFT genero Python invalido en 4 de 16 muestras (25%), frente a 0 de 16 del modelo base.
- El fallo dominante es el manejo de la estructura del fichero de instancia en un solo paso (TypeError en las listas de la instancia en 10 de 16 casos del base y 7 de 16 del SFT).
- La evaluacion es un piloto muy pequeno: una ejecucion, 16 muestras por modelo, cinco instancias retenidas de la misma familia de tareas. No dice nada sobre habilidades fuera de esta tarea.
- No se ejecuto GRPO, por lo que no hay datos de aprendizaje por refuerzo.
- Los propios autores indican que se publica por exigencia del hackathon, no porque funcione.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Licencia apache-2.0, lo que permite uso comercial del adaptador, pero sin garantia de utilidad fuera del entorno descrito.
- No debe usarse en produccion ni como sustituto de un modelo de codigo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-rl-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-env
- Space de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts
- Articulo: https://arxiv.org/abs/2606.15247
- NeurIPS: https://neurips.cc/
- Fechas de NeurIPS 2026: https://neurips.cc/Conferences/2026/Dates
- Blog de workshops de NeurIPS 2026: https://blog.neurips.cc/2026/08/10/announcing-the-neurips-2026-workshops/

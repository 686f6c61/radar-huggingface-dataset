# Srija9632/parisima-reader-4b-GGUF

## Resumen

PARISIMA reader 4B es un modelo de lenguaje especializado en la extraccion estructurada de informacion de relatos de clientes sobre disputas civiles en la India. Lo desarrolla el usuario Srija9632 y se distribuye como cuantizacion GGUF de un modelo base Qwen/Qwen3.5-4B afinado para la tarea. Su funcion concreta es convertir un relato libre de hechos (en siete idiomas) en un fichero JSON de caso, dejando el calculo del plazo legal a un componente determinista separado (`reckoner.py`).

El modelo esta disenado para ejecucion completamente offline, de modo que la informacion privilegiada del cliente no abandona el equipo local. Con 4.205.751.296 parametros y un enfoque de extraccion mas que de generacion abierta, se posiciona como herramienta de apoyo a despachos y profesionales juridicos que trabajan con la Limitation Act india y necesitan plazos y datos estructurados verificables.

Es relevante por su enfoque hibrido: el modelo no calcula fechas limite, solo extrae y estructura hechos, lo que reduce el riesgo de errores peligrosos en un dominio sensible. Se ofrece en dos cuantizaciones (Q4_K_M y Q8_0) con licencia Apache 2.0 y soporte para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server; maximo no disponible) |
| Tipos de cuantizacion | Q4_K_M (2,74 GB) y Q8_0 (4,48 GB) |
| Idiomas soportados | en, hi, mr, ta, te, kn, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha afinado para la tarea de extraccion de casos civiles indios (modelo de origen: `Srija9632/adaption_indian_civil_case_extraction`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de diseno del sistema: la separacion entre la extraccion de hechos (modelo) y el calculo del plazo legal (componente determinista `reckoner.py`), lo que evita que el modelo genere fechas limite por si mismo.

El conjunto de evaluacion descrito consta de 49 casos fijos (7 por idioma), lo que sugiere un entrenamiento y validacion orientados especificamente a las siete lenguas declaradas. No hay datos publicos sobre la composicion del corpus juridico utilizado.

## Capacidades

- Extraccion de informacion estructurada: convierte relatos de disputas civiles en un fichero JSON de caso.
- Generacion de texto conversacional (tag `conversational`).
- Soporte multilingue en siete idiomas: ingles, hindi, marati, tamil, telugu, kannada y bengali.
- Ejecucion offline completa, sin llamadas a servicios externos.
- Integracion con llama.cpp (llama-server) y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No consta soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de casos en despachos juridicos: un abogado introduce el relato del cliente en texto libre y el modelo devuelve un JSON estructurado con los hechos y datos relevantes, listo para revision.
- Calculo asistido de plazos bajo la Limitation Act: el modelo extrae las fechas y hechos y el componente `reckoner.py` calcula el plazo, reduciendo el riesgo de errores en fechas limite.
- Atencion en zonas con conectividad limitada: al ejecutarse en CPU con llama.cpp, permite trabajar en portatiles sin GPU ni conexion a internet.
- Trabajo con clientes en lenguas regionales: cubre hindi, marati, tamil, telugu, kannada y bengali ademas del ingles, lo que facilita la toma de datos de clientes que no hablan ingles.
- Prototipado de pipelines juridicos: el JSON de salida puede alimentar sistemas de gestion de expedientes o bases de datos internas.
- Cumplimiento de confidencialidad: al no salir los datos del equipo, encaja en flujos donde la informacion privilegiada del cliente no puede enviarse a APIs en la nube.
- Despliegue en servidor local con llama-server para uso por varios profesionales de un mismo despacho.

## Benchmarks y rendimiento

Resultados sobre 49 casos fijos (7 por idioma), segun la model card:

| Modelo | Ultimo dia exacto | Errores peligrosos | Mismo resultado que precision completa (%) | Segundos por caso |
|---|---|---|---|---|
| Q4_K_M GGUF (CPU, 4 hilos) | 95,9% | 0 | no disponible | 44,91 |

Rendimiento llama-bench (tokens por segundo):

| Cuantizacion | Prompt 512 | Generacion 128 |
|---|---|---|
| Q4_K_M | 16,2 | 6,0 |
| Q8_0 | 12,4 | 3,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 3 GB de memoria; Q8_0, aproximadamente 5 GB.
- Funciona en CPU: los datos de la model card se obtuvieron en una CPU de Kaggle con 4 hilos.
- GPU: no se especifican GPU recomendadas; por tamano, cabe en GPU consumer (por ejemplo, RTX 3060 12 GB o superiores) con margen amplio.
- Despliegue: llama.cpp (llama-server) y Ollama.
- Latencia: aproximadamente 44,91 segundos por caso en CPU de 4 hilos para Q4_K_M; un portatil reciente suele ser mas rapido segun la model card.
- Throughput: 6,0 tokens/s en generacion y 16,2 tokens/s en prompt con Q4_K_M en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARISIMA reader 4B | 4,2 B | 4096 (uso) | Extraccion juridica india, offline | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4 B aprox. | no disponible | Modelo generalista | no disponible | no disponible |
| Modelos juridicos generalistas | no disponible | no disponible | Generacion juridica general | variable | variable |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: esta especializado en disputas civiles indias y no es un modelo generalista fiable fuera de esa tarea.
- El resultado es un calculo para que lo revise un abogado, no asesoramiento juridico; la model card lo indica explicitamente.
- No calcula plazos por si mismo: depende de `reckoner.py` para las fechas limite.
- Riesgo de alucinacion inherente a los modelos de lenguaje, aunque el diseno separa la extraccion del calculo para mitigar errores peligrosos.
- Cobertura limitada a siete idiomas; no se declara soporte de castellano.
- Contexto de uso de 4096 tokens en el ejemplo; relatos mas largos pueden requerir truncado o particionado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: madurez y validacion externa limitadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Hugging Face: https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Modelo de origen (adaptacion): https://huggingface.co/Srija9632/adaption_indian_civil_case_extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

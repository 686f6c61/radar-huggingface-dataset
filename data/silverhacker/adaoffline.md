# silverhacker/AdaOffline

## Resumen

AdaOffline es un modelo de lenguaje derivado de Qwen/Qwen2.5-3B-Instruct mediante fine-tuning y publicado en formato GGUF. Lo desarrolla Juan Yaguaro (silverhacker) como motor de inferencia local para Ada, una asistente virtual de escritorio escrita en C++ y de código abierto. Su objetivo es ofrecer conversación en local, sin conexión a internet, sobre hardware de consumo.

El modelo conserva la arquitectura del Qwen2.5-3B-Instruct original, con 3.085.938.688 parámetros en los metadatos del Hub y un repositorio de 2,9 GB. La model card no documenta la longitud de contexto efectiva tras el fine-tuning ni los idiomas soportados, por lo que esos datos deben tratarse como no disponibles y no como los del modelo base.

Su relevancia es acotada pero clara: es un ejemplo de especialización de un modelo de 3B para un asistente de escritorio con despliegue offline, con licencia MIT y evaluación pública parcial (un único benchmark, ARC-Challenge, con 49,4 puntos). Resulta útil como referencia para quien quiera integrar un LLM pequeño en una aplicación local tipo asistente personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct; detalles internos no disponibles) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros, y ha sido sometido a un proceso de fine-tuning orientado a conversación asistencial para el proyecto Ada. La model card enlaza un cuaderno de Google Colab con el fine-tuning, pero no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste.

Tampoco se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal, modos de razonamiento, etc.). La evaluación publicada se generó con WeightForge usando lm-eval, con temperatura 0 y sin control de razonamiento, sobre el commit `1cb5328` y el preset `default@2`.

## Capacidades

- Generación de texto conversacional en formato multi-turno, orientada a un asistente virtual de escritorio.
- Inferencia completamente local y offline gracias al formato GGUF, pensada para funcionar sin conexión a internet.
- Integración como backend de una aplicación de escritorio en C++ (proyecto Ada).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas del modelo no se documentan).
- Capacidades especiales (visión, audio, modo de razonamiento explícito): no disponibles.

## Casos de uso

- Asistente personal de escritorio offline: el modelo actúa como núcleo conversacional de Ada, gestionando peticiones del usuario sin salida a red, lo que encaja con escenarios de privacidad o entornos sin conectividad.
- Automatización de tareas básicas en escritorio: al estar integrado en una app C++, puede recibir comandos en lenguaje natural y devolver respuestas o acciones estructuradas para el sistema anfitrión.
- Prototipado rápido de asistentes: su tamaño de 3B y su formato GGUF permiten probar un asistente completo en un portátil antes de invertir en infraestructura mayor.
- Educación y demostraciones: sirve como ejemplo reproducible de fine-tuning de Qwen2.5-3B con cuaderno público y licencia permisiva para talleres o cursos.
- Chat de soporte interno en entornos aislados: puede desplegarse en redes sin acceso a Internet para responder consultas frecuentes de documentación o procedimientos internos.
- Evaluación comparativa de modelos pequeños: al estar evaluado con WeightForge y lm-eval, puede usarse como referencia base para medir el impacto de técnicas de cuantización o ajuste en modelos de ~3B.

## Benchmarks y rendimiento

| Benchmark | Resultado | ± stderr | Configuración |
|---|---:|---:|---|
| ARC-Challenge | 49,4 | 1,5 | lm-eval, temperatura 0, sin control de razonamiento |

No se han publicado resultados de benchmarks adicionales en la información disponible. No se dispone de comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB para una cuantización de 4 bits, y aproximadamente 6-7 GB en FP16 (estimación a partir de los 3.085.938.688 parámetros; el autor no publica cifras).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son compatibles, aunque para un modelo de 3B las consumer de gama media ya son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB o superiores con cuantización GGUF de 4 bits, lo que es coherente con el objetivo de asistente offline.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales por el formato GGUF; vLLM y TGI no están documentados como soportados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| AdaOffline | 3.085.938.688 | No disponible | ARC-Challenge 49,4 | MIT | GGUF en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base) | ~3.000.000.000 | No disponible en esta ficha | No evaluado aquí | No disponible | Safetensors en Hugging Face |
| Modelos GGUF de 3B de la familia Llama | No disponible | No disponible | No disponible | No disponible | No disponible |

La información de la model card no ofrece comparativas con alternativas; los datos de la base Qwen2.5-3B-Instruct no están presentes en la información proporcionada y tanto su licencia como su contexto deberían consultarse en su propia ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta un análisis de sesgos en la model card; al provenir de Qwen2.5-3B-Instruct puede heredar los sesgos de su modelo base, que aquí no se detallan.
- Riesgo de alucinación: como todo modelo de 3B sin control de razonamiento específico, puede inventar información; el resultado de ARC-Challenge (49,4) sugiere un rendimiento moderado en tareas de razonamiento y conocimiento.
- Limitaciones de contexto e idioma: no disponibles; la ausencia de especificación impide garantizar ventanas largas ni cobertura multilingüe.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial, siempre que se respeten los términos de redistribución; conviene verificar además las condiciones de la licencia del modelo base Qwen2.5-3B-Instruct.
- Caveat en producción: el proyecto está asociado a un autor individual y a una aplicación de escritorio; el mantenimiento, la trazabilidad del dataset de fine-tuning y las versiones de GGUF no están documentados, por lo que para un despliegue crítico conviene validar réplicas propias y fijar versiones del repositorio (por ejemplo, el commit `1cb5328`).
- Los metadatos del Hub indican 321 descargas y 0 likes, lo que sugiere una adopción escasa y poca validación por parte de la comunidad.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/silverhacker/AdaOffline)
- [Cuaderno de fine-tuning en Google Colab](https://colab.research.google.com/drive/1agEHPi2u_tL_KKBkeHzMt8yBpHKnxB6p?usp=sharing)
- [Repositorio de Ada Virtual Assistant](https://github.com/Silver148/Ada-Virtual-Assistant)
- [Perfil de GitHub del autor](https://github.com/Silver148)
- [Reporte de evaluación](https://huggingface.co/silverhacker/AdaOffline/resolve/main/report-evaluation.json)
- [Modelos con la etiqueta tpn-workbench](https://huggingface.co/models?other=tpn-workbench)
- [WeightForge](https://weightforge.ai)

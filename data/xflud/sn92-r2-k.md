# xflud/sn92-r2-k

## Resumen

xflud/sn92-r2-k es un modelo de lenguaje de 31.273 millones de parametros (31,27 B) publicado en Hugging Face por el usuario xflud. Se trata de un fine-tuning del modelo MachinePulseAI/karpo-decision-31B, según declara la propia model card a traves de los metadatos de la ficha. Los tags indican que forma parte del ecosistema de la subred 92 (SN92) de Bittensor, una red descentralizada de incentivos para modelos de IA, y que se distribuye bajo un framework interno denominado "reax" junto con la etiqueta "gemma4", lo que sugiere una arquitectura de la familia Gemma.

El modelo se publica en formato safetensors con un tamano de repositorio de 62,6 GB, coherente con pesos en precision bf16 o fp16 para 31 B de parametros. La licencia declarada es Apache 2.0 y el acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. El modelo base karpo-decision-31B apunta a un fine-tuning orientado a toma de decisiones y razonamiento, aunque la informacion publica disponible sobre esta variante concreta es muy limitada.

La relevancia de este modelo radica en su contexto de publicacion: modelos entrenados o ajustados en el marco de subredes de Bittensor, con licencias permisivas y tamanos de 30 B, que buscan ofrecer alternativas abiertas a modelos propietarios de rango medio para tareas de razonamiento y agentes. No obstante, al no haber model card detallada, benchmarks publicados ni documentacion tecnica accesible, cualquier evaluacion debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag "gemma4" sugiere familia Gemma) |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. Los tags del repositorio incluyen "gemma4", lo que apunta a que el modelo base MachinePulseAI/karpo-decision-31B deriva de la familia Gemma de Google, probablemente de un modelo de aproximadamente 31 B de parametros. El tag "reax" podria referirse a un framework de entrenamiento o a una metodologia de ajuste especifica del autor, pero no hay documentacion publica que lo confirme.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo es un fine-tuning del citado karpo-decision-31B, orientado presumiblemente a tareas de decision y razonamiento, pero la model card no aporta detalles sobre el proceso de ajuste ni sobre los datos utilizados. Toda esta seccion debe considerarse "no disponible".

## Capacidades

- Generacion de texto: capacidad basica esperable en un modelo de 31 B, aunque no hay evaluacion publicada que la cuantifique.
- Razonamiento y toma de decisiones: el nombre del modelo base ("karpo-decision") sugiere un ajuste orientado a decisiones, pero no hay documentacion que lo verifique.
- Codigo y matematicas: no disponible; no se han publicado resultados ni declaraciones al respecto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la ficha no declara idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dado que no hay documentacion sobre capacidades verificadas, los casos de uso que se enumeran a continuacion son escenarios plausibles para un modelo denso de 31 B con licencia Apache 2.0, no aplicaciones validadas por el autor:

- Fine-tuning especifico de dominio: al ser un modelo de 31 B con licencia permisiva y pesos safetensors, puede servir como base para ajuste supervisado en tareas verticales (legal, financiero, soporte tecnico) siempre que se valide previamente su calidad base.
- Experimentacion en el ecosistema Bittensor: el tag "sn92" indica su integracion en la subred 92, por lo que resulta adecuado para participantes que quieran reproducir o comparar el comportamiento del modelo dentro de esa red.
- Investigacion sobre fine-tunings derivados de Gemma: util para estudiar como se comporta un ajuste sobre un modelo base de 31 B en tareas de decision, comparando con el modelo original.
- Generacion de texto asistida en entornos con requisitos de licencia laxa: Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales, lo que facilita su integracion en productos propietarios.
- Evaluacion comparativa interna: como candidato en pruebas A/B frente a otros modelos de 30 B para tareas de razonamiento, midiendo latencia y calidad con datos propios.
- Despliegue en infraestructura propia: al publicarse en safetensors, puede servirse con frameworks como vLLM o TGI en GPUs de 80 GB, lo que permite control total sobre los datos y la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 31,27 B de parametros requieren aproximadamente 62,5 GB solo para pesos, mas overhead de KV cache; en la practica se necesitan 70-80 GB de VRAM.
- Cuantizacion: en int8 (GPTQ/AWQ) se estima en torno a 32-35 GB; en 4 bits (GGUF Q4_K_M) alrededor de 18-20 GB, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precision completa; dos RTX 4090 (24 GB cada una) o una RTX 6000 Ada (48 GB) para cuantizacion int8; una sola RTX 4090 o RTX 3090 para 4 bits.
- Cabe en GPU consumer: si, en configuraciones de 4 bits con 24 GB de VRAM, con posible offload a CPU si se necesita contexto largo.
- Opciones de despliegue: vLLM y TGI para precision completa o cuantizacion AWQ/GPTQ; llama.cpp y Ollama para GGUF (requiere conversion propia, ya que no hay cuantizaciones publicadas); Transformers como via de referencia.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xflud/sn92-r2-k | 31,27 B | no disponible | Apache 2.0 | Gated en HF |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B | no disponible | no disponible | HF |
| Gemma 2 27B (referencia de familia) | 27 B | 8K tokens | Gemma license | Abierto con condiciones |
| Qwen2.5 32B (referencia de tamano) | 32,5 B | 128K tokens | Apache 2.0 | Abierto |

La comparacion con Gemma 2 27B y Qwen2.5 32B es orientativa por tamano y licencia, no por rendimiento verificado, ya que no hay benchmarks publicados de sn92-r2-k. El modelo base karpo-decision-31B carece igualmente de documentacion publica accesible en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre datos de entrenamiento, alineacion ni evaluacion, lo que impide valorar sesgos o calidad de forma rigurosa.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no puede descartarse un comportamiento deficiente en tareas factuales o de razonamiento complejo.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Idiomas no declarados: se desconoce si el modelo mantiene el multilingusimo de su base o si el ajuste lo ha degradado en idiomas distintos del ingles.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin conocer la ventana real.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que el modelo base karpo-decision-31B no imponga restricciones adicionales que se hereden en el fine-tuning.
- Procedencia Bittensor: los modelos de subredes pueden tener ciclos de vida cortos y documentacion escasa; no se recomienda su uso en produccion sin una evaluacion interna previa.
- Sin cuantizaciones oficiales: habria que generarlas y validarlas por cuenta propia, con el riesgo de degradacion que ello conlleva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xflud/sn92-r2-k
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (red de subredes): https://bittensor.com
- Subred 92 (SN92): no disponible en la informacion proporcionada

# raftechx42/tucano-160m-machado

## Resumen
Tucano-160m-machado es un ajuste completo (fine-tuning) del modelo base TucanoBR/Tucano-160m, desarrollado por el usuario raftechx42 en el contexto de una prueba de la asignatura Machine Learning Engineering (FIAP). El modelo está especializado en generar prosa en portugués imitando el estilo del escritor brasileño Machado de Assis, a partir de un corpus de dominio público extraído de Wikisource. Con 162.417.408 parámetros y arquitectura tipo llama (etiqueta `llama` en el Hub y librería `transformers`), es un modelo pequeño orientado a generación de texto creativo en portugués.

Su relevancia es acotada pero clara como caso práctico de ajuste de un modelo base compacto para un dominio literario concreto: el autor reporta una mejora de perplejidad en obras fuera del conjunto de entrenamiento, de 48.7 en el modelo original a 34.0 en el ajustado, lo que evidencia que el ajuste reduce el error de modelado del lenguaje en el estilo objetivo. No obstante, se trata de un modelo experimental de uso académico, con bajo número de descargas y sin benchmarks publicados.

Los datos disponibles no incluyen especificaciones de contexto, cuantizaciones ni composición detallada del entrenamiento, por lo que varios apartados se completan indicando "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | llama (etiqueta del Hub, librería transformers) |
| Parámetros totales | 162.417.408 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0.6 GB) |

## Arquitectura y entrenamiento
El modelo parte de TucanoBR/Tucano-160m, un modelo de lenguajes en portugués de 162 millones de parámetros. El autor realizó un ajuste completo (full fine-tuning) sobre el corpus `ronenfilho/machado-de-assis-corpus`, formado por páginas de prosa en dominio público de Wikisource de Machado de Assis, sin repeticiones.

Los hiperparámetros reportados son: tasa de aprendizaje de 0.0003, bloques de 512 tokens y selección del checkpoint con menor pérdida en validación en el paso 217 de 217. La model card señala que parte del corpus está en ortografía antigua. No se detalla composición exacta del dataset, número de tokens totales ni uso de técnicas de alineación (RLHF/DPO), por lo que esos datos figuran como no disponibles.

## Capacidades
- Generación de texto en portugués con imitación estilística de la prosa de Machado de Assis.
- Escritura creativa y continuación de pasajes literarios.
- Generación con los parámetros sugeridos por el autor: temperature=0.9, top_p=0.95, top_k=50, repetition_penalty=1.15, max_new_tokens recomendado de 160.
- Soporte en `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`.
- Tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo más allá del portugués: no disponible.

## Casos de uso
- Generación de continuaciones literarias al estilo de Machado de Assis: el modelo acepta un prefijo en portugués y genera hasta 160 tokens adicionales con los parámetros recomendados, ideal para prototipos de asistencia creativa orientada a ese autor.
- Estudio de estilometría y ajuste fino: sirve como ejemplo didáctico reproducible de un fine-tuning completo sobre un corpus literario acotado y en dominio público.
- Pruebas de investigación sobre reducción de perplejidad: la mejora reportada (48.7 a 34.0) puede usarse como referencia comparativa en trabalhos académicos sobre adaptación de modelos pequeños a dominios específicos.
- Generación de textos de relleno con sabor clásico para entornos educativos de portugués, dado el dominio público del corpus.
- Base para experimentos de cuantización del modelo de 162 millones de parámetros en entornos con recursos limitados (por su tamaño reducido y formato safetensors).
- Integración en pipelines de `transformers` para notebooks de experimentación y tests de inferencia local en CPU o GPU modestas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo reportado es la perplejidad en validación sobre obras fuera del conjunto de entrenamiento:

| Métrica | Modelo original | Modelo ajustado |
|---|---|---|
| Perplejidad (obras fuera de entrenamiento) | 48.7 | 34.0 |

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: en torno a 650 MB para los pesos (acorde al tamaño del repo de 0.6 GB); en fp16/bf16 aproximadamente 325 MB.
- GPU recomendadas: cualquier GPU consumer, por ejemplo RTX 3060, RTX 4090 o superiores; también funciona en GPUs de datacenter (A100, H100) sin utilización significativa.
- Cabe holgadamente en GPU consumer (por debajo de 1 GB de VRAM para pesos en precisión completa) y también en CPU.
- Opciones de despliegue: `transformers`, y, aunque no está confirmado por el autor, el formato safetensors permite conversión a GGUF para `llama.cpp` u `Ollama` según las herramientas estándar.
- Latencia y throughput estimados: no disponibles; el modelo es pequeño, por lo que la inferencia será rápida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos comparables dentro de la información proporcionada. Como referencia estructural se indica que el modelo deriva directamente de TucanoBR/Tucano-160m.

| Modelo | Parámetros | Contexto | Perplejidad (fora de entren.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raftechx42/tucano-160m-machado | 162.417.408 | no disponible | 34.0 | Apache 2.0 | Hugging Face |
| TucanoBR/Tucano-160m (base) | no disponible en esta ficha | no disponible | 48.7 | no disponible | Hugging Face |

## Limitaciones y advertencias
- Coherencia: con 160 millones de parámetros, el modelo imita el estilo pero pierde coherencia en textos largos, según reconoce el autor.
- Ortografía: parte del corpus está en ortografía antigua, que puede reaparecer en la salida generada.
- Sesgos: no hay documentación sobre sesgos específicos, pero al entrenarse sobre literatura histórica es probable la reproducción de estilemas y vocabulario propios de la época.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Contexto e idiomas: solo portugués; no se especifica la longitud de contexto.
- Licencia: Apache 2.0, permite uso comercial, pero el modelo base TucanoBR/Tucano-160m debe verificar su propia licencia antes de explotación comercial.
- Uso en producción: modelo experimental de una prueba académica, con cero descargas y cero likes en el momento de la consulta; no debe considerarse listo para producción sin validación adicional.
- Alineación: no se documentan técnicas de RLHF ni de control de seguridad en la generación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/raftechx42/tucano-160m-machado
- Modelo base TucanoBR/Tucano-160m: https://huggingface.co/TucanoBR/Tucano-160m
- Dataset ronenfilho/machado-de-assis-corpus: https://huggingface.co/datasets/ronenfilho/machado-de-assis-corpus

# Nox-AI-health/Ember-4-2B-Research-Preview

## Resumen

Ember-4-2B-Research-Preview es un modelo de generacion de texto de 2.000 millones de parametros desarrollado por Nox-AI-health, orientado especificamente al dominio medico y sanitario. Se trata de un modelo entrenado desde cero ("from-scratch"), no un fine-tuning de una base existente, con enfasis declarado en seguridad y recuperacion (retrieval), segun las etiquetas de su model card. Su publicacion se realiza como vista previa de investigacion, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face.

El modelo se distribuye bajo la licencia propietaria "ember4-community" y utiliza una libreria propia de inferencia denominada "ember4", lo que implica que no es directamente compatible con los runners estandar (transformers, llama.cpp, vLLM) sin adaptacion. El repositorio ocupa 4,2 GB, coherente con pesos en precision alta (probablemente fp16/bf16) para un modelo de 2B. Su unico idioma declarado es el ingles.

Su relevancia radica en ser una propuesta de modelo pequeno y especializado en salud, un nicho donde la mayoria de alternativas son modelos generalistas grandes o fine-tunings de bases abiertas. Al estar en fase de research preview y con acceso restringido, debe tratarse como un artefacto experimental y no como un modelo listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer de texto; detalles no publicados) |
| Parametros totales | 2B (2.000 millones, segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | ember4-community (licencia "other", propietaria de Nox-AI-health) |
| Formato de pesos | No disponible (repo de 4,2 GB; libreria propia "ember4") |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna mas alla de que se trata de un modelo de generacion de texto entrenado desde cero. Las etiquetas de la model card indican que el entrenamiento pone enfasis en dominio medico ("medical", "health"), seguridad ("safety") y recuperacion ("retrieval"), lo que sugiere un pipeline de entrenamiento orientado a respuestas fundamentadas en fuentes y a la mitigacion de respuestas daninas en contexto sanitario. No hay datos publicos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

La innovacion tecnica mas destacable es el uso de una libreria de inferencia propia ("ember4") en lugar de los formatos y runtimes habituales. Esto puede deberse a optimizaciones especificas para el dominio medico o a mecanismos de seguridad integrados en el runtime, pero no se aportan detalles tecnicos. La ausencia de pesos en safetensors o GGUF estandar limita la portabilidad del modelo fuera del ecosistema del autor.

## Capacidades

- Generacion de texto en ingles con enfoque en contenido medico y sanitario.
- Capacidades de recuperacion (retrieval): la etiqueta "retrieval" sugiere soporte para fundamentar respuestas en documentos o fuentes externas, aunque no se especifica el mecanismo (RAG, tool calling o integracion en el runtime).
- Enfasis en seguridad ("safety"): probablemente incluye filtros o comportamientos orientados a reducir respuestas daninas en contexto clinico, sin detalles publicos.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion academica en NLP clinico: el modelo puede servir como base experimental para estudiar modelos pequenos entrenados desde cero en dominio medico, comparando su comportamiento con fine-tunings de bases generalistas.
- Prototipado de asistentes de triaje informativo: en un entorno de laboratorio, el modelo podria generar respuestas preliminares a consultas sanitarias en ingles, siempre con revision humana y sin uso clinico real.
- Evaluacion de pipelines de retrieval en salud: gracias a su etiqueta "retrieval", puede integrarse en experimentos de generacion aumentada por recuperacion (RAG) sobre corpus medicos para medir fidelidad y seguridad de las respuestas.
- Estudio de seguridad en modelos medicos: su enfasis declarado en "safety" lo hace candidato para analizar como un modelo de 2B entrenado desde cero gestiona consultas sensibles o potencialmente daninas.
- Benchmarking de runtimes propietarios: al requerir la libreria "ember4", puede usarse para evaluar el rendimiento y la portabilidad de dicho runtime frente a soluciones estandar como vLLM o llama.cpp.
- Educacion y formacion: como ejemplo didactico de como se estructura un modelo de dominio especifico con acceso restringido y licencia comunitaria, util en cursos de IA aplicada a salud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 2B en fp16, se requeririan aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits, en torno a 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo.
- GPU recomendadas: no disponibles. Por tamano, un modelo de 2B cabria en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o RTX 4090, asi como en A100, H100 o L40S para despliegue en servidor.
- Compatibilidad con GPU de consumo: probable por tamano, pero condicionada a que la libreria "ember4" soporte dichas GPUs, dato no disponible.
- Opciones de despliegue: la model card indica la libreria "ember4"; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al no haber pesos en GGUF ni safetensors estandar, el despliegue fuera del runtime propio no esta garantizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember-4-2B-Research-Preview | 2B | No disponible | ember4-community (propietaria) | Gated, libreria propia | Entrenado desde cero, dominio medico, solo ingles |
| Qwen2.5-1.5B / 3B | 1,5B / 3B | 32K (1.5B) / 32K-128K (3B) | Apache 2.0 / Qwen | Abierta, safetensors y GGUF | Generalista, multilingue, amplio ecosistema |
| Llama 3.2 1B / 3B | 1B / 3B | 128K | Llama 3.2 Community | Abierta, safetensors y GGUF | Generalista, multilingue, tool calling |
| Gemma 2 2B | 2B | 8K | Gemma Terms | Abierta, safetensors y GGUF | Generalista, multilingue, buena eficiencia |

La comparativa es orientativa: no hay datos publicos de rendimiento de Ember-4 para confrontarlo con estas alternativas. Frente a ellas, Ember-4 destaca por su especializacion medica y su entrenamiento desde cero, pero pierde en apertura (acceso gated, licencia propietaria), portabilidad (runtime propio) y soporte multilingue (solo ingles).

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso y reproducibilidad.
- Licencia propietaria "ember4-community": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier uso en produccion.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Dominio medico: un modelo de este tipo puede generar informacion sanitaria incorrecta o peligrosa; no debe usarse para diagnostico, tratamiento ni decision clinica sin supervision profesional.
- Riesgo de alucinacion: inherente a los modelos generativos de 2B; la etiqueta "retrieval" sugiere mitigacion, pero no hay evidencia publicada de su eficacia.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas con datos objetivos.
- Runtime propietario: la dependencia de la libreria "ember4" y la ausencia de formatos estandar (safetensors, GGUF) dificultan la integracion en infraestructuras existentes.
- Fase research preview: el modelo puede cambiar o retirarse sin aviso; no es apto para produccion.
- Sesgos: no se documentan analisis de sesgos; en dominio medico, los sesgos pueden tener consecuencias graves.

## Enlaces

- Hugging Face: https://huggingface.co/Nox-AI-health/Ember-4-2B-Research-Preview
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.

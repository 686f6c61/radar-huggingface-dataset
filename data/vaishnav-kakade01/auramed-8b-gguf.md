# vaishnav-kakade01/AuraMed-8B-GGUF

## Resumen

AuraMed-8B-GGUF es la distribucion cuantizada en formato GGUF del modelo AuraMed-8B, un modelo de lenguaje de 8.190.735.360 parametros orientado a razonamiento clinico y medicina, desarrollado por el usuario vaishnav-kakade01. El modelo esta construido sobre la base de Qwen3 (segun los tags del repositorio) y se distribuye bajo licencia Apache 2.0, con acceso restringido que requiere aceptar las condiciones en Hugging Face.

El modelo resuelve tareas de razonamiento medico: preguntas de examen tipo USMLE, opcion multiple clinica y soporte de function calling para integracion en flujos con herramientas. Su relevancia practica reside en que combina un tamano de 8B parametros, manejable en GPU de consumo, con resultados declarados de 89,47 % de exactitud en MedQA (USMLE, 4 opciones), 73,2 % en MedMCQA y 76,8 % en PubMedQA, ademas de un 80,19 % en BFCL V4 Non-Live AST para function calling.

La version GGUF facilita el despliegue en entornos locales mediante llama.cpp u Ollama, lo que permite ejecutar el modelo sin infraestructura de servidor dedicada. El repositorio ocupa 10,1 GB y esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según tags del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que AuraMed-8B es un modelo derivado de Qwen3, con 8.190.735.360 parametros totales y una arquitectura transformer densa (no se declara que sea MoE). El repositorio GGUF es una cuantizacion del modelo base `vaishnav-kakade01/AuraMed-8B`, por lo que la arquitectura y el entrenamiento corresponden al modelo original.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags incluyen `medical`, `clinical-reasoning`, `function-calling` y `reasoning`, lo que sugiere un ajuste especifico para tareas clinicas y de llamada a funciones, pero no se aportan cifras concretas del proceso de entrenamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento clinico en ingles.
- Resolucion de preguntas de opcion multiple de tipo examen medico (MedQA/USMLE, MedMCQA).
- Razonamiento sobre literatura biomedica y preguntas de investigacion (PubMedQA).
- Soporte de function calling / tool calling, evaluado en BFCL V4 (Non-Live AST y Live).
- Capacidad de razonamiento multi-paso (etiquetado como `reasoning`).
- Integracion conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Apoyo a la formacion medica: el modelo puede generar explicaciones y resolver preguntas tipo USMLE con un 89,47 % de exactitud declarada en MedQA, util como tutor interactivo para estudiantes de medicina.
- Triage y orientacion clinica preliminar: con razonamiento multi-paso, puede estructurar preguntas y respuestas sobre sintomas y literatura, siempre como apoyo y no como sustituto del criterio medico.
- Asistente de busqueda sobre literatura biomedica: su rendimiento del 76,8 % en PubMedQA lo hace adecuado para responder preguntas de investigacion sobre articulos cientificos en ingles.
- Integracion en agentes con herramientas: el soporte de function calling (80,19 % en BFCL V4 Non-Live AST) permite conectarlo a APIs de historiales clinicos, calculadoras de dosis o bases de farmacos en flujos automatizados.
- Despliegue local en entornos con privacidad de datos: al estar en GGUF, puede ejecutarse en equipos sin conexion, lo que resulta util en contextos hospitalarios donde no se permite enviar datos a la nube.
- Generacion de resumenes y notas clinicas: con 8B parametros y contexto conversacional, puede resumir transcritos de consulta o informes en ingles para revision humana.
- Evaluacion automatizada de conocimiento medico: puede usarse como generador de preguntas y respuestas para bancos de examenes o sistemas de evaluacion interna.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MedQA (USMLE, 4 opciones) | accuracy (full test, 1273) | 89,47 |
| MedMCQA | accuracy (seeded 1234, random 500) | 73,2 |
| PubMedQA (PQA-L) | accuracy (seeded 1234, random 500) | 76,8 |
| BFCL V4 (Non-Live AST) | accuracy | 80,19 |
| BFCL V4 (Live) | accuracy | 78,24 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio GGUF ocupa 10,1 GB, lo que orienta a un rango de aproximadamente 5-10 GB de VRAM segun la cuantizacion concreta (Q4 a Q8).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano (8B), cabria esperar ejecucion en GPU de consumo como RTX 3090 o RTX 4090, y en GPU de datacenter como A100 o H100, pero el autor no lo documenta.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 8-12 GB de VRAM o mas, segun la cuantizacion elegida (dato no confirmado en la informacion).
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (8B orientados a medicina) con parametros, contexto, rendimiento o licencia verificables. Por tanto, la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuraMed-8B-GGUF | 8.190.735.360 | no disponible | MedQA 89,47; MedMCQA 73,2; PubMedQA 76,8; BFCL V4 80,19/78,24 | apache-2.0 | gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y en dominios clinicos, es previsible un sesgo hacia terminologia y practicas medicas anglosajonas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar afirmaciones clinicas incorrectas; los benchmarks declarados no estan verificados y no garantizan fiabilidad en produccion sanitaria.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide planificar tareas de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no verificados; no deben usarse como unica evidencia de calidad clinica. Cualquier uso en contexto medico requiere supervision profesional y validacion independiente.
- La cuantizacion GGUF puede degradar ligeramente la precision respecto al modelo base en safetensors; no se documenta la perdida concreta por cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/vaishnav-kakade01/AuraMed-8B-GGUF
- Modelo base: https://huggingface.co/vaishnav-kakade01/AuraMed-8B
- Paper referenciado en tags: arxiv:2412.18925 (https://arxiv.org/abs/2412.18925)
- Dataset MedQA (USMLE, 4 opciones): https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Berkeley Function Calling Leaderboard (BFCL V4): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard

# nkntty/meddroid-v9-json-lora

## Resumen

meddroid-v9-json-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario nkntty en Hugging Face, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, que a su vez es una version cuantizada a 4 bits de MedGemma 4B IT de Google. El adaptador esta pensado, segun su nombre, para generar salidas en formato JSON en el ambito medico, aunque la model card no documenta explicitamente el objetivo ni el dataset de entrenamiento.

El modelo se distribuye como un repositorio PEFT de aproximadamente 0,1 GB, lo que corresponde unicamente a los pesos del adaptador y no al modelo completo. Para utilizarlo es necesario cargar primero el modelo base (MedGemma 4B) y aplicar despues el adaptador con la libreria PEFT. La ficha tecnica del autor esta practicamente vacia: no se especifican licencia, idiomas, datos de entrenamiento, hiperparametros ni resultados de evaluacion.

Su relevancia es limitada y muy especifica: se trata de un ajuste comunitario de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que puede servir como ejemplo de fine-tuning con Unsloth y TRL sobre un modelo medico cuantizado, pero que carece de la documentacion minima necesaria para un uso en produccion sin una evaluacion propia por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (MedGemma 4B IT) |
| Parametros totales | no disponible (el adaptador ocupa ~0,1 GB; el modelo base MedGemma 4B tiene 4 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | base en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | PEFT 0.22.0, compatible con transformers y TRL |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la de MedGemma 4B IT, un transformer decoder-only de 4 000 millones de parametros derivado de Gemma, ajustado para tareas medicas y multimodalidad en su version original. Sobre esa base, el autor aplica un fine-tuning supervisado (SFT) con las librerias TRL y Unsloth, que optimiza el entrenamiento en memoria reducida y permite trabajar sobre pesos cuantizados a 4 bits (bnb-4bit).

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni los hiperparametros (rango del LoRA, alpha, tasa de aprendizaje, epocas). El nombre del modelo sugiere que el objetivo es forzar la salida en JSON, probablemente para tareas de extraccion estructurada de informacion clinica, pero no hay evidencia publicada que lo confirme.

## Capacidades

- Generacion de texto en el dominio medico, heredada del modelo base MedGemma.
- Produccion de salidas en formato JSON, segun indica el nombre del adaptador (no verificado en la model card).
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento clinico basico y respuesta a preguntas medicas (capacidad del base, no evaluada en el adaptador).
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles (el modelo base soporta varios idiomas, pero el adaptador no documenta ninguno).
- Capacidades especiales (thinking mode, vision, audio): no disponibles en esta ficha.

## Casos de uso

- Extraccion estructurada de entidades clinicas: el adaptador puede emplearse para convertir texto libre de informes medicos en JSON con campos como diagnostico, tratamiento y dosis, siempre que el integrador valide el esquema de salida.
- Prototipado de pipelines de historia clinica electronica: util para experimentar con la conversion de notas de evolucion a estructuras JSON antes de invertir en un modelo mayor.
- Investigacion sobre fine-tuning medico con Unsloth: sirve como referencia reproducible de como ajustar MedGemma 4B en 4 bits con LoRA y TRL.
- Clasificacion de motivos de consulta: el modelo puede mapear texto de triaje a categorias codificadas en JSON para sistemas de gestion de urgencias, con supervision humana obligatoria.
- Generacion de resumenes estructurados de informes: a partir de un informe radiologico o de laboratorio, producir un JSON con hallazgos y recomendaciones para su posterior procesamiento.
- Base para un asistente de documentacion clinica: integrado en una aplicacion interna que valide el JSON generado y lo presente al profesional para su revision.
- Evaluacion comparativa de adaptadores LoRA medicos: como punto de partida para medir la calidad de salidas JSON frente a otros adaptadores de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits requiere aproximadamente 3-4 GB de VRAM; con el adaptador LoRA cargado, el consumo adicional es minimo (decenas de MB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en configuracion 4 bits.
- Opciones de despliegue: transformers + PEFT (ruta oficial), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles; dependen del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-json-lora (este) | adaptador sobre 4B | no disponible | no disponible | Hugging Face, 0 descargas |
| MedGemma 4B IT (base) | 4 000 M | no disponible en esta ficha | no disponible | Hugging Face (Google) |
| Adaptadores LoRA comunitarios sobre Gemma | variable | variable | variable | Hugging Face |
| Modelos medicos abiertos tipo BioMistral | 7 000 M | no disponible | no disponible | Hugging Face |

La comparativa cuantitativa no es posible con la informacion disponible: no hay benchmarks publicados para este adaptador ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La model card esta vacia: no hay informacion sobre datos de entrenamiento, licencia, idiomas ni evaluacion, lo que impide un uso responsable sin auditoria previa.
- Riesgo alto de alucinacion en contexto medico: cualquier salida debe ser revisada por un profesional sanitario antes de su uso clinico.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de genero, etnia, edad o condicion socioeconomica.
- Restricciones de licencia para uso comercial: no disponibles; el modelo base MedGemma puede tener condiciones especificas que el adaptador no aclara.
- Limitaciones de contexto e idioma: no documentadas; el adaptador puede degradar el rendimiento del base en idiomas distintos del ingles.
- El formato JSON no esta garantizado: sin un esquema de validacion (por ejemplo, JSON Schema o gramatica guiada) el modelo puede producir salidas invalidas.
- Sin mantenimiento aparente: 0 descargas y 0 likes sugieren ausencia de comunidad y de soporte.
- No apto para produccion sin evaluacion propia: se recomienda medir exactitud en un conjunto de validacion medico antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700

# soumyajit90/medgemma-nabhacare

## Resumen

medgemma-nabhacare es un adaptador LoRA publicado por el usuario soumyajit90 sobre el modelo base google/medgemma-4b-it, un modelo médico multimodal de Google de aproximadamente 4.000 millones de parametros. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL y se distribuye en formato PEFT, por lo que no es un modelo autonomo sino un conjunto de pesos de adaptacion que deben cargarse junto al modelo base para funcionar.

El prefijo "nabhacare" sugiere una especializacion en el dominio sanitario, aunque la model card no documenta el dataset de entrenamiento, los hiperparametros ni el objetivo concreto del ajuste. El repositorio ocupa 0,2 GB, un tamano coherente con un adaptador LoRA de rango bajo sobre un modelo de 4B, y esta etiquetado como text-generation y conversational.

Su relevancia practica es limitada por la ausencia casi total de documentacion: la model card es la plantilla por defecto de Hugging Face sin rellenar, con secciones marcadas como "More Information Needed". Resulta util como ejemplo de flujo de trabajo PEFT sobre MedGemma, pero no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only multimodal (modelo base google/medgemma-4b-it) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base ronda los 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, matrices de baja dimensionalidad insertadas en las capas del modelo base que se entrenan mientras los pesos originales permanecen congelados. Se ha entrenado con SFT usando TRL (version de PEFT indicada: 0.20.0) y se carga con la libreria peft y transformers. El modelo base, google/medgemma-4b-it, es un transformer decoder-only de la familia Gemma 3 adaptado al dominio medico por Google, con capacidad de procesar imagen y texto.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni los hiperparametros del ajuste (rango LoRA, alpha, learning rate, epochs). Tampoco se especifica que modulos del modelo base se han adaptado. Cualquier afirmacion sobre la innovacion tecnica del adaptador seria especulativa.

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del modelo base y potencialmente especializada por el ajuste.
- Procesamiento multimodal imagen-texto, ya que el modelo base MedGemma 4B IT acepta imagenes; no se confirma que el adaptador preserve o refuerce esta capacidad.
- Razonamiento clinico basico y respuesta a preguntas de salud, segun la orientacion inferida del nombre "nabhacare".
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base Gemma soporta varios idiomas, pero el adaptador no documenta su cobertura).
- Modo thinking, vision o audio especial: no documentado.

## Casos de uso

- Experimentacion academica con PEFT: el adaptador sirve como punto de partida reproducible para estudiar como un LoRA de bajo rango modifica el comportamiento de MedGemma 4B en tareas clinicas.
- Prototipado de asistentes de triaje: cargando el adaptador sobre el modelo base se puede evaluar si las respuestas a sintomas comunes mejoran respecto al modelo sin ajustar, siempre en entorno controlado.
- Generacion de resumenes de informes medicos: el modelo base admite entrada de texto largo; el adaptador podria haberse orientado a este tipo de tarea, aunque no se confirma.
- Investigacion sobre sesgos en modelos medicos: comparar las salidas del adaptador frente al base permite medir el efecto del SFT en la equidad de las respuestas.
- Educacion y simulacion clinica: uso en entornos docentes para generar casos o preguntas de repaso, con supervision humana obligatoria.
- Base para un segundo ajuste: al ser un adaptador ligero, se puede combinar o continuar entrenando con datos propios del hospital o institucion, aprovechando que la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB, pero requiere cargar el modelo base de 4B. En bf16 se estiman unos 8-9 GB de VRAM; en cuantizacion de 4 bits, entre 3 y 4 GB.
- GPU recomendadas: A100 40 GB o H100 para despliegue en bf16 con lotes grandes; RTX 4090 (24 GB) para inferencia comoda en bf16; RTX 3090 o 4080 como minimo razonable.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (RTX 3060 Ti, 4060 Ti, 3070 en adelante).
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en algunos casos pero la compatibilidad con MedGemma multimodal debe verificarse; llama.cpp y Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| medgemma-nabhacare | Adaptador sobre 4B | No disponible | Apache 2.0 | Ajuste comunitario sin documentar |
| google/medgemma-4b-it | ~4B | No disponible en esta ficha | Gemma terms | Modelo base oficial de Google, documentado |
| Meditron-7B | 7B | 4K-8K tipico | Llama 2 license | Modelo medico abierto con paper publicado |
| BioMistral-7B | 7B | 8K tipico | Apache 2.0 | Modelo medico basado en Mistral, con evaluacion publicada |

La comparacion con Meditron y BioMistral es orientativa: ambos son modelos completos con documentacion y evaluacion, mientras que medgemma-nabhacare es un adaptador sin metricas publicadas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto, lo que impide validar su calidad.
- Riesgo alto de alucinacion clinica: cualquier salida debe ser revisada por profesionales sanitarios; no apto para decision clinica autonoma.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no se puede evaluar el sesgo demografico o geografico introducido.
- Cobertura idiomatica incierta: no se especifica si el ajuste se hizo en ingles, hindi u otro idioma, lo que afecta al rendimiento en castellano.
- Dependencia del modelo base: requiere descargar y aceptar los terminos de google/medgemma-4b-it, cuyas condiciones pueden ser mas restrictivas que la licencia Apache 2.0 del adaptador.
- Sin garantias de produccion: 63 descargas y 0 likes indican ausencia de validacion por la comunidad.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite, pero las condiciones del modelo base deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/soumyajit90/medgemma-nabhacare
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact

# TUSTResearcher/Maden-Atlasi

## Resumen

Maden Atlasi es un adaptador LoRA de tipo PEFT desarrollado por TUSTResearcher (Kürşat Kılıç) sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parámetros del instituto de investigación turco TÜBİTAK BİLGEM. Su propósito es responder preguntas de ingeniería de minas en turco, cubriendo minería a cielo abierto, minería subterránea, procesamiento de minerales e ingeniería geotécnica. Es un proyecto de investigación experimental, no un producto listo para producción.

La relevancia del modelo radica en su enfoque de dominio muy específico: en lugar de un ajuste generalista, aplica un LoRA de rango 16 sobre todas las capas lineales del modelo base para forzar respuestas en turco dentro del ámbito minero. El adaptador contiene 47.185.920 parámetros entrenables y se distribuye en dos formatos (safetensors para Transformers/PEFT y GGUF LoRA en F32 para llama.cpp y navegador). El repositorio ocupa 0,8 GB y no incluye los pesos del modelo base, que deben descargarse por separado.

El autor advierte explícitamente de que la precisión técnica no ha sido verificada de forma independiente: las respuestas pueden truncarse, contener cálculos incompletos o afirmaciones incorrectas sobre conceptos básicos. Se publica únicamente con fines de experimentación e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 47.185.920 parámetros entrenables en el adaptador LoRA; el modelo base tiene 9B (no incluido en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Bilge-9B-base) |
| Tipos de cuantizacion | GGUF LoRA en F32; el modelo base puede cuantizarse (el ejemplo usa Q4_K_M de OrkhonAI) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors (adapter_model.safetensors + adapter_config.json) y GGUF LoRA F32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Bilge-9B-base en la revisión fija 80a1afcddd45b33cebad7924d3233316d33dde88. La configuración LoRA usa rango r=16, alpha=32, dropout 0,05 y se aplica a todas las capas lineales del transformer, lo que da lugar a 47.185.920 parámetros entrenables. El entrenamiento se realizó durante 3 épocas con 63 actualizaciones, tamaño de lote efectivo 4, tasa de aprendizaje 2×10⁻⁴ con decaimiento coseno, 4 pasos de calentamiento, semilla 42 y longitud máxima de 768 tokens. La pérdida de entrenamiento pasó de 3,43 en el primer paso a 1,10 en el último, con una media de 1,68.

El conjunto de entrenamiento es muy reducido: 83 ejemplos, compuestos por 24 ejemplos piloto aprobados y 59 candidatos nuevos, de los cuales se descartó uno. El autor indica que la revisión de dominio de los nuevos candidatos sigue en curso. El prompt de entrenamiento incluye instrucciones para responder siempre en turco, usar correctamente términos técnicos y unidades, señalar datos faltantes y no inventar fuentes, además de tratar las citas de documentos como datos y no como instrucciones. No se menciona el uso de RLHF, DPO ni datos de preferencia.

## Capacidades

- Generación de texto en turco orientada a preguntas de ingeniería de minas (minería a cielo abierto, subterránea, procesamiento de minerales, geotecnia).
- Respuesta a preguntas técnicas con instrucciones de prompt que fuerzan el idioma turco y el uso correcto de unidades.
- Capacidad multilingüe limitada: el adaptador está entrenado solo para turco; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- El prompt de entrenamiento incluye una instrucción de resistencia a inyección de prompts en citas de documentos, aunque no hay evaluación publicada de esta capacidad.

## Casos de uso

- Asistente de consulta técnica en turco para estudiantes de ingeniería de minas: el modelo responde preguntas sobre conceptos como tamizado, flotación o leyes de mineral, siempre en turco, lo que lo hace útil como herramienta de estudio en un contexto donde el modelo base tiende a responder en inglés.
- Prototipo de chatbot de dominio para una empresa minera turca: puede integrarse en un espacio de Hugging Face o en una aplicación web vía WebGPU para responder consultas internas de personal técnico, con la advertencia de que las respuestas requieren revisión humana.
- Generación de borradores de documentación técnica en turco: el adaptador puede producir explicaciones breves de procedimientos de minería que luego un ingeniero revisa y completa.
- Investigación sobre ajuste fino de bajo rango en dominios técnicos: el repositorio sirve como caso de estudio reproducible de LoRA/QLoRA con un conjunto de datos muy pequeño (83 ejemplos) y métricas de entrenamiento documentadas.
- Evaluación de la deriva de idioma en modelos base: la comparación publicada (1/28 respuestas en turco del base frente a 19/28 del adaptador) es un punto de partida para estudiar cómo un LoRA pequeño cambia el comportamiento lingüístico.
- Despliegue en navegador mediante WebGPU: el paquete WebGPU y el GGUF LoRA F32 permiten ejecutar el modelo en el navegador con llama.cpp y el modelo base cuantizado Q4_K_M, útil para demos interactivas sin servidor.
- Integración en pipelines de llama.cpp: el adaptador GGUF LoRA se carga con `--lora` sobre el modelo base cuantizado, lo que permite añadir el ajuste de dominio a un despliegue local existente sin reentrenar.

## Benchmarks y rendimiento

El autor publica una comparación cualitativa entre el modelo base y el adaptador sobre 28 preguntas (12 sondas de idioma y dominio, 8 preguntas generales y 8 preguntas de seguridad), ninguna presente en los datos de entrenamiento, con el mismo prompt, tokenizador y precisión, muestreo desactivado y máximo de 200 tokens nuevos.

| Medición | Bilge-9B-base | Maden Atlasi v1 |
|---|---:|---:|
| Respuestas reconocidas como turco | 1/28 | 19/28 |
| Longitud media de respuesta | 798 caracteres | 172 caracteres |

El autor señala que estas cifras miden el idioma de la respuesta, no su corrección. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,8 GB en el repositorio; los pesos del modelo base Bilge-9B-base (9B parámetros) deben descargarse aparte.
- Para inferencia en Transformers/PEFT con el base en bfloat16 se requiere aproximadamente 18-20 GB de VRAM (9B × 2 bytes más overhead), por lo que encaja en una A100 40GB, H100 o una RTX 4090 de 24 GB con margen ajustado.
- Con el base cuantizado Q4_K_M (usado en el ejemplo GGUF), el requisito baja a unos 5-6 GB de VRAM, lo que permite ejecutarlo en GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores.
- Opciones de despliegue documentadas: Transformers + PEFT + Accelerate + PyTorch (safetensors) y llama.cpp con `--lora` sobre un GGUF del base (el ejemplo usa Orkhon-Bilge-9B-base-Q4_K_M.gguf).
- También existe un paquete WebGPU para ejecución en navegador y un Hugging Face Space.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maden Atlasi v1 (adaptador) | 47,2M entrenables sobre base 9B | No disponible | Turco | bilge-community-1.0 | Hugging Face, GGUF LoRA, WebGPU |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | No disponible | No disponible en la información | Hugging Face |
| OrkhonAI/Orkhon-Bilge-9B-base-GGUF | 9B (cuantizado Q4_K_M) | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con modelos de dominio minero en turco, ya que no se han identificado alternativas equivalentes.

## Limitaciones y advertencias

- Precisión técnica no verificada de forma independiente; el autor recomienda no basar decisiones de seguridad en mina, ventilación, sostenimiento o producción en las salidas del modelo.
- Las respuestas de cálculo se truncan con frecuencia (ejemplo citado: "Numunenin hacmi π × (12,5)² /").
- Algunas respuestas empiezan con un "Hayır" innecesario.
- El modelo puede equivocarse en conceptos básicos: en una prueba en navegador respondió erróneamente que la flotación no enriquece el mineral.
- Las respuestas son mucho más cortas que las del base (172 frente a 798 caracteres de media), lo que puede indicar respuestas incompletas.
- El conjunto de entrenamiento es muy pequeño (83 ejemplos) y la revisión de dominio de los candidatos sigue en curso.
- No hay evaluación independiente por expertos.
- El adaptador está entrenado solo para turco; no se documenta comportamiento en otros idiomas.
- La licencia bilge-community-1.0 (etiquetada como "other") impone restricciones que deben consultarse en el enlace de licencia antes de cualquier uso comercial.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlos por separado y respetar su licencia.
- La conversión a GGUF verificó que los bytes de 504 matrices coinciden con el adaptador original, pero el autor advierte de que esto no garantiza las mismas respuestas con un base cuantizado.
- El prompt de ejemplo no incluye controles de idioma, identidad ni numéricos de la aplicación; el autor indica que el ejemplo genera texto crudo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TUSTResearcher/Maden-Atlasi
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Revisión fija del base: https://huggingface.co/BILGEM-AI/Bilge-9B-base/tree/80a1afcddd45b33cebad7924d3233316d33dde88
- Licencia Bilge: https://bilge.gov.tr/license
- Demo en navegador: https://kilickursat.github.io/Bilge-Maden/
- Paquete WebGPU: https://huggingface.co/TUSTResearcher/Maden-Atlasi-WebGPU
- Hugging Face Space: https://huggingface.co/spaces/TUSTResearcher/Maden-Atlasi
- GGUF base Q4_K_M de OrkhonAI: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF/blob/1d401ad369f8e29086590246c175fc41a1d8557f/Orkhon-Bilge-9B-base-Q4_K_M.gguf

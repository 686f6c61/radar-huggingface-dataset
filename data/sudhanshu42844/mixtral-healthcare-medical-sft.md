# sudhanshu42844/mixtral-healthcare-medical-sft

## Resumen

MedSparse Healthcare LLM es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) disperso, desarrollado por el usuario sudhanshu42844 como un proyecto de investigación independiente. No contiene pesos de los modelos oficiales de Mistral AI ni de Mixtral; se trata de una arquitectura propia inspirada en Mixtral, entrenada desde inicialización aleatoria sobre documentos del dominio sanitario y posteriormente sometida a un ajuste supervisado (SFT) de parámetros completos con datos médicos de instrucciones. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado exclusivamente para inglés.

Con 38.779.008 parámetros totales, 4 capas transformer, dimensión oculta de 384 y 4 expertos dispersos con enrutamiento top-2 por token, se trata de un modelo de escala muy reducida, orientado a la experimentación técnica más que a la producción. Su relevancia actual reside en la demostración de linaje de checkpoints (preentrenamiento desde cero y SFT posterior) y en la especialización MoE dentro de un dominio concreto, no en su capacidad clínica.

La model card es explícita: el modelo es solo para investigación y no es apto para decisiones clínicas, diagnóstico, tratamiento, triaje de pacientes ni dosificación de medicamentos. No es un checkpoint compatible con `AutoModelForCausalLM` de Transformers, sino que requiere el paquete propio del proyecto (`mixtral_lab.MixtralLM`) y el script `load_model.py` incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso (inspirada en Mixtral), implementación propia en PyTorch |
| Parametros totales | 38.779.008 |
| Parametros activos | 4 expertos por bloque, top-2 por token (parámetros activos exactos no disponibles) |
| Longitud de contexto | 2048 tokens configurados (no validado clínicamente a esa longitud); SFT entrenado con secuencias de 128 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con 4 capas, dimensión oculta de 384, 6 cabezas de consulta y 2 cabezas KV (atención con consultas agrupadas), y un bloque MoE disperso con 4 expertos por capa y enrutamiento top-2 por token. La dimensión intermedia de cada experto es 768. La longitud máxima de posición configurada es de 2048 tokens, aunque el SFT se realizó con secuencias de 128 tokens, por lo que la capacidad de contexto largo no está demostrada.

El entrenamiento se articula en dos etapas. La primera consistió en entrenar desde inicialización aleatoria sobre documentos del dominio sanitario (checkpoint `medsparse-healthcare-pretrained-from-scratch`). La segunda etapa, correspondiente a este checkpoint, es un ajuste supervisado de parámetros completos (sin LoRA ni QLoRA, sin pesos congelados) que actualiza embeddings, proyecciones de atención, routers, expertos, layer norms y la cabeza LM. Se inicializa un optimizador AdamW nuevo, con tasa de aprendizaje objetivo de 2e-5, warmup de 100 pasos, evaluación cada 200 pasos y guardado cada 500 pasos; el checkpoint exportado contiene 2000 pasos de optimizador, que es el objetivo configurado. Los datos de SFT provienen de `FreedomIntelligence/medical-o1-reasoning-SFT` (configuración en inglés), usando los campos `Question` y `Response`; el campo `Complex_CoT` no se emplea como objetivo de completación. El formato de muestra usa secciones `### System:`, `### User:` y `### Assistant:`, con pérdida solo sobre la completación (los tokens de sistema y usuario se enmascaran con -100). Se añade además un objetivo de balanceo de carga de expertos. La partición por hash de pregunta proporciona una validación retenida, aunque la card advierte que pueden existir duplicados y contaminación de las fuentes originales.

## Capacidades

- Generación de texto causal en inglés, con formato de instrucciones conversacionales (system/user/assistant).
- Razonamiento médico básico dentro del dominio sanitario, derivado del dataset de SFT medical-o1-reasoning.
- Especialización MoE con enrutamiento top-2, que activa solo una fracción de los expertos por token.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial de thinking mode: no disponible (el campo `Complex_CoT` del dataset no se usa como objetivo).
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en ajuste de instrucciones médicas con pesos completos: sirve como caso de estudio reproducible de un pipeline de SFT sobre un modelo MoE de dominio, comparando el checkpoint preentrenado y el ajustado.
- Demostración técnica de linaje de checkpoints: permite ilustrar cómo se inicializa un SFT desde un checkpoint preentrenado propio y se guarda un checkpoint separado con pesos distintos.
- Evaluación offline de modelos de dominio sanitario: adecuado para probar metodologías de evaluación con ejemplos médicos no identificativos y revisados por expertos, sin implicar uso clínico.
- Experimentación con arquitecturas MoE dispersas: su tamaño reducido (38,8 M de parámetros) permite iterar rápidamente sobre enrutamiento, balanceo de carga y especialización de expertos en hardware modesto.
- Docencia y formación en NLP médico: útil para explicar formatos de instrucción con secciones system/user/assistant y enmascaramiento de pérdida solo en la completación.
- Pruebas de inferencia nativa en PyTorch: sirve para validar el paquete `mixtral_lab` y el script `load_model.py` en entornos controlados, sin depender de Transformers.
- Prototipado de pipelines de datos médicos: permite ensayar la partición por hash de preguntas y la detección de duplicados o contaminación en datasets de instrucciones sanitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas de desarrollo (cross-entropy y perplejidad de validación con pérdida solo en completación), que no constituyen medidas de competencia clínica, y declara explícitamente que no se reclama ningún benchmark verificado de seguridad, precisión, robustez, equidad, privacidad o seguridad de medicamentos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 38,8 M de parámetros, los pesos en fp32 ocupan aproximadamente 155 MB y en fp16 unos 78 MB; la VRAM total depende del runtime y del tamaño de lote, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma estándar, ya que no es un checkpoint `AutoModelForCausalLM`; requiere el paquete propio `mixtral_lab` y el script `load_model.py` con PyTorch, safetensors, tokenizers y huggingface_hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (MoE médico de escala reducida entrenado desde cero) con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Modelo solo para investigación: no apto para decisiones clínicas, diagnóstico, tratamiento, triaje de pacientes ni dosificación de medicamentos; su corrección y seguridad médicas no están establecidas.
- Riesgo de alucinación, exceso de confianza, omisiones y respuestas potencialmente dañinas.
- Los datos de SFT pueden contener respuestas sintéticas, razonamientos no respaldados, errores o conocimiento sanitario desactualizado.
- Limitaciones de escala y de longitud de secuencia: el máximo arquitectónico de 2048 tokens no prueba capacidad de contexto largo, y el SFT se entrenó con 128 tokens.
- Idioma limitado al inglés; sin capacidades multilingües demostradas.
- La partición de validación por hash de pregunta no descarta duplicados ni contaminación de las fuentes originales; deben auditarse licencias, privacidad e integridad factual del dataset y de sus fuentes.
- Antes de cualquier uso más allá de investigación, deben verificarse benchmarks clínicos revisados por humanos, manejo de incertidumbre, prompting adversarial, fuga de PHI y riesgos de memorización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia card desaconseja cualquier uso clínico o que implique aprobación regulatoria; el uso comercial fuera de investigación queda bajo responsabilidad del usuario.
- No es un checkpoint estándar de Transformers: requiere el paquete `mixtral_lab` y `load_model.py`; no funciona con `AutoModelForCausalLM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/mixtral-healthcare-medical-sft
- Modelo base (Stage 1): https://huggingface.co/sudhanshu42844/medsparse-healthcare-pretrained-from-scratch
- Repositorio del proyecto: https://github.com/su394611-del/MedSparse-Healthcare-LLM-From-Scratch
- Dataset de SFT: https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT

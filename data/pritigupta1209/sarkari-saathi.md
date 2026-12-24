# Pritigupta1209/sarkari-saathi

## Resumen

Sarkari Saathi es un modelo de lenguaje pequeno ajustado (fine-tuned) para responder preguntas sobre planes de ayuda gubernamental de la India en Hinglish, el registro informal que combina hindi e ingles y que se usa habitualmente en WhatsApp. Lo desarrolla Pritigupta1209 en el marco del Adaptive Intelligence Challenge (tema "Build, Customize & Release Your Model") sobre la plataforma Adaption.

El modelo se construye a partir de Qwen3.5 4B mediante LoRA (rank 16, alpha 32) y se entrena con un conjunto sintetico de 19.961 ejemplos generados a partir de 193 pares semilla. Cubre 12 planes centrales indios (PM-KISAN, Ayushman Bharat/PM-JAY, PMUY, SSY, APY, PMJDY, Mudra, PMSBY, PMJJBY, PMAY-G, PM Vishwakarma y PM SVANidhi) y responde con una estructura fija: elegibilidad, beneficio, documentos y como solicitarlo, ademas de avisos antifraude.

Su relevancia radica en que aborda un problema real de acceso a informacion (planes de bienestar con portales en su mayoria en ingles) con un modelo ligero que podria desplegarse en bots de WhatsApp o en telefono, reduciendo la dependencia de intermediarios y evitando alucinaciones sobre importes o URLs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen3.5 4B) con adaptadores LoRA |
| Parametros totales | No disponible (modelo base declarado: 4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) e ingles (en), con Hinglish como registro principal |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 4B y se ajusta mediante LoRA con rank 16, alpha 32, aplicados a todas las proyecciones de atencion y MLP. El entrenamiento se realizo con "Tiny AutoScientist" (bajo 10B de parametros) en la plataforma Adaption, que busco la configuracion con mayor tasa de victoria frente al modelo base.

El conjunto de datos comenzo con 193 pares prompt/completion escritos a mano en Hinglish sobre 12 planes centrales, incluyendo ejemplos de emparejamiento por perfil y de prevencion de fraude. Posteriormente se expandio con recetas de Adaption (Prompt Deduplication, Prompt Rephrase, Hallucination Mitigation y House Special), un blueprint personalizado que fija el tono en Hinglish, la estructura de respuesta y la prohibicion de inventar importes o URLs, longitud "Detailed", clasificacion de seguridad activada (sexual, acoso, odio, autolesion, violencia) y crecimiento hasta 19.961 filas. No se indica que hubiera RLHF/DPO especifico.

## Capacidades

- Generacion de texto en Hinglish con formato estructurado (Eligibilidad, Beneficio, Documentos, Como aplicar).
- Emparejamiento de perfil: a partir de una descripcion del usuario (edad, ocupacion, situacion) devuelve entre 1 y 4 planes adecuados con una razon breve.
- Avisos antifraude integrados: rechaza fomentar el pago a agentes o compartir OTP y remite a la linea 1930 de ciberseguridad.
- Aviso recurrente de verificacion en el portal oficial o en un CSC.
- Contenido limitado a 12 planes centrales indios; no cubre planes estatales.
- No se declara soporte de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Bot de informacion ciudadana en WhatsApp: el modelo esta disenado para el registro y el formato de WhatsApp, lo que permite respuestas escaneables y lenguaje cercano para usuarios que no dominan el ingles.
- Atencion en ventanilla de CSC (Common Service Centre): el operario puede introducir la situacion del ciudadano y obtener una lista corta de planes con documentacion necesaria antes de derivar al portal oficial.
- Emparejamiento de beneficios en programas de ONG: una entidad puede filtrar rapidamente solicitantes describiendo su perfil y priorizar los planes en los que encajan.
- Deteccion y prevencion de estafas: gracias a los avisos integrados, el modelo responde a preguntas sobre intermediarios y OTP con advertencias y la linea 1930.
- Formacion de agentes comunitarios: uso como apoyo para explicar planes en hindi/ingles hibrido, con la estructura fija de elegibilidad y beneficios.
- Asistencia en centros de llamadas publicos: un modelo de 4B puede alojarse de forma economica y servir como primera capa de triaje antes de escalar a un agente humano.
- Guia para emprendedores: por ejemplo, recomendar la categoria Kishore de Mudra para necesidades de capital circulante con los documentos pertinentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Calidad del dataset semilla (Adaption score) | 6.0 |
| Calidad del dataset adaptado | 7.1 (+18,3 % relativo) |
| Tamano del dataset | 193 filas semilla -> 19.961 filas adaptadas |
| Win rate de entrenamiento frente al modelo base | No disponible ("to be added after training") |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un modelo base de 4B, la inferencia en bf16 ronda habitualmente ~8-10 GB y en cuantizacion 4-bit ~2-3 GB (estimacion general para 4B, no confirmada en la model card).
- GPU recomendadas: no indicadas; un modelo de 4B cabe en GPUs de consumo como RTX 4090 o RTX 3090 en bf16, y en GPUs de 6-8 GB con cuantizacion 4-bit.
- Despliegue: no se especifica; no hay pesos en GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- El autor destaca que el modelo es lo bastante pequeno para ejecutarse en un bot de WhatsApp o sin conexion en un telefono.

## Comparativa con modelos similares

No se han incluido modelos comparables en la informacion disponible. Como referencia de base, el propio modelo cita a Qwen3.5 4B, con el que se compara mediante win rate, pero el resultado no esta publicado.

## Limitaciones y advertencias

- Las reglas de los planes cambian con el tiempo; el modelo recomienda verificar en el portal oficial, pero puede quedar desactualizado.
- No es asesoramiento legal ni financiero.
- Solo cubre planes centrales indios; no cubre planes estatales.
- Riesgo de alucinacion sobre importes, URLs o requisitos, mitigado con instrucciones en el dataset pero no garantizado.
- Win rate de entrenamiento frente al modelo base sin publicar; no hay evidencia cuantitativa de mejora.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.5) impone sus propias condiciones; conviene verificar.
- No se declaran tipos de cuantizacion ni formatos de pesos disponibles; los 0 descargas y 1 like sugieren un modelo recien publicado y poco validado.
- No se documenta longitud de contexto; puede limitar conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pritigupta1209/sarkari-saathi
- Dataset adaptado en Kaggle: https://www.kaggle.com/datasets/pritigupta123/adaption-hindi-govt-scheme-qa
- Portal oficial de Mudra (citado por el autor): https://mudra.org.in
- Portal Jansamarth (citado por el autor): https://jansamarth.in

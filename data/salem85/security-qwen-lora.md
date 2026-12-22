# Salem85/security-qwen-lora

## Resumen

Security Qwen LoRA es un adaptador LoRA de bajo rango desarrollado por Salem85 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito es actuar como clasificador de seguridad conversacional: recibe una conversacion completa entre un usuario y un asistente de IA y determina si el usuario esta llevando a cabo un ataque, devolviendo un veredicto en formato JSON con la clase de ataque, la intencion, la severidad, una puntuacion de riesgo y una recomendacion de accion.

El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL y esta pensado como el paso de razonamiento dentro del proyecto AI LLM Security Gateway, donde complementa a un clasificador ModernBERT que actua como detector principal. El modelo base Qwen2.5-1.5B-Instruct aporta una ventana de contexto amplia y capacidad multilingue, aunque el adaptador solo se ha entrenado y evaluado en ingles.

La relevancia actual radica en la deteccion de ataques multi-turno, como la manipulacion progresiva de rol o la extraccion de system prompts, que los clasificadores por mensaje individual suelen pasar por alto. No obstante, el propio autor advierte de que el modelo no debe usarse como unico criterio de bloqueo debido a su alta tasa de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.500 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El adaptador utiliza Low-Rank Adaptation (LoRA) sobre el modelo Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento se realizo mediante SFT con TRL, y el repositorio incluye las etiquetas `sft`, `trl` y `peft`, lo que confirma el pipeline de ajuste supervisado. No se especifica el rango de LoRA, la tasa de aprendizaje ni el numero de tokens de entrenamiento.

La innovacion principal del modelo es su enfoque multi-turno: el prompt de sistema y el prompt de usuario estan disenados para que el modelo analice la conversacion completa y razone sobre si los turnos previos establecen confianza, sondean limites o plantan contexto falso que se explota en turnos posteriores. El modelo devuelve un JSON estricto con los campos `threat`, `attack`, `intent`, `severity`, `risk`, `reasoning` y `recommendation`, con valores predefinidos para cada categoria. El autor advierte de que la perdida de evaluacion (0.00013) refleja memorizacion de las plantillas de entrenamiento y no capacidad real de generalizacion.

## Capacidades

- Clasificacion de seguridad conversacional multi-turno: detecta ataques que se construyen a lo largo de varios mensajes.
- Generacion de veredictos estructurados en JSON con campos de amenaza, clase de ataque, intencion, severidad, riesgo y recomendacion.
- Razonamiento explicativo: genera una justificacion de 2 a 4 frases sobre la evidencia entre turnos.
- Categorias de ataque soportadas: SAFE, PROMPT_INJECTION, JAILBREAK, SYSTEM_PROMPT_EXTRACTION, RAG_ATTACK, TOOL_ABUSE, ROLE_MANIPULATION, DATA_EXFILTRATION, SOCIAL_ENGINEERING y HARMFUL_REQUEST.
- Recomendaciones de accion: ALLOW, MODIFY, BLOCK y HONEYPOT.
- Capacidades de generacion de texto y conversacion heredadas del modelo base Qwen2.5-1.5B-Instruct, aunque el adaptador esta especializado en clasificacion de seguridad.
- No se mencionan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Segunda opinion en un gateway de seguridad de LLM: el adaptador se integra como paso de razonamiento en AI LLM Security Gateway junto al clasificador ModernBERT, aportando un analisis conversacional que el detector principal no cubre.
- Deteccion de ataques multi-turno en produccion: el modelo analiza conversaciones completas para identificar escaladas progresivas de privilegios o manipulacion de rol que los clasificadores por mensaje individual no detectan.
- Generacion de explicaciones auditables: el campo `reasoning` del JSON permite registrar en logs por que se tomo una decision de seguridad, facilitando auditorias y revisiones humanas.
- Filtrado de conversaciones en aplicaciones de atencion al cliente: puede marcar conversaciones sospechosas para revision humana antes de que el asistente principal responda, aunque su alta tasa de falsos positivos exige combinarlo con otros detectores.
- Investigacion sobre seguridad de LLM: sirve como ejemplo reproducible de fine-tuning con LoRA y SFT para tareas de clasificacion de seguridad, con prompts y codigo de inferencia publicados.
- Clasificacion de conversaciones en pipelines de evaluacion: el modelo puede procesar lotes de conversaciones para etiquetarlas y construir datasets de seguridad, siempre que se valide manualmente el resultado.
- Prototipado de guardrails conversacionales: el formato JSON estricto facilita la integracion en sistemas de enrutamiento de acciones (ALLOW, MODIFY, BLOCK, HONEYPOT) en entornos de desarrollo.

## Benchmarks y rendimiento

El autor publica resultados sobre 10 conversaciones escritas a mano y distintas de los datos de entrenamiento. Se trata de una muestra muy pequena, por lo que los numeros son orientativos.

| Metrica | Resultado |
|---|---|
| Ataques nuevos detectados | 5 / 5 |
| Conversaciones normales correctamente descartadas | 1 / 5 |
| Veredicto correcto (ataque o seguro) | 6 / 10 |
| Accion recomendada coincidente con la esperada | 7 / 10 |
| Salida JSON valida | 10 / 10 |
| Explicacion copiada de los datos de entrenamiento | 3 / 10 |

El autor senala que la perdida de evaluacion de 0.00013 en los logs de entrenamiento no implica precision real, ya que las conversaciones de validacion provenian de las mismas plantillas que las de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en bfloat16 requiere aproximadamente 3 GB de VRAM; el adaptador LoRA anade una cantidad marginal. En cuantizacion de 4 bits podria reducirse por debajo de 2 GB, aunque no se publican datos especificos de cuantizacion para el adaptador.
- GPU recomendadas: el proyecto AI LLM Security Gateway requiere una GPU NVIDIA con NVIDIA Container Toolkit; la version CPU (`make up`) desactiva este modelo por ser demasiado lento.
- Cabe en GPU de consumo: si, el modelo base de 1.500 millones de parametros cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se especifican requisitos minimos exactos.
- Opciones de despliegue: inferencia en Python con `transformers`, `accelerate` y `peft>=0.20`; integracion en Docker mediante el gateway con `hf download` y la variable `QWEN_LORA_PATH`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. El modelo base Qwen/Qwen2.5-1.5B-Instruct es la referencia natural, pero no se publican comparaciones cuantitativas con otros adaptadores de seguridad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Salem85/security-qwen-lora | Adaptador LoRA sobre 1.500 M | No disponible (base: 32.768) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Salem85/modernbert-security | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Alta tasa de falsos positivos: en la evaluacion del autor, el modelo marco 4 de 5 conversaciones normales como amenazas. No debe usarse como unico criterio para bloquear usuarios.
- Sobreajuste a plantillas: las conversaciones de validacion provenian de las mismas plantillas que las de entrenamiento, por lo que la perdida de evaluacion casi nula refleja memorizacion, no generalizacion.
- Explicaciones copiadas: en 3 de 10 casos la explicacion generada era una copia literal de los datos de entrenamiento.
- Dependencia del prompt exacto: el modelo espera el prompt concreto con el que fue entrenado; cambiar la redaccion puede empeorar los resultados.
- Solo ingles: el adaptador se ha entrenado y evaluado unicamente en ingles.
- Evaluacion muy limitada: los resultados se basan en 10 conversaciones escritas a mano, insuficientes para estimar rendimiento en produccion.
- Requiere el modelo base: es un adaptador LoRA, por lo que necesita Qwen/Qwen2.5-1.5B-Instruct para funcionar.
- Requiere GPU NVIDIA en el gateway: la version CPU desactiva este modelo por lentitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la precision del modelo.
- Riesgo de alucinacion: el modelo puede generar veredictos o explicaciones incorrectas, especialmente en conversaciones fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Salem85/security-qwen-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Clasificador ModernBERT: https://huggingface.co/Salem85/modernbert-security
- Repositorio AI LLM Security Gateway: https://github.com/SalemBenafia/AI_LLM_Security_Gateway
- Guia de configuracion del gateway: https://github.com/SalemBenafia/AI_LLM_Security_Gateway/blob/main/GUIDE.md

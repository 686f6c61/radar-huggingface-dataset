# SUBEAN7/Llama-3-Ko-8B-FinAI-Advisor-LoRA

## Resumen

Llama-3-Ko-8B-FinAI-Advisor-LoRA es un adaptador LoRA para el modelo base coreano beomi/Llama-3-Open-Ko-8B, desarrollado por el usuario SUBEAN7 y orientado a la generacion de recomendaciones financieras personalizadas en coreano. El modelo resuelve el problema de producir asesoramiento financiero explicable y estructurado a partir de perfiles de cliente (edad, ingresos, ocupacion, tolerancia al riesgo, objetivos), generando una cadena de razonamiento que separa analisis del cliente, perfil de inversion, justificacion y recomendacion final.

Se trata de un adaptador PEFT de rango 16 (alpha 32) entrenado con QLoRA en 4 bits NF4 sobre un total de 8.000 muestras del dataset de productos financieros y caracteristicas del consumidor del proyecto AI Hub de Corea (6.400 de valores y 1.600 de seguros). El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que su uso requiere cargar el base de 8.000 millones de parametros.

Su relevancia es acotada pero concreta: demuestra un pipeline completo de adaptacion de un LLM coreano a un dominio vertical regulado (finanzas y seguros) combinando SFT con instrucciones y una capa RAG basada en FAISS sobre 335.506 registros de clientes. Es un artefacto de investigacion, no un producto listo para produccion, y su model card lo restringe explicitamente a fines educativos y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador es de rango 16; el base beomi/Llama-3-Open-Ko-8B tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento uso secuencias de 2.048 tokens) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador es compatible con las cuantizaciones del modelo base (no especificadas) |
| Idiomas soportados | Coreano (ko) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre beomi/Llama-3-Open-Ko-8B, un Llama 3 de 8.000 millones de parametros adaptado al coreano. El ajuste se realizo mediante QLoRA con cuantizacion 4-bit NF4, rango LoRA r=16 y alpha=32, durante 2 epocas, con learning rate 2e-4, batch size 1 y longitud maxima de secuencia de 2.048 tokens, sobre una NVIDIA A100 y con el stack Transformers + PEFT. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla del recuento de muestras.

Los datos provienen del dataset etiquetado de productos financieros, servicios y caracteristicas del consumidor de AI Hub (Corea), con 8.000 muestras en total (6.400 de valores y 1.600 de seguros). La transformacion convierte consultas estructuradas en formato de instrucciones SFT con una plantilla Llama 3 que impone una estructura de razonamiento fija: analisis del cliente, perfil de inversion, justificacion de la recomendacion y respuesta final. No se menciona RLHF ni DPO, solo SFT supervisado. La capa RAG (FAISS sobre 335.506 registros de clientes y una base vectorial de productos) se describe como implementada en el sistema, no como parte de los pesos del adaptador.

## Capacidades

- Generacion de recomendaciones financieras personalizadas a partir de perfiles de cliente (edad, genero, nivel de ingresos, ocupacion, scoring crediticio, preferencia de riesgo, productos existentes y objetivos).
- Razonamiento explicable estructurado en cuatro fases: analisis del cliente, analisis del perfil de inversion, justificacion de la recomendacion y recomendacion final.
- Cobertura de dominios de seguros y valores, incluyendo planificacion de jubilacion, planificacion de ahorro e inversion.
- Generacion de texto conversacional en coreano con plantilla de chat tipo Llama 3 (etiquetas INST).
- Integracion con un pipeline RAG externo: recuperacion semantica de clientes similares y de productos mediante FAISS.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido mas alla de la estructura fija de respuesta.

## Casos de uso

- Investigacion en NLP financiero coreano: servir como punto de partida reproducible para estudiar adaptacion LoRA de LLMs a dominios regulados con datos etiquetados de AI Hub.
- Prototipado de chatbots de recomendacion de seguros: el modelo genera justificaciones estructuradas que un equipo de producto puede evaluar antes de invertir en un sistema completo.
- Experimentos de RAG en finanzas: combinado con la base vectorial de 335.506 clientes descrita en la model card, permite medir como la recuperacion de perfiles similares mejora la calidad de las recomendaciones.
- Generacion de borradores de asesoria para revision humana: el modelo produce un texto con secciones separadas (analisis, justificacion, recomendacion) que un asesor cualificado puede validar y corregir.
- Evaluacion de sesgos en recomendacion financiera: al condicionar por edad, genero, ingresos u ocupacion, permite auditar si el modelo reproduce patrones discriminatorios en las recomendaciones.
- Educacion y formacion de asesores: generar ejemplos sinteticos de consultas y respuestas razonadas para materiales docentes, siempre con supervision experta.
- Pruebas de concepto de asistentes de planificacion de jubilacion o ahorro en coreano, midiendo la coherencia de la estructura de respuesta frente a modelos genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB; el coste real de inferencia lo determina el modelo base de 8.000 millones de parametros.
- VRAM estimada para el base: aproximadamente 16 GB en FP16/BF16, en torno a 5-6 GB en cuantizacion 4-bit (GGUF o NF4), y alrededor de 10-12 GB en 8-bit.
- GPU recomendadas: A100 (la usada en entrenamiento), H100 o L40S para despliegue en FP16; RTX 4090 o RTX 3090 para FP16 con margen; RTX 4070 Ti / 4080 para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4-bit, y en 16 GB o mas en FP16.
- Opciones de despliegue: vLLM o TGI para servir el base con el adaptador cargado (soporte de adaptadores LoRA); llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; Transformers + PEFT para experimentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Ko-8B-FinAI-Advisor-LoRA | 8B (base) + LoRA r=16 | No disponible | Asesoria financiera coreana con RAG | llama3 | Hugging Face (adaptador) |
| beomi/Llama-3-Open-Ko-8B | 8B | 8K (tipico en Llama 3 8B) | LLM general coreano | llama3 | Hugging Face |
| Modelos financieros en coreano de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables equivalentes en la informacion proporcionada, por lo que la comparacion se limita al modelo base y a la categoria.

## Limitaciones y advertencias

- Las recomendaciones se generan a partir de datos historicos de entrenamiento; productos financieros y regulaciones cambian con el tiempo y el modelo no se actualiza.
- Riesgo de alucinacion en nombres de productos, rentabilidades y caracteristicas fiscales; el ejemplo de la model card ya incluye referencias ofuscadas ("OOOOOO OO") que sugieren productos no verificables.
- Sesgos potenciales al condicionar por edad, genero, ingresos, ocupacion o scoring crediticio, sin documentacion de auditoria de equidad.
- Solo soporta coreano; no se ha validado su comportamiento en otros idiomas.
- La licencia llama3 impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- La model card prohibe explicitamente su uso como asesoria financiera real, garantia de inversion o servicio financiero en produccion sin revision humana.
- El repositorio contiene solo el adaptador; requiere descargar el modelo base y respetar su licencia.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas.
- El pipeline RAG descrito (FAISS, 335.506 clientes) no forma parte de los pesos y debe replicarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/SUBEAN7/Llama-3-Ko-8B-FinAI-Advisor-LoRA
- Modelo base: https://huggingface.co/beomi/Llama-3-Open-Ko-8B
- Dataset AI Hub (productos financieros y caracteristicas del consumidor): no disponible enlace directo en la informacion proporcionada

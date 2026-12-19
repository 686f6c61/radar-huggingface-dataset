# theden7/haqdaar-4b

## Resumen

Haqdaar-4B es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por theden7 (Rochit Lenin) para el HackCulture x Adaption Adaptive Intelligence Challenge en diciembre de 2026. Su propósito es leer la descripción en lenguaje natural de la situación vital de una persona y determinar a qué esquemas de bienestar social centrales de la India es elegible, explicando el motivo de cada decisión y los documentos necesarios para solicitarlos.

El modelo cubre 11 esquemas: PM-KISAN, PMSBY, PMJJBY, APY, PM-SYM, PMMVY, IGNOAPS, IGNWPS, PMUY, SSY y Ayushman Bharat PM-JAY (solo para la expansión de 70 años o más). La elección de un modelo de 4B parámetros responde a un requisito de despliegue en hardware modesto: portátiles o PCs de Centros de Servicio Común (CSC), de modo que los datos personales de los ciudadanos no abandonen la máquina local.

La relevancia actual del proyecto radica en su enfoque de verificación por motor de reglas: todas las etiquetas del dataset SchemeBench-IN provienen de un motor de reglas construido a partir de las páginas oficiales de los esquemas, lo que permite auditar las respuestas del modelo contra criterios objetivos. El adaptador ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA tiene r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (entrenado en ingles; expansion a hindi y tamil en preparacion, sin medir) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Haqdaar-4B es un adaptador LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizó con la plataforma Adaption (AutoScientist), que ejecutó una búsqueda de SFT con LoRA durante 3 épocas, learning rate 1e-4 con decaimiento coseno y warmup del 8%. El adaptador final alcanzó una pérdida de evaluación de 0,020.

Los datos de entrenamiento consisten en 1.500 pares de prompt y completion en inglés extraídos del split de entrenamiento de SchemeBench-IN, un dataset cuyas etiquetas provienen de un motor de reglas escrito a partir de las páginas oficiales de los esquemas del Gobierno de la India (myScheme). AutoScientist ejecutó 2 iteraciones y seleccionó la mejor según la tasa de victoria frente al modelo base, que alcanzó un 77,65%. De forma separada, Adaption Adaptive Data se utilizó para construir una expansión en hindi y tamil alineada con el Blueprint, aunque la calidad de estos idiomas aún no se ha medido.

Una innovación destacable es el formato de salida estructurado: el modelo produce un bloque JSON con las claves `eligible` (lista de esquemas elegibles) y `not_eligible` (mapa de esquema a motivo de no elegibilidad), seguido de explicación en lenguaje natural, documentos a llevar y referencia al portal oficial o CSC más cercano. Esto permite que la respuesta sea verificable por máquina y auditable por una persona.

## Capacidades

- Generación de texto conversacional en inglés orientada a evaluación de elegibilidad de esquemas de bienestar social.
- Salida estructurada en JSON con conjuntos de esquemas elegibles y no elegibles, con motivos por esquema.
- Explicación en lenguaje natural de la decisión, documentos requeridos y referencia al portal oficial o CSC.
- Razonamiento sobre criterios de elegibilidad de 11 esquemas centrales indios: PM-KISAN, PMSBY, PMJJBY, APY, PM-SYM, PMMVY, IGNOAPS, IGNWPS, PMUY, SSY y Ayushman Bharat PM-JAY (70+).
- Capacidad de distinguir entre elegibilidad y no elegibilidad, indicando la razón de exclusión.
- Soporte de modo thinking desactivado en la generación (el autor indica greedy decoding, thinking off).
- No dispone de capacidades de visión, audio, tool calling ni agentes multi-paso documentadas.

## Casos de uso

- Atención al ciudadano en Centros de Servicio Común (CSC): el modelo puede ejecutarse en el PC del CSC para que un operador introduzca la descripción de la situación del ciudadano y obtenga la lista de esquemas elegibles, los motivos y los documentos requeridos, sin que los datos salgan de la máquina.
- Asistente de ventanilla en oficinas de bienestar social: permite a funcionarios verificar rápidamente la elegibilidad de un solicitante frente a los 11 esquemas centrales y justificar la decisión con el bloque JSON auditable.
- Aplicación móvil offline de orientación: al ser un adaptador de 0,1 GB sobre un modelo de 4B, puede integrarse en una app que funcione sin conexión y que muestre al ciudadano qué esquemas le corresponden y qué documentos debe llevar.
- Auditoría de decisiones automatizadas: el bloque JSON con `eligible` y `not_eligible` permite que un sistema registre y revise las decisiones del modelo contra el motor de reglas oficial, facilitando la trazabilidad.
- Formación de trabajadores sociales: el modelo puede generar explicaciones en lenguaje natural de por qué una persona no cumple un criterio, útil como material didáctico para agentes de campo.
- Prototipado de asistentes de elegibilidad para ONG: organizaciones que trabajan con poblaciones rurales pueden desplegar el modelo en portátiles para orientar a beneficiarios sobre esquemas centrales antes de derivarlos a la oficina correspondiente.
- Investigación sobre evaluación de modelos en dominios de reglas: SchemeBench-IN y el adaptador sirven como banco de pruebas para medir la fidelidad de modelos pequeños a reglas administrativas explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación sobre los 300 perfiles reservados de SchemeBench-IN está en curso y que las cifras se añadirán. El único dato de rendimiento reportado es la tasa de victoria del 77,65% frente al modelo base durante la selección de hiperparámetros por AutoScientist, y una pérdida de evaluación final de 0,020.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, la inferencia requiere cargar el modelo base Qwen/Qwen3.5-4B, cuyo consumo depende de la cuantización elegida (no especificada).
- GPU recomendadas: no disponible. El autor indica que el objetivo es ejecutarlo en un portátil o en el PC de un Centro de Servicio Común, lo que sugiere hardware de consumo.
- Cabe en GPU de consumo: sí, según la afirmación del autor de que un modelo de 4B es lo bastante pequeño para un portátil o PC de CSC; no se especifican modelos concretos de GPU.
- Opciones de despliegue: PEFT + Transformers (ejemplo de código en la model card con `PeftModel.from_pretrained` y `AutoModelForCausalLM`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (asistentes de elegibilidad de esquemas de bienestar social) ni resultados de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es una herramienta de orientación, no asesoramiento legal: nunca garantiza la aprobación de un esquema, ya que la decisión final corresponde al departamento competente.
- Solo cubre esquemas centrales; no incluye complementos estatales. PM-JAY se decide únicamente para la expansión de personas de 70 años o más.
- Entrenado con perfiles sintéticos en inglés. La calidad en hindi y tamil no se ha medido todavía, aunque se construyó una expansión de datos en esos idiomas.
- Si falta un dato en el mensaje del usuario, el modelo asume que no aplica; un asistente real debería formular preguntas de seguimiento.
- Riesgo de alucinación en criterios de elegibilidad no cubiertos por el motor de reglas o en descripciones de documentos.
- El modelo nunca debe solicitar números de Aadhaar, datos bancarios ni OTP, y el despliegue debería bloquear cualquier petición de ese tipo.
- Sesgos conocidos: no disponibles de forma explícita; al entrenarse con perfiles sintéticos, puede no reflejar la variabilidad real de situaciones de los ciudadanos.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B también es Apache-2.0 según la atribución de la model card.
- La evaluación completa sobre los 300 perfiles reservados está pendiente, por lo que no hay métricas de precisión publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theden7/haqdaar-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SchemeBench-IN: https://huggingface.co/datasets/theden7/schemebench-in
- Código y datos en Kaggle: https://www.kaggle.com/datasets/rochitlen/schemebench-in
- Portal oficial myScheme (Gobierno de la India): https://www.myscheme.gov.in
- Plataforma Adaption: https://adaptionlabs.ai

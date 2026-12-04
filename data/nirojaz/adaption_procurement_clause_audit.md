# nirojaz/adaption_procurement_clause_audit

## Resumen

`adaption_procurement_clause_audit` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Base, publicado por el usuario nirojaz en Hugging Face. Su proposito declarado es la auditoria de clausulas en documentacion de compras (procurement), un dominio que combina contenido legal y corporativo. No es un modelo completo, sino un conjunto de pesos de adaptacion de 0,3 GB que debe cargarse junto al modelo base de 4 mil millones de parametros.

El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma Adaption (AutoScientist), usando un dataset de 803 filas con distribucion declarada de un 61% legal y un 40% corporativo-empresarial (las cifras suman mas de 100, probablemente por solapamiento de etiquetas). El resultado es un ajuste de dominio estrecho, orientado a tareas de revision y clasificacion de clausulas contractuales en ingles.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de adaptacion de un modelo Qwen3 pequeno a un vertical legal; por otro, sirve como ejemplo de las limitaciones de los adaptadores LoRA de dominio muy especifico, con evaluacion publicada minima (un unico win rate del 45% frente al modelo base en el dominio legal) y sin benchmarks estandar. La licencia es "other", lo que exige revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=32); tamano del repo 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de 4B parametros. La adaptacion es un LoRA con rango 32, alpha 64 y dropout 0,05, aplicado a los modulos `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. El entrenamiento es SFT con formato de datos tipo chat, 6 epochs, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs` desactivado (solo se calcula la perdida sobre las respuestas). Se realizaron 5 evaluaciones durante el entrenamiento.

El dataset de entrenamiento consta de 803 filas adaptadas, con distribucion declarada de un 61% legal y un 40% corporate-business. No se especifica el numero de tokens, la composicion exacta del corpus, ni si hubo etapas de RLHF o DPO posteriores. La innovacion tecnica es limitada: se trata de un ajuste supervisado estandar con hiperparametros razonables para un dominio estrecho, sin tecnicas especiales de decodificacion, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto en ingles orientada a revision y auditoria de clausulas de compras.
- Clasificacion y analisis de contenido legal y corporativo dentro del dominio de entrenamiento.
- Formato de conversacion multi-turno (chat) heredado del pipeline del modelo base.
- Razonamiento basico y generacion de texto general, limitado por el tamano del base (4B).
- Soporte de tool calling / function calling: no disponible de forma especifica en este adaptador (depende del base y no se documenta).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Auditoria de clausulas en contratos de compras: el adaptador puede revisar borradores de contratos y senalar clausulas potencialmente problematicas en el dominio legal/corporativo para el que fue entrenado, siempre con revision humana posterior.
- Clasificacion de clausulas por categoria: util para etiquetar automaticamente fragmentos contractuales en un pipeline de gestion documental, aprovechando el ajuste sobre datos legales.
- Extraccion de resumen de obligaciones contractuales: generar resumenes de las obligaciones y riesgos de un contrato de suministro o servicio para revision por el equipo legal.
- Pre-revision en flujos de aprobacion de compras: integrar el adaptador como primer filtro en un flujo interno que marque contratos para revision humana, reduciendo el volumen de documentos que llegan al equipo juridico.
- Asistencia a equipos de procurement: responder preguntas sobre clausulas concretas en ingles dentro de un asistente interno, con contexto limitado al dominio entrenado.
- Prototipado de herramientas legales verticales: servir como base para experimentar con adaptadores LoRA de dominio en entornos de investigacion o pruebas internas antes de invertir en modelos mayores.
- Generacion de borradores de comentarios de auditoria: producir observaciones estructuradas sobre clausulas para que un revisor las valide y edite.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| legal | 45% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el win rate del 45% en el dominio legal frente al modelo base, que indica un rendimiento inferior o cercano al azar en comparacion con el base en esa metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el base Qwen3-4B-Base. En FP16, aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en FP16 (RTX 3060 Ti/4060 Ti y superiores) o 6 GB en cuantizacion.
- Opciones de despliegue: transformers + peft (como muestra la model card, con `merge_and_unload`), vLLM o TGI tras fusionar el adaptador, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_procurement_clause_audit | 4B (base) + LoRA | no disponible | Adaptador LoRA de dominio legal | other | Hugging Face (31 descargas) |
| Qwen/Qwen3-4B-Base | 4B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Adaptadores LoRA legales genericos | variable | variable | Ajuste de dominio | variable | Hugging Face |

No se dispone de datos de rendimiento comparables con alternativas especificas de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El win rate del 45% frente al modelo base en el dominio legal sugiere que el adaptador no supera de forma clara al base; conviene validar antes de usarlo en produccion.
- Dataset de entrenamiento muy pequeno (803 filas), lo que limita la generalizacion fuera del dominio legal/corporativo.
- Solo declarado para ingles; no se garantiza comportamiento en castellano ni otros idiomas.
- Riesgo de alucinacion en contenido legal: el modelo puede generar clausulas o referencias inexistentes; toda salida debe ser revisada por un profesional.
- Licencia "other": es imprescindible revisar los terminos exactos antes de cualquier uso comercial o redistribucion.
- No se documentan sesgos especificos, pero al entrenarse sobre datos legales/corporativos puede heredar sesgos del corpus y del modelo base.
- No hay informacion sobre la longitud de contexto efectiva del adaptador ni sobre su comportamiento en conversaciones largas.
- No se han publicado benchmarks estandar ni evaluaciones independientes; la unica metrica disponible es el win rate interno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirojaz/adaption_procurement_clause_audit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft

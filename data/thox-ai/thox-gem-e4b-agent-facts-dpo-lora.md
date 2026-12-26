# Thox-ai/thox-gem-e4b-agent-facts-dpo-lora

## Resumen
thox-gem-e4b-agent-facts-dpo-lora es un adaptador LoRA (PEFT) desarrollado por Thox-ai sobre el modelo base google/gemma-4-E4B-it. Su propósito es ajustar el comportamiento del modelo en tareas relacionadas con hechos de agente y empresa (agent facts), mediante entrenamiento con DPO (Direct Preference Optimization). El adaptador tiene rango r=16 y alpha=32, y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB.

El modelo está marcado con el estado "not-for-release": segun la model card, no supera los controles de calidad internos de la empresa (THOX factuality gates) y esta indicado como fallido en las suites de evaluacion "product" y "company". Es, por tanto, un adaptador experimental de uso interno, no destinado a produccion ni a promocion publica, aunque el repositorio es visible publicamente en Hugging Face desde el 23 de diciembre de 2026.

Su relevancia es limitada: no supera los umbrales de factualidad que el propio autor exige (puntuaciones medias de 1,545 y 0,481 frente a un umbral de 3,0), por lo que su interes es principalmente como material de estudio de procesos de entrenamiento DPO aplicados a modelos Gemma y no como componente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base transformer de tipo Gemma (google/gemma-4-E4B-it); rango r=16, alpha=32 |
| Parametros totales | No disponible (corresponde al modelo base Gemma 4 E4B; el adaptador ocupa 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de bajo rango (r=16, alpha=32) montado sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 con 4B de parametros de la variante "E4B" (Efficient 4B). El adaptador introduce matrices de rango reducido en las capas del transformer base para especializar el modelo en el dominio de "agent facts" sin reentrenar los pesos completos.

El entrenamiento empleo DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza el modelo a partir de pares de respuestas preferidas y no preferidas, en lugar de RLHF con recompensa explicita. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el procedimiento de recogida de preferencias. Se desconoce si se aplicaron otras tecnicas adicionales (por ejemplo, filtrado o decodificacion especulativa).

## Capacidades
- Generacion de texto y conversacion en ingles.
- Respuestas orientadas a hechos de agente y empresa (agent facts), que es el dominio para el que fue ajustado.
- Razonamiento en contexto conversacional de forma limitada, al heredar las capacidades del modelo base Gemma 4 E4B-it.
- Capacidad multilingue: no disponible (solo ingles declarado).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Prototipado interno de respuestas factuales sobre entidades y hechos de empresa: el adaptador se puede cargar sobre Gemma 4 E4B-it para experimentar con respuestas que respeten hechos definidos por la organizacion, aunque las evaluaciones disponibles muestran que no alcanza el umbral de calidad exigido.
- Investigacion sobre alineacion con DPO: sirve como caso practico para analizar como un adaptador LoRA r=16 entrenado con DPO modifica el comportamiento de un modelo Gemma en dominios factuales, comparando las puntuaciones de las suites product y company.
- Estudio de fallos en modelos de hechos de agente: las evaluaciones publicadas (media 1,545 en product y 0,481 en company frente a umbral 3,0) permiten replicar y estudiar los modos de fallo de un adaptador DPO de bajo rango en tareas factuales.
- Banco de pruebas de pipelines de PEFT: el ejemplo de carga con peft y transformers (PeftModel.from_pretrained) permite validar cadenas de carga de adaptadores sobre google/gemma-4-E4B-it en infraestructura propia.
- Analisis de datos de preferencias: el adaptador y sus archivos de evaluacion (thox_factuality_gate.json, thox_gate_company.json) sirven como material de referencia para disenar nuevos conjuntos de evaluacion de factualidad.
- No se recomienda su uso en atencion al cliente, generacion de codigo, agentes desplegados ni cualquier escenario de produccion, dado el estado "not-for-release" y los resultados de evaluacion negativos.

## Benchmarks y rendimiento
Los unicos resultados disponibles son los de las puertas de factualidad de THOX, medidos en los archivos de evaluacion del repositorio:

| Suite | Prompts | Puntuacion media | Umbral | Respuestas fabricadas | Veredicto |
|---|---:|---:|---:|---:|---|
| thox_factuality_gate.json (product) | 12 | 1,545 | 3,0 | 0 | FAIL |
| thox_gate_company.json (company) | 13 | 0,481 | 3,0 | 0 | FAIL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: dominio no disponible para el adaptador; el modelo base Gemma 4 E4B (4B parametros) requiere tipicamente entre 8 y 10 GB de VRAM en FP16/BF16, y menos con cuantizacion de 4 o 8 bits (estimacion general, no confirmada en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base, cabria esperar GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y accelerators de datacenter (A100, H100) para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: previsiblemente si para el modelo base en cuantizacion de 4 bits, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante peft y transformers segun el ejemplo de la model card; no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI, por lo que se considera no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (adaptadores LoRA sobre Gemma 4 E4B-it para hechos de agente) con datos verificables de parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias
- Estado "not-for-release": la propia model card indica que el adaptador falla el control de hechos de empresa de THOX y no debe publicarse ni promocionarse. No es apto para produccion.
- Resultados de evaluacion negativos: puntuaciones medias de 1,545 (product) y 0,481 (company) frente a un umbral de 3,0, con veredicto FAIL en ambas suites.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, se exponen los sesgos propios de Gemma 4.
- Riesgo de alucinacion: las puertas de factualidad no detectaron respuestas fabricadas (0 en ambas suites), pero las puntuaciones bajas indican respuestas insuficientemente correctas o incompletas.
- Limitaciones de idioma: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: licencia Gemma, que impone terminos de uso comercial y restricciones adicionales definidas por Google; debe revisarse antes de cualquier uso, especialmente en productos comerciales.
- Ambiguedad sobre la visibilidad: la model card original describia el repositorio como interno o no publicado, pero desde el 23 de diciembre de 2026 es publico en Hugging Face; las restricciones de uso y licencia siguen aplicando.
- Contexto y cuantizacion: no se especifica la longitud de contexto efectiva tras el ajuste ni se ofrecen instrucciones de cuantizacion, lo que limita su integracion directa en pipelines de despliegue.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-agent-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion de Thox: https://docs.thox.ai
- Archivos de evaluacion citados en el repositorio: thox_factuality_gate.json y thox_gate_company.json

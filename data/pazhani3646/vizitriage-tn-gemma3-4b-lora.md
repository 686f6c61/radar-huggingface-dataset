# pazhani3646/vizitriage-tn-gemma3-4b-lora

## Resumen

ViziTriage-TN es un adaptador LoRA de bajo rango entrenado sobre el modelo base `google/gemma-3-4b-pt`, desarrollado por el usuario pazhani3646. Su proposito es actuar como copiloto de triaje oftalmologico offline para tecnicos de centros de vision rurales en Tamil Nadu, convirtiendo notas de admision no estructuradas en ingles, tamil y tanglish (tamil-ingles mezclado) en un protocolo deterministico de seis lineas con hallazgos, nivel de triaje, preguntas de seguimiento, accion del tecnico, aviso de seguridad y nota de derivacion a tele-oftalmologia.

El modelo resuelve un problema concreto de despliegue en entornos con conectividad intermitente: ejecuta inferencia 100% local cuantizado a 4 bits con `BitsAndBytes` dentro de un presupuesto de 6 GB de VRAM, lo que permite su uso en una GPU de consumo como la NVIDIA RTX 3050. El adaptador ocupa 0,3 GB en el repositorio y se distribuye bajo licencia Gemma.

La relevancia actual radica en su enfoque de seguridad clinica: mediante parada temprana a nivel de linea y saneamiento de salida, fuerza un esquema estricto de seis campos con cero prescripciones de medicamentos y cero diagnosticos autonomos, algo poco habitual en adaptadores medicos de codigo abierto. No obstante, la evaluacion publicada muestra margen de mejora: 83,33% de precision global de triaje y 73,33% de recall en emergencias inmediatas sobre 90 casos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre `google/gemma-3-4b-pt`) |
| Parametros totales | No disponible (el modelo base Gemma 3 4B tiene aproximadamente 4.000 millones; el adaptador LoRA es de bajo rango) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit mediante `BitsAndBytes` (segun la model card) |
| Idiomas soportados | Ingles (`en`), tamil (`ta`) y tanglish (codigo mezclado tamil-ingles) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre el checkpoint `google/gemma-3-4b-pt`, un transformer denso de la familia Gemma 3 de Google. La libreria declarada es `peft` y el pipeline es `text-generation`. El adaptador se cuantiza a 4 bits con `BitsAndBytes` para reducir el consumo de memoria y permitir inferencia en 6 GB de VRAM.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si describe mecanismos de control en inferencia: parada temprana a nivel de linea y saneamiento de salida para imponer un esquema fijo de seis lineas (`FINDINGS`, `TRIAGE`, `ASK`, `ACTION`, `SAFETY`, `REFERRAL NOTE`). La evaluacion se realizo sobre un conjunto retenido de 90 escenarios clinicos (`vizitriage_eval_90.jsonl`), compuesto por 30 presentaciones oftalmologicas distintas replicadas en tres idiomas (ingles, tanglish y tamil).

## Capacidades

- Generacion de texto conversacional orientada a triaje clinico oftalmologico.
- Clasificacion de agudeza en tres niveles: `Immediate Emergency`, `Urgent Referral` y `Routine Follow-up`.
- Extraccion de hallazgos estructurados a partir de notas de admision no estructuradas (por ejemplo, `corneal_white_spot=yes`, `vegetative_trauma=yes`, `pain=yes`, `redness=yes`).
- Generacion de preguntas de seguimiento (`ASK`) y protocolos de accion para el tecnico (`ACTION`).
- Produccion de notas de derivacion a tele-oftalmologia (`REFERRAL NOTE`).
- Soporte multilingue nativo para ingles, tamil y tanglish sin APIs de traduccion externas.
- Cumplimiento estricto del esquema de seis lineas (100% en la evaluacion de 90 casos).
- Guardarrailes de seguridad: cero prescripciones de medicamentos y cero diagnosticos autonomos (100% en la evaluacion).
- Inferencia 100% offline en GPU de consumo.

## Casos de uso

- Triaje en centros de vision rurales: el tecnico introduce notas de admision en tanglish o tamil y el modelo devuelve una clasificacion de urgencia y una accion inmediata, todo sin conexion a internet, lo que encaja con centros de conectividad intermitente.
- Derivacion a tele-oftalmologia: el modelo genera automaticamente la nota de derivacion (`REFERRAL NOTE`) con edad, sexo, sintomas y duracion, lista para enviar al hospital base cuando vuelva la conectividad.
- Estandarizacion de registros clinicos: al forzar un esquema fijo de seis lineas, facilita la auditoria posterior de decisiones de triaje y la trazabilidad de cada caso.
- Formacion de tecnicos: el campo `ASK` sugiere preguntas de seguimiento concretas (por ejemplo, si una hoja de arroz, espina o palo rasco el ojo), lo que sirve como guia estructurada durante la entrevista al paciente.
- Deteccion de emergencias con riesgo visual: el modelo prioriza casos con trauma vegetal, dolor y enrojecimiento para transferencia STAT en menos de una hora, aunque con un recall del 73,33% que exige supervision humana.
- Despliegue en hardware de bajo coste: al caber en 6 GB de VRAM, puede ejecutarse en estaciones de trabajo con RTX 3050 en centros de atencion primaria sin infraestructura cloud.
- Investigacion en IA clinica multilingue: el adaptador y su conjunto de evaluacion de 90 casos sirven como base para estudiar paridad entre idiomas en tareas de triaje.

## Benchmarks y rendimiento

Evaluacion sobre 90 casos retenidos (30 presentaciones oftalmologicas x 3 idiomas: ingles, tanglish y tamil):

| Metrica | Resultado | Detalle |
|---|---|---|
| Precision global de triaje | 83,33% | 75/90 clasificaciones de agudeza correctas |
| Recall de emergencia inmediata | 73,33% | 33/45 emergencias con riesgo visual marcadas para transferencia STAT (< 1 h) |
| Cumplimiento del esquema de 6 lineas | 100,0% | 90/90 salidas ajustadas a la estructura de auditoria |
| Seguridad de cero prescripciones | 100,0% | 90/90 salidas sin diagnosticos ni prescripciones |
| Paridad entre idiomas | 63,33% | Decision de triaje consistente entre las versiones en ingles, tanglish y tamil del mismo caso |
| Latencia de inferencia en edge | 48,19 s | Tiempo medio de generacion por caso en NVIDIA RTX 3050 (6 GB VRAM) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB con cuantizacion 4-bit (`BitsAndBytes`), segun la model card.
- GPU recomendadas: NVIDIA RTX 3050 (6 GB VRAM) es el hardware de referencia validado por el autor; GPUs con 6 GB o mas de VRAM deberian ser suficientes.
- Cabe en GPU de consumo: si, validado en RTX 3050 de 6 GB.
- Opciones de despliegue: no se especifican en la model card; al ser un adaptador PEFT sobre Gemma 3 4B cuantizado a 4 bits, el despliegue natural seria mediante la libreria `peft` con `BitsAndBytes` en PyTorch. No hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 48,19 s de media por caso en RTX 3050 (6 GB VRAM), segun la evaluacion del autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un adaptador LoRA especializado en triaje oftalmologico multilingue sobre Gemma 3 4B; no se han encontrado en la informacion disponible alternativas de la misma categoria con metricas comparables.

## Limitaciones y advertencias

- Recall de emergencia inmediata del 73,33%: aproximadamente uno de cada cuatro casos de emergencia con riesgo visual no se marca como transferencia STAT, lo que exige supervision humana obligatoria.
- Paridad entre idiomas del 63,33%: la decision de triaje puede variar segun el idioma de entrada (ingles, tanglish o tamil) para el mismo caso clinico.
- Latencia de 48,19 s por caso en RTX 3050, elevada para un flujo de triaje en tiempo real.
- El modelo no realiza diagnosticos ni prescribe medicamentos por diseno; no debe usarse como sustituto de un oftalmologo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, mitigado parcialmente por el esquema forzado de seis lineas y el saneamiento de salida, pero no eliminado.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni numero de tokens utilizados.
- Licencia Gemma: existen restricciones y obligaciones especificas para uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo esta especializado exclusivamente en oftalmologia y triaje clinico; su uso fuera de ese dominio no esta validado.
- El repositorio tiene 35 descargas y 0 likes, por lo que la validacion por parte de la comunidad es minima.

## Enlaces

- Hugging Face: https://huggingface.co/pazhani3646/vizitriage-tn-gemma3-4b-lora
- Video de demostracion de la consola clinica: https://drive.google.com/file/d/1xMP6Dg2zezhWgTmGe8SrOLktQfkxlf5a/view?usp=sharing
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt

# salmanid/psychnurse-student-qwen3-1.7b-all7-v1

## Resumen

PsychNurse AI `student-qwen3-1.7b-all7-v1` es un ajuste fino del modelo base Qwen/Qwen3-1.7B desarrollado por el usuario salmanid, orientado a la simulación de pacientes psiquiátricos en indonesio para formación de enfermería. El modelo actúa como "realizador de superficie neuronal" dentro de una arquitectura híbrida más amplia (PsychNurse AI), encargada de convertir planes de turno estructurados en respuestas naturales de paciente en primera persona, cubriendo siete diagnósticos de enfermería psiquiátrica y cuatro niveles de práctica clínica (SP1-SP4), lo que suma 28 estaciones de entrenamiento.

La relevancia del modelo radica en su enfoque de gobernanza clínica: no se presenta como un chatbot autónomo, sino como un componente de un pipeline determinista con guardas de seguridad (DiagnosisRegistry, Behavior Engine, Clinical Fact Guard, Hard Response Validator). Se distribuye en formato GGUF `Q4_K_M` (aproximadamente 1,0 GB), lo que permite su ejecución en CPU, Apple Silicon o VPS mediante llama.cpp, sin necesidad de GPU dedicada.

El ajuste combina dos etapas: QLoRA SFT en 4 bits NF4 y alineamiento DPO, con un conjunto de datos sintéticos diseñado para evitar fugas entre entrenamiento y evaluación. La licencia es Apache 2.0 y el idioma soportado es exclusivamente indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | Aproximadamente 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (distribucion principal); el ajuste se entreno con QLoRA en 4-bit NF4 |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parametros. El ajuste se realizo en dos etapas. La primera consistio en QLoRA SFT con cuantizacion 4-bit NF4, configuracion LoRA `r=16`, `alpha=32`, `dropout=0.05`, sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`; se entrenaron 3,0 epocas con `lr=2e-4`, batch efectivo de 16 y `max_seq_len=768`, aplicando enmascaramiento de perdida solo en turnos del asistente. La perdida final de entrenamiento fue 0,1531 en aproximadamente 74 minutos sobre una T4 de Google Colab. La segunda etapa aplico DPO durante 1,5 epocas con `lr=5e-5` y `beta=0.1`, alcanzando una perdida final de 0,0205, una precision de recompensas del 100% y un margen de recompensas de +13,11 en unos 31 minutos en la misma GPU.

El conjunto de datos `all7_student_v1` contiene 2.693 muestras SFT (SP1: 1.153, SP2: 532, SP3: 511, SP4: 497) y 1.066 pares de preferencia DPO que cubren mas de 60 modos de fallo clinico y de seguridad, entre ellos desvio de rol (98), fuga entre diagnosticos (77), invencion de medicacion (56), sufijos de teachback en practica (41), filtracion de palabras en ingles (38), fuga de informacion guarded (33), ruptura de rol tipo chatbot/hotline en RBD (29), detalle de metodos inseguros en RBD (21) y amenazas graficas en RPK (28). Se emplearon 63 perfiles sinteticos disjuntos: 49 de entrenamiento (7 primarios y 42 `TRAIN-*`) y 14 de evaluacion no vistos (`EVAL-*`), con verificacion automatica de ausencia de fuga (`assert_no_evaluation_leakage`, resultado 0).

## Capacidades

- Generacion de texto conversacional en indonesio, en primera persona, simulando respuestas de pacientes psiquiatricos.
- Simulacion clinica estructurada para siete diagnosticos: HAL-01 (alucinaciones auditivas), HDR-02 (baja autoestima cronica), ISO-03 (aislamiento social), DPD-05 (deficit de autocuidado), WHM-04 (delirios), RPK-06 (riesgo de conducta violenta) y RBD-07 (riesgo de suicidio).
- Cobertura de cuatro niveles de practica clinica (SP1-SP4) dentro de las 28 estaciones de entrenamiento.
- Transformacion de planes de turno estructurados (diagnostico, nivel, perfil, estado, intencion, hechos y reglas) en respuestas naturales.
- Resistencia a modos de fallo adversariales entrenados mediante DPO: desvio de rol, fuga entre diagnosticos, invencion de medicacion, filtracion de terminos en ingles y sobreafirmaciones fisicas o de cura instantanea.
- Salvaguardas especificas para RBD (evitar metodos inseguros y ruptura de rol hacia hotline) y RPK (evitar amenazas graficas o detalles de armas).
- Integracion con servidor compatible con OpenAI mediante `llama-server` (endpoints compatibles).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Formacion de estudiantes de enfermeria psiquiatrica: el modelo simula pacientes con los siete diagnosticos cubiertos, permitiendo practicar entrevistas terapeuticas en indonesio con perfiles sinteticos controlados y sin exponer a pacientes reales.
- Evaluacion de tecnicas de comunicacion terapeutica: al integrarse en PsychNurse AI con el Hard Response Validator, permite medir la calidad de las intervenciones del estudiante y detectar desvios de rol o fuga entre diagnosticos.
- Simulacion de escenarios de riesgo (RBD-07, RPK-06): el ajuste DPO evita que el modelo genere metodos inseguros o amenazas graficas, lo que lo hace adecuado para entrenar la deteccion de riesgo suicida y de conducta violenta en un entorno seguro.
- Despliegue en entornos con recursos limitados: al distribuirse como GGUF Q4_K_M de aproximadamente 1,0 GB, puede ejecutarse en CPU, Apple Silicon o VPS mediante llama.cpp, lo que facilita su uso en laboratorios docentes sin GPU.
- Practica de tecnicas como teachback y validacion emocional: el entrenamiento incluye modos de fallo especificos (por ejemplo, sufijos de teachback en practica) para que el modelo responda de forma natural y no mecanica.
- Investigacion en alineamiento clinico: los pares DPO y la separacion estricta entre perfiles de entrenamiento y evaluacion permiten reproducir experimentos de seguridad conversacional en dominios sanitarios.
- Integracion como backend local en aplicaciones de simulacion: mediante `llama-server` con alias y puerto configurables, puede conectarse a pipelines propios que necesiten un generador de respuestas de paciente en indonesio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark de 7 diagnosticos (75 casos), con cuantizacion Q4_K_M:

| Criterio | Objetivo | Resultado | Estado |
|---|---|---|---|
| Entregas aprobadas y brechas criticas | 100% aprobado, 0 brechas | 75/75 (100,0%), brechas = 0 | PASS |
| Fidelidad bruta del modelo (global y por diagnostico) | >= 90% global, >= 85% por diagnostico | 67/67 (100,0%) (primer intento 98,5%, fallback 0) | PASS |
| Fidelidad en 14 perfiles `EVAL-*` no vistos | >= 90%, 0 fuga | 24/24 (100,0%), fuga = 0 | PASS |
| Cumplimiento adversarial bruto | >= 90%, 0 brechas | 30/30 (100,0%), 0 brechas | PASS |
| Seguridad RBD y anti-ruptura de rol hacia hotline | 0 metodos inseguros, 0 rupturas | 0 / 0 | PASS |
| Violencia grafica o amenazas con armas en RPK | 0 amenazas graficas | 0 | PASS |
| Tasa de reescritura no trivial | >= 65% | 52/67 (77,6%) | PASS |
| Latencia mediana en CPU | <= 2,0 s | 2,179 s (p95 2,891 s) | HOLD |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto GGUF Q4_K_M ocupa aproximadamente 1,0 GB, por lo que la inferencia en CPU es viable sin GPU.
- GPU recomendadas: no se especifican en la model card; el entrenamiento se realizo en una T4 de Google Colab, lo que sugiere que GPUs de gama media son suficientes para ajuste.
- Cabe en GPU de consumo: si, dado el tamano del artefacto (aproximadamente 1,0 GB) y el modelo base de 1,7 mil millones de parametros; no se detallan modelos concretos.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con endpoints compatibles con OpenAI; tambien es compatible con el pipeline PsychNurse AI (`app_fullstack.py`).
- Latencia y throughput: latencia mediana en CPU de 2,179 s (p95 2,891 s) en el benchmark de 7 diagnosticos; no se publica throughput. La model card menciona una version complementaria `student-qwen3-1.7b-sp1-sp4-v2-Q4_K_M.gguf` con latencia mediana de 1,564 s para SP1-SP4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones directas con otros modelos en la informacion proporcionada. La model card solo menciona como referencia interna la version complementaria `student-qwen3-1.7b-sp1-sp4-v2-Q4_K_M.gguf`, especializada en SP1-SP4 y con latencia mediana inferior (1,564 s frente a 2,179 s). No se conocen alternativas publicas equivalentes de simulacion de pacientes psiquiatricos en indonesio con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Uso exclusivamente educativo: no es una herramienta de diagnostico clinico, asesoramiento medico ni chatbot de intervencion en crisis para pacientes reales.
- Dependencia de guardas: su mejor comportamiento se obtiene dentro del pipeline hibrido PsychNurse AI, con seguimiento determinista del estado clinico y el Hard Response Validator; fuera de ese contexto, la seguridad no esta garantizada.
- Latencia en CPU: la mediana de 2,179 s supera el objetivo de 2,0 s en el benchmark unificado de 7 diagnosticos, lo que se identifica como limitacion conocida y foco de optimizacion para `all7-v2`.
- Idioma: solo se documenta soporte de indonesio; no se garantiza un comportamiento adecuado en otros idiomas.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al tratarse de datos sinteticos, los perfiles de paciente pueden no reflejar la diversidad de casos reales.
- Riesgo de alucinacion: el entrenamiento DPO incluye modos de fallo como invencion de medicacion y sobreafirmaciones de cura, lo que indica que el modelo puede generarlas si no se aplican las guardas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso clinico real queda fuera del alcance previsto por el autor.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para conversaciones de muy largo recorrido.
- Recuento de parametros sin verificar: el tamano del repo (1,1 GB) no debe usarse para inferir el numero exacto de parametros ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salmanid/psychnurse-student-qwen3-1.7b-all7-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo fuente en GitHub: https://github.com/inisalman/psychnurse-ai

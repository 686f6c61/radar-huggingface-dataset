# shreyasggowda/schemesathi-qwen3.5-4b-lora

## Resumen

SchemeSathi es un adaptador LoRA de bajo rango (r = 32, alpha = 64, dropout 0,05) entrenado sobre el modelo base Qwen3.5-4B y publicado por el usuario shreyasggowda. Su proposito es leer el texto de elegibilidad de una beca y el perfil de un solicitante, y devolver una respuesta estrictamente en JSON con un veredicto (ELIGIBLE, NOT_ELIGIBLE o NEEDS_MORE_INFORMATION), citas textuales de evidencia, campos faltantes del perfil, una razon breve y un indicador `verify_officially`.

El adaptador esta orientado al portal de becas del estado de Karnataka (SSP), donde las reglas de elegibilidad aparecen como paneles densos de etiqueta/valor. El entrenamiento se realizo con 1.800 ejemplos sinteticos generados a partir de plantillas ficticias, no de politica real, mediante la plataforma Adaption AutoScientist. El adaptador ocupa aproximadamente 0,2 GB en el repositorio y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que demuestra un caso de uso acotado y verificable de ajuste fino con LoRA sobre un modelo de 4B: mejora la precision de veredicto del 0,55 al 0,83 y la validez del JSON del 0,90 al 1,00 en un conjunto de prueba sellado de 100 casos, con un coste de computo muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B; proyecciones q/k/v/o/gate/up/down de las capas de texto |
| Parametros totales | No disponible (el adaptador LoRA tiene r = 32, alpha = 64, dropout 0,05; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 con dropout 0,05 aplicado sobre las proyecciones q/k/v/o/gate/up/down de las capas de texto de Qwen3.5-4B. La metadata del adaptador nombra `togethercomputer/Qwen3.5-4B` como copia base contra la que se entreno Adaption. El entrenamiento se ejecuto en Adaption AutoScientist (run `e2ca2dd1`, 2 iteraciones), con 3 epocas, tasa de aprendizaje 1e-4, schedule coseno y perdida calculada solo sobre las respuestas. La perdida final de entrenamiento fue 0,010 y la de evaluacion 0,016.

Los datos de entrenamiento son 1.800 ejemplos sinteticos generados desde plantillas de esquemas ficticios, subidos en modo raw. Las reglas ficticias imitan el estilo etiqueta/valor de los paneles del SSP, pero ninguna regla es politica real del SSP y ninguna linea con numeros se copio de un panel real. El conjunto cubre valores en el limite exacto (renta justo en el umbral), uno o dos datos faltantes, una regla incumplida junto a un dato faltante (gana el fallo), comprobaciones administrativas que requieren confirmacion de oficina y contradicciones. Existe un conjunto de desarrollo separado de 360 filas con esquemas ficticios distintos. El generador, validador e informe de validacion estan en `scripts/gen_synthetic_v2.py`, `scripts/validate_dataset.py` y `data/synthetic_v2/validation_report.txt`.

## Capacidades

- Generacion de texto con salida estricta en JSON: veredicto, citas de evidencia, campos faltantes, razon y marca `verify_officially`.
- Razonamiento sobre reglas de elegibilidad expresadas en formato etiqueta/valor.
- Extraccion de citas textuales exactas del texto del esquema.
- Deteccion de campos faltantes del perfil del solicitante.
- Distincion entre elegible, no elegible y necesidad de mas informacion.
- Soporte de modo de razonamiento desactivado (`enable_thinking=False`) en la plantilla de chat.
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling, vision, audio ni capacidades de agente documentadas.

## Casos de uso

- Asistencia a estudiantes en el portal SSP de Karnataka: el modelo lee el texto de elegibilidad de una beca y el perfil del solicitante y devuelve un veredicto preliminar con citas textuales que el estudiante puede contrastar con el portal oficial.
- Triaje previo de solicitudes: un gestor puede pasar lotes de perfiles y textos de esquemas para obtener una clasificacion inicial (elegible, no elegible, faltan datos) antes de la revision humana.
- Deteccion de documentacion incompleta: el campo `missing_fields` identifica que datos del perfil faltan para decidir, lo que permite solicitar al estudiante la informacion pendiente antes de enviar la solicitud.
- Generacion de borradores de respuesta a consultas: la salida JSON estructurada puede convertirse en una respuesta legible para el estudiante, manteniendo las citas de evidencia como justificacion.
- Integracion en pipelines de validacion de formularios: el JSON estricto (validez del 1,00 en el conjunto de prueba) permite consumir la salida directamente en sistemas downstream sin parseo tolerante.
- Auditoria de reglas: las citas de evidencia extraidas del texto del esquema sirven para revisar si una decision se apoya en lineas reales del documento.
- Prototipado de asistentes para becas en otros estados o paises: el adaptador sirve como base para ajustar sobre nuevos corpus de reglas con el mismo formato etiqueta/valor.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de prueba sellado de 100 casos: 10 esquemas reales del SSP (texto de elegibilidad recogido del portal en diciembre de 2026) x 10 solicitantes ficticios. Las respuestas correctas fueron etiquetadas por una IA (Claude) siguiendo una politica escrita (`docs/LABELING_POLICY.md`), con dos pasadas independientes que coincidieron en los 100 casos; no fueron etiquetadas por humanos. Doce casos de juicio estan listados en `data/sealed_test/REVIEW_THESE.md`. El hash SHA-256 del fichero de etiquetas es `b8bc01ed9819a2f2e49fbd600ed5003e6a7c745fd7682cfbe30b8e934a2f399e`. La evaluacion se ejecuto en Kaggle con 2 GPU T4, bfloat16, decodificacion greedy y los mismos prompts para ambos modelos. El scoring es estricto: una respuesta que no sea exactamente un objeto JSON valido cuenta como incorrecta.

| Metrica | Qwen3.5-4B base (zero-shot) | SchemeSathi (fine-tuned) |
|---|---|---|
| Precision de veredicto | 0,55 | 0,83 |
| Macro-F1 de veredicto | 0,561 | 0,819 (IC 95 %: 0,738-0,893) |
| JSON valido | 0,90 | 1,00 |
| Tasa de falso ELIGIBLE (menor es mejor) | 0,444 | 0,167 |
| Recall de campos faltantes | 0,318 | 0,773 |
| Precision de campos faltantes | 0,778 | 0,810 |
| Recall de "necesita mas informacion" | 0,364 | 0,818 |
| Tasa de sobre-abstencion (menor es mejor) | 0,026 | 0,064 |
| Citas de evidencia encontradas exactamente en el texto | 0,995 | 1,000 |
| Precision de citas frente a las de referencia | 0,459 | 0,755 |
| Recall de citas de referencia | 0,949 | 0,893 |
| F1 de `verify_officially` | 0,333 | 0,833 |

Comparacion emparejada sobre los mismos 100 casos: macro-F1 +0,258 (IC de bootstrap emparejado al 95 %: +0,158 a +0,380). El modelo ajustado corrigio 32 casos que el base erro y rompio 4; McNemar exacto p < 0,001. Como compensaciones, el modelo ajustado cita menos lineas en total (menor recall de citas de referencia) pero muchas menos irrelevantes, y dice "necesita mas informacion" algo mas a menudo cuando habia respuesta posible. Se intento una linea base del modelo base con 3-shot, pero se agoto la memoria de GPU y no produjo respuestas validas, por lo que no se reporta.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,2 GB en disco; el modelo base Qwen3.5-4B debe cargarse ademas.
- La evaluacion se ejecuto en 2 GPU T4 con bfloat16.
- VRAM estimada para inferencia con el modelo base en bfloat16: no disponible en la documentacion proporcionada.
- GPU recomendadas: no disponibles de forma especifica; la evaluacion uso T4.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria es PEFT, por lo que se requiere cargar el modelo base y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SchemeSathi (Qwen3.5-4B + LoRA) | 4B base + adaptador LoRA | No disponible | Precision de veredicto 0,83; macro-F1 0,819 | Apache-2.0 | Hugging Face (PEFT) |
| Qwen3.5-4B base (zero-shot) | 4B | No disponible | Precision de veredicto 0,55; macro-F1 0,561 | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es asesoramiento oficial: es una ayuda de lectura y puede equivocarse; la elegibilidad debe confirmarse en el portal oficial del SSP o con el departamento.
- No conoce la politica vigente: solo lee el texto que se le proporciona.
- Falso ELIGIBLE en 8 de 50 estudiantes no elegibles; los fallos tipicos son reglas raras en los datos sinteticos (tipo de plaza excluido como ComedK, plaza de residencia ya asignada, ano de estudio no cubierto, residencia gestionada por un departamento gubernamental).
- Errores aritmeticos en la razon: en 2 casos la razon afirma que una renta esta "dentro del limite" cuando lo supera (por ejemplo, 1,50,000 frente a 1,00,000); el texto de la razon puede sonar seguro y estar equivocado.
- Nombres de campo inventados: en 5 casos `missing_fields` uso un nombre que no existe en el perfil (`boys_in_family_claiming` en lugar de `boy_children_in_family_claiming_incl_applicant`); algunos de estos tambien trataron erroneamente a una solicitante femenina como bloqueada por un limite de hermanos varones.
- Conjunto de prueba pequeno y etiquetado por IA: 100 casos de 10 esquemas; los resultados pueden no generalizar a otros esquemas y las etiquetas de referencia no han sido revisadas por humanos.
- Idioma limitado al ingles.
- Entrenado con datos sinteticos de esquemas ficticios, no con politica real del SSP.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia Apache-2.0 que debe respetarse.
- En produccion, la salida JSON debe validarse contra un esquema y la `verify_officially` debe tratarse como senal, no como garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyasggowda/schemesathi-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Copia base usada en Adaption: https://huggingface.co/togethercomputer/Qwen3.5-4B
- Generador de datos sinteticos: `scripts/gen_synthetic_v2.py`
- Validador de datos: `scripts/validate_dataset.py`
- Informe de validacion: `data/synthetic_v2/validation_report.txt`
- Politica de etiquetado: `docs/LABELING_POLICY.md`
- Casos a revisar del conjunto sellado: `data/sealed_test/REVIEW_THESE.md`
- Predicciones y informes: `results/kaggle_run1/`

# philgear/philgear

## Resumen

PocketGull es un ecosistema de IA clinica de ciencia abierta publicado por el desarrollador Phil Gear bajo el identificador `philgear/philgear` en Hugging Face. El repositorio actua como punto de entrada (model card paraguas) de una flota de modelos y adaptadores denominada "Sovereign Fleet" o "Gull Squadron", construida sobre arquitecturas Gemma 4 (7.5B) y Gemma 3 (4B), ademas de un modelo edge de 3.2B. El objetivo declarado es ofrecer razonamiento clinico, triaje de urgencias, farmacogenomica y seguridad de medicacion con inferencia completamente offline y sin egreso de datos.

El modelo se presenta como un adaptador PEFT (la libreria declarada es `peft`), lo que sugiere que los pesos publicados son adaptadores de bajo rango sobre modelos base Gemma, no un modelo completo entrenado desde cero. La model card describe siete "personas" especializadas (Gulliver, Drift, Quill, Swoop, Sentinel, Samaritan y Skimmer) que cubren triaje ESI 1-5, notas clinicas SOAP/SBAR con FHIR, interacciones farmaco-hierba y ajuste renal, prevencion de errores de dosificacion ISMP, triaje humanitario con lista WHO EML y triaje edge de baja latencia.

La relevancia actual reside en la propuesta de "zero-egress" (sin salida de datos) para entornos sanitarios con requisitos de privacidad estrictos, junto con la integracion de estandares como HIPAA Safe Harbor, CPIC Tier 1, WHO EML y MSF. No obstante, la informacion publica disponible es escasa en cuanto a especificaciones tecnicas verificables, resultados de benchmarks y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Gemma 4 y Gemma 3, segun la model card); el repositorio se distribuye como adaptador PEFT |
| Parametros totales | No disponible (la flota incluye modelos de 7.5B, 4B y 3.2B; el repositorio `philgear/philgear` no declara parametros propios) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tag `en`); la model card menciona traduccion offline a ingles, espanol, frances, arabe, ucraniano y suajili |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (libreria declarada: `peft`, lo que implica adaptadores; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que la flota se apoya en motores Gemma 4 7.5B, Gemma 3 4B y un modelo edge de 3.2B, lo que implica una arquitectura transformer decoder-only propia de la familia Gemma. El repositorio `philgear/philgear` se declara con la libreria `peft`, por lo que lo mas probable es que contenga adaptadores LoRA u otra variante PEFT sobre esos modelos base, en lugar de pesos completos. No se especifica si los adaptadores se aplican de forma independiente por persona o si existe un unico adaptador multi-proposito.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card menciona verificacion con Inspect AI bajo protocolos de UK AISI y US AISI, y modelado de riesgo clinico STRIDE-H, pero no detalla la metodologia de evaluacion ni los resultados. Tampoco se documenta el proceso de anotacion clinica ni la procedencia de los datos de farmacogenomica (CPIC Tier 1) o de la lista WHO EML.

## Capacidades

- Razonamiento clinico y triaje de agudeza ESI 1-5 (persona Gulliver, sobre Gemma 4 7.5B).
- Generacion de notas clinicas SOAP y SBAR con integracion FHIR y redaccion de PHI conforme a HIPAA Safe Harbor (persona Quill, sobre Gemma 3 4B).
- Farmacologia y posologia: metabolismo CYP450, cribado de interacciones farmaco-hierba y ajuste por aclaramiento renal (persona Swoop).
- Seguridad de medicacion: prevencion de ceros finales segun ISMP y auditoria de medicamentos de alto riesgo (persona Sentinel).
- Farmacogenomica: alertas de contraindicacion CPIC Tier 1, como codeina y tramadol en metabolizadores ultra-rapidos CYP2D6 y abacavir en HLA-B*5701.
- Triaje humanitario: busqueda offline en formulario WHO EML con mas de 30 medicamentos, dosificacion pediatrica por peso y triaje de desnutricion por MUAC (persona Samaritan).
- Traduccion offline multilingue en seis idiomas y generacion de codigos QR 2D con resumenes clinicos JSON comprimidos para continuidad asistencial transfronteriza.
- Triaje edge de baja latencia (inferencia en dispositivo, WebGPU/DirectML) con la persona Skimmer de 3.2B.
- Protocolos de bienestar autonomico: estimulacion resonante a 0.1 Hz y luz escotopica de 650 nm (persona Drift).
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de urgencias en entornos con conectividad limitada: el despliegue de la persona Gulliver sobre Gemma 4 7.5B permite clasificar pacientes en niveles ESI 1-5 sin enviar datos a la nube, lo que encaja en hospitales de campana o ambulancias con redes intermitentes.
- Documentacion clinica automatizada: Quill genera notas SOAP/SBAR y las estructura para FHIR, con redaccion previa de identificadores PHI segun HIPAA Safe Harbor, lo que reduce el tiempo administrativo del personal sanitario.
- Verificacion de prescripciones en farmacia hospitalaria: Sentinel audita medicamentos de alto riesgo y detecta errores de ceros finales (ISMP), integrandose en el flujo de validacion antes de la dispensacion.
- Ajuste de dosis en pacientes con comorbilidades: Swoop calcula posologia considerando metabolismo CYP450, interacciones con plantas medicinales y aclaramiento renal, util en consultas de atencion primaria y unidades de farmacogenomica.
- Ayuda humanitaria y desastres: Samaritan ofrece busqueda offline en la lista WHO EML, calculo de dosis pediatrica por peso y triaje MUAC para desnutricion aguda, adecuado para equipos medicos en zonas sin infraestructura de red.
- Continuidad asistencial transfronteriza: la generacion de codigos QR con resumenes JSON comprimidos y la traduccion a seis idiomas facilitan el traspaso de informacion clinica entre sistemas sanitarios de distintos paises sin conexion.
- Triaje en dispositivos de borde: Skimmer, con 3.2B parametros, esta pensado para tablets y wearables de cabecera con latencia inferior a 50 ms mediante WebGPU o DirectML, apropiado para preclasificacion rapida en el punto de atencion.
- Formacion y alfabetizacion sanitaria: la persona Compass 2B (mencionada en la model card como modelo separado) se orienta a triaje escalonado y educacion del paciente mediante dialogo socratico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita verificacion con Inspect AI bajo protocolos de UK AISI y US AISI, y una calificacion A+ de Mozilla Observatory (125/100) para la seguridad de los endpoints cliente, pero no incluye cifras de MMLU, HumanEval, GSM8K, MedQA ni de evaluaciones clinicas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa de la familia Gemma, un modelo de 7.5B en FP16 requiere del orden de 15-16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 4-5 GB; un modelo de 3.2B en 4 bits puede ocupar unos 2 GB. Estas cifras son estimaciones genericas y no proceden de la informacion proporcionada.
- GPU recomendadas: no disponible. La model card menciona inferencia en dispositivo con WebGPU y DirectML, lo que sugiere compatibilidad con GPU integradas y aceleradores de consumo, pero no especifica modelos concretos.
- Cabe en GPU de consumo: no confirmado. Por tamano, los modelos de 3.2B y 4B podrian ejecutarse en GPU de consumo con cuantizacion, y el de 7.5B en tarjetas con 8 GB o mas en 4 bits, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI. La referencia a WebGPU/DirectML apunta a despliegue en navegador o en dispositivo.
- Latencia y throughput: la model card afirma latencia inferior a 50 ms para el modelo edge de 3.2B, pero no se aportan condiciones de medicion ni hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PocketGull (flota) | 3.2B / 4B / 7.5B | No disponible | Apache 2.0 | Clinico offline y farmacogenomica | Hugging Face (adaptadores PEFT) |
| Meditron (familia) | 7B / 70B | No disponible en esta ficha | Llama 2 (uso restringido) | LLM clinico de codigo abierto | Hugging Face |
| BioMistral | 7B | No disponible en esta ficha | Apache 2.0 | LLM biomedico basado en Mistral | Hugging Face |
| MedGemma | 4B / 27B | No disponible en esta ficha | Gemma (uso condicionado) | Modelos medicos multimodales de Google | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible porque PocketGull no publica resultados de benchmarks. La principal diferencia frente a Meditron, BioMistral y MedGemma es el enfasis en inferencia sin egreso de datos y en un ecosistema de personas especializadas con estandares WHO EML, CPIC e ISMP, frente a modelos generalistas de dominio medico.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento clinico, lo que impide validar las afirmaciones de la model card.
- Riesgo de alucinacion: en un dominio clinico, una salida incorrecta sobre posologia, contraindicaciones o triaje puede causar dano al paciente; el modelo no debe usarse como unico criterio de decision.
- Datos de entrenamiento no documentados: se desconoce la composicion del dataset, la procedencia de los datos clinicos y si hubo revision medica.
- Sesgos: al declararse solo en ingles como idioma del repositorio, el rendimiento en espanol, arabe, ucraniano o suajili puede ser inferior al anunciado en la model card; tampoco se documentan sesgos demograficos.
- Limitaciones de contexto: no se especifica la longitud de contexto, lo que impide garantizar el manejo de historiales clinicos largos.
- Licencia: Apache 2.0 para el repositorio, pero los modelos base Gemma 4 y Gemma 3 tienen sus propias condiciones de uso que pueden imponer restricciones adicionales al uso comercial; conviene verificar la compatibilidad.
- Estado del repositorio: 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un proyecto en fase temprana o de demostracion sin validacion externa.
- Fechas de creacion y actualizacion (2026) y referencias a modelos Gemma 4 no verificables en el momento de redactar esta ficha; tratar la informacion como declarativa del autor.
- Cumplimiento normativo: la afirmacion de conformidad con HIPAA Safe Harbor, eSafety Commissioner y STRIDE-H no equivale a certificacion regulatoria; el uso clinico real requiere evaluacion independiente y aprobacion por el organismo competente.

## Enlaces

- Repositorio principal: https://huggingface.co/philgear/philgear
- Modelo clinico: https://huggingface.co/philgear/pocketgull-clinical
- Modelo edge: https://huggingface.co/philgear/pocketgull-edge
- Farmacogenomica: https://huggingface.co/philgear/pocketgull-rxguard-pgx
- Adaptador de seguridad: https://huggingface.co/philgear/pocketgull-sentinel-peft
- Motor de triaje: https://huggingface.co/philgear/pocketgull-compass-2b
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.

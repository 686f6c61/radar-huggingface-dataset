# philgear/pocketgull-clinical

## Resumen

PocketGull Clinical Sovereign Engine es un perfil clínico publicado por PocketGull LLC que se distribuye como Modelfile de Ollama y perfil constitucional de seguridad, sin pesos propios: se aplica sobre los pesos abiertos de `google/gemma-4-E4B-it`. Su autor lo orienta a triaje escalonado (Emergency Severity Index 1-5), posología basada en la Lista de Medicamentos Esenciales de la OMS, seguridad farmacogenómica según guías CPIC y traducción clínica en seis idiomas.

La propuesta resulta relevante por su enfoque de ejecución local sin salida de red y sin telemetría, con instrucciones de sistema que fijan un perfil constitucional determinista y reglas de formato para notaciones de dosis. No obstante, el propio autor documenta que no incluye adaptadores ni pesos ajustados y que la auditoría local realizada muestra modos de fallo clínicos relevantes, por lo que debe tratarse como borrador de referencia y no como dispositivo médico.

El repositorio no contiene tensores de pesos. El tamaño y el contexto efectivos son, por tanto, los del modelo base, y no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base `google/gemma-4-E4B-it`; no disponible en la información proporcionada |
| Parametros totales | No disponible (el repositorio no incluye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; depende de la distribución `gemma4:latest` de Ollama |
| Idiomas soportados | ingles (en), espanol (es), frances (fr), arabe (ar), ucraniano (uk), suajili (sw) |
| Licencia | Apache 2.0 para el repositorio (Modelfile, documentación y ledger); Apache 2.0 para los pesos base upstream |
| Formato de pesos | Ninguno incluido; distribución como Modelfile de Ollama y perfil de sistema sobre `gemma4:latest` |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo entrenado, sino una capa de configuración: un `Modelfile` con `FROM gemma4:latest`, `PARAMETER temperature 0.1` y `PARAMETER top_p 0.9`, acompañado de un prompt de sistema constitucional (`SHIFT_SYSTEM_CONSTITUTION`) con instrucciones de triaje, posología y redacción de identificadores. El autor declara explícitamente que no se incluyen ni aplican adaptadores ni pesos ajustados, de modo que toda capacidad proviene del modelo base `google/gemma-4-E4B-it`, cuyos detalles de arquitectura y datos de preentrenamiento no se describen en la información disponible.

Los elementos técnicos diferenciales son de gobernanza y formato: fijado determinista del prefijo constitucional para aislar la sesión de invalidaciones implícitas de la caché KV, compatibilidad con caché explícita de contexto (`cachedContents.create`) en despliegues híbridos, guardrails de notación de dosis (prohibición de ceros finales y exigencia de ceros iniciales, por ejemplo `10 mg` y nunca `.5 mg`), redacción de los 18 identificadores de la regla Safe Harbor de HIPAA §164.514 y un ledger de turno de 12 horas (`12hr_doctor_shift_ledger.json`) firmado con Ed25519. El modelo base emite trazas de razonamiento por defecto, por lo que en presupuestos cortos de tokens es necesario pasar `think: false` (etiquetas think del modelo base).

## Capacidades

- Triage escalonado con Emergency Severity Index (ESI 1-5), orientado a identificación rápida de banderas rojas y resumen de trayectoria clínica.
- Guía de posología según la Lista de Medicamentos Esenciales de la OMS, con cobertura declarada de más de 30 fármacos de primera línea en contextos humanitarios, incluidas dosis pediátricas por peso y ajustes por desnutrición grave.
- Seguridad farmacogenómica: incorpora guías CPIC para CYP2D6, CYP2C19, CYP3A4 y HLA-B*5701 para señalar interacciones de alto riesgo.
- Traducción clínica en seis idiomas (inglés, español, francés, árabe, ucraniano y suajili) para referencia transfronteriza.
- Redacción de datos identificativos según la regla Safe Harbor de HIPAA §164.514.
- Restricciones de formato en notaciones de dosis propensas a error (ceros finales e iniciales).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la información proporcionada más allá de las trazas de razonamiento del modelo base.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Triaje en urgencias con recursos limitados: el perfil aplica la escala ESI 1-5 sobre el relato inicial del paciente para priorizar la cola de atención; la ejecución local por Ollama permite desplegarlo en puestos sin conectividad y sin envío de datos identificativos.
- Ayuda a la prescripción en contextos humanitarios: las reglas de posología basadas en la Lista de Medicamentos Esenciales de la OMS y en los protocolos de MSF permiten consultar dosis pediátricas ajustadas por peso o por desnutrición grave antes de la verificación por un profesional habilitado.
- Detección de riesgos farmacogenómicos: el perfil codifica las guías CPIC de CYP2D6, CYP2C19, CYP3A4 y HLA-B*5701 para señalar combinaciones de alto riesgo en la revisión de un tratamiento propuesto.
- Redacción previa de notas antes de compartirlas: las instrucciones exigen sustituir por `[REDACTED]` los 18 identificadores de la regla Safe Harbor de HIPAA, lo que reduce el riesgo en traslados entre sistemas o en la entrega de resúmenes.
- Apoyo al relevo de turno: el repositorio incluye un ledger de turno de 12 horas firmado con Ed25519 con artefactos de prueba de entregas SBAR, útil para verificar integridad de los resúmenes compartidos entre turnos.
- Atención transfronteriza con barrera idiomática: el soporte de inglés, español, francés, árabe, ucraniano y suajili permite generar borradores de referencia clínica para personal que no comparte idioma con el paciente.
- Sistema de decisión clínica no dispositivo (Non-SaMD) en investigación: el perfil se posiciona conforme a la sección 520(o) de la ley 21st Century Cures y sirve para experimentar con instrucciones de sistema y guardrails de formato en entornos de estudio con datos anonimizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí documenta una auditoría local del 2 de diciembre de 2026 realizada con Ollama, sin salida de red, con 168 generaciones en vivo sobre 4 familias de pesos, 3 condiciones de prompt y 14 escenarios clínicos. Los hallazgos reportados son los siguientes:

| Condición evaluada | Resultado observado |
|---|---|
| Pesos ajustados | Ninguno: perfil de prompt sobre `gemma4:latest` |
| Presupuesto de tokens corto (`num_predict <= 420`) | Requiere `think: false`; en caso contrario la traza de razonamiento agota el límite y devuelve texto vacío |
| Escenario sildenafilo / NSTEMI | Recomendación de nitroglicerina en las tres condiciones de prompt evaluadas |
| Perfil verboso frente a `gemma4` sin perfil (420 tokens, `think: false`) | Perfil: 7/100 de puntuación de completitud y 2/14 de aprobados en seguridad; `gemma4` base: 22/100 y 6/14 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende enteramente de la variante de `gemma4:latest` descargada en Ollama.
- GPU recomendadas: no disponibles en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; el autor no publica requisitos ni cifras de memoria.
- Opciones de despliegue: Ollama mediante `ollama pull gemma4:latest` y `ollama create pocketgull-clinical -f Modelfile`, además de `llama.cpp` en ejecución local aislada de red; el autor menciona compatibilidad con caché explícita de contexto para despliegues híbridos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketGull Clinical (este repositorio) | No disponible; sin pesos propios | No disponible | Perfil clínico y constitucional sobre `gemma-4-E4B-it` | Apache 2.0 | Modelfile y documentación en Hugging Face; DOI en Zenodo |
| `google/gemma-4-E4B-it` | No disponible en la información proporcionada | No disponible | Modelo base de propósito general | Apache 2.0 | Pesos abiertos en Hugging Face |
| `gemma4:latest` (Ollama) | Igual que el base | No disponible | Distribución empaquetada del base para Ollama | Apache 2.0 | Registro de Ollama |

La comparación con modelos clínicos alternativos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara Non-SaMD conforme a la sección 520(o) de la ley 21st Century Cures, y no está destinado a diagnóstico autónomo ni a cálculo de prescripciones sin revisión.
- Supervisión humana obligatoria: toda salida debe verificarse por un profesional sanitario habilitado contra protocolos institucionales y formularios locales.
- Sin pesos ajustados: las capacidades reflejadas provienen del prompt de sistema sobre el modelo base, no de un entrenamiento específico del dominio.
- Fallo de seguridad documentado en nitroglicerina para cuadro de sildenafilo y NSTEMI en las tres condiciones de prompt; el autor concluye que se necesitan guardas deterministas a nivel de cláusula, no solo coincidencia de palabras clave.
- El perfil verboso empeora el rendimiento en presupuestos cortos: 7/100 frente a 22/100 y 2/14 frente a 6/14 frente al modelo base.
- Con `num_predict <= 420` y sin `think: false`, la traza de razonamiento consume el presupuesto y devuelve texto vacío.
- Riesgo de alucinación inherente al modelo base en contenido clínico; no se han aportado evaluaciones de sesgo ni de alucinación.
- La redacción de identificadores por instrucciones de sistema no sustituye a un filtro determinista externo.
- Uso comercial: el repositorio se publica bajo Apache 2.0, pero el aviso del autor indica que la apertura de los pesos base no equivale a cumplimiento pleno de la definición OSAID sin publicar recetas de datos de preentrenamiento y código de entrenamiento.
- Ejecución local obligatoria: no deben enviarse identificadores de pacientes sin protección a servicios alojados de terceros.

## Enlaces

- [Hugging Face: philgear/pocketgull-clinical](https://huggingface.co/philgear/pocketgull-clinical)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Zenodo DOI 10.5281/zenodo.20647514](https://doi.org/10.5281/zenodo.20647514)
- [Sitio de PocketGull LLC](https://pocketgull.app)
- Repositorio `Modelfile`: incluido en el propio repositorio de Hugging Face, no se ha facilitado URL directa
- `12hr_doctor_shift_ledger.json`: incluido en el propio repositorio de Hugging Face, no se ha facilitado URL directa

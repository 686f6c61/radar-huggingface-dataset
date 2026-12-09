# TimesheetMe/timesheetme-lfm2.5-1.2b-release

## Resumen

TimesheetMe LFM2.5-1.2B es un ajuste fino del modelo LiquidAI/LFM2.5-1.2B-Instruct desarrollado por TimesheetMe, la empresa detrás de una aplicación de escritorio para Mac y Windows que genera partes de horas (timesheets) a partir de capturas de pantalla procesadas localmente. El modelo resuelve una tarea muy concreta: a partir del texto OCR de una captura de pantalla y de la lista de proyectos del usuario, devuelve en una sola llamada una entrada de timesheet de una frase, el proyecto correspondiente (o null) y un valor de confianza, en formato JSON.

Se trata de un modelo de 1.170.340.608 parámetros (~1,2 mil millones) distribuido en formato GGUF Q4_K_M para llama.cpp, con un tamaño de repositorio de 3,7 GB. Deriva de la arquitectura LFM2.5 de Liquid AI y está entrenado sobre datos sintéticos y pantallas reales pseudonimizadas. Su relevancia radica en que es un ejemplo de modelo vertical de borde (edge), diseñado para ejecutarse íntegramente en el ordenador del usuario sin enviar capturas a la nube.

La ficha debe leerse con una advertencia fundamental: no es un modelo abierto. Su licencia (TimesheetMe Model License v1.0) solo permite ejecutarlo dentro de la aplicación TimesheetMe. Cualquier uso externo, redistribución, ajuste fino o uso comercial distinto del previsto requiere permiso escrito del autor. Además, hereda la LFM Open License v1.0 del modelo base, aplicándose siempre el término más restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM2.5 de Liquid AI); detalles internos de atención no disponibles |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | en, fr |
| Licencia | timesheetme-model-license (TimesheetMe Model License v1.0) + LFM Open License v1.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct |
| Dataset de entrenamiento | timesheet_sft_v10 |
| Tamano del repositorio | 3,7 GB |
| Temperatura recomendada | 0 (con gramatica/JSON schema) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del LFM2.5-1.2B-Instruct de Liquid AI, una arquitectura transformer de aproximadamente 1,2 mil millones de parámetros. No se han publicado en la información disponible los detalles internos de la arquitectura (tipo de atención, número de capas, dimensión oculta ni longitud de contexto nativa). El ajuste se realizó sobre el dataset `timesheet_sft_v10`, compuesto por capturas de pantalla sintéticas (personas y proyectos generados, incluidos proyectos de vida personal) y pantallas reales pseudonimizadas, donde se sustituyeron personas, proyectos, clientes, instituciones, direcciones y correos electrónicos.

El entrenamiento cubre varias llamadas de la aplicación con los mismos prompts que esta utiliza: la generación de la entrada de timesheet y la selección de proyecto, la síntesis de sesión, la fusión de entradas, la reescritura de alto nivel, la extracción de palabras clave de proyecto y la comprobación de nombres de persona. La salida se estructura como JSON con las claves `summary` (cadena), `project_number` (número o null) y `confidence` (número), y se recomienda decodificación con temperatura 0 y una gramática o JSON schema que fuerce esas tres claves. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de entradas de timesheet de una frase a partir de texto OCR de capturas de pantalla.
- Selección del proyecto correspondiente de una lista dada, con posibilidad de devolver null cuando no aplica.
- Salida estructurada en JSON con tres claves fijas (`summary`, `project_number`, `confidence`), apta para decodificación con gramática.
- Síntesis de sesión y fusión de entradas de timesheet.
- Reescritura de alto nivel de descripciones de trabajo.
- Extracción de palabras clave de proyecto.
- Comprobación de nombres de persona.
- Multilingüe limitado: inglés y francés; los resúmenes siguen el idioma de la pantalla.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión nativa (recibe texto OCR, no imágenes), audio ni modo de razonamiento explícito.

## Casos de uso

- Generación automática de partes de horas en la aplicación TimesheetMe: el modelo recibe el OCR de una captura y la lista de proyectos del usuario y devuelve la entrada y el proyecto en una sola llamada, eliminando la necesidad de cronómetros manuales.
- Clasificación de actividad por proyecto: gracias a la salida `project_number` con null permitido, el modelo puede decidir si una pantalla corresponde a un proyecto facturable o a actividad personal, integrándose en el flujo de facturación de la app.
- Fusión y consolidación de entradas: la capacidad de entry merge permite agrupar varias capturas de una misma sesión de trabajo en una sola entrada de timesheet coherente.
- Reescritura de descripciones para informes: la función de high-level rewrite permite transformar descripciones técnicas o fragmentadas en texto legible para clientes o facturas.
- Extracción de palabras clave de proyecto: útil para etiquetar y organizar proyectos dentro de la aplicación a partir del contenido de las pantallas.
- Verificación de nombres de persona: la comprobación de nombres ayuda a evitar atribuciones erróneas en las entradas antes de que el usuario las revise.
- Procesamiento local con privacidad: al ejecutarse en el dispositivo del usuario mediante llama.cpp dentro de la app, las capturas y el texto OCR no salen del ordenador, lo que lo hace adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de validación sobre personas sintéticas retenidas (held-out):

| Metrica | Resultado |
|---|---|
| Precision de proyecto (incluye "sin proyecto") | 93,6% |
| Precision de proyecto con descripciones degradadas | 89,9% |
| Precision de proyecto en personas de vida personal | 84,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantización Q4_K_M de ~1,2 mil millones de parámetros, el peso del modelo ronda los 0,8-1 GB; con overhead de contexto y runtime de llama.cpp, se puede estimar un uso de memoria en torno a 1,5-2,5 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) debería poder ejecutarlo.
- Cabe en GPU consumer: sí, por el tamaño del modelo y la cuantización Q4_K_M, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: llama.cpp (formato GGUF). El autor prohíbe explícitamente su uso mediante Ollama, LM Studio, Jan, Docker o cualquier API alojada fuera de la aplicación TimesheetMe.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Uso permitido |
|---|---|---|---|---|---|
| TimesheetMe LFM2.5-1.2B | ~1,17 B | no disponible | TimesheetMe Model License v1.0 + LFM Open License v1.0 | GGUF Q4_K_M | Solo dentro de la app TimesheetMe |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | ~1,2 B | no disponible | LFM Open License v1.0 | safetensors y otros | Según LFM Open License v1.0 |
| Otros modelos de ~1-2 B para tareas de extracción | no disponible | no disponible | variable | variable | variable |

No se dispone de datos de rendimiento comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia muy restrictiva: solo se permite ejecutar el modelo dentro de la aplicación TimesheetMe; se prohíbe su uso en otro software, redistribución, conversión, re-cuantización, ajuste fino, destilación y uso comercial distinto del previsto, salvo permiso escrito.
- Cualquier incumplimiento de la licencia la extingue automáticamente y obliga a borrar todas las copias (sección 6).
- El modelo se entrega "tal cual", sin garantía; el autor advierte que la salida puede ser errónea y que deben revisarse los timesheets y facturas antes de enviarlos.
- Riesgo de alucinación: al generar texto libre en el campo `summary`, puede producir descripciones inexactas del contenido de la pantalla.
- Idiomas limitados a inglés y francés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Precisión no perfecta: entre el 84,0% y el 93,6% según el escenario de validación, con caída notable en descripciones degradadas y en proyectos de vida personal.
- El prompt está embebido en la aplicación; el modelo no está pensado para recibir prompts arbitrarios.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos y pantallas pseudonimizadas puede heredar sesgos de esos datos.
- Sujeto también a la LFM Open License v1.0 del modelo base, incluido su umbral de uso comercial; prevalece el término más restrictivo.
- Los nombres "TimesheetMe", "Liquid AI" y "LFM" no están licenciados con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimesheetMe/timesheetme-lfm2.5-1.2b-release
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Aplicación TimesheetMe: https://timesheetme.com/
- Cómo funciona la IA local: https://timesheetme.com/local-ai-timesheet/
- Contacto para licencias: support@timesheetme.com

# philgear/pocketgull-edge

## Resumen

PocketGull Edge E2B es un perfil de configuracion para Ollama (Modelfile) publicado por philgear y mantenido por el proyecto PocketGull, orientado a triaje clinico rapido en dispositivos de borde. No contiene pesos binarios: define una configuracion sobre el modelo base google/gemma-4-E2B-it, que se descarga por separado desde la biblioteca de Ollama mediante la etiqueta gemma4:e2b. El perfil fija parametros de muestreo conservadores (temperatura 0.1, top_p 0.9) y una serie de reglas de seguridad clinica.

El problema que aborda es la ejecucion local, sin conexion y sin salida de datos, de asistencia a la decision clinica en entornos con recursos limitados, como puestos de cabecera, estaciones de trabajo aisladas o navegadores con WebGPU. Las reglas que impone el perfil incluyen la prevencion de errores decimales segun criterios ISMP, directrices de redaccion segura para la desidentificacion de datos conforme a HIPAA §164.514 (Safe Harbor), referencias a protocolos de crisis de la lista de medicamentos esenciales de la OMS y un lenguaje no alarmista de enfoque salutogenico.

Su relevancia actual radica en que ejemplifica un patron de distribucion ligero para modelos de borde: en lugar de replicar gigabytes de pesos, el repositorio versiona unicamente la configuracion y la documentacion de gobernanza, lo que facilita la auditoria y el despliegue en entornos con restricciones de privacidad. El modelo base es pequeno (familia E2B de Gemma 4), lo que permite inferencia de baja latencia en hardware modesto. La licencia declarada es Apache 2.0 tanto para el repositorio como para los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la model card; heredada del modelo base google/gemma-4-E2B-it) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de la distribucion de gemma4:e2b en Ollama) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (repositorio y pesos base) |
| Formato de pesos | Ninguno incluido en el repositorio; Modelfile de Ollama que referencia gemma4:e2b |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni documenta el proceso de entrenamiento del modelo base. Se trata de un Modelfile de Ollama que parte de google/gemma-4-E2B-it (instruccion FROM gemma4:e2b) y sobreescribe parametros de generacion: temperatura 0.1 y top_p 0.9. La arquitectura concreta, el numero de tokens de entrenamiento, la composicion del dataset y si hubo etapas de RLHF o DPO no se especifican en la informacion disponible.

La innovacion del perfil no es arquitectonica, sino de gobernanza y configuracion: incorpora en el prompt de sistema reglas operativas para triaje clinico (seguridad decimal ISMP, redaccion HIPAA Safe Harbor, referencia a protocolos de crisis de la OMS y tono no alarmista), disenado para ejecucion completamente local con cero telemetria y cero salida de datos (zero egress). Existe ademas una referencia de procedencia cientifica abierta mediante un DOI de Zenodo (10.5281/zenodo.20647514).

## Capacidades

- Generacion de texto en ingles orientada a triaje clinico y asistencia a la decision, heredada del modelo base.
- Aplicacion de reglas de seguridad en la generacion: prevencion de confusiones decimales en dosis (ISMP), guias de desidentificacion de identificadores de paciente (HIPAA §164.514 Safe Harbor) y lenguaje no alarmista.
- Referencia a protocolos de crisis basados en la lista de medicamentos esenciales de la OMS.
- Ejecucion local sin conexion (air-gapped) con cero telemetria y cero transmision de datos.
- Compatibilidad con flujos de despliegue en Ollama local, acompanantes moviles sin conexion y patrones WebGPU en navegador.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje en puesto de cabecera: el perfil esta pensado como configuracion de referencia para el componente Skimmer (Rapid Edge Triage), de modo que un profesional sanitario puede obtener orientacion estructurada en un dispositivo local de baja latencia sin enviar datos fuera de la red.
- Estaciones de trabajo aisladas en entornos sanitarios: al ejecutarse con Ollama y sin conexion, encaja en instalaciones con requisitos de cumplimiento estrictos donde no se permite trafico saliente ni telemetria.
- Borrador de notas clinicas con desidentificacion: las reglas de redaccion HIPAA Safe Harbor del perfil ayudan a producir textos que evitan exponer identificadores directos antes de su revision humana.
- Formacion y simulacion clinica: el tono no alarmista y la prevencion de errores decimales lo hacen util en escenarios de practica para entrenar la lectura critica de recomendaciones generadas.
- Despliegue en navegador con WebGPU: para aplicaciones de acompanamiento en cliente que requieren inferencia local sin servidor intermedio, eliminando la dependencia de infraestructura en la nube.
- Prototipado de asistentes de borde con requisitos de auditoria: al no incluir pesos binarios, el repositorio es facil de revisar por equipos de cumplimiento, que solo auditan la configuracion y la documentacion de gobernanza.
- Investigacion reproducible: la publicacion con DOI de Zenodo permite citar y versionar la configuracion exacta usada en estudios sobre asistencia clinica local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano efectivo de gemma4:e2b y de la cuantizacion elegida al descargarlo con Ollama, dato que no se especifica.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el perfil esta dirigido a dispositivos de borde y moviles, lo que sugiere requisitos moderados, pero no se aportan cifras.
- Opciones de despliegue: Ollama (flujo principal: ollama pull gemma4:e2b; ollama create pocketgull-edge:e2b -f Modelfile; ollama run pocketgull-edge:e2b), acompanante movil sin conexion y ejecucion en navegador mediante WebGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| PocketGull Edge E2B | Modelfile de Ollama sobre Gemma 4 E2B | No disponible | No disponible | Apache 2.0 | Perfil clinico con reglas ISMP, HIPAA y OMS; sin pesos incluidos |
| google/gemma-4-E2B-it | Modelo base de pesos abiertos | No disponible | No disponible | Apache 2.0 | Modelo subyacente; sin reglas clinicas especificas de este perfil |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara explicitamente como Software as a Medical Device no autorizado (Non-SaMD), amparado en la guia de no-dispositivo de la seccion 520(o) de la FDA 21st Century Cures Act. No debe usarse para triaje autonomo ni dosificacion automatizada.
- Requiere supervision humana: toda salida debe ser verificada por personal clinico cualificado frente a los protocolos de la institucion.
- Solo ingles: el unico idioma declarado es en, lo que limita su uso en entornos hispanohablantes sin traduccion intermedia.
- Sin pesos en el repositorio: el despliegue depende de la disponibilidad de gemma4:e2b en Ollama; no hay binarios versionados que garanticen reproducibilidad bit a bit en el propio repositorio.
- Modelo base pequeno: la familia E2B implica menor capacidad de razonamiento que modelos mayores; el riesgo de alucinacion en contenido clinico es relevante y exige revision.
- La licencia Apache 2.0 del modelo base no cumple, segun el propio autor, la definicion OSAID de IA de codigo abierto al no publicarse datasets de preentrenamiento ni codigo de entrenamiento.
- Sin telemetria ni salida de datos por diseno, pero la seguridad depende de que el despliegue respete esa configuracion (por ejemplo, no exponer el servicio Ollama a la red).
- No hay datos publicados de benchmarks, cuantizacion ni contexto, lo que impide estimar rendimiento cuantitativo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/philgear/pocketgull-edge
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Organizacion: https://pocketgull.app
- Procedencia cientifica (DOI): https://doi.org/10.5281/zenodo.20647514
- Modelfile en el repositorio: ./Modelfile (relativo a la raiz del repositorio de Hugging Face)

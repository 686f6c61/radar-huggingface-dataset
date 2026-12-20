# TreyPrograms/Agentic-MiniCPM5-2B-GGUF

## Resumen

Agentic-MiniCPM5-2B-GGUF es la distribucion en formato GGUF de Agentic MiniCPM5 2B, un ajuste fino orientado a programacion agentica y uso de herramientas sobre el modelo base openbmb/MiniCPM5-2B, publicado por TreyPrograms bajo licencia Apache 2.0. El modelo esta disenado para flujos de trabajo de agentes de codigo: planificar, leer ficheros, editar, ejecutar pruebas, verificar y resumir resultados.

El ajuste conserva el formato nativo de herramientas de MiniCPM5: las herramientas se pasan como esquemas JSON, la plantilla de chat las inyecta dentro de etiquetas tools y el modelo emite llamadas con etiquetas function y param, recibiendo los resultados en etiquetas tool_response. Por defecto opera en modo sin razonamiento (no-think) y permite activar un modo de razonamiento mediante enable_thinking=true en la plantilla.

Su relevancia practica radica en ofrecer un modelo de 2B parametros cuantizado en una amplia gama de precisiones (desde F32 hasta Q1_0) ejecutable con llama.cpp, lo que facilita su despliegue en hardware modesto para tareas de asistencia a la programacion y automatizacion de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5; arquitectura concreta no detallada en la model card) |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base MiniCPM5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M (recomendada), Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atencion ni innovaciones tecnicas). Se trata de un ajuste fino del modelo openbmb/MiniCPM5-2B, de 2B parametros, especializado en tareas de programacion agentica y uso de herramientas.

El entrenamiento se ha orientado a un bucle agentico completo: planificacion, lectura de ficheros, edicion, ejecucion de pruebas, verificacion y resumen. El modelo utiliza el formato de llamada a herramientas nativo de MiniCPM5, con inyeccion de esquemas JSON por parte de la plantilla de chat y respuestas estructuradas en etiquetas function, param y tool_response, incluyendo CDATA para valores multilinea. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y asistencia a la programacion en flujos agenticos.
- Llamada a herramientas (tool calling) con el formato nativo de MiniCPM5: esquemas JSON inyectados por la plantilla de chat y llamadas con etiquetas function y param.
- Ejecucion de flujos multi-paso: planificar, leer ficheros, editar, ejecutar pruebas, verificar y resumir.
- Modo de razonamiento opcional activable con enable_thinking=true en la plantilla de chat (por defecto, no-think).
- Manejo de valores multilinea en parametros de herramientas mediante CDATA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Automatizacion de tareas de refactorizacion en repositorios: el modelo puede leer ficheros con read_file, proponer ediciones y verificar los cambios ejecutando pruebas, siguiendo el bucle planificar-editar-verificar para el que fue ajustado.
- Asistente de CI/CD para diagnostico de fallos: integrado mediante tool calling, puede inspeccionar logs y ficheros de configuracion, ejecutar comandos de prueba y resumir la causa raiz de un fallo de build.
- Agente de correccion de errores en entornos de desarrollo: con el modo de razonamiento activado (enable_thinking=true), el modelo puede analizar un fallo, planificar hipotesis y validarlas ejecutando pruebas antes de aplicar un parche.
- Generacion de scripts y utilidades de linea de comandos: el modelo produce codigo y puede verificar su funcionamiento ejecutandolo como herramienta, lo que reduce iteraciones manuales.
- Automatizacion de tareas de mantenimiento de codigo (actualizacion de dependencias, migraciones de API): el agente lee los ficheros afectados, aplica cambios y ejecuta la suite de pruebas para confirmar que no hay regresiones.
- Despliegue local en estaciones de trabajo con GPU de consumo: al estar disponible en GGUF con cuantizaciones desde Q4_K_M hasta Q1_0, puede ejecutarse con llama.cpp en equipos sin aceleradores de datacenter para asistencia de codigo offline.
- Prototipado de agentes con formato de herramientas estructurado: util para desarrolladores que necesitan probar pipelines de agentes con llamadas a funciones en un modelo pequeno y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 2B parametros en GGUF, las cuantizaciones Q4_K_M ocupan del orden de 1,2-1,5 GB y las de menor bit (Q2_0, Q1_0) menos de 1 GB, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de 2B y la disponibilidad de cuantizaciones GGUF, pero el autor no publica requisitos concretos.
- Opciones de despliegue: llama.cpp, con el ejemplo proporcionado en la model card: `llama-cli -m agentic-minicpm5-2b-Q4_K_M.gguf -c 4096 -t 4 --jinja`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni comparativas en la informacion disponible. Como referencia estructural, el modelo se apoya en openbmb/MiniCPM5-2B (2B parametros, misma licencia Apache 2.0) como base, y se distribuye en GGUF frente a otros formatos de pesos; no hay datos para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del ajuste fino.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de 2B parametros, la fiabilidad en tareas complejas de razonamiento y codigo puede ser limitada en comparacion con modelos de mayor tamano.
- Longitud de contexto: no disponible; el ejemplo de uso fija -c 4096, por lo que el contexto efectivo en despliegue dependera de la configuracion.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue mas alla del ingles y el chino habituales en el modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM5-2B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion ni pruebas independientes.
- El modelo depende de la plantilla de chat con soporte Jinja (--jinja en llama.cpp) para la inyeccion correcta de herramientas; sin ella, el tool calling no funcionara segun el formato documentado.
- El autor se identifica como "a non-profit goofy fine-tune company", lo que sugiere un proyecto no profesional sin garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Agentic-MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

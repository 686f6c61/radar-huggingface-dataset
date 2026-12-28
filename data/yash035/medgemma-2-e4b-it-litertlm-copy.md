# yash035/medgemma-2-e4b-it-litertlm-copy

## Resumen

Este repositorio es una copia sin modificaciones del archivo `medgemma-2-e4b-it.litertlm`, publicado por el usuario yash035 para que la aplicación Nirolekh pueda descargarlo. No se trata de un modelo nuevo ni de un fine-tuning: el contenido es idéntico al del repositorio original `litert-community/medgemma-2-e4b-it-litert-lm`, que es la fuente oficial para consultar la documentación técnica y la explicación del modelo.

El modelo subyacente es MedGemma 2 E4B IT en formato LiteRT-LM, un modelo de la familia MedGemma de Google orientado a aplicaciones clínicas, distribuido como archivo binario único para ejecución en dispositivo (*on-device*). El nombre E4B indica un modelo de 4.000 millones de parámetros en el *checkpoint*; no se especifica si usa mezcla de expertos (MoE), por lo que no se puede confirmar parámetros activos.

Su relevancia es limitada: la página actúa como espejo para consumo de una aplicación concreta, con 0 descargas y 0 *likes* en el momento de la consulta, creada y actualizada el 28 de diciembre de 2026. La licencia HAI-DEF impone restricciones de uso relevantes para cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo MedGemma 2 E4B IT empaquetado en formato LiteRT-LM para ejecución en dispositivo) |
| Parametros totales | 4.000 millones (según la denominación E4B; no se detalla en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un único archivo `.litertlm` preempaquetado) |
| Idiomas soportados | no disponibles |
| Licencia | health-ai-developer-foundations (HAI-DEF, sección 3.2 de los términos) |
| Formato de pesos | LiteRT-LM (archivo único `medgemma-2-e4b-it.litertlm`, 4.692.606.976 bytes) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en esta página. La model card indica únicamente que se trata de una copia literal de un archivo de 4.692.606.976 bytes con SHA-256 `559f7104cf562b26d201019879ab3f122b5566817915bdb3b86099c3e6f4d793`, extraído de `litert-community/medgemma-2-e4b-it-litert-lm` en la revisión `077ef7b1dcf9f25bc846966d45fbe7f9264a3ddc`.

Tampoco se detallan el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. La denominación "IT" sugiere instrucción-tuning, pero sin detalles verificables en la información proporcionada. Para obtener datos de arquitectura y entrenamiento, debe consultarse la página original del modelo en la comunidad LiteRT.

## Capacidades

- Generación de texto orientada al dominio médico y sanitario, según la denominación MedGemma del modelo base.
- Ejecución en dispositivo mediante el runtime LiteRT-LM, sin necesidad de servidor externo.
- Se distribuye como archivo binario único que integra pesos y runtime.
- No se documentan en esta página capacidades de *tool calling*, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta el soporte multilingüe.

## Casos de uso

- Aplicaciones móviles sanitarias sin conectividad: el formato LiteRT-LM y el tamaño de 4,7 GB permiten integrar inferencia local en una app (como Nirolekh) para consultas médicas orientativas en dispositivos con capacidad de almacenamiento y memoria adecuada.
- Asistentes de triaje informativo en atención primaria: el modelo puede responder preguntas generales sobre síntomas o educación sanitaria, siempre con supervisión clínica y sin sustituir el diagnóstico profesional.
- Verificación de integridad de descargas en pipelines: el SHA-256 publicado permite automatizar comprobaciones de integridad del archivo antes de desplegarlo en aplicaciones cliente.
- Distribución reproducible en entornos aislados: como copia identificada con revisión del repositorio origen, sirve para fijar una versión concreta del artefacto en un entorno sin acceso continuo a Hugging Face.
- Pruebas de integración del runtime LiteRT-LM: útil para prototipar el desempeño del runtime en dispositivo sin depender de descargas desde repositorios comunitarios.
- Escenarios con datos clínicos sensibles que no pueden salir del dispositivo: la inferencia local reduce la exposición de información del paciente a servicios en la nube.
- Educación y formación en ciencias de la salud: generación de explicaciones de conceptos médicos para uso divulgativo, con las advertencias y restricciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada no disponible para cuantizaciones específicas; el artefacto único ocupa 4,7 GB en disco, lo que da una cota inferior aproximada de memoria para cargarlo.
- GPU recomendadas: no disponible. El formato LiteRT-LM está pensado para ejecución en dispositivo (móvil y *edge*), aunque no se detallan aceleradores concretos compatibles.
- Compatibilidad con GPU de consumo: no disponible; no puede confirmarse en tarjetas concretas como RTX 4090 o similares.
- Opciones de despliegue: runtime LiteRT-LM (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y *throughput*: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas que permitan una comparación con alternativas como MedGemma 1, modelos generalistas de 4B o Gemma estándar. La comparativa más relevante es con el propio repositorio origen:

| Aspecto | Esta copia (`yash035`) | Original (`litert-community`) |
|---|---|---|
| Contenido del archivo | Idéntico (misma revisión y SHA-256) | Idéntico |
| Documentación técnica | No incluida; remite al original | Documentación y explicación del modelo |
| Mantenimiento | Copia puntual del 28-12-2026 | Repositorio comunitario de referencia |
| Licencia | HAI-DEF (se arrastra del original) | HAI-DEF |
| Descargas / likes | 0 / 0 | No disponible en esta consulta |

## Limitaciones y advertencias

- El modelo puede equivocarse; la propia model card indica que lo que escribe no sustituye a un médico.
- La licencia HAI-DEF (Health AI Developer Foundations Terms of Use) restringe actividades como practicar medicina sin licencia, usos que puedan hacer que una autoridad sanitaria considere a Google fabricante de un dispositivo médico, y usos ilegales.
- Si se redistribuye el archivo, deben acompanarse los términos, las restricciones y `Notice.txt`.
- Esta página y la aplicación Nirolekh no están hechas, revisadas ni recomendadas por Google.
- Al ser una copia literal de un archivo de terceros, no se cubren parches de seguridad ni actualizaciones del original; conviene usar el repositorio origen para uso distinto al de la app mencionada.
- Riesgo de alucinación en contenidos médicos sin cuantificar; no hay benchmarks publicados en esta ficha.
- No hay información disponible sobre sesgos, idiomas soportados, límites de contexto ni compatibilidad con cuantizaciones adicionales.
- Uso comercial sujeto a la licencia HAI-DEF; no es una licencia permisiva al estilo Apache 2.0.

## Enlaces

- Página de esta copia en Hugging Face: https://huggingface.co/yash035/medgemma-2-e4b-it-litertlm-copy
- Repositorio original: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Términos de la licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Política de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Fichas auxiliares incluidas en el repositorio: `TERMS.txt`, `PROHIBITED_USES.txt`, `Notice.txt`
- Verificación de integridad: `sha256sum medgemma-2-e4b-it.litertlm` (SHA-256 `559f7104cf562b26d201019879ab3f122b5566817915bdb3b86099c3e6f4d793`)

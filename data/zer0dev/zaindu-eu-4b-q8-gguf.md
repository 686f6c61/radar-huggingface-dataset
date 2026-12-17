# Zer0Dev/zaindu-eu-4b-Q8-GGUF

## Resumen

Zer0Dev/zaindu-eu-4b-Q8-GGUF es una cuantizacion GGUF en 8 bits del modelo google/medgemma-4b-it, ajustada y orientada al euskera (codigo de idioma `eu`) y al dominio de enfermeria. Lo publica el usuario Zer0Dev en Hugging Face como modelo experimental, con etiquetas que lo describen como conversacional y compatible con endpoints. El modelo base, MedGemma 4B IT, es un modelo multimodal de Google derivado de la familia Gemma 3, disenado para tareas clinicas y medicas.

El interes de esta ficha radica en que combina tres elementos poco frecuentes: un modelo base medico de 4.000 millones de parametros, una adaptacion al euskera y una cuantizacion Q8 en formato GGUF pensada para despliegue local. El repositorio ocupa 4,1 GB y los metadatos del Hub indican 3.880.263.168 parametros. La licencia es `health-ai-developer-foundations` (etiquetada como `other` en el Hub) y el acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Conviene senalar que la informacion publica disponible es escasa: no hay pipeline declarado, no hay resultados de benchmarks y el numero de descargas es cero en el momento de la consulta. Esta ficha recoge todo lo que consta en los metadatos y marca explicitamente como "no disponible" cualquier dato que no se haya publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: google/medgemma-4b-it, familia Gemma 3) |
| Parametros totales | 3.880.263.168 (3,88 B) |
| Parametros activos | No aplica (no es un modelo MoE, segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (GGUF, 8 bits); el repositorio contiene unicamente la variante Q8 |
| Idiomas soportados | Euskera (`eu`), segun los metadatos del Hub |
| Licencia | health-ai-developer-foundations (etiquetada como `other`) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 4,1 GB |
| Modelo base | google/medgemma-4b-it |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Dominio declarado | Enfermeria (`nursing`), experimental |

## Arquitectura y entrenamiento

Los metadatos del Hub indican que el modelo deriva de `google/medgemma-4b-it` mediante cuantizacion a 8 bits en formato GGUF. No se publican en la informacion disponible detalles sobre la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones de embeddings), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco consta informacion sobre el procedimiento de adaptacion al euskera ni sobre el ajuste al dominio de enfermeria: no se especifica si se trato de fine-tuning supervisado, ajuste con LoRA, destilacion o simplemente una evaluacion en ese idioma y dominio.

La unica innovacion tecnica verificable es la propia cuantizacion Q8 en GGUF, que reduce el peso del modelo base de 4B a un repositorio de 4,1 GB y permite su ejecucion con runtimes compatibles con GGUF (llama.cpp, Ollama, entre otros). Al tratarse de una cuantizacion de 8 bits, la perdida de calidad respecto al modelo en precision completa deberia ser reducida, aunque no se han publicado evaluaciones que lo confirmen. No consta el uso de decodificacion especulativa, atencion lineal ni otras tecnicas avanzadas.

## Capacidades

- Generacion de texto conversacional en euskera, segun los metadatos del modelo.
- Capacidades clinicas y de enfermeria heredadas del modelo base MedGemma 4B IT (orientacion a preguntas y respuestas de ambito sanitario).
- Soporte multimodal potencial heredado de MedGemma 4B IT (vision), aunque no se confirma en la informacion disponible para esta cuantizacion concreta.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta modo de razonamiento explicito ni etiquetas think.
- Cobertura multilingue: unicamente euskera declarado en los metadatos; no se especifica si conserva capacidades en castellano o ingles del modelo base.

## Casos de uso

- Asistencia en enfermeria en euskera: el modelo puede responder consultas de personal sanitario o pacientes vascoparlantes sobre cuidados basicos, procedimientos y educacion para la salud, aprovechando el ajuste declarado al dominio `nursing` y al idioma `eu`.
- Despliegue local en entornos sanitarios con requisitos de privacidad: al ser un GGUF Q8 de 4,1 GB, puede ejecutarse en equipos sin conexion a la nube, lo que facilita el cumplimiento de normativas de proteccion de datos en centros de salud.
- Prototipado de asistentes conversacionales en euskera: util para equipos que necesiten un chatbot de dominio sanitario en una lengua minoritaria, donde existen pocas alternativas open source.
- Educacion y formacion de estudiantes de enfermeria: el modelo puede actuar como tutor conversacional en euskera para repasar conceptos clinicos, siempre con supervision humana.
- Investigacion en NLP para lenguas de bajos recursos: sirve como punto de partida para estudiar el rendimiento de modelos medicos cuantizados en euskera y comparar con el modelo base.
- Integracion en pipelines de inferencia compatibles con GGUF: mediante llama.cpp u Ollama, puede incorporarse a aplicaciones internas que expongan una API conversacional en euskera.
- Evaluacion comparativa de cuantizaciones: al ser una variante Q8 de MedGemma 4B IT, permite medir la degradacion de calidad frente al modelo original en tareas clinicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para el archivo Q8 de 4,1 GB, mas el overhead del runtime y la cache KV (el contexto concreto no esta disponible).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. En entornos profesionales, A10, L4, A100 o H100 funcionan sin problema, aunque estan sobredimensionadas para un modelo de 4B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con al menos 6 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF. No consta soporte verificado para vLLM o TGI, que habitualmente requieren pesos en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Acceso |
|---|---|---|---|---|---|---|
| Zer0Dev/zaindu-eu-4b-Q8-GGUF | 3,88 B | No disponible | Euskera | health-ai-developer-foundations | GGUF Q8 | Restringido |
| google/medgemma-4b-it | ~4 B | No disponible | Multilingue (segun modelo base) | health-ai-developer-foundations | Safetensors | Restringido |
| Gemma 3 4B IT | ~4 B | No disponible | Multilingue | Gemma Terms of Use | Safetensors, GGUF | Abierto con aceptacion de terminos |

La comparativa se limita al modelo base y a la familia Gemma 3, ya que no se dispone de informacion sobre otras adaptaciones al euskera en el dominio sanitario. La principal diferencia de esta variante es el formato GGUF Q8 y su orientacion declarada al euskera y a enfermeria; el rendimiento relativo frente al modelo base no puede evaluarse sin benchmarks publicados.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones de la licencia `health-ai-developer-foundations` en Hugging Face antes de descargar el modelo.
- Licencia con condiciones especificas para uso sanitario: conviene revisar los terminos completos antes de cualquier despliegue comercial o clinico, ya que la licencia del modelo base impone restricciones adicionales.
- Modelo experimental: la etiqueta `experimental` y la ausencia de benchmarks sugieren que no debe usarse en produccion clinica sin validacion previa.
- Riesgo de alucinacion: como todo modelo de lenguaje de 4B, puede generar informacion medica incorrecta; en un contexto sanitario esto es especialmente critico y requiere supervision profesional.
- Cobertura linguistica limitada: solo se declara euskera; no consta el comportamiento en castellano ni en otras lenguas.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que dificulta planificar conversaciones multi-turno largas.
- Sin datos de sesgo: no se han publicado analisis de sesgos ni evaluaciones de seguridad.
- Cuantizacion Q8: aunque la perdida de calidad es normalmente baja, no hay evaluaciones que confirmen el impacto en tareas clinicas.
- Repositorio con cero descargas en el momento de la consulta: no existe validacion comunitaria ni informes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Zer0Dev/zaindu-eu-4b-Q8-GGUF
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Licencia health-ai-developer-foundations: https://huggingface.co/google/health-ai-developer-foundations

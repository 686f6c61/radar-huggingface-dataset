# Vecburn/VecitAI-Mini-4B

## Resumen
VecitAI-Mini-4B es un modelo de lenguaje conversacional especializado en la explicación de resultados de pruebas de encendido en caliente (hot-fire) de motores cohete. Lo desarrolla Vecburn, empresa cuyo software ayuda a equipos de propulsión a localizar fallos analizando datos de pruebas mediante comprobaciones físicas, patrones de fallo conocidos y comparación con ensayos nominales, todo ejecutándose localmente sin conexión a internet.

El modelo se publica en Hugging Face con arquitectura declarada `phi3`, 3.836.021.760 parámetros totales y pesos en safetensors bajo licencia MIT, con capacidad de generación de texto conversacional. Su propuesta diferencial no es el rendimiento generalista, sino la especialización: leer datos de ensayo y traducirlos a explicaciones en lenguaje llano con sugerencias de verificación, manteniendo un flujo de solo lectura para no modificar los datos originales del equipo.

Es relevante ahora por la combinación de tamaño compacto (~3,8 mil millones de parámetros), ejecución offline y licencia permisiva, lo que facilita su despliegue en entornos de ingeniería con requisitos de confidencialidad. La información pública disponible es escasa (87 descargas, 1 like, sin benchmarks ni detalles de entrenamiento en la model card), por lo que varias especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | phi3 (transformers) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors; no se documentan variantes GGUF o GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 8,6 GB) |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-25 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento
El modelo se declara bajo la arquitectura `phi3` de la libreria `transformers`, con 3.836.021.760 parametros totales registrados en los metadatos del Hub y pesos en formato safetensors (repositorio de 8,6 GB). No se especifica en la model card el numero de capas, la dimension de los embeddings, el mecanismo de atencion ni el tamanio de ventana de contexto.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica indicacion funcional de la model card es su orientacion a explicar resultados de hot-fire y sugerir comprobaciones posteriores, ademas de su capacidad de leer datos de prueba sin modificarlos.

## Capacidades
- Generacion de texto conversacional en ingles, orientada a explicaciones en lenguaje llano.
- Interpretacion de resultados de pruebas de encendido en caliente de motores cohete y sugerencia de verificaciones siguientes.
- Lectura (solo lectura) de datos de prueba, sin modificarlos.
- Ejecucion offline: el flujo descrito por Vecburn no requiere conexion a internet, lo que permite mantener los datos de ensayo en el equipo del usuario.
- Integracion con el ecosistema transformers: compatible con text-generation-inference y endpoints.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: solo ingles (`en`).

## Casos de uso
- Analisis post-ensayo de hot-fire: el modelo traduce datos de sensores y telemetria a un resumen en lenguaje llano, señalando anomalias detectadas y que comprobar a continuacion. Es adecuado por su especializacion declarada por Vecburn en motores cohete.
- Revision de repetibilidad entre ensayos: comparar la ejecucion actual con una nominal para detectar desviaciones, aprovechando la orientacion del modelo a la comparacion con un ensayo normal.
- Asistente de diagnostico offline en bancos de pruebas: despliegue en el portatil o estacion del equipo sin acceso a red, manteniendo los datos en local y sin exponerlos a servicios externos.
- Documentacion tecnica de incidentes: generar borradores de informes de fallo en tiempo casi real tras cada disparo, con explicaciones comprensibles para perfiles no especialistas.
- Formacion de personal: uso conversacional para responder preguntas sobre resultados y patrones de fallo conocidos, con un modelo pequeno (~3,8B) y licencia MIT.
- Integracion en herramientas de Vecburn: el modelo puede actuar como capa de explicacion dentro del software de Vecburn, que ya aplica comprobaciones fisicas y patrones de fallo.
- Soporte a pipelines de test en produccion: integracion via text-generation-inference o endpoints para servir respuestas sobre resultados de ensayo bajo demanda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de dominio (por ejemplo, exactitud al identificar fallos en hot-fire).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion publicada. Como referencia orientativa por tamano (~3,8B parametros), en fp16 se situaria en el orden de 7,7-8 GB y en cuantizaciones de 8 bits o 4 bits por debajo de ~5 GB, aunque el modelo no publica variantes cuantizadas ni estas cifras.
- GPU recomendadas: no especificadas por el autor. Por tamano, un modelo de 3,8B puede ejecutarse en GPUs de gama consumer y profesional habituales; no hay datos oficiales de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente si por numero de parametros, pero no hay confirmacion ni lista de modelos concretos en los datos disponibles.
- Opciones de despliegue: transformers, text-generation-inference y endpoints (segun los tags y la libreria declarada). No se documentan integraciones con Ollama, llama.cpp ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VecitAI-Mini-4B | 3.836.021.760 | no disponible | Explicacion de hot-fire de motores cohete, offline | MIT | Hugging Face (87 descargas) |
| Phi-3-mini (referencia de arquitectura declarada) | ~3,8B | no disponible en esta ficha | Generalista | MIT | Hugging Face |
| Alternativas especializadas en dominio aeroespacial | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite establecer una comparativa cuantitativa con modelos de las mismas caracteristicas: no hay benchmarks publicados ni detalles de entrenamiento. La referencia a Phi-3-mini se incluye unicamente porque la arquitectura declarada del modelo es `phi3`, no porque se haya verificado un rendimiento equivalente.

## Limitaciones y advertencias
- Datos publicos muy escasos: 87 descargas, 1 like y una model card breve sin benchmarks, sin detalles de entrenamiento y sin especificaciones de contexto.
- Especializacion estrecha: esta orientado a explicar resultados de hot-fire; su utilidad fuera de ese dominio no esta documentada.
- Solo ingles: el idioma declarado es `en`.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones publicadas, no se puede valorar su fiabilidad en explicaciones tecnicas criticas.
- Uso en entornos de seguridad: al tratarse de analisis de motores cohete, las salidas deben revisarse por personal cualificado; el propio autor indica que el modelo sugiere que comprobar, no dictamina causas definitivas.
- La afirmacion de solo lectura sobre datos de prueba proviene de la model card y no es verificable desde los artefactos publicados.
- Licencia MIT: permisiva para uso comercial, pero no se documentan condiciones adicionales de uso ni responsabilidad del autor.
- No hay informacion sobre sesgos, ventana de contexto maxima ni gestion de datos sensibles mas alla del despliegue offline recomendado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Vecburn/VecitAI-Mini-4B
- Web de Vecburn: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
- Banner del modelo: https://i.ibb.co/5hXYkLjv/banner.png
- Paper, repositorio de codigo y dataset de entrenamiento: no disponible

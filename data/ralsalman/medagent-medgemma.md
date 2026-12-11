# ralsalman/medagent-medgemma

## Resumen

MedAgent MedGemma es una réplica no modificada de los ficheros oficiales empleados por la aplicación Android MedAgent, publicada por el usuario ralsalman en Hugging Face. El artefacto concreto es `medgemma-2-e4b-it.litertlm`, una conversión al formato LiteRT-LM del modelo MedGemma 2 E4B, derivado a su vez del modelo base `google/medgemma` de Google. No se trata, por tanto, de un modelo entrenado por el autor del repositorio, sino de una redistribución de pesos ya existentes empaquetados para inferencia en dispositivo.

El interés de esta ficha radica en su formato: LiteRT-LM es el runtime de Google para ejecutar modelos de lenguaje en Android y otros entornos de borde, lo que permite desplegar un modelo médico de aproximadamente 4 000 millones de parámetros efectivos en teléfonos y tablets sin conexión a la nube. El repositorio ocupa 7,7 GB y acumula 16 descargas en el momento de la consulta.

La licencia es la Health AI Developer Foundations (HAI-DEF) de Google, que restringe el uso a investigación y educación y prohíbe explícitamente el uso clínico. Cualquier evaluación debe partir de esa base: el modelo no está pensado para diagnóstico ni para toma de decisiones médicas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MedGemma 2 E4B; presumiblemente transformer con parametros efectivos E4B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B efectivos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | formato LiteRT-LM precompilado (nivel de cuantizacion no especificado) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF), uso solo investigacion y educacion |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras) en la informacion proporcionada. El autor indica que se trata de copias no modificadas de los ficheros oficiales de `litert-community/medgemma-2-e4b-it-litert-lm`, por lo que las caracteristicas arquitectonicas reales corresponden al modelo MedGemma 2 E4B de Google, no documentadas aqui.

La unica innovacion tecnica constatable es el empaquetado en LiteRT-LM, un formato orientado a inferencia en dispositivo con aceleracion por GPU/NPU movil. El sufijo `-it` indica que es una variante instruida (instruction-tuned), es decir, ajustada para seguir instrucciones en formato conversacional.

## Capacidades

- Generacion de texto conversacional en el dominio medico, segun la denominacion del modelo base.
- Inferencia en dispositivo (on-device) sin necesidad de servidor ni conexion permanente.
- Ejecucion en Android mediante el runtime LiteRT-LM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes medicos en Android: el modelo puede integrarse en una app movil mediante LiteRT-LM para experimentar con triaje conversacional o educacion sanitaria, sin enviar datos a la nube.
- Investigacion sobre privacidad en IA medica: al ejecutarse localmente, permite estudiar flujos donde los datos del paciente no abandonan el dispositivo, un requisito habitual en entornos regulados.
- Docencia y simulacion clinica: util para generar dialogos de practica o material formativo controlado, siempre bajo la restriccion de uso educativo de la licencia HAI-DEF.
- Evaluacion comparativa de formatos de despliegue: sirve como referencia para medir latencia y consumo de memoria de un modelo de ~4B en hardware movil frente a alternativas en GGUF o cuantizaciones de llama.cpp.
- Desarrollo de demos offline en ferias o entornos sin conectividad: el caracter on-device permite demostraciones en tablets o telefonos sin red.
- Base para experimentos de destilacion o ajuste fino posterior: al ser pesos accesibles, un equipo de investigacion puede estudiar adaptaciones sobre el modelo, respetando los terminos HAI-DEF.
- Integracion en pipelines de investigacion con requisitos de baja latencia local: la inferencia en el dispositivo elimina la latencia de red en escenarios de respuesta inmediata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 7,7 GB, lo que da una cota superior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible. El formato LiteRT-LM esta orientado a aceleradores moviles (GPU/NPU de Android) mas que a GPU de escritorio.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el destino declarado es el dispositivo movil.
- Opciones de despliegue: runtime LiteRT-LM; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedAgent MedGemma (este) | no disponible (~4B efectivos por nomenclatura) | no disponible | LiteRT-LM | HAI-DEF (investigacion) | Hugging Face, 16 descargas |
| google/medgemma (base) | no disponible | no disponible | no disponible | HAI-DEF | Hugging Face |
| litert-community/medgemma-2-e4b-it-litert-lm (origen) | no disponible | no disponible | LiteRT-LM | HAI-DEF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso restringido a investigacion y educacion; prohibido el uso clinico segun la propia model card.
- Licencia HAI-DEF con terminos adicionales de uso recogidos en NOTICE.txt; es imprescindible revisarlos antes de cualquier uso comercial, que en principio no esta permitido.
- Al ser una copia no modificada, el autor no aporta garantias ni soporte tecnico sobre el modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en dominio medico.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no debe asumirse un buen rendimiento en castellano.
- Longitud de contexto desconocida, lo que limita el diseno de aplicaciones con historiales largos.
- El formato LiteRT-LM restringe las opciones de despliegue fuera de Android.
- El repositorio tiene un volumen de descargas muy bajo (16), lo que reduce la validacion comunitaria disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ralsalman/medagent-medgemma
- Modelo origen de la conversion: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma
- Terminos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms

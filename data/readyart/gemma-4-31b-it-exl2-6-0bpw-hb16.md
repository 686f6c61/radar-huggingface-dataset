# ReadyArt/Gemma-4-31B-IT-EXL2-6.0BPW-HB16

## Resumen

Gemma-4-31B-IT-EXL2-6.0BPW-HB16 es una cuantización en formato EXL2 del modelo Gemma 4 31B en su variante instruida (IT), publicada por el usuario ReadyArt. El repositorio no contiene un modelo entrenado desde cero, sino una conversión de pesos a 6.0 bits por peso (BPW) con el objetivo de reducir el espacio en VRAM y acelerar la inferencia en GPUs de consumo mediante ExLlamaV2. El tamaño del repositorio es de 27,6 GB, coherente con una cuantización de 6 bits sobre un modelo de aproximadamente 31.000 millones de parámetros.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras cuantizaciones EXL2 disponibles de la familia Gemma 4 de Google DeepMind; por otro, advierte de que requiere una bifurcación (fork) específica del runtime. El autor indica explícitamente que la build estándar de exllamav2 y tabbyAPI no funciona con estos pesos, y remite a sus repositorios `exllamav2-Fork` y `tabbyAPI-Fork`. Esta dependencia de un fork no oficial es un caveat crítico para cualquier despliegue en producción.

La información publicada en el repositorio es mínima: no se detallan parámetros de arquitectura, composición del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks. Los datos que siguen se limitan a lo verificable en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, familia transformer; detalles no publicados en el repo) |
| Parametros totales | aproximadamente 31.000 millones (inferido del nombre "31B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL2 a 6.0 BPW (bits por peso), con cabecera HB16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL2 (requiere exllamav2-Fork de Ready-Art) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Gemma 4 31B IT en la documentación proporcionada. Por el nombre y la familia a la que pertenece, se trata presumiblemente de un transformer decoder-only de aproximadamente 31.000 millones de parámetros, pero no se confirma en la model card ni en los metadatos. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones más allá del sufijo "IT" que indica una variante instruida.

El único detalle técnico verificable es el proceso de cuantización: conversión a EXL2 con 6.0 bits por peso y cabecera de 16 bits (HB16). EXL2 es un formato de cuantización de precisión mixta orientado a ExLlamaV2 que permite ajustar el número de bits por capa para encajar el modelo en un presupuesto de VRAM concreto. El autor no documenta el método exacto de calibración, el dataset de calibración ni la distribución de bits por capa. La innovación destacable, y a la vez el mayor riesgo, es que estos pesos requieren una bifurcación específica del runtime, lo que sugiere modificaciones en el formato o en el kernel de inferencia respecto a ExLlamaV2 estándar.

## Capacidades

- Generación de texto y ajuste a instrucciones: al ser una variante IT, está orientada a seguir instrucciones en formato conversacional.
- Razonamiento y conocimiento general: capacidades heredadas del modelo base Gemma 4 31B, no documentadas en este repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no se listan en los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Inferencia acelerada en GPU: la cuantización EXL2 a 6.0 BPW está pensada para reducir huella de VRAM manteniendo una calidad cercana a la precisión completa.

## Casos de uso

- Despliegue local en una sola GPU de consumo o workstation: con 27,6 GB de pesos en EXL2 a 6.0 BPW, el modelo puede cargarse en GPUs con 32 GB o más de VRAM (por ejemplo, RTX 5090 o A6000), lo que permite ejecutar un modelo de 31B en hardware de gama alta no empresarial.
- Asistente conversacional autoalojado: la variante IT permite mantener diálogos multi-turno en entornos donde no se quiere enviar datos a APIs externas; útil para equipos con requisitos de privacidad.
- Prototipado de aplicaciones de razonamiento y generación de texto: sirve para evaluar la calidad de la familia Gemma 4 antes de invertir en infraestructura mayor, gracias a su menor huella de VRAM frente a los pesos originales.
- Investigación sobre cuantización: este repositorio es útil para estudiar el impacto de EXL2 a 6.0 BPW en la calidad de salida de un modelo de 31B, comparándolo con los pesos en BF16.
- Integración en servidores de inferencia con tabbyAPI: el autor proporciona un fork de tabbyAPI, lo que permite exponer el modelo como API compatible con OpenAI para pruebas internas.
- Evaluación de forks de runtime: para desarrolladores interesados en modificaciones de ExLlamaV2, este repo sirve como caso de prueba de kernels y formatos no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28-30 GB solo para los pesos (27,6 GB de repositorio), más overhead de contexto KV cache; se recomienda un mínimo de 32 GB de VRAM.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB, insuficiente para los pesos completos sin offloading), A6000 (48 GB), A100 40/80 GB, H100.
- ¿Cabe en GPU de consumo? Solo en GPUs con 32 GB o más de VRAM; en una RTX 4090 de 24 GB requeriría offloading parcial a CPU/RAM, con la consiguiente penalización de latencia.
- Opciones de despliegue: exclusivamente el fork de exllamav2 de Ready-Art y el fork de tabbyAPI del mismo autor. No es compatible con la build estándar de exllamav2, tabbyAPI, vLLM, llama.cpp, Ollama ni TGI según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-EXL2-6.0BPW-HB16 (este) | ~31B | no disponible | EXL2 6.0 BPW | Apache 2.0 | Hugging Face, requiere fork |
| Gemma 4 31B IT (pesos originales) | ~31B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face (presumible) |
| Otras cuantizaciones GGUF de Gemma 4 31B | ~31B | no disponible | Q4_K_M, Q5_K_M, Q8_0 | Apache 2.0 | Hugging Face (presumible) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork no oficial: los pesos no funcionan con exllamav2 ni tabbyAPI estándar; hay que usar los repositorios de Ready-Art, lo que introduce riesgo de mantenimiento y de seguridad de la cadena de suministro.
- Información mínima: la model card no documenta arquitectura, contexto, idiomas, dataset ni benchmarks; evaluar la calidad real requiere pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4 original, ya que las condiciones de Google pueden imponer restricciones adicionales que este repo no recoge.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay documentación específica sobre mitigaciones en esta variante.
- Sesgos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: desconocidas; no se listan idiomas soportados ni longitud de contexto.
- Producción: el uso de forks no auditados y la falta de benchmarks desaconsejan su despliegue directo en entornos críticos sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ReadyArt/Gemma-4-31B-IT-EXL2-6.0BPW-HB16
- Fork de exllamav2: https://github.com/Ready-Art/exllamav2-Fork
- Fork de tabbyAPI: https://github.com/Ready-Art/tabbyAPI-Fork

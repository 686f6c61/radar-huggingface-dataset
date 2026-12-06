# seerror/seerie-GGUF

## Resumen

Seerie es un modelo de lenguaje compacto de 1.700 millones de parámetros, desarrollado por Seerror Technologies, especializado en la prevención y el reconocimiento de fraudes digitales en el contexto de la India. Se distribuye como cuantizaciones GGUF del modelo base Qwen/Qwen3-1.7B, afinado mediante QLoRA con Unsloth durante tres épocas sobre un conjunto de 36.669 conversaciones curadas (dataset v224). Su propuesta principal es la inferencia totalmente offline en dispositivos móviles, de modo que las consultas del usuario y sus datos personales no abandonan el teléfono.

El modelo cubre un catálogo muy concreto de amenazas: fraude de OTP y KYC, fraude de pagos UPI, uso indebido de Aadhaar, intercambio de SIM, phishing, estafas de "arresto digital", fraudes de lotería e inversión, ransomware, extorsión sexual, deepfakes y clonación de voz, entre otros. Las respuestas están diseñadas para derivar al usuario a canales oficiales, como la línea de ayuda nacional 1930 o el portal cybercrime.gov.in.

La relevancia actual del modelo radica en su enfoque de despliegue: con cuantización Q4_K_M ocupa 1,11 GB y puede ejecutarse con llama.cpp, Ollama o LM Studio en teléfonos y equipos de baja memoria. La versión publicada es la v2 (septiembre de 2026) y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (heredada de Qwen3-1.7B), ajuste instruccional por QLoRA |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, F16 |
| Idiomas soportados | Ingles, hinglish, hindi, bengali, tamil, telugu, kannada, malayo, guyarati, punyabi y odia |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio del modelo completo |

## Arquitectura y entrenamiento

Seerie parte de Qwen3-1.7B, un transformer causal decoder-only denso de 1,7B parámetros, y se afina mediante QLoRA con la librería Unsloth durante 3 épocas. El conjunto de entrenamiento, denominado dataset v224, contiene 36.669 conversaciones curadas distribuidas por temática: 10.416 sobre fraude de OTP y KYC, 8.906 sobre fraude de pagos UPI, 4.671 sobre uso indebido de Aadhaar, 2.324 sobre intercambio de SIM, 2.102 sobre phishing, 1.904 sobre seguridad cibernética general, 1.056 sobre orientación legal relativa a la IT Act india, 730 sobre estafas de arresto digital y volúmenes menores en otras quince categorías, hasta las 44 conversaciones de suplantación de identidad militar.

El comportamiento conversacional está entrenado dentro del modelo, de modo que la model card recomienda dejar el system prompt vacío y usar la plantilla de chat embebida en el propio archivo GGUF. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa ni mecanismos de razonamiento explícito); las mejoras se concentran en el ajuste de dominio y en la compresión del modelo para despliegue en dispositivo.

## Capacidades

- Generación de texto conversacional multi-turno orientada a la orientación sobre fraude digital.
- Reconocimiento y explicación de tipologías de estafa: UPI, OTP, KYC, Aadhaar, SIM swap, phishing, arresto digital, lotería, inversión, préstamos fraudulentos, ransomware, sextorsión, deepfake y clonación de voz.
- Orientación procedimental: pasos de actuación inmediata tras un fraude, preparación de pruebas (ID de transacción, extractos) y derivación a canales oficiales (1930, cybercrime.gov.in).
- Orientación legal básica sobre la IT Act india y la DPDP Act.
- Multilingüismo con respuesta en el idioma de la pregunta: inglés, hinglish y nueve idiomas indios en sus escrituras nativas.
- Ejecución totalmente offline, sin envío de datos a servidores externos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al ciudadano tras un fraude UPI: el modelo guía paso a paso el bloqueo de tarjeta y UPI, la presentación de denuncia y la conservación de pruebas, respondiendo en hinglish o en el idioma regional del usuario.
- Aplicación móvil de prevención integrada: al ejecutarse desde un GGUF Q4_K_M de 1,11 GB, puede embeberse en una app Android que funcione sin conectividad, útil en zonas con cobertura limitada.
- Triaje de mensajes sospechosos: el usuario pega el texto de un SMS o correo y el modelo identifica patrones de phishing, suplantación o estafa de premio y explica por qué es sospechoso.
- Soporte en centros de llamadas de bancos y fintechs indias: como primera línea automatizada para consultas de fraude en varios idiomas, con derivación a agente humano en casos complejos.
- Educación y concienciación: generación de explicaciones adaptadas al nivel del usuario sobre OTP, KYC y deepfakes, para programas de alfabetización digital.
- Asistencia a ONG y líneas de ayuda: respuestas consistentes sobre canales oficiales de denuncia, con independencia de la carga del operador.
- Escenarios de privacidad estricta: al no requerir red, es apto para entornos donde la consulta contiene datos personales sensibles (Aadhaar, números de cuenta) que no pueden salir del dispositivo.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Benchmark interno de 70 casos en 14 categorías | 63/70 superados (90 %) |

El benchmark interno cubre fraude UPI, estafas de arresto digital, manejo de OTP, límites en orientación sobre seguridad infantil, legal, médica y financiera, y afirmaciones de privacidad. No se han publicado resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,2 GB con Q4_K_M, 1,5 GB con Q6_K y 3,5 GB con F16, más el overhead de la ventana de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16; para Q4_K_M basta con GPU integradas o aceleración por CPU.
- Compatibilidad con GPU de consumo: sí; cabe en tarjetas como RTX 3060, RTX 4060 o superiores, y en teléfonos de gama media con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run hf.co/seerror-technologies/seerie-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF.
- Ajustes recomendados: temperatura entre 0,3 y 0,4, system prompt vacío y plantilla de chat embebida en el GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Seerie (este modelo) | 1,7B | No disponible | Fraude digital en India, 10 idiomas | Apache 2.0 | GGUF, safetensors |
| Qwen3-1.7B (base) | 1,7B | No disponible | Propósito general, multilingüe | Apache 2.0 | safetensors, GGUF |
| Modelos generalistas de ~1-2B (p. ej. Llama 3.2 1B) | ~1-3B | No disponible | Propósito general | Licencia propia | safetensors, GGUF |

La ventaja diferencial de Seerie frente a su modelo base y a los generalistas del mismo tamaño no es el rendimiento bruto, sino el ajuste de dominio: cobertura temática específica de fraude en India, respuestas alineadas con canales oficiales y multilingüismo indio. No se dispone de comparaciones cuantitativas públicas con alternativas.

## Limitaciones y advertencias

- El benchmark de evaluación es interno (70 casos) y no ha sido validado de forma independiente; el 90 % de acierto debe interpretarse con cautela.
- Riesgo de alucinación en procedimientos legales o financieros: las respuestas no sustituyen asesoramiento profesional ni deben tomarse como instrucciones legales vinculantes.
- El alcance está deliberadamente limitado al dominio de fraude digital en India; su utilidad fuera de ese contexto es reducida en comparación con modelos generalistas del mismo tamaño.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar conversaciones largas o el análisis de documentos extensos.
- Sesgos potenciales derivados del dataset curado (36.669 conversaciones) y de la distribución temática, muy concentrada en OTP/KYC y UPI.
- Aunque la licencia Apache 2.0 permite uso comercial, la responsabilidad sobre la exactitud de la orientación ofrecida recae en el integrador.
- El modelo no incorpora mecanismos de tool calling ni de verificación externa, por lo que no puede consultar estado de denuncias ni bases de datos en tiempo real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/seerror/seerie-GGUF
- Modelo completo (safetensors): https://huggingface.co/seerror-technologies/seerie
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Web del desarrollador: https://www.seerror.com
- GitHub: https://github.com/Seerror-Technologies
- Aplicación en Google Play: https://play.google.com/store/apps/details?id=com.seerror.seerie&hl=en
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Unsloth: https://github.com/unslothai/unsloth

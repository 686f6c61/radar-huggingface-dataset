# sripathi-yadav/sprichst-tutor-gemma4-gguf

## Resumen

Sprichst German tutor (Gemma 4, GGUF) es un modelo afinado para dar soporte a una aplicación de aprendizaje de alemán llamada Sprichst. Se distribuye en formato GGUF y está pensado para ejecutarse en local mediante llama.cpp, con el objetivo de ofrecer un tutor de idiomas que funcione en dispositivos con recursos limitados, incluidos teléfonos móviles.

El modelo parte de dos variantes de la familia Gemma 4 de Google (E2B IT y E4B IT) y aplica un ajuste LoRA de QLoRA con rango 16 sobre capas de lenguaje, fusionado al 50 % de intensidad. Se publican dos ficheros cuantizados en Q4_K_M: uno de 3,4 GB basado en E2B, orientado a dispositivos con 6–8 GB de memoria, y otro de 5,3 GB basado en E4B, para dispositivos con 12 GB.

La relevancia del modelo radica en su enfoque especializado y su formato de salida estructurado en JSON, diseñado para integrarse directamente en los flujos de la aplicación: chat de tutor, escenas de rol, corrección de errores y traducción entre alemán e inglés. La licencia es CC BY-SA 4.0, condicionada por el uso del corpus MERLIN durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), ajuste LoRA fusionado |
| Parametros totales | No disponible (el autor no publica el recuento; el tamano del repo es de 8,8 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre dos modelos base de Google, Gemma 4 E2B IT y Gemma 4 E4B IT, mediante un ajuste QLoRA con rango 16, alpha 16, aplicado a las capas de lenguaje durante 2 épocas y entrenando únicamente sobre las respuestas. El adaptador resultante se fusiona con el modelo base a una intensidad del 0,5. Cada fichero publicado es un único GGUF cuantizado en Q4_K_M listo para llama.cpp.

Los datos de entrenamiento combinan frases del curso de Sprichst (dejadas intactas o con un error inyectado y su corrección conocida), pares de frases del curso para traducción, conversaciones de tutor y escenas de rol escritas a mano, y frases reales de estudiantes procedentes del corpus MERLIN. El uso de MERLIN, licenciado CC BY-SA 4.0, es el motivo de que el modelo se publique bajo esa misma licencia.

## Capacidades

- Chat de tutor: corrige el mensaje del estudiante, responde brevemente en alemán sencillo y formula una nueva pregunta de seguimiento.
- Escenas de rol: mantiene conversaciones guiadas en contextos simulados de práctica del idioma.
- Corrección selectiva: detecta únicamente errores reales (artículos, terminaciones verbales, casos, orden de palabras, ortografía) y deja intactas las frases correctas, con una explicación breve en inglés.
- Traducción alemán-inglés e inglés-alemán.
- Salida estructurada en JSON en el formato que solicita la aplicación.
- Capacidad conversacional multi-turno dentro de las conversaciones de tutor.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Tutor conversacional en aplicación móvil: el modelo gestiona turnos de chat en alemán sencillo, corrige al estudiante y plantea una pregunta nueva, integrándose en el flujo JSON de la app Sprichst.
- Práctica mediante escenas de rol: simula situaciones cotidianas guiadas por la aplicación, manteniendo el registro y el nivel adecuados al estudiante.
- Corrección automática de redacciones: analiza frases del estudiante y marca solo errores reales de gramática u ortografía, con explicación en inglés, útil como ayuda de estudio.
- Traducción integrada en la app: convierte pares de frases entre alemán e inglés dentro de la propia interfaz de aprendizaje.
- Ejecución en dispositivo sin conexión: al distribuirse en GGUF Q4_K_M, permite inferencia local en teléfonos con 6–8 GB (E2B) o 12 GB (E4B) de memoria, sin depender de la nube.
- Evaluación y prototipado de tutores de idiomas: sirve como base para experimentar con prompts y flujos de corrección en un entorno reproducible con llama.cpp.

## Benchmarks y rendimiento

El autor publica una evaluación cualitativa propia sobre 228 turnos de tutor en conversaciones completas (chat y escenas) nunca vistas en entrenamiento, ejecutados con los prompts y comprobaciones de la aplicación y revisados manualmente:

| Modelo | Turnos respondidos correctamente |
|---|---|
| Sprichst tutor Gemma 4 E4B (Q4_K_M) | ~91 % |
| Sprichst tutor Gemma 4 E2B (Q4_K_M) | ~83 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria estimada: 6–8 GB para el fichero E2B (3,4 GB) y 12 GB para el E4B (5,3 GB), según el autor.
- Orientado a teléfonos móviles y dispositivos de consumo; el E2B está pensado para dispositivos que no pueden ejecutar el E4B.
- Despliegue mediante llama.cpp (formato GGUF Q4_K_M). No se documentan otras opciones de despliegue como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sprichst tutor Gemma 4 E2B (Q4_K_M) | No disponible | No disponible | ~83 % de turnos correctos (evaluación propia, 228 turnos) | CC BY-SA 4.0 | GGUF en Hugging Face |
| Sprichst tutor Gemma 4 E4B (Q4_K_M) | No disponible | No disponible | ~91 % de turnos correctos (evaluación propia, 228 turnos) | CC BY-SA 4.0 | GGUF en Hugging Face |
| Gemma 4 E2B IT (base) | No disponible | No disponible | No disponible | Apache 2.0 (según el autor) | Modelo base de Google |
| Gemma 4 E4B IT (base) | No disponible | No disponible | No disponible | Apache 2.0 (según el autor) | Modelo base de Google |

No se dispone de datos comparativos con otros tutores de idiomas especializados en la información proporcionada.

## Limitaciones y advertencias

- Comete errores: explicaciones gramaticales incorrectas, correcciones innecesarias y preguntas de seguimiento extrañas.
- Es una ayuda de práctica, no una autoridad en gramática alemana; no debe usarse como referencia normativa.
- Solo cubre alemán e inglés; no hay soporte documentado para otros idiomas.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartición bajo la misma licencia, relevante para uso comercial o derivados.
- La licencia deriva del uso del corpus MERLIN (CC BY-SA 4.0) en el entrenamiento.
- No se documentan sesgos específicos ni longitud de contexto; el uso en producción debería validar ambos aspectos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sripathi-yadav/sprichst-tutor-gemma4-gguf
- Modelo base Gemma 4 E2B IT: google/gemma-4-E2B-it
- Modelo base Gemma 4 E4B IT: google/gemma-4-E4B-it
- Corpus MERLIN: Boyd, A., Hana, J., Nicolas, L., Meurers, D., Wisniewski, K., Abel, A., Schöne, K., Štindlová, B. and Vettori, C. (2014). The MERLIN corpus: Learner Language and the CEFR. LREC 2014. Licenciado CC BY-SA 4.0.

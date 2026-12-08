# Professorminta/mande-ia.v3

## Resumen

Mande-IA v3 es un ajuste (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el autor independiente Professor Issa Minta (Minta Services, Ségou, Malí). Su objetivo es ofrecer un asistente conversacional que responda en bambara (bamanankan), francés e inglés, pensado para usuarios de Malí y de la diáspora mande, con un enfoque explícito en el uso offline sobre hardware de consumo.

El modelo no introduce una arquitectura nueva: se apoya en el transformer decoder-only de Llama 3.2 3B Instruct, al que se añade un system prompt propio y unos parámetros de generación definidos (temperatura 0.5, contexto de 4096 tokens). La distribución se realiza principalmente a través de Ollama, con un paquete de aproximadamente 2 GB y requisitos de 8 GB de RAM (16 GB recomendados).

Su relevancia radica en la escasez de modelos abiertos con soporte funcional de bambara, una lengua mande con decenas de millones de hablantes y muy poca representación en corpus de entrenamiento de gran escala. El autor publica además un léxico de bambara y el código fuente, lo que facilita la reproducibilidad y la ampliación comunitaria del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, fine-tuning) |
| Parametros totales | 3 000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en el Modelfile) |
| Tipos de cuantizacion | no disponible (el paquete de Ollama de ~2 GB sugiere cuantizacion de 4-5 bits, sin confirmar) |
| Idiomas soportados | Bambara (bm), frances (fr), ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | no disponible (distribucion via Ollama; no se indica safetensors ni GGUF en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA) y ventana de contexto nativa de 128 000 tokens en el modelo base, aunque aquí se limita a 4096 tokens mediante configuración. La ficha no detalla el procedimiento de ajuste: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado sobre el corpus de bambara.

El componente diferencial declarado es un system prompt de Mande-IA y unos ajustes de generación fijos (temperatura 0.5, contexto de 4096). El autor mantiene un léxico de bambara publicado como dataset y el Modelfile completo en el repositorio, lo que permite inspeccionar la configuración exacta de inferencia. No se documentan innovaciones arquitectónicas propias ni técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en bambara, francés e inglés, con cambio de idioma siguiendo el idioma del mensaje del usuario.
- Comprensión de entradas informales y sin acentos («bjr», «slt», «i ni ce»), orientada a escritura rápida en teclados móviles.
- Estilo de respuesta adaptado: frases cortas, vocabulario simple y ejemplos contextualizados en Malí.
- Declaración explícita de desconocimiento ante preguntas fuera de su alcance, en lugar de generar contenido inventado (según la model card).
- Herencia de las capacidades del modelo base Llama 3.2 3B Instruct: razonamiento básico, generación de código y matemáticas elementales, aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles en esta versión (la versión online del servicio sí anuncia voz y fotos, pero no este modelo).
- Modo thinking: no disponible.

## Casos de uso

- Asistencia conversacional en bambara para hablantes nativos: el modelo responde en el idioma del mensaje y acepta entradas sin acentos, lo que lo hace utilizable por usuarios con alfabetización digital limitada o teclados no configurados para caracteres especiales.
- Despliegue offline en escuelas y centros comunitarios de Malí: al ejecutarse con Ollama sin conexión tras la descarga de ~2 GB, funciona en equipos con 8 GB de RAM, un requisito realista para aulas con conectividad intermitente.
- Traducción informal bambara-francés en atención al cliente: útil para entidades locales que atienden a población que escribe en bamanankan y necesitan una primera respuesta en francés o viceversa.
- Apoyo a la alfabetización y práctica lingüística: el estilo de frases cortas y ejemplos locales permite usarlo como herramienta de práctica de lectura y escritura en bambara.
- Prototipado de asistentes locales para pymes: el autor ofrece una versión online con voz y fotos, y este modelo sirve como base para integrar un asistente en aplicaciones propias mediante la API de Ollama.
- Investigación en lenguas de bajos recursos: el par modelo + léxico publicado permite experimentar con ajuste adicional, evaluación de calidad en bambara y ampliación del corpus.
- Formación técnica: el autor publica un módulo de curso sobre cómo instalar el modelo y construir un asistente propio, orientado a desarrolladores noveles en la región.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: 8 GB mínimo, 16 GB recomendados (según la model card).
- Almacenamiento: aproximadamente 2 GB para el paquete de Ollama.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del paquete (~2 GB) y los 3 000 millones de parámetros, una cuantización de 4 bits requiere del orden de 2-3 GB de VRAM, pero el dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. Por tamaño, el modelo es viable en GPU de consumo como RTX 3060, RTX 4060 o superiores con cuantización; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6-8 GB de VRAM o más, aunque el autor no lo confirma.
- Opciones de despliegue: Ollama (vía principal, `ollama run professor-minta/mande-ia.v3`); otras opciones como vLLM, llama.cpp o TGI no están documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Distribucion |
|---|---|---|---|---|---|
| Mande-IA v3 | ~3 000 M | 4096 | bm, fr, en | Llama 3.2 Community | Ollama |
| Llama 3.2 3B Instruct | 3 000 M | 128 000 (nativo) | multilingue (sin bambara garantizado) | Llama 3.2 Community | HF, Ollama, etc. |
| Modelos abiertos con soporte de bambara | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en lenguas mande no está disponible en la información proporcionada. Frente a su modelo base, Mande-IA v3 reduce el contexto efectivo a 4096 tokens y añade soporte declarado de bambara, a cambio de una distribución limitada a Ollama y sin pesos publicados en formatos estándar.

## Limitaciones y advertencias

- El propio autor reconoce que el bambara del modelo «sigue mejorando» y puede contener errores; la calidad lingüística no está validada con métricas publicadas.
- Riesgo de alucinación: aunque el modelo declara decir cuándo no sabe, se trata de un comportamiento inducido por prompt, no garantizado.
- Al ser offline, no conoce noticias, meteorología ni precios actuales; cualquier consulta dependiente de datos recientes fallará.
- Advertencia explícita del autor para salud, dinero y cuestiones legales: verificar con un profesional.
- Contexto limitado a 4096 tokens, muy por debajo de los 128 000 nativos del modelo base, lo que restringe tareas de documentos largos.
- Licencia Llama 3.2 Community: uso comercial permitido con condiciones (incluida la denominación «Built with Llama» y restricciones de la licencia de Meta); es necesario revisar los términos antes de desplegar en producción.
- Sin datos publicados sobre sesgos, evaluación de seguridad ni rendimiento en benchmarks; no hay evidencia de validación independiente.
- Distribución exclusiva vía Ollama en la información disponible: no se confirma la existencia de pesos en safetensors o GGUF en el repositorio de Hugging Face.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Professorminta/mande-ia.v3
- Página en Ollama: https://ollama.com/professor-minta/mande-ia.v3
- Dataset de léxico bambara: https://huggingface.co/datasets/Professorminta/mande-ia-bambara-lexicon
- Código fuente: https://github.com/Professor-minta/Mande-IA
- Servicio online: https://ia.mintaservices.com
- Recogida de datos: https://data.mintaservices.com
- Curso (módulo 8): https://mintaservices.com/academy/08-ollama-mande-ia.html
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

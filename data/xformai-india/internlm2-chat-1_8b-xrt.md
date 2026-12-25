# XformAI-india/internlm2-chat-1_8b-xrt

## Resumen

`XformAI-india/internlm2-chat-1_8b-xrt` es un empaquetado del modelo de chat `internlm/internlm2-chat-1_8b` de Shanghai AI Laboratory en el formato propietario `.xrt`, pensado para ejecutarse con el runtime XformAI. No introduce cambios en los pesos ni en el entrenamiento: se trata de una conversión de formato del checkpoint original a seis niveles de cuantización (q3, q4, q5, q6, q8 y q16) distribuidas en un repositorio de 10,9 GB.

El modelo base es un transformer causal de 1.800 millones de parámetros afinado para conversación, con soporte declarado de tool calling y ventana de contexto de 200.000 tokens en la familia InternLM2 (dato correspondiente al modelo base original, no verificado en esta ficha por no aparecer en la información proporcionada sobre el repositorio).

La relevancia de esta publicación es operativa: permite desplegar el chat de InternLM2 1.8B en el runtime de XformAI con cuantizaciones tan agresivas como q3, lo que reduce el peso en memoria del orden de 10,9 GB del repositorio completo a unos pocos cientos de megabytes por archivo en los niveles bajos. El autor declara paridad funcional con la implementación de referencia a 16 bits (mismo token elegido en 96 de 96 posiciones y tokenizador coincidente en 40 de 40 textos de prueba), aunque no se aportan datos de degradación para q3–q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (la arquitectura original de InternLM2; no se detalla en el repositorio) |
| Parametros totales | 1.800 millones (modelo base `internlm2-chat-1_8b`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información del repositorio (el modelo base InternLM2 declara 200.000 tokens) |
| Tipos de cuantizacion | q3, q4, q5, q6, q8 y q16 en formato `.xrt` |
| Idiomas soportados | no disponible |
| Licencia | `internlm2-weights` (nombre de licencia `other`; código del base Apache-2.0, pesos abiertos para investigación y uso comercial bajo solicitud) |
| Formato de pesos | `.xrt` (formato del runtime XformAI); no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La comunidad XformAI-india no entrena ni modifica el modelo: empaqueta el checkpoint `internlm/internlm2-chat-1_8b` de Shanghai AI Laboratory en archivos `.xrt` que consume su runtime. Por tanto, la arquitectura, los datos de entrenamiento, el proceso de alineación (SFT, RLHF, DPO) y cualquier innovación técnica del modelo son los del base y no se documentan en esta publicación. La información disponible sobre el base indica que es un transformer causal de 1,8B de parámetros ajustado para diálogo y con soporte de tool calling, pero el repositorio no recoge número de tokens de entrenamiento, composición del dataset ni detalles del post-entrenamiento.

La única información técnica aportada por el autor es la validación de la conversión: a 16 bits, el runtime de XformAI selecciona el mismo token que la implementación de referencia en 96 de 96 posiciones y el tokenizador empaquetado coincide con el original en 40 de 40 textos de prueba. No se publican métricas equivalentes para q3, q4, q5, q6 ni q8.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, modelo afinado para chat).
- Razonamiento y matemáticas: capacidades heredadas del base, no verificadas en la información del repositorio.
- Generación de código y soporte de tool calling / function calling: sí, según la documentación del modelo base InternLM2.
- Capacidades de agente y razonamiento multi-paso: sí, según el base (tool calling declarado por el autor original).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Capacidades especiales: ninguna específica aparte del empaquetado `.xrt`; no se mencionan modo de pensamiento, visión ni audio.

## Casos de uso

- **Chat en el runtime de XformAI**: cargar los archivos `.xrt` directamente con el runtime propietario para servicios de conversación donde ya se haya adoptado ese stack; el paquete evita reconvertir el checkpoint.
- **Despliegue en memoria muy restringida con q3/q4**: usar las variantes de 3 y 4 bits para inferencia en dispositivos con poca RAM o VRAM, sacrificando precisión en generación de texto conversacional.
- **Asistente conversacional embebido**: un modelo de 1,8B con cuantización q4 o q5 cabe en un contenedor pequeño y puede atender sesiones de soporte o FAQ internas.
- **Generación de código asistida en entornos con tool calling**: el soporte de function calling del base permite llamadas a herramientas en pipelines de automatización ligeros, siempre que el runtime `.xrt` exponga esas funciones.
- **Investigación sobre cuantización**: comparar la salida de q3, q4, q5, q6, q8 y q16 sobre los mismos prompts, ya que el autor publica todos los niveles y la referencia de paridad a 16 bits.
- **Evaluación de portabilidad de runtimes**: medir coste de conversión y fidelidad de tokenizador e inferencia frente a safetensors originales antes de adoptar el formato `.xrt` en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo declara la prueba de coincidencia a 16 bits (96 de 96 posiciones de token y 40 de 40 textos de tokenizador); no hay MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible por nivel de cuantización en la documentación. Como referencia de tamaño, el repositorio completo ocupa 10,9 GB con seis cuantizaciones; un modelo de 1,8B a 16 bits ronda 3,6 GB de pesos, a 8 bits ~1,8 GB y a 4 bits ~0,9 GB, pero estas cifras no las publica el autor.
- GPU recomendadas: no disponibles. El formato `.xrt` solo es utilizable con el runtime de XformAI, por lo que los requisitos dependen de ese runtime y no se detallan.
- Cabe en GPU de consumo: previsiblemente sí para q3–q8 dado el tamaño del modelo base, pero el repositorio no lo confirma.
- Opciones de despliegue: exclusivamente el runtime XformAI (archivos `.xrt`). No se distribuyen GGUF ni safetensors, por lo que no se puede usar con llama.cpp, Ollama, vLLM ni TGI sin reconvertir el checkpoint original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad en el repositorio |
|---|---|---|---|---|---|
| internlm2-chat-1_8b-xrt | 1,8B | no disponible | `.xrt` (q3–q16) | internlm2-weights (comercial con solicitud) | Sí, 6 cuantizaciones |
| internlm/internlm2-chat-1_8b | 1,8B | 200.000 tokens (según documentación del base) | safetensors originales | internlm2-weights | Modelo base de referencia |
| Otros 1,8B-GGUF de la misma familia | 1,8B | n/a | GGUF | según base | No disponible en esta información |

La única comparación documentada es frente al propio checkpoint original en safetensors. El autor no ofrece comparativa de rendimiento con modelos de tamaño comparable y el repositorio no incluye datos de terceros; por tanto, no hay comparativa cuantitativa disponible.

## Limitaciones y advertencias

- **Dependencia de runtime propietario**: los archivos `.xrt` solo se cargan en el runtime XformAI; el formato no es estándar y no hay interoperabilidad declarada con vLLM, llama.cpp, Ollama, TGI ni llama-cpp-python.
- **Sin datos de degradación por cuantización**: la paridad con la referencia se afirma únicamente a 16 bits; se desconoce la pérdida de calidad en q3, q4, q5, q6 y q8.
- **Riesgo de alucinación**: inherente a un modelo de chat de 1,8B; el repositorio no incluye evaluaciones al respecto.
- **Licencia**: los pesos se rigen por `internlm2-weights`; el uso comercial requiere presentar una solicitud a los autores originales (internlm@pjlab.org.cn, según el enlace de la model card). XformAI no concede derechos propios sobre las obras derivadas.
- **Contexto e idiomas**: la ventana de contexto y los idiomas soportados no se documentan en este repositorio; no asumir los valores del base sin revisar su model card.
- **Repositorio sin validación de comunidad**: 0 descargas y 0 likes en el momento de la consulta; no hay reportes independientes de funcionamiento.
- **Tamaño total del repositorio**: 10,9 GB si se descargan todas las cuantizaciones; conviene seleccionar únicamente el archivo `.xrt` necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/internlm2-chat-1_8b-xrt
- Modelo base: https://huggingface.co/internlm/internlm2-chat-1_8b
- Licencia original del modelo base: https://huggingface.co/internlm/internlm2-chat-1_8b#open-source-license

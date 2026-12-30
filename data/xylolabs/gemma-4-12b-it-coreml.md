# Xylolabs/gemma-4-12B-it-CoreML

## Resumen

Gemma-4-12B-it-CoreML es un paquete de conversión a Core ML del modelo de texto google/gemma-4-12B-it, publicado por Xylolabs para su ejecución en el Apple Neural Engine (ANE) de los chips de Apple. Se distribuye con pesos cuantizados a 8 bits en un repositorio de 13,1 GB y una ventana de contexto de 4.096 tokens compartida entre prompt y respuesta.

La conversión mantiene la licencia Apache-2.0 del modelo original y está pensada para desplegar inferencia local en Mac con Apple silicon (macOS 15 o superior), sin GPU dedicada ni servidores externos. El autor reporta en un Mac mini con M4 una velocidad de lectura de prompt de 212 tokens/s y de generación de 4,4 tokens/s, con un consumo de 5,18-5,58 W durante la respuesta.

Su relevancia práctica está en ofrecer una alternativa de inferencia on-device sobre Neural Engine para un modelo de 12B, con métricas de fidelidad frente al original en FP32 (divergencia KL de 0,02222 en WikiText-2 y 96,0% de coincidencia en el token más probable). El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B-it; no se detalla en la información disponible) |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | Pesos a 8 bits (INT8) para Core ML / Neural Engine |
| Idiomas soportados | No disponible (la evaluación de precisión incluye inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); librería coreml |

## Arquitectura y entrenamiento

El paquete es una conversión cuantizada del modelo google/gemma-4-12B-it, no un entrenamiento nuevo. La model card no describe la arquitectura interna del modelo base (tipo de atención, número de capas, composición de datos, uso de RLHF/DPO o innovaciones técnicas), por lo que esa información no está disponible en la documentación proporcionada.

La innovación técnica relevante de esta publicación es la conversión a Core ML con pesos de 8 bits dirigida al Apple Neural Engine. El autor mide la fidelidad frente al modelo original en FP32 mediante divergencia KL y coincidencia en el token más probable: 0,02222 / 96,0% en WikiText-2, 0,23216 / 89,9% en Wikipedia en coreano, 0,02920 / 94,1% en texto plano inglés y coreano, y 0,00426 / 98,3% en conversaciones inglés y coreano. Incluye un archivo BENCHMARKS.md que compara el paquete con BF16 sobre las mismas posiciones.

## Capacidades

- Generación de texto en inglés, con evaluación adicional en coreano.
- Inferencia local sobre el Apple Neural Engine de chips Apple silicon.
- Exposición de métodos `read` y `logits` en la clase `Model` de `gemma12.py` para implementar bucles de muestreo propios.
- Soporte de descarga vía `huggingface_hub` y ejecución con `coremltools`.
- Compatibilidad con flujos de agentes de programación mediante un prompt de inicio rápido documentado.
- Capacidades de tool calling, agentes multi-paso, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de escritorio local en Mac: ejecutar preguntas y respuestas sobre el Neural Engine sin conexión ni servidor, con arranque en caliente de aproximadamente 1 segundo tras la preparación inicial de macOS.
- Generación de texto en aplicaciones macOS nativas: integrar el paquete en una app Swift/Python de escritorio que necesite un modelo de 12B en 8 bits y acepte una ventana de 4.096 tokens.
- Prototipado e investigación con fidelidad controlada: usar las métricas de divergencia KL frente al original en FP32 para validar decisiones de cuantización antes de llevarlas a producción.
- Muestreo personalizado: aprovechar `logits` y `read` para implementar decodificación con parámetros propios (temperatura, top-k, top-p) sin depender de un bucle cerrado del paquete.
- Automatización de agentes de código en local: emplear el inicio rápido documentado para que un agente de programación ejecute el modelo en la máquina del desarrollador y resuelva tareas de texto acotadas a 4.096 tokens.
- Evaluación de despliegues de bajo consumo energético: medir el coste de 1,23 J/token en respuesta y 0,035 J/token en lectura de prompt como referencia para arquitecturas on-device en energía.
- Comparación de precisión en distintos dominios: usar los resultados de WikiText-2, Wikipedia coreana y conversaciones para decidir si la cuantización de 8 bits es aceptable en tareas de chat (0,00426 de KL) frente a texto general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor sí publica métricas de fidelidad de la cuantización y de velocidad:

| Texto | Divergencia KL frente al original | Coincidencia en token más probable |
|---|---:|---:|
| WikiText-2 | 0,02222 | 96,0% |
| Wikipedia en coreano | 0,23216 | 89,9% |
| Texto plano (inglés y coreano) | 0,02920 | 94,1% |
| Conversaciones (inglés y coreano) | 0,00426 | 98,3% |

| Métrica (Mac mini M4) | Valor |
|---|---|
| Velocidad de respuesta | 4,4 tokens/s |
| Velocidad de lectura de prompt | 212 tokens/s |
| Consumo en respuesta | 5,18 a 5,58 W (1,23 J por token) |
| Consumo en lectura de prompt | 6,91 a 7,57 W (0,035 J por token) |
| Memoria pico del proceso Python | 1,63 GiB |
| Incremento de memoria wired del sistema | 22,37 GiB sobre reposo |
| Tiempo de arranque en frío | ~114 s (preparación de macOS) |
| Tiempo de arranque en caliente | ~1 s |

## Requisitos de hardware

- Apple silicon (mediciones publicadas en Mac mini con M4) con macOS 15 o superior.
- Espacio libre en disco: aproximadamente 35 GB para los paquetes y la copia que prepara macOS para el Neural Engine; el repositorio ocupa 13,1 GB.
- Incremento de memoria wired del sistema: 22,37 GB sobre reposo; memoria pico del proceso Python: 1,63 GiB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato Core ML / Neural Engine está dirigido a Apple silicon.
- Despliegue: `coremltools` como librería de ejecución; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Velocidad medida: 212 tokens/s en lectura de prompt y 4,4 tokens/s en generación sobre M4.

## Comparativa con modelos similares

No se dispone de datos de otros paquetes Core ML comparables en la información proporcionada. Como referencias directas:

| Modelo | Parámetros | Contexto | Formato | Licencia | Datos de comparación |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-CoreML | 12B (8 bits) | 4.096 tokens | Core ML | Apache-2.0 | KL 0,02222 en WikiText-2; 96,0% de coincidencia |
| google/gemma-4-12B-it (original) | 12B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Referencia FP32 y BF16 usada por el autor en BENCHMARKS.md |

## Limitaciones y advertencias

- El contexto efectivo es de 4.096 tokens para prompt y respuesta combinados, considerablemente inferior a lo habitual en modelos de 12B desplegados en servidor.
- La fidelidad cae en coreano: KL de 0,23216 y 89,9% de coincidencia, frente a 0,00426 y 98,3% en conversaciones.
- Generación lenta: 4,4 tokens/s en M4, lo que limita respuestas largas y flujos interactivos.
- Requiere aproximadamente 35 GB de disco y 22,37 GB de memoria wired adicionales, lo que excluye equipos con poca RAM o almacenamiento.
- El primer arranque tarda unos 114 segundos por la preparación de macOS; en producción hay que prever este coste.
- Dependencia de plataforma: Core ML y Neural Engine solo funcionan en Apple silicon con macOS 15 o superior; no hay ruta documentada a CUDA.
- Riesgo de alucinación y sesgos del modelo base: no se documentan evaluaciones de sesgo ni de seguridad en la model card; hereda los del modelo google/gemma-4-12B-it.
- Licencia Apache-2.0: permeable a uso comercial, pero debe revisarse el archivo NOTICE y las condiciones del modelo base.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-CoreML
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/gemma-4-12B-it-CoreML/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-12B-it-CoreML/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/gemma-4-12B-it-CoreML/blob/main/NOTICE

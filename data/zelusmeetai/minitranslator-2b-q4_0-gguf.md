# zelusmeetai/MiniTranslator-2B-Q4_0-GGUF

## Resumen

MiniTranslator-2B-Q4_0-GGUF es una cuantización pura en Q4_0 del modelo MiniTranslator-2B, un modelo de traducción automática de 2.516.756.480 parámetros desarrollado originalmente por Caldalis sobre la base de openbmb/MiniCPM5-2B. El repositorio lo publica el usuario zelusmeetai con el objetivo específico de habilitar la inferencia en la NPU Qualcomm Hexagon a través del backend de llama.cpp, que requiere pesos en formato Q4_0 o Q8_0 y no admite cuantizaciones K-quant.

La relevancia de esta ficha radica en su carácter de artefacto de despliegue: no introduce cambios en el modelo base, sino que adapta la cuantización a un hardware concreto (NPU Hexagon en dispositivos on-device). Frente al repositorio oficial de GGUF, que ofrece Q4_K_M, Q6_K, Q8_0 y F16, esta versión prioriza la compatibilidad con el backend Hexagon sobre la fidelidad de cuantización, asumiendo una ligera pérdida de precisión respecto a Q4_K_M a tamaño similar.

El modelo es de tipo conversacional y pipeline de traducción, con licencia Apache-2.0 y un tamaño de repositorio de 1,7 GB. La información disponible sobre idiomas soportados, contexto y datos de entrenamiento es limitada y se remite a la model card del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B) |
| Parámetros totales | 2.516.756.480 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 puro (token_embd y output en Q8_0, norms en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero MiniTranslator-2B-Q4_0.gguf, 1.688.806.176 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Se sabe que MiniTranslator-2B deriva de openbmb/MiniCPM5-2B, un modelo de 2.500 millones de parámetros aproximadamente, y que ha sido ajustado por Caldalis para la tarea de traducción. La model card del repositorio cuantizado no aporta datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de este repositorio concreto es la cuantización pura en Q4_0 realizada con `llama-quantize` de llama.cpp (release b12359), partiendo del fichero F16 oficial. El comando empleado fue `llama-quantize --pure --token-embedding-type q8_0 --output-tensor-type q8_0`, lo que deja los tensores de embedding y de salida en Q8_0, los pesos de bloque en Q4_0 y las normas en F32. No se utilizó imatrix, lo que según el propio autor implica una precisión ligeramente inferior a Q4_K_M a tamaño comparable. El propósito de esta configuración es cumplir los requisitos del backend Qualcomm Hexagon de llama.cpp, que solo acepta Q4_0 y Q8_0.

## Capacidades

- Traducción automática: pipeline declarado del modelo, orientado a la conversión entre idiomas.
- Generación de texto conversacional: el tag `conversational` indica soporte de diálogo multi-turno.
- Inferencia on-device: diseñado para ejecutarse en NPU Qualcomm Hexagon mediante llama.cpp.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con APIs compatibles con el formato de llama.cpp.
- Ejecución en CPU/GPU convencional mediante llama.cpp, además del backend Hexagon.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Traducción en dispositivos móviles con NPU: el modelo puede desplegarse en smartphones o tablets con Qualcomm Hexagon, traduciendo texto localmente sin conexión y con bajo consumo energético, gracias a su cuantización Q4_0 compatible con el backend NPU de llama.cpp.
- Traducción de documentación técnica en entornos air-gapped: al caber en 1,7 GB y ejecutarse con llama.cpp, permite traducir manuales y documentación en máquinas sin acceso a red, manteniendo la confidencialidad del contenido.
- Asistentes de traducción en tiempo real: integrado en aplicaciones de mensajería o correo, el modelo puede traducir mensajes entrantes y salientes de forma local, reduciendo la latencia y evitando el envío de datos a servicios en la nube.
- Traducción de subtítulos y transcripciones: con un pipeline de traducción ligero, puede procesar segmentos de texto cortos en flujos de vídeo o audio transcrito, ejecutándose en hardware de consumo.
- Prototipado de pipelines de traducción: investigadores pueden usar esta cuantización para validar flujos de traducción con llama.cpp antes de escalar a versiones de mayor precisión (Q8_0 o F16), gracias a su reducido tamaño de descarga.
- Despliegue en entornos con recursos limitados: en dispositivos embebidos o mini-PC sin GPU dedicada, el modelo puede ejecutarse en CPU con llama.cpp, ofreciendo traducción local con un footprint de memoria inferior a 2 GB.
- Evaluación de cuantizaciones: sirve como referencia para comparar la calidad de Q4_0 puro frente a Q4_K_M en tareas de traducción, útil para decidir qué formato emplear en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en Q4_0; con overhead de contexto y KV cache, se recomienda reservar entre 2 y 3 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para ejecución completa en GPU; para el backend Hexagon, se requiere un SoC Qualcomm compatible con la NPU Hexagon y la versión de llama.cpp que incluya dicho backend.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060), así como en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), backend Qualcomm Hexagon de llama.cpp, y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniTranslator-2B-Q4_0-GGUF (este) | 2.516.756.480 | no disponible | Q4_0 puro | Apache-2.0 | Hugging Face (zelusmeetai) |
| MiniTranslator-2B-GGUF (oficial) | 2.516.756.480 | no disponible | Q4_K_M, Q6_K, Q8_0, F16 | Apache-2.0 | Hugging Face (Caldalis) |
| MiniCPM5-2B (base) | ~2.500 millones | no disponible | no disponible | no disponible | Hugging Face (openbmb) |

La diferencia principal frente al GGUF oficial es el formato de cuantización: este repositorio sacrifica algo de precisión (Q4_0 sin imatrix) a cambio de compatibilidad con el backend Hexagon. Frente al modelo base MiniCPM5-2B, MiniTranslator-2B está ajustado específicamente para traducción, aunque no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Precisión de cuantización: al ser Q4_0 puro sin imatrix, la calidad es ligeramente inferior a Q4_K_M según el propio autor; no se recomienda para producción donde la fidelidad de traducción sea crítica sin evaluar previamente la degradación.
- Idiomas soportados: no especificados en la información disponible; es necesario consultar la model card del modelo base para conocer la cobertura lingüística real.
- Longitud de contexto: no disponible; limita la planificación de casos de uso con documentos largos.
- Sesgos y alucinaciones: no se han documentado sesgos conocidos ni tasas de alucinación en la información proporcionada; al ser un modelo de traducción, existe riesgo de omisiones o invenciones en segmentos ambiguos.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y la licencia del modelo base para confirmar compatibilidad.
- Dependencia de hardware específico: la ventaja principal (backend Hexagon) requiere un SoC Qualcomm compatible y una versión de llama.cpp con dicho backend; fuera de ese entorno, el formato Q4_0 no aporta ventajas frente a Q4_K_M.
- Madurez del repositorio: 0 likes y 379 descargas en la fecha de consulta; es un artefacto reciente sin validación comunitaria extensa.
- Sin datos de benchmarks: no es posible comparar su calidad de traducción con alternativas sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/MiniTranslator-2B-Q4_0-GGUF
- Modelo base (Caldalis): https://huggingface.co/Caldalis/MiniTranslator-2B
- GGUF oficial (Caldalis): https://huggingface.co/Caldalis/MiniTranslator-2B-GGUF
- Modelo base original (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp

# Pavelonia/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF

## Resumen

Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF es una cuantización en formato GGUF del modelo Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated, publicado por el usuario Pavelonia. Se trata de una variante "abliterated" (sin censura) del Qwen3-Coder-30B-A3B-Instruct de Alibaba, un modelo de arquitectura Mixture of Experts (MoE) con 30.532.122.624 parámetros totales y aproximadamente 3.000 millones activos por token, orientado a generación de código y tareas de razonamiento.

La relevancia de esta ficha radica en que ofrece cuantizaciones estáticas listas para usar con llama.cpp y Ollama en un rango de 11,4 GB (Q2_K) a 32,6 GB (Q8_0), lo que permite desplegar un modelo MoE de 30B en hardware de consumo con una huella de memoria reducida. El modelo base es de licencia Apache 2.0 y está etiquetado únicamente para inglés, aunque hereda las capacidades multilingües del Qwen3 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base Qwen3-Coder-30B-A3B-Instruct |
| Parámetros totales | 30.532.122.624 |
| Parámetros activos | Aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) |
| Tamaño del repositorio | 208,1 GB |
| Modelo base | huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia Qwen3-Coder, con 30.532.122.624 parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. La variante "abliterated" ha sido producida por huihui-ai mediante técnicas de abliteración que eliminan direcciones de rechazo en el espacio de activaciones, reduciendo las negativas del modelo a peticiones sensibles.

Las cuantizaciones GGUF han sido generadas por mradermacher (según los metadatos `quantized_by: mradermacher` y `quantize_version: 2`) a partir del modelo base en formato Hugging Face, con `output_tensor_quantised: 1` y `convert_type: hf`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de código en múltiples lenguajes de programación (heredadas del Qwen3-Coder base).
- Razonamiento multi-paso y resolución de problemas técnicos.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidad de tool calling y function calling (heredada del modelo base Qwen3-Coder, no verificada en la información proporcionada).
- Modo "thinking" mediante etiquetas think (heredado del Qwen3 base, no verificado en la información proporcionada).
- Comportamiento sin censura gracias a la abliteración, con menor tasa de rechazos.
- Soporte multilingüe limitado según la etiqueta `en`; el modelo base Qwen3 soporta más idiomas, pero esta variante solo declara inglés.

## Casos de uso

- Asistente de programación local: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo con GPU de consumo (por ejemplo, RTX 4090 con una cuantización Q4_K_M de 18,7 GB) para autocompletar, explicar y refactorizar código sin enviar datos a la nube.
- Generación de código en pipelines de CI/CD: gracias a su tamaño MoE con ~3B parámetros activos, ofrece latencia baja por token y puede integrarse en tareas de revisión estática, generación de tests o documentación automática.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, útil para analizar sesgos, robustez y riesgos en entornos controlados.
- Chat técnico multi-turno: con la etiqueta `conversational` y compatibilidad con endpoints, puede desplegarse detrás de una API compatible con OpenAI para asistentes de soporte técnico especializado.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 11 niveles de cuantización (de Q2_K a Q8_0), lo que permite medir el impacto de la compresión en calidad y velocidad para un modelo MoE de 30B.
- Despliegue en hardware con VRAM limitada: la cuantización Q2_K (11,4 GB) permite ejecutar el modelo en GPUs de 12-16 GB, aunque con pérdida de calidad; Q4_K_S (17,6 GB) es la opción recomendada por el autor para GPUs de 24 GB.
- Fine-tuning o destilación sobre dominio específico: al estar en formato GGUF y con licencia Apache 2.0, puede servir como base para experimentos de adaptación en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: 11,4 GB
  - Q3_K_S: 13,4 GB
  - Q3_K_M: 14,8 GB
  - Q3_K_L: 16,0 GB
  - IQ4_XS: 16,7 GB
  - Q4_K_S: 17,6 GB (recomendada, rápida)
  - Q4_K_M: 18,7 GB (recomendada, rápida)
  - Q5_K_S: 21,2 GB
  - Q5_K_M: 21,8 GB
  - Q6_K: 25,2 GB
  - Q8_0: 32,6 GB (mejor calidad)
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40/80 GB o H100 para Q6_K y Q8_0; GPUs de 12-16 GB solo con Q2_K o Q3_K_S.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M (18,7 GB) dejando margen para el contexto; en GPUs de 12 GB solo con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también es posible usar vLLM o TGI si se convierte a otro formato, aunque no está documentado en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF (este) | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Variante abliterated, solo inglés declarado |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo base con alineación estándar |
| Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Variante abliterated sin cuantizar |
| mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix |

## Limitaciones y advertencias

- La abliteración reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido sensible, sesgado o inapropiado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- El modelo solo declara soporte de inglés (`en`); el rendimiento en castellano no está garantizado y puede degradarse respecto al Qwen3 base.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código puede producir APIs o funciones inexistentes.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar despliegues que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño del repositorio (208,1 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Hugging Face: https://huggingface.co/Pavelonia/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

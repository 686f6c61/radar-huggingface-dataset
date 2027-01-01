# rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt

## Resumen

`rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt` es una redistribución de pesos cuantizados del modelo Qwen4-35B-A3B de Qwen (Alibaba), empaquetada en el formato `.basalt` definido por el repositorio de GitHub `jesdga95/basalt`. El autor, `rnr1`, toma como origen la cuantización Q4_K_S publicada por ISTA-DASLab y la reempaqueta con un componente Q8PLE adicional, orientado a despliegues de inferencia local con memoria limitada.

El modelo base es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token (de ahí el sufijo A3B). La cuantización Q4_K_S reduce sustancialmente el espacio en disco frente a los pesos originales en BF16, mientras que el componente Q8PLE (cuantización de precisión mixta para embeddings y capas lineales específicas) busca preservar calidad en las partes más sensibles del modelo.

Es relevante ahora porque permite ejecutar un MoE de 35B en hardware de consumo o en GPUs de 24-48 GB de VRAM con una huella reducida, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no dispone de model card propia más allá de los agradecimientos al modelo base, a la cuantización GGUF de origen y a herramientas auxiliares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parámetros activos | 3.000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_S (componente principal) + Q8PLE (precisión mixta adicional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (empaquetado propietario del proyecto basalt; basado en GGUF de origen) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. El sufijo "A3B" del identificador confirma el número de parámetros activos. Al tratarse de una redistribución cuantizada, no se ha publicado información sobre número de tokens de entrenamiento, composición del dataset, métodos de alineación (RLHF, DPO) ni innovaciones técnicas del modelo base en el material proporcionado.

El repositorio concreto redistribuye pesos cuantizados con el esquema Q4_K_S de la cuantización GGUF publicada por ISTA-DASLab, más un componente Q8PLE que aplica precisión de 8 bits a partes seleccionadas del modelo. El formato `.basalt` es un empaquetado propio del proyecto `jesdga95/basalt`, que actúa como herramienta de carga y ejecución para estos pesos. No se dispone de detalles sobre si el formato añade metadatos adicionales, cambios en la configuración de tensores o mejoras de rendimiento respecto al GGUF original.

## Capacidades

- Generación de texto autoregresiva mediante el modelo base Qwen4-35B-A3B.
- Razonamiento y resolución de tareas de lógica, matemáticas y código, heredadas del modelo base (no verificadas en esta cuantización concreta).
- Capacidad de mixture-of-experts: activa 3.000 millones de parámetros por token, lo que reduce el coste computacional frente a un modelo denso de 35B.
- Capacidades multilingües: no disponibles en la información del repositorio; el modelo base Qwen suele ser multilingüe, pero no se confirma aquí.
- Capacidades de agentes, tool calling o function calling: no disponibles en la información proporcionada.
- Capacidades de visión: no disponibles; el repositorio hace referencia a un archivo `mmproj` de la fuente ISTA-DASLab, lo que sugiere posible soporte multimodal en el ecosistema, pero no se detalla en la ficha.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 24-48 GB: el empaquetado Q4_K_S + Q8PLE reduce la huella en disco a 52,9 GB totales del repositorio y permite cargar un MoE de 35B en GPUs consumer de alta gama o en GPUs de servidor de gama media. Adecuado para desarrolladores que quieren probar un MoE grande sin infraestructura de centro de datos.
- Prototipado de aplicaciones de generación de texto con presupuesto de VRAM limitado: el uso de un MoE con 3B activos permite iterar rápidamente sobre prompts y flujos de evaluación en hardware modesto frente a un modelo denso de 35B.
- Investigación sobre cuantización y formatos de empaquetado: el formato `.basalt` y la combinación Q4_K_S + Q8PLE son útiles para comparar calidad y rendimiento frente a GGUF estándar o AWQ/GPTQ en el mismo modelo base.
- Despliegue de asistentes de código en entornos aislados (air-gapped): la licencia Apache 2.0 y el empaquetado local permiten ejecutar el modelo en máquinas sin acceso a servicios en la nube, siempre que el hardware soporte la carga de pesos cuantizados.
- Entrenamiento de downstream o fine-tuning ligero sobre el modelo base: los pesos cuantizados sirven como referencia de evaluación, aunque para fine-tuning se requerirían los pesos originales en BF16/FP16.
- Docencia y formación en arquitecturas MoE: el modelo permite demostrar empíricamente el funcionamiento de parámetros activos frente a totales en un entorno de laboratorio con recursos acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_S el tamaño aproximado de los pesos es de 4 bits por parámetro más las capas Q8PLE a 8 bits; para 35B parámetros totales la huella se estima en torno a 20-24 GB de VRAM, sin contar el KV cache (cuya longitud de contexto no está disponible).
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB, RTX 4090 24 GB (posible con contexto reducido), RTX 3090 24 GB, L40S 48 GB, AMD MI300X para entornos de servidor.
- GPU consumer: cabe previsiblemente en RTX 4090, RTX 3090, RTX 4080 Super (16 GB) con contexto muy limitado, y en GPUs de 24 GB o más de forma más holgada.
- Opciones de despliegue: la herramienta nativa es el proyecto `basalt` (https://github.com/jesdga95/basalt). Para el GGUF original pueden usarse llama.cpp, Ollama y servidores compatibles con GGUF; no se confirma compatibilidad directa del formato `.basalt` con vLLM o TGI.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, el throughput esperado es superior al de un modelo denso de 35B, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 (según este repo) | safetensors (presumible) | Repositorio oficial Qwen |
| Qwen4-35B-A3B-GSQ-RCO-Q4_K_S (ISTA-DASLab) | 35B | 3B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt | 35B | 3B | no disponible | Apache 2.0 | basalt | 0 descargas, 0 likes |

La comparativa se limita al ecosistema inmediato del modelo base y sus cuantizaciones; no se dispone de datos de rendimiento ni contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación comunitaria del empaquetado `.basalt`.
- No se publican resultados de benchmarks ni comparativas de calidad frente al modelo base o a la cuantización GGUF original.
- La cuantización Q4_K_S introduce pérdida de precisión frente a BF16/FP16; en tareas sensibles a exactitud numérica (matemáticas complejas, código fino) la degradación puede ser notable, aunque no está cuantificada.
- La longitud de contexto no está disponible, lo que impide planificar aplicaciones con ventanas largas.
- No se confirma el soporte multilingüe ni capacidades de tool calling o agentes en esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B en su repositorio oficial, ya que Qwen suele utilizar licencias específicas (como Qwen License) en algunos de sus modelos.
- El formato `.basalt` es un formato no estándar; su adopción depende del proyecto `jesdga95/basalt`, lo que introduce un riesgo de mantenimiento y compatibilidad futuro.
- La referencia a `mmproj` en los agradecimientos sugiere soporte multimodal en el origen, pero no se documenta cómo usar visión con este empaquetado.
- El tamaño del repositorio (52,9 GB) supera el tamaño esperado de una cuantización Q4_K_S pura, lo que puede deberse a componentes adicionales (Q8PLE, mmproj, ngram); conviene revisar los archivos antes de descargar en entornos con cuota de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio del formato basalt: https://github.com/jesdga95/basalt
- Referencia Dflash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

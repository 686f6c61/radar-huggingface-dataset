# Xylolabs/Qwen3.5-2B-Base-EXL3-4.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-Base-EXL3-4.0bpw es una cuantización de 4,0 bits por peso (bpw) de Qwen/Qwen3.5-2B-Base, generada por Xylolabs Inc. con el formato EXL3 y destinada a servirse con ExLlamaV3 (por ejemplo, mediante TabbyAPI). El checkpoint ocupa 2,527 GB en `model.safetensors` y el repositorio completo 2,5 GB. La model card indica que las capas de visión elegibles se almacenan a 6 bpw, lo que sugiere que el modelo base incluye alguna componente multimodal, aunque no se detalla su arquitectura.

El objetivo es ofrecer una versión servible y de bajo consumo del modelo base manteniendo la fidelidad numérica: sobre 80 ventanas de WikiText-2, 40 de conversación y 40 de validación cruzada, la cuantización obtiene un KL medio de 0,0183 y una concordancia top-1 media del 92,84 % frente a BF16. Los metadatos del Hub declaran 1.263.342.400 parámetros de pesos completos, mientras que el nombre del checkpoint indica 2B; la diferencia no se explica en la model card, por lo que conviene tratarla como un dato no reconciliado.

La relevancia práctica es directa: es un modelo extremadamente pequeño (menos de 3 GB en disco) ejecutable con ExLlamaV3 en GPU de gama media, con licencia Apache-2.0 y sin las restricciones de cuantizaciones de bajo nivel de bits propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5 (transformer); la model card no especifica detalles internos ni si emplea componentes multimodales |
| Parametros totales | 1.263.342.400 (metadatos del Hub); el nombre del checkpoint indica 2B y no se reconcilia en la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (capas de visión elegibles a 6 bpw); formato EXL3/safetensors de ExLlamaV3 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un entrenamiento nuevo: los pesos derivan del checkpoint `Qwen/Qwen3.5-2B-Base` (revisión `b1485b2fa6`). La model card no documenta la arquitectura del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se indica el contexto máximo ni la estrategia de atención.

La innovación técnica relevante es la propia cuantización EXL3 a 4,0 bpw, con un tratamiento diferenciado de las capas de visión, que se mantienen a 6 bpw para limitar la degradación de las representaciones visuales. El autor publica métricas de fidelidad del procedimiento (divergencia KL y concordancia top-1 respecto a BF16) bajo ExLlamaV3 1.7.5 en NVIDIA H200, lo que permite auditar la pérdida de calidad antes de desplegar.

## Capacidades

- Generación de texto en modo `text-generation` con soporte de formato conversacional (el checkpoint declara `conversational`).
- Probable soporte multimodal (visión), inferido de la mención a capas de visión en la model card; no se detallan tareas concretas como VQA o captioning.
- Capacidad de razonamiento, código y matemáticas: no documentada en la información disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible (el campo de idiomas del Hub no está cumplimentado).
- Modo de razonamiento extendido o etiquetas think: no documentado.
- Ajuste de cuantización: ejecución bajo ExLlamaV3 con TabbyAPI, incluyendo destilación de KV cache y otros ajustes propios de ese motor (no detallados en la card).

## Casos de uso

- Inferencia local en GPU de gama media: con menos de 3 GB de pesos en EXL3, puede cargarse íntegramente en RTX 3060, RTX 4060 Ti o incluso en GPU integradas con memoria unificada suficiente, sin recurrir a offloading.
- Prototipado de asistentes conversacionales de bajo coste: la concordancia top-1 del 92,84 % frente a BF16 permite usar este checkpoint en pruebas de producto antes de migrar al modelo base en producción.
- Servicio multipetición en CPUs de bajo perfil con GPU auxiliar: integrado en TabbyAPI, el modelo puede atender varias peticiones concurrentes con un consumo de VRAM pequeño, útil para entornos con varias instancias en la misma máquina.
- Procesamiento por lotes en documentos cortos: tareas de extracción, resumen o clasificación sobre textos breves en despliegues donde el contexto largo no es necesario (no se documenta la ventana máxima).
- Evaluación de pipelines multimodales: si se confirma el soporte de visión, puede servir para pruebas de clasificación o descripción de imágenes en prototipos sin infraestructura dedicada.
- Docencia y experimentación con cuantización: al ser un checkpoint pequeño con métricas KL publicadas, es útil para reproducir comparativas entre bpw, motores y tamaños de ventana.
- Personajes y chatbots en juegos o aplicaciones offline: su formato conversacional y su tamaño reducido facilitan la distribución empaquetada junto a la aplicación.

## Benchmarks y rendimiento

La model card publica fidelidad numérica de la cuantización (mapa de pesos 4,0 bpw) frente a BF16, evaluada con ExLlamaV3 1.7.5 en NVIDIA H200, del repositorio. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la información disponible.

| Metrica de fidelidad (vs BF16) | Valor |
|---|---|
| Tamano del archivo `model.safetensors` | 2,526891 GB |
| WikiText-2 KL | 0,014841807 |
| Chat KL | 0,020945481 |
| Held-out KL | 0,019231405 |
| KL medio | 0,018339564 |
| Concordancia top-1 media | 92,8385 % |

Ventanas evaluadas: 80 de WikiText-2, 40 de chat y 40 de validación cruzada (held-out).

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 2,53 GB en EXL3 con caché configurada; el uso total real depende de la ventana de contexto y del overhead de ExLlamaV3. Con un contexto moderado, cabe holgadamente en 4 GB de VRAM.
- GPU recomendadas: NVIDIA H200 (usada para la evaluación de fidelidad), RTX 4090, RTX 4080/4070 Ti y, en general, cualquier GPU Ampere o posterior con al menos 4-6 GB de VRAM.
- GPU de consumidor: sí; cabe en RTX 3060 (12 GB), RTX 4060 (8 GB) y RTX 4060 Ti. También se podría ejecutar en GPU integradas con memoria unificada si el motor lo permite, aunque la información disponible no lo documenta.
- Opciones de despliegue: ExLlamaV3 vía TabbyAPI (flujo documentado en la model card). Otros motores como llama.cpp, Ollama, vLLM o TGI no están soportados para este formato EXL3 según la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Se comparan las magnitudes disponibles frente al checkpoint base sin cuantizar.

| Modelo | Parametros | Contexto | Cuantizacion | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Base-EXL3-4.0bpw | 1,26e9 (metadatos Hub) / 2B segun nombre | No disponible | EXL3 4,0 bpw | KL medio 0,0183; top-1 92,84 % | Apache-2.0 | ExLlamaV3 / TabbyAPI |
| Qwen/Qwen3.5-2B-Base (base) | 2B (segun nombre) | No disponible | BF16 | Referencia | Apache-2.0 (segun el base_model) | Transformers y compatible en safetensors |

Otras alternativas cuantizadas del mismo base (GGUF, EXL2 u otros bpw) no aparecen en la información disponible; tampoco se publican comparativas frente a modelos de distinto origen.

## Limitaciones y advertencias

- Sesgos: no documentados. Al ser una cuantización del base, hereda los sesgos del modelo original, que la card no detalla.
- Alucinación: no hay evaluación de alucinación ni de tareas abiertas; la única métrica es la fidelidad numérica, que no informa de calidad factual.
- Limitación de contexto: la ventana no está documentada; debe confirmarse en el modelo base o en el `config.json` antes de producción.
- Idiomas: no se especifican; no se puede asumir cobertura multilingüe sin verificarla.
- Licencia: Apache-2.0, compatible con uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio, que mencionan copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Reconciliación de parámetros: los metadatos del Hub indican 1.263.342.400 parámetros mientras que el nombre del checkpoint dice 2B; conviene verificar la configuración antes de dimensionar recursos.
- Formato no portable: EXL3 solo se ejecuta en motores compatibles con ExLlamaV3; no es un GGUF ni un checkpoint de Transformers estándar, lo que restringe el ecosistema de despliegue.
- Contexto y calidad multimodal: la mención a "vision layers" sugiere multimodalidad, pero la card no documenta tareas ni resultados; no debe asumirse soporte de visión validado.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, lo que indica un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Base-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6`)
- Documentación de benchmarks del autor: `BENCHMARKS.md` en el repositorio del checkpoint
- CSV de precisión por tamaño: `accuracy-by-size.csv` en el repositorio del checkpoint
- TabbyAPI (motor recomendado): https://github.com/theroyallab/tabbyAPI
- Repositorio Xylolabs (assets enlazados desde la card): https://github.com/XylolabsInc/tensix-bfp-gptq

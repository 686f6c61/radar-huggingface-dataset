# ViuAI/ViuAI-10M

## Resumen

ViuAI-10M es un modelo de lenguaje de tipo Mixture of Experts (MoE) construido desde cero por ViuAI, con aproximadamente 8,96 millones de parametros totales y 4,25 millones de parametros activos por token. Se trata de un experimento de investigacion centrado en combinar tecnicas de arquitectura modernas de modelos frontera (MLA de DeepSeek-V4, MoE de grano fino al estilo Kimi y Hyper-Connections mHC) a una escala extremadamente reducida y con una profundidad inusualmente alta para su tamano: 32 capas.

La relevancia del modelo es fundamentalmente academica y experimental: sirve como banco de pruebas para estudiar el comportamiento de arquitecturas MoE profundas y dispersas con un coste de computo minimo (el peso en FP32 ocupa unos 34,20 MB). No es un modelo orientado a produccion ni a tareas reales de generacion de texto, sino una pieza de investigacion reproducible con licencia Apache 2.0.

La ventana de contexto es de 512 tokens, el vocabulario de 4.096 tokens y los idiomas declarados son ingles e hindi, aunque el campo `language` de la metadata de Hugging Face solo lista ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 32 capas, DeepSeek MLA (Multi-Head Latent Attention), MoE de grano fino (1 compartido + 8 enrutados, Top-2) y residuales mHC (Hyper-Connections) |
| Parametros totales | 8.964.736 (~8,96M) |
| Parametros activos | 4.246.144 (~4,25M); 1 experto compartido + 2 enrutados por capa |
| Longitud de contexto | 512 tokens (soporta generacion con cache KV) |
| Tipos de cuantizacion | No disponible (solo se indica huella en FP32 de ~34,20 MB) |
| Idiomas soportados | Ingles e hindi (segun la model card); la metadata de Hugging Face solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`); no se especifica safetensors ni GGUF |

Datos adicionales: dimension oculta (`d_model`) de 128, `q_lora=48`, `kv_lora=32`, vocabulario de 4.096 tokens con BPE que preserva mayusculas y weight tying, dispersidad de computo del 52,6 %.

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de 32 capas con dimension oculta de 128. La atencion utiliza Multi-Head Latent Attention (MLA) al estilo DeepSeek-V4, con proyecciones latentes de 48 dimensiones para las queries y 32 para claves/valores, lo que reduce la huella de la cache KV. El bloque de mezcla de expertos sigue el diseno de grano fino de Kimi: 1 experto compartido y 8 expertos enrutados con seleccion Top-2 por token, junto con una perdida auxiliar de balanceo de carga. Las conexiones residuales emplean Hyper-Connections (mHC) con escalado aprendible.

El entrenamiento se realizo desde cero (`from-scratch`) con el optimizador Muon sobre los pesos bidimensionales ocultos (mediante iteraciones de Newton-Schulz) y AdamW para embeddings y parametros unidimensionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo se presenta explicitamente como material de investigacion.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 512 tokens y cache KV.
- Razonamiento en 32 pasos secuenciales por token (segun la propia model card, "32 Sequential Thinking Steps per Token").
- Enrutamiento disperso de tokens por expertos con Top-2 y un experto compartido.
- Capacidades multilingues limitadas a ingles e hindi segun la documentacion.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso fuera del propio mecanismo de capas.
- No se declara vision, audio ni modo de pensamiento explicito con etiquetas think.
- Vocabulario reducido (4.096 tokens) con BPE que preserva mayusculas.

## Casos de uso

- Investigacion academica sobre arquitecturas MoE dispersas: el modelo permite reproducir y experimentar con MLA, MoE de grano fino y Hyper-Connections en un entorno de ~34 MB en FP32, adecuado para laboratorios con recursos limitados.
- Docencia y formacion en LLM: sirve para ilustrar el funcionamiento interno de un MoE real (enrutamiento Top-2, experto compartido, perdida de balanceo) con un coste de entrenamiento e inferencia muy bajo.
- Prototipado rapido de pipelines de inferencia: al ser un checkpoint PyTorch pequeno, permite probar integraciones con frameworks de generacion y validar el flujo de cache KV antes de escalar a modelos mayores.
- Experimentos de cuantizacion: su tamano reducido lo convierte en un candidato para comparar tecnicas de cuantizacion (aunque el autor no publica variantes cuantizadas) y medir el impacto en perplejidad.
- Estudio de estrategias de optimizacion: permite analizar el efecto de Muon frente a AdamW en pesos 2D ocultos en un regimen de escala pequena y reproducible.
- Evaluacion de tecnicas de atencion eficiente: la configuracion MLA con `q_lora=48` y `kv_lora=32` permite medir el ahorro de memoria en cache KV frente a atencion multi-cabeza estandar en contextos de hasta 512 tokens.
- Generacion de texto muy basica en ingles o hindi dentro de dominios restringidos: con 8,96M de parametros y un vocabulario de 4.096 tokens, su utilidad practica en produccion es marginal y se limita a demos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada para ViuAI-10M con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 34,20 MB solo de pesos, mas la cache KV y las activaciones; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU; no requiere aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con amplio margen, dado su tamano inferior a 10 millones de parametros.
- Opciones de despliegue: al ser pesos PyTorch con `library_name: pytorch`, la ruta natural es cargarlo con PyTorch/Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (MoE de investigacion de ~10M de parametros con MLA y Hyper-Connections) en la informacion disponible.

## Limitaciones y advertencias

- Escala muy reducida: con 8,96M de parametros totales y 4,25M activos, la capacidad de conocimiento y la calidad de generacion son muy limitadas; no es apto para tareas de produccion.
- Vocabulario de solo 4.096 tokens: restringe la cobertura lexica y la calidad en textos fuera de dominios simples.
- Contexto de 512 tokens: insuficiente para conversaciones multi-turno largas, documentos o razonamiento extenso.
- Idiomas: solo ingles e hindi segun la model card; no hay soporte declarado de castellano.
- Riesgo de alucinacion: alto, como es esperable en un modelo de este tamano entrenado desde cero y sin datos publicados de alineamiento (RLHF/DPO no documentados).
- Sesgos conocidos: no disponibles; no se publica informacion sobre la composicion del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se declara explicitamente como material de investigacion (`research`), por lo que su uso en produccion no esta respaldado por el autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que permita compararlo con alternativas.
- Sin variantes cuantizadas publicadas: no se documentan formatos GGUF ni safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/ViuAI/ViuAI-10M
- Perfil del autor en Hugging Face: https://huggingface.co/ViuAI

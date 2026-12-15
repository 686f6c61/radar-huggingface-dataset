# Pileggi/curumim5

## Resumen

curumim5 es un modelo de lenguaje causal en portugués brasileño desarrollado por el usuario Pileggi y publicado en Hugging Face. Se trata de un modelo entrenado desde cero (pre-entrenamiento más ajuste supervisado o SFT) con aproximadamente 131,7 millones de parámetros, orientado a generar respuestas cortas y conocimiento factual. Su arquitectura es un transformer decoder-only con LayerNorm, RoPE, SwiGLU y weight tying, con 16 capas, dimensión de modelo 768, 12 cabezas de atención y un vocabulario BPE de 24.000 tokens.

El modelo emplea una arquitectura propia y una librería propia llamada `curumim`, por lo que no es compatible con `AutoModel` de Transformers y requiere cargar los pesos mediante el código incluido en el repositorio. Su ventana de contexto es de 1.024 tokens y los pesos se distribuyen en formato safetensors en bf16 (aproximadamente 305 MB). Es relevante como ejemplo de modelo pequeño entrenado íntegramente en portugués, útil para experimentación, prototipado y despliegue en recursos muy limitados, aunque su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con LayerNorm, RoPE, SwiGLU y weight tying |
| Parametros totales | 131.705.856 (aproximadamente 131,7M; los metadatos del Hub listan 152.258.048, cifra que la model card corrige como errónea) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | portugués (pt), principalmente portugués brasileño |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (bf16, aproximadamente 305 MB) |

Datos adicionales de arquitectura: 16 capas, d_model de 768, 12 cabezas de atención, vocabulario de 24.000 tokens (BPE), tamaño del repositorio de 0,6 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con dimensión de modelo 768 y 12 cabezas de atención. Incorpora LayerNorm, codificación posicional rotatoria (RoPE), activación SwiGLU y weight tying entre la capa de embedding y la de salida. El vocabulario es un tokenizador BPE de 24.000 tokens, adecuado para portugués. El entrenamiento se realizó desde cero en dos fases: pre-entrenamiento y ajuste supervisado (SFT), con el objetivo declarado de producir respuestas cortas y conocimiento factual.

La model card indica que los datos de entrenamiento proceden de fuentes con licencias variadas, incluyendo Alpaca-PT (CC BY-NC) y Wikipedia (CC BY-SA). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO; estos datos no están disponibles. Tampoco se documentan innovaciones técnicas destacables más allá de la propia arquitectura y la librería `curumim` que acompaña al modelo.

## Capacidades

- Generación de texto en portugués brasileño con un estilo orientado a respuestas breves.
- Conocimiento factual básico dentro de los límites de un modelo de 131,7M de parámetros.
- Generación causal autoregresiva estándar (pipeline de text-generation).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: entrenado mayoritariamente en portugués brasileño, puede rendir mal en otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado y experimentación con modelos de lenguaje en portugués: por su tamaño reducido (131,7M de parámetros) y su carga sencilla mediante safetensors, es adecuado para probar pipelines de generación en entornos de investigación con recursos limitados.
- Respuestas factuales breves en portugués: el ajuste SFT está orientado a respuestas cortas, por lo que encaja en escenarios de preguntas y respuestas simples con prompts del tipo instrucción/respuesta.
- Despliegue en hardware de consumo: al ocupar aproximadamente 305 MB en bf16, puede ejecutarse en GPU de gama media o incluso en CPU para pruebas, lo que facilita demostraciones locales.
- Educación y divulgación sobre LLM: sirve como ejemplo didáctico de un transformer decoder-only entrenado desde cero, con arquitectura y tokenizador propios, para explicar el funcionamiento interno de estos modelos.
- Generación de texto de bajo coste en entornos sin conexión: su tamaño permite integrarlo en aplicaciones locales con requisitos de privacidad o sin acceso a internet, siempre que el uso sea no comercial.
- Evaluación comparativa de tokenizadores y arquitecturas: su vocabulario BPE de 24.000 tokens y su configuración concreta (16 capas, d_model 768, 12 cabezas) lo convierten en una referencia útil para estudiar el impacto de decisiones de diseño en modelos pequeños en portugués.
- Filtrado o autocompletado de texto en portugués: puede emplearse en tareas auxiliares de generación corta, como sugerencias o completados, dentro de prototipos no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 305 MB en bf16 para los pesos; con overhead de activaciones y contexto de 1.024 tokens, el consumo real será algo mayor, pero cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GTX 1650 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la model card indica explícitamente que no carga con `AutoModel`; debe usarse la librería `curumim` incluida en el repositorio (con `Generator`, `ModelConfig`, `CurumimModel` y `BPETokenizerWrapper`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curumim5 | 131,7M | 1.024 tokens | pt (PT-BR) | CC BY-NC-SA 4.0 | Hugging Face, librería propia `curumim` |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han incluido alternativas para no inventar datos.

## Limitaciones y advertencias

- Con 131,7M de parámetros, el conocimiento factual es limitado y el modelo puede alucinar en temas fuera de sus datos de entrenamiento.
- Entrenado mayoritariamente en portugués brasileño; su rendimiento en otros idiomas puede ser deficiente.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir igual; además, los datos de origen (Alpaca-PT CC BY-NC, Wikipedia CC BY-SA) imponen condiciones adicionales que deben revisarse antes de cualquier uso, especialmente comercial.
- La ventana de contexto de 1.024 tokens limita tareas que requieran documentos largos o conversaciones multi-turno extensas.
- No es compatible con `AutoModel` de Transformers; requiere el código de la librería `curumim`, lo que reduce la portabilidad frente a modelos estándar.
- Los metadatos del Hub listan 152.258.048 parámetros, pero la model card corrige la cifra a 131.705.856; conviene verificar la configuración real antes de integrarlo en producción.
- No se documentan procesos de alineación (RLHF/DPO) ni evaluaciones de seguridad, por lo que no hay garantías sobre sesgos o contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/Pileggi/curumim5
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

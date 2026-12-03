# webbrain-one/WebBrain-RingLoop-16B-A1.4B-INT3

## Resumen

WebBrain-RingLoop-16B-A1.4B-INT3 es una edición cuantizada a baja VRAM del modelo `webbrain-one/WebBrain-RingLoop-16B-A1.4B`, desarrollado por webbrain-one en el contexto de su agente de navegador de código abierto WebBrain. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura de transformer con bucles (looped transformer): el modelo nominal es de 16.4B parámetros, pero solo activa aproximadamente 1.4B por token gracias al enrutado de expertos, lo que permite un coste de inferencia muy reducido frente a su tamaño total.

La innovación principal de esta ficha es la compresión: los pesos se han cuantizado de forma agresiva (NF3 de 3 bits para los expertos enrutados, INT8 para embeddings y cabeza de salida, y BF16/FP32 para los pesos críticos) para que el modelo completo quepa en GPUs de consumo con 8 GB de VRAM, ejecutándose nativamente con `transformers` y `trust_remote_code=True`. El repositorio ocupa 7.5 GB y el modelo cargado consume 7.01 GiB según las mediciones del autor.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 16B con bucle de dos pasadas en hardware de gama media sin perder paridad de precisión en el modo sin cadena de pensamiento (35,00% frente a la referencia FP8). La licencia MIT facilita su adopción comercial, aunque la información publicada sobre idiomas, datos de entrenamiento y benchmarks externos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y Mixture of Experts (looped_bailing_moe_int3) |
| Parametros totales | 6.942.546.688 (según safetensors); el modelo base se describe como 16.4B nominales |
| Parametros activos | Aproximadamente 1.4B por token (según el nombre y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF3 (3-bit NormalFloat, Group-64 simétrico) para expertos enrutados; INT8 por fila para embeddings y LM head; BF16 para atención, routers, expertos compartidos, MLP denso de la capa 0 y normas; FP32 para los pesos de puente entre pasadas del bucle |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con código personalizado, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con bucle: las capas 1 a 19 contienen 256 expertos enrutados, y el bloque se aplica en dos pasadas (2-pass looped) con pesos de puente entre pasadas (10,53M parámetros en FP32) que conectan la información entre iteraciones. La capa 0 es un MLP denso. El enrutado activa solo una fracción de los expertos por token, de ahí que el modelo nominal de 16.4B active aproximadamente 1.4B parámetros.

La cuantización es el rasgo técnico diferencial de esta edición: los expertos enrutados usan NF3 (código NormalFloat de 3 bits, empaquetado en `uint8` con escala `bfloat16`) con descompresión por fragmentos solo de los expertos activos; embeddings y cabeza de salida usan INT8 simétrico por fila; y los pesos sensibles a la precisión (atención, routers, expertos compartidos, MLP denso de la capa 0, normas y puentes del bucle) se mantienen sin cuantizar en BF16 o FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con formato de roles (`<role>SYSTEM</role>`, `<role>HUMAN</role>`, `<role>ASSISTANT</role>`).
- Razonamiento con modo de cadena de pensamiento (etiquetas think), tal como muestra el ejemplo de quickstart.
- Razonamiento matemático básico (el ejemplo de la model card resuelve un problema de aritmética modular).
- Ejecución local en GPUs de consumo de 8 GB de VRAM.
- Integración con el agente de navegador WebBrain (chat con páginas y PDF, automatización de tareas de navegador).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente; el contexto de producto es un agente de navegador.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local en equipos de gama media: el modelo cabe en 8 GB de VRAM (7,01 GiB cargado), por lo que puede desplegarse en una RTX 4060 Ti, RTX 3060 de 12 GB o similar para chat multi-turno sin conexión a la nube.
- Automatización de navegador con WebBrain: al ser el modelo asociado al agente de navegador de webbrain-one, puede usarse para interpretar instrucciones del usuario y decidir acciones sobre páginas y PDFs en un flujo agéntico.
- Razonamiento matemático y resolución de problemas con cadena de pensamiento: el modo short-CoT (192 tokens) alcanza un 50,00% de precisión en `dev_80`, adecuado para tareas de cálculo moderado donde el presupuesto de tokens es limitado.
- Prototipado e investigación en arquitecturas MoE con bucles: al ser de código abierto (MIT) y ejecutable en `transformers`, sirve para estudiar el comportamiento de transformers con bucle y cuantización de 3 bits en entornos académicos con hardware modesto.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente y con licencia MIT, permite procesar texto sensible sin enviar datos a servicios externos.
- Evaluación de técnicas de cuantización extrema: el repositorio documenta la paridad frente a FP8 en modo sin CoT, lo que lo convierte en referencia para comparar esquemas NF3/INT8 en modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación `dev_80`, decodificación greedy, medidos en RTX 5090):

| Metrica | FP8 referencia (`phase2_2pass`) | WebBrain-RingLoop-16B-A1.4B-INT3 |
|---|---:|---:|
| VRAM del modelo cargado | 16,25 GiB | 7,01 GiB |
| VRAM pico (BS=1, 2-pass) | — | 7,31 GiB |
| VRAM pico (BS=8, 2-pass) | — | 15,10 GiB |
| Precisión `dev_80` sin CoT | 35,00% | 35,00% |
| Precisión `dev_80` short-CoT-192 | 57,50% | 50,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,01 GiB para el modelo cargado; 7,31 GiB de pico con batch size 1 y 2 pasadas; 15,10 GiB de pico con batch size 8.
- GPU recomendadas: RTX 5090 (medición del autor); cualquier GPU con al menos 8 GB de VRAM para BS=1, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM para inferencia con batch 1.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map` a `cuda:0`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se reportan cifras de VRAM y precisión.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, la comparación directa es con su modelo base sin cuantizar:

| Modelo | Parametros | VRAM cargado | Precisión sin CoT | Licencia |
|---|---|---:|---:|---|
| WebBrain-RingLoop-16B-A1.4B-INT3 | 6,94B (safetensors); 16.4B nominales, ~1.4B activos | 7,01 GiB | 35,00% | MIT |
| WebBrain-RingLoop-16B-A1.4B (FP8) | 16.4B nominales, ~1.4B activos | 16,25 GiB | 35,00% | MIT |

Comparativa con alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- La cuantización a 3 bits de los expertos degrada el rendimiento en modo short-CoT: 50,00% frente al 57,50% de la referencia FP8 en `dev_80`.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de alucinaciones.
- La longitud de contexto no está documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- Los idiomas soportados no están especificados; el prompt de ejemplo está en inglés.
- El batch size 8 eleva el pico de VRAM a 15,10 GiB, por lo que el despliegue con concurrencia alta requiere GPUs de mayor capacidad.
- Aunque la licencia es MIT, el uso comercial debe verificar las condiciones del modelo base y del código personalizado incluido.
- El repositorio tiene pocas descargas (212) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-INT3
- Modelo base: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B
- Sitio del proyecto WebBrain: https://webbrain.one/
- Repositorio del proyecto: https://github.com/webbrain-one/webbrain
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

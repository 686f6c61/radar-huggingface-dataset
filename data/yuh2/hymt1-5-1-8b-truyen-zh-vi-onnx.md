# yuh2/hymt1.5-1.8b-truyen-zh-vi-ONNX

## Resumen

El modelo `yuh2/hymt1.5-1.8b-truyen-zh-vi-ONNX` es una adaptación al chino-vietnamita de la familia Hunyuan de Tencent, distribuida en formato ONNX optimizado para ejecución en navegador mediante `@huggingface/transformers` (transformers.js) y WebGPU. El autor del repositorio es `yuh2`, y el modelo está especializado en la traducción de novelas web (webnovel) entre chino y vietnamita, un dominio con vocabulario, estructuras narrativas y registros muy específicos que los modelos generalistas suelen traducir con pérdida de matices.

La etiqueta `hunyuan_v1_dense` indica que parte de una arquitectura transformer densa de Hunyuan v1 (no MoE), con aproximadamente 1.800 millones de parámetros según el nombre del modelo. El artefacto publicado es un grafo ONNX fusionado de 658 nodos y 1.075,1 MB en cuantización `q4f16`, con operadores `GroupQueryAttention`, `SkipSimplifiedLayerNormalization` y `MatMulNBits`, generado con `onnxruntime_genai.models.builder`. El repositorio completo ocupa 3,5 GB, lo que sugiere que incluye también otros artefactos además del grafo principal.

Su relevancia actual radica en que permite ejecutar traducción zh-vi de narrativa directamente en el navegador con aceleración WebGPU, sin backend de servidor, lo que abre la puerta a lectores de novelas web con traducción en cliente. El modelo tiene 52 descargas y 0 likes en el momento de redactar esta ficha, por lo que es un artefacto reciente y de baja difusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Hunyuan v1, `hunyuan_v1_dense`) |
| Parámetros totales | ~1.800 millones (según el nombre del modelo) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `q4f16` (4 bits de peso, activaciones FP16) en el artefacto ONNX publicado |
| Idiomas soportados | Chino (zh) y vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | ONNX fusionado para ONNX Runtime GenAI / transformers.js (1.075,1 MB el grafo principal) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `hunyuan_v1_dense`, un transformer decoder-only denso de la familia Hunyuan de Tencent. El artefacto publicado no es un checkpoint de entrenamiento, sino un grafo ONNX fusionado construido con `onnxruntime_genai.models.builder`, que aplica optimizaciones de grafo y cuantización para inferencia en WebGPU. Los 658 nodos incluyen operadores `GroupQueryAttention` (atención con query agrupadas, que reduce el coste de memoria del KV cache), `SkipSimplifiedLayerNormalization` (normalización de capa fusionada con la conexión residual) y `MatMulNBits` (multiplicaciones de matrices cuantizadas a 4 bits).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste para traducción zh-vi, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico para el dominio de webnovel. El nombre del repositorio (`truyen-zh-vi`, donde "truyen" es "novela" en vietnamita) y la etiqueta `webnovel` indican un ajuste orientado a narrativa serializada, pero los detalles de ese ajuste no están documentados en la model card.

## Capacidades

- Traducción chino-vietnamita y vietnamita-chino de texto narrativo, con especial atención al registro y las convenciones de las novelas web.
- Generación de texto autoregresiva estándar (decoder-only), apta para continuación y reescritura.
- Ejecución en navegador mediante transformers.js y WebGPU, sin necesidad de servidor.
- Cuantización `q4f16` que reduce la huella de memoria a costa de cierta pérdida de precisión.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües limitadas a los dos idiomas declarados (zh, vi); no hay evidencia de otros idiomas.

## Casos de uso

- Lector de novelas web en el navegador: integrar el grafo ONNX en una extensión o aplicación web que traduzca capítulos zh-vi en el cliente con WebGPU, evitando enviar el texto a un servidor y reduciendo latencia percibida.
- Traducción por lotes de capítulos para editoriales digitales: procesar lotes de texto narrativo con un pipeline ONNX Runtime GenAI en servidor, usando la cuantización q4f16 para abaratar el coste por token.
- Preservación de estilo en traducción literaria: al estar ajustado sobre webnovel, es adecuado para mantener nombres propios, fórmulas de tratamiento y estructuras de diálogo típicas del género.
- Prototipado rápido de funciones de traducción en aplicaciones web: transformers.js permite cargar el modelo desde el CDN de Hugging Face y probar la traducción sin infraestructura propia.
- Investigación sobre traducción de bajo recurso: sirve como punto de partida para estudiar el comportamiento de modelos densos de ~1,8B en un par de idiomas poco cubierto (zh-vi).
- Herramientas de accesibilidad para lectores: subtitulado o traducción asistida de contenido narrativo chino para lectores vietnamitas en dispositivos con GPU integrada compatible con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un smoke test cualitativo con una frase en vietnamita (`Khương Nghị mang theo gói hành lý...`), sin métricas BLEU, COMET ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo principal pesa 1.075,1 MB en `q4f16`, por lo que se necesita al menos ~1,5-2 GB de memoria de GPU para pesos y KV cache, dependiendo de la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge recientes) para ejecución en navegador; para servidor, GPUs con soporte ONNX Runtime GenAI como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y GPUs integradas compatibles con WebGPU, dado el tamaño reducido del grafo cuantizado.
- Opciones de despliegue: transformers.js con WebGPU, ONNX Runtime GenAI, y potencialmente llama.cpp u Ollama si se convierte el modelo a GGUF (no se distribuye en ese formato).
- Latencia y throughput: no disponibles; dependen del hardware y del backend WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hymt1.5-1.8b-truyen-zh-vi-ONNX | ~1,8B | No disponible | zh, vi | No disponible | ONNX q4f16 |
| Hunyuan v1 dense (base) | ~1,8B (según familia) | No disponible | Multilingüe (no confirmado) | No disponible | safetensors/ONNX |
| Modelos de traducción zh-vi generalistas (p. ej. NLLB-200) | ~600M-1,3B | 512-1024 tokens | 200 idiomas | CC-BY-NC (NLLB) | safetensors/ONNX |
| Modelos de traducción literaria ajustados (varios) | 1-7B | Variable | Pares específicos | Variable | Variable |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo para establecer una comparación cuantitativa con alternativas. La ventaja diferencial del artefacto es su empaquetado ONNX para navegador con WebGPU, no necesariamente su calidad de traducción frente a modelos mayores.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo bloqueante para producción hasta aclararlo con el autor.
- Sesgos desconocidos: no hay documentación sobre sesgos de género, culturales o dialectales en la traducción zh-vi.
- Riesgo de alucinación: como todo modelo generativo de ~1,8B, puede inventar contenido, omitir frases o alterar nombres propios en pasajes largos o ambiguos.
- Limitaciones de contexto: la longitud de contexto no está documentada; para capítulos largos puede ser necesario fragmentar el texto, con pérdida de coherencia entre fragmentos.
- Cobertura de idiomas restringida a zh y vi; no se debe usar para otros pares sin validación.
- La cuantización q4f16 introduce pérdida de precisión frente al modelo en FP16; la calidad en pasajes complejos puede degradarse.
- El smoke test de la model card es una única frase; no constituye una evaluación de calidad.
- Modelo de baja difusión (52 descargas, 0 likes): no hay evidencia de uso en producción ni informes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/yuh2/hymt1.5-1.8b-truyen-zh-vi-ONNX
- ONNX Runtime GenAI (builder): https://github.com/microsoft/onnxruntime-genai
- transformers.js: https://github.com/huggingface/transformers.js
- Documentación de WebGPU: https://developer.mozilla.org/es/docs/Web/API/WebGPU_API

# Plateule/Hy-MT3-1.8B-MLC

## Resumen

Hy-MT3-1.8B-MLC es una conversión no oficial del modelo de traducción Hy-MT3 1.8B de Tencent, cuantizado a 4 bits y compilado con MLC LLM para ejecutarse íntegramente en el navegador mediante WebLLM y WebGPU. El modelo original es un transformer de 1.8B parámetros orientado a traducción automática; esta conversión preserva sus pesos redondeados a 4 bits y lo adapta al formato y a los ajustes de posición que lee el motor de MLC.

La relevancia de esta ficha radica en su despliegue: permite inferencia de traducción en cliente, sin servidor, con un peso de descarga de aproximadamente 1 GB y unos 2 GB de memoria gráfica estimada, lo que habilita casos de uso con requisitos de privacidad o de latencia local. La conversión declara una ventana de contexto de 4.096 tokens y está pensada para WebLLM 0.2.89.

No se trata de un modelo entrenado desde cero ni de un ajuste fino: el autor indica explícitamente que no se entrenó nada y que la conversión no está respaldada por Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base tencent/Hy-MT3-1.8B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 1.8B (según el nombre y el modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (configurado en WebLLM) |
| Tipos de cuantizacion | 4 bits en formato MLC: variantes q4f16_1 (requiere shader-f16) y q4f32_1 (sin shader-f16) |
| Idiomas soportados | No disponible en esta ficha; la model card remite a la página del modelo original |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato MLC LLM, con librería WebGPU compilada (.wasm) en el directorio `lib/` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza de modelo de traducción de 1.8B parámetros. Esta conversión concreta no incluye entrenamiento: según el autor, los pesos se redondearon a 4 bits, se guardaron en el formato de MLC y se reescribieron el formato de prompt y los ajustes de posición tal como los interpreta MLC LLM.

Se ofrecen dos compilaciones: `q4f16_1/`, para GPU con soporte de `shader-f16`, y `q4f32_1/`, para GPU sin esa característica. Cada build pesa aproximadamente 1 GB y requiere unos 2 GB de memoria gráfica según la estimación del autor. La librería compilada para WebGPU se distribuye en `lib/` con el nombre `Hy-MT3-1.8B-q4f16_1-ctx4k_cs1k-webgpu.wasm`.

## Capacidades

- Traducción automática de texto, con el modelo orientado a un único texto por petición en un solo mensaje de usuario y sin mensaje de sistema.
- Ejecución en navegador mediante WebGPU a través de WebLLM, sin backend de servidor.
- Dos variantes de cuantización para adaptarse a GPU con o sin `shader-f16`.
- Ventana de contexto de 4.096 tokens configurada en el motor.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción en cliente en aplicaciones web: integrar el modelo con WebLLM para traducir texto directamente en el navegador del usuario, sin enviar contenido a un servidor, gracias a la compilación WebGPU y a los aproximadamente 2 GB de memoria gráfica requeridos.
- Traducción de contenido sensible o regulado: al ejecutarse localmente en el dispositivo, el texto no sale del entorno del usuario, lo que resulta adecuado para documentos internos o comunicaciones con requisitos de privacidad.
- Herramientas de traducción offline en PWA: con un único archivo de aproximadamente 1 GB por build, puede precargarse en caché y usarse sin conexión en aplicaciones web progresivas.
- Traducción de fragmentos cortos en interfaces de usuario: para textos de menos de 4.096 tokens, el modelo puede traducir mensajes, descripciones o notificaciones con una llamada por texto.
- Prototipado y demostraciones sin infraestructura: permite validar flujos de traducción en el navegador sin desplegar GPU ni servidores de inferencia.
- Evaluación comparativa de cuantizaciones en el navegador: las dos variantes q4f16_1 y q4f32_1 permiten comparar comportamiento en hardware con y sin shader-f16, con la advertencia de que solo la primera tiene puntuación publicada.

## Benchmarks y rendimiento

El autor publica una evaluación limitada sobre 10 frases de FLORES-200 por cada uno de 20 pares de idiomas (inglés hacia y desde diez idiomas):

| Modelo | Cuantizacion | chrF medio | Notas |
|---|---|---|---|
| Hy-MT3-1.8B-MLC | q4f16_1 | 56.4 | Conversión a 4 bits en formato MLC |
| tencent/Hy-MT3-1.8B (4 bits) | 4 bits con algunas capas en 6 u 8 bits | 57.5 | Archivo oficial de Tencent |
| Hy-MT3-1.8B-MLC | q4f32_1 | No evaluado | El autor indica que no se puntuó |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria gráfica estimada: aproximadamente 2 GB para cualquiera de los dos builds, según el autor.
- Tamaño de descarga: aproximadamente 1 GB por build (`q4f16_1/` o `q4f32_1/`).
- GPU compatibles: cualquier GPU con WebGPU; la variante `q4f16_1` exige `shader-f16`, mientras que `q4f32_1` está pensada para GPU sin esa extensión.
- Cabe en GPU de consumo con WebGPU y alrededor de 2 GB de VRAM disponibles; el autor no especifica modelos concretos de GPU.
- Opciones de despliegue: WebLLM 0.2.89 en navegador con WebGPU; no se documentan otros motores para esta conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plateule/Hy-MT3-1.8B-MLC | 1.8B | 4.096 tokens (WebLLM) | chrF 56.4 en 20 pares EN<->X con 10 frases FLORES-200 por par (q4f16_1) | Apache 2.0 | Hugging Face, formato MLC para WebLLM |
| tencent/Hy-MT3-1.8B (4 bits) | 1.8B | No disponible en esta ficha | chrF 57.5 en el mismo conjunto de evaluación | Apache 2.0 | Hugging Face, modelo oficial |
| tencent/Hy-MT3-1.8B (original) | 1.8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos de traducción comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Tencent, según indica el propio autor.
- No se realizó ningún entrenamiento ni ajuste fino durante la conversión.
- La evaluación es reducida: 10 frases de FLORES-200 por cada uno de 20 pares de idiomas, y solo para el build q4f16_1; el build q4f32_1 no fue evaluado.
- Pérdida de calidad frente al archivo oficial de 4 bits: chrF medio de 56.4 frente a 57.5, porque la conversión redondea todos los pesos a 4 bits mientras el oficial mantiene algunas capas en 6 u 8 bits.
- Contexto limitado a 4.096 tokens, lo que restringe documentos largos.
- Restricción de uso del prompt: un solo texto por petición, en un único mensaje de usuario y sin mensaje de sistema.
- Dependencia de WebGPU y de `shader-f16` para la variante q4f16_1; el soporte de navegadores y GPU es variable.
- Los idiomas soportados no se listan en esta ficha; el autor remite a la página del modelo original.
- Licencia Apache 2.0, con copyright de Tencent (2026); conviene revisar el aviso de licencia incluido en el repositorio antes de uso comercial.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Plateule/Hy-MT3-1.8B-MLC
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy-MT3-1.8B
- WebLLM (GitHub): https://github.com/mlc-ai/web-llm
- Licencia del repositorio: https://huggingface.co/Plateule/Hy-MT3-1.8B-MLC/blob/main/LICENSE

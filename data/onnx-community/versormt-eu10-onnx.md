# onnx-community/versorMT-EU10-ONNX

## Resumen

versorMT-EU10-ONNX es la conversión a ONNX del modelo de traducción automática versorMT-EU10, desarrollado originalmente por Software Mansion S.A. y convertido por la comunidad onnx-community para su uso con Transformers.js. Es un modelo encoder-decoder de 45 millones de parámetros que traduce directamente entre cualquiera de los 10 idiomas europeos soportados (alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués y rumano) en las 90 direcciones posibles, sin pasar por el inglés como idioma pivote.

Su relevancia radica en la combinación de tamaño reducido y calidad competitiva: con 45M de parámetros obtiene 52,9 chrF en FLORES-200, prácticamente a la altura de NLLB-200 distilled 600M (53,1 chrF) con 14 veces más parámetros. Además, procesa una frase en 128 ms en CPU de portátil, lo que lo hace adecuado para traducción en dispositivo (navegador con WebGPU o WASM, Node.js, Bun y Deno) mediante Transformers.js.

La conversión ONNX conserva la arquitectura y los pesos del modelo base, con un tamaño de repositorio de 1,2 GB que incluye los ficheros ONNX en varias precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con rotaciones ortogonales por idioma (versores) y mezcla de expertos en el decoder |
| Parametros totales | 45M |
| Parametros activos | No disponible (el decoder usa mezcla de expertos, pero no se detalla el número de expertos ni los parámetros activos) |
| Longitud de contexto | Hasta 512 tokens |
| Tipos de cuantizacion | Pesos ONNX en varias precisiones (conversión a ONNX para Transformers.js; precisiones concretas no detalladas en la información disponible) |
| Idiomas soportados | 10: alemán (de), griego (el), inglés (en), español (es), francés (fr), italiano (it), neerlandés (nl), polaco (pl), portugués (pt), rumano (ro) |
| Licencia | software-mansion-ai-license (licencia "other" de Software Mansion) |
| Formato de pesos | ONNX (para Transformers.js) |

## Arquitectura y entrenamiento

versorMT se basa en la idea de que la traducción es más sencilla si la entrada ya se parece a una traducción palabra por palabra al idioma destino: la red solo tiene que corregir el orden de las palabras, la gramática y las expresiones idiomáticas. Para lograrlo emplea rotaciones ortogonales ("versores"). Todos los idiomas comparten una única tabla de embeddings de tokens, y cada frase se rota dos veces: primero, antes del encoder, aplicando las matrices ortogonales del idioma origen y destino para rotar los embeddings; después, tras el encoder, aplicando una segunda matriz ortogonal del idioma destino que fija el idioma de salida del decoder. Con dos matrices por idioma se cubren las 90 direcciones sin necesidad de etiquetas de idioma. El resto es un transformer encoder-decoder de anchura 512, con 5 capas de encoder ejecutadas dos veces y 3 capas de decoder con mezcla de expertos.

El entrenamiento utilizó unos 20 millones de ejemplos, el mismo número para cada una de las 90 direcciones. Cada ejemplo es un pasaje real de 1 a 64 frases consecutivas de un mismo documento (media de 1,6 frases, hasta 1.600 caracteres) procedente de Wikipedia (wikimedia/wikipedia, versión 20231101), texto web de HPLT 3.0 y Europarl v8, más frases sueltas de Tatoeba. Los objetivos son traducciones de pasajes completos generadas por Index-Translate 9B. Tras el entrenamiento se aplicaron tres rondas de ajuste fino sobre ejemplos nuevos orientados a los errores persistentes del modelo, y finalmente se promediaron los pesos de esas rondas con los anteriores.

## Capacidades

- Traducción automática directa entre las 90 combinaciones de los 10 idiomas europeos soportados, sin pivote por inglés.
- Traducción de frases sueltas o de pasajes completos de hasta 512 tokens en una sola pasada.
- Sin etiquetas de idioma explícitas: el par origen-destino se controla mediante las matrices de rotación.
- Ejecución en dispositivo (on-device) mediante Transformers.js en navegador (WebGPU o WASM) y en Node.js, Bun y Deno.
- Baja latencia: 128 ms por frase en CPU de portátil.
- No se describen capacidades de tool calling, agentes, visión, audio ni modo de razonamiento: el modelo es exclusivamente de traducción.

## Casos de uso

- Traducción en el navegador sin backend: integrado con Transformers.js, el modelo puede traducir texto de usuario dentro de una aplicación web usando WebGPU o WASM, sin enviar datos a servidores externos, lo que resulta adecuado para contenido sensible o entornos con requisitos de privacidad.
- Localización de interfaces y documentación: con 45M de parámetros y 128 ms por frase en CPU, se puede ejecutar en pipelines de compilación o scripts de CI para traducir cadenas de recursos y documentación entre los 10 idiomas soportados de forma económica.
- Traducción de atención al cliente en tiempo real: la latencia de 128 ms por frase permite incrustar el modelo en chats o correos para traducir mensajes entre clientes y agentes de distintos países europeos sin depender de una API externa.
- Aplicaciones de escritorio y extensiones: al ejecutarse en Node.js, Deno o Bun, el modelo puede integrarse en herramientas locales (editores, gestores de correo, extensiones) para traducir selecciones o documentos completos sin conexión.
- Procesamiento por lotes de corpus multilingües: el soporte de pasajes de hasta 512 tokens permite traducir bloques de texto de Wikipedia o Europarl en entornos con recursos limitados, por ejemplo en servidores sin GPU.
- Prototipado e investigación en traducción multilingüe: su tamaño reducido y su arquitectura con rotaciones ortogonales lo hacen útil para experimentos académicos sobre traducción sin pivote y para comparar enfoques con modelos mucho mayores.

## Benchmarks y rendimiento

Resultados en FLORES-200 devtest (las 1.012 frases de las 90 direcciones, medias sobre direcciones):

| Modelo | Parametros | chrF ↑ | chrF++ ↑ | BLEU ↑ | spBLEU ↑ | COMET-22 ↑ | MetricX-24 ↓ | Tiempo CPU ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| versorMT-EU10 | 45M | 52,9 | 50,1 | 23,0 | 29,3 | 83,8 | 3,30 | 128 ms |
| NLLB-200 distilled 600M | 615M | 53,1 | 50,4 | 24,7 | 30,5 | 84,9 | 3,06 | 1.954 ms |
| SMaLL-100 | 333M | 51,8 | 49,1 | 22,6 | 28,2 | 82,2 | 3,99 | 778 ms |
| M2M-100 418M | 484M | 51,0 | 48,3 | 21,8 | 27,2 | 81,5 | 4,18 | 1.526 ms |
| OPUS-MT mul-mul | 250M | 49,8 | 47,1 | 20,3 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 45M de parámetros; en FP32 ocupa aproximadamente 180 MB de pesos y en cuantizaciones de 8 o 4 bits bastante menos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil con 128 ms por frase. En GPU, cualquier tarjeta consumer (por ejemplo, RTX 4090 o inferiores) es más que suficiente; para servidores, A100 o H100 son innecesarias pero compatibles.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en iGPU mediante WebGPU.
- Opciones de despliegue: Transformers.js en navegador (WebGPU o WASM) y en Node.js, Bun y Deno; al estar en formato ONNX, también puede ejecutarse con runtimes ONNX (ONNX Runtime) según la información disponible.
- Latencia y throughput estimados: 128 ms por frase en CPU de portátil, frente a 1.954 ms de NLLB-200 distilled 600M (unas 15 veces más rápido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF FLORES-200 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| versorMT-EU10 (ONNX) | 45M | 512 tokens | 52,9 | software-mansion-ai-license | Hugging Face (onnx-community) |
| NLLB-200 distilled 600M | 615M | no disponible en la información | 53,1 | no disponible en la información | Hugging Face (facebook) |
| SMaLL-100 | 333M | no disponible en la información | 51,8 | no disponible en la información | Hugging Face (alirezamsh) |
| M2M-100 418M | 484M | no disponible en la información | 51,0 | no disponible en la información | Hugging Face (facebook) |
| OPUS-MT mul-mul | 250M | no disponible en la información | 49,8 | no disponible en la información | Hugging Face (Helsinki-NLP) |

## Limitaciones y advertencias

- Cobertura lingüística limitada a 10 idiomas europeos; no cubre otros idiomas ni variantes dialectales.
- Longitud máxima de 512 tokens por pasada; documentos más largos deben segmentarse.
- Riesgo de alucinación y de errores en terminología especializada, nombres propios o textos muy técnicos, habitual en modelos de traducción pequeños.
- La model card no detalla sesgos conocidos; al entrenarse con Wikipedia, HPLT 3.0, Europarl y Tatoeba, puede heredar los sesgos de esas fuentes.
- La licencia software-mansion-ai-license puede imponer restricciones para uso comercial; debe revisarse en el enlace de licencia antes de desplegar en producción.
- Esta versión ONNX es una conversión no oficial de onnx-community, no está avalada por Software Mansion S.A. y puede diferir ligeramente del modelo base en precisión numérica según la cuantización utilizada.
- El idioma origen y destino se controlan mediante las matrices de rotación; un uso incorrecto de esos parámetros puede producir salidas en el idioma equivocado.

## Enlaces

- Hugging Face (esta versión ONNX): https://huggingface.co/onnx-community/versorMT-EU10-ONNX
- Modelo base: https://huggingface.co/software-mansion/versorMT-EU10
- Repositorio GitHub: https://github.com/software-mansion-labs/versorMT-EU10
- Demo en Spaces: https://huggingface.co/spaces/software-mansion/versorMT-EU10-runntime
- Licencia: https://ai.swmansion.com/license/v1.0
- Transformers.js: https://github.com/huggingface/transformers.js
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- SMaLL-100: https://huggingface.co/alirezamsh/small100
- M2M-100 418M: https://huggingface.co/facebook/m2m100_418M
- OPUS-MT mul-mul: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul

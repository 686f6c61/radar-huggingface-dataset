# weavetab/gate-2

## Resumen

Weavetab Gate v2.0 (`weavetab/gate-2`) es un conjunto de pesos ONNX cuantizados a INT8 (menos de 90 MB en total) que implementan un motor de decisión multimodal zero-shot local, distribuido como parte del proyecto Weavetab Gate. No se trata de un modelo generativo de lenguaje, sino de un clasificador NLI zero-shot que combina un codificador de texto y un codificador de visión para decidir, sin entrenamiento específico por tarea, si una etiqueta o categoría se aplica a una entrada de texto o imagen. El autor es weavetab y la licencia es Apache-2.0.

El modelo está pensado para ejecutarse en local, sin llamadas a servicios externos, y se distribuye con bindings nativos en Rust, Node.js (`@weavetab/gate`), Python (`weavetab-gate`) y C. Su relevancia radica en el tamaño: al mantenerse por debajo de los 90 MB y en formato ONNX INT8, puede desplegarse en entornos con recursos muy limitados (edge, CLI, plugins) donde un modelo generativo no sería viable.

La arquitectura combina un encoder de texto derivado por destilación de `MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33` y `Qwen/Qwen3-8B` / `MoritzLaurer/deberta-v3-large-zeroshot-v2.0`, y un encoder visual derivado de `wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M`. El pipeline declarado en Hugging Face es `zero-shot-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NLI zero-shot (texto) + encoder visual tipo CLIP (TinyCLIP-ViT-8M); empaquetado ONNX |
| Parametros totales | no disponible (pesos combinados <= 90 MB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un motor de decisión multimodal zero-shot compuesto por dos encoders. El encoder de texto es un modelo NLI (natural language inference) derivado por destilación de `MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33` (MIT) y de los modelos `Qwen/Qwen3-8B` y `MoritzLaurer/deberta-v3-large-zeroshot-v2.0` (Apache-2.0 / MIT). El encoder visual deriva de `wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M` (MIT), un CLIP de muy bajo parámetro (ViT de 8M y encoder de texto de 3M). Ambos se exportan a ONNX y se cuantizan a INT8, resultando en menos de 90 MB combinados.

La innovación principal no está en el entrenamiento sino en el empaquetado y la distribución: pesos ONNX INT8 ligeros, ejecutables en local, con bindings nativos en Rust, Node.js, Python y C. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; al tratarse de un clasificador NLI zero-shot, el ajuste fino se orienta a la tarea de inferencia de etiquetas, no a generación.

## Capacidades

- Clasificación zero-shot de texto: decidir si una etiqueta o categoría se aplica a una entrada, sin entrenamiento específico por tarea.
- Clasificación zero-shot multimodal: combinación de encoder de texto y encoder visual para decisiones sobre imágenes y texto.
- Ejecución local-first: inferencia en el dispositivo sin dependencia de API externa.
- Bindings nativos: Rust, Node.js (`@weavetab/gate`), Python (`weavetab-gate`) y C.
- Formato ONNX INT8: despliegue ligero y portable.
- Soporte de idioma: inglés (`en`).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling ni agentes; el modelo es un clasificador de decisión, no un LLM generativo.

## Casos de uso

- Enrutamiento de peticiones en aplicaciones locales: usar el modelo como "gate" para decidir si una consulta o imagen pertenece a una categoría antes de derivarla a otro componente, aprovechando su tamaño inferior a 90 MB.
- Moderación y filtrado en el borde (edge): clasificar contenido de texto o imagen como perteneciente o no a una política concreta sin enviar datos a la nube, gracias a la ejecución ONNX local.
- Plugins y extensiones de escritorio: integrar el clasificador mediante los bindings de Node.js o Python para etiquetar entradas del usuario en tiempo real con latencia baja y sin red.
- Preprocesado en pipelines de datos: etiquetar grandes lotes de texto o imágenes con categorías definidas en tiempo de ejecución (zero-shot) usando el binding de Rust para throughput.
- Automatización de decisiones en CLI: incorporar el motor en herramientas de línea de comandos en Rust para clasificar archivos o entradas según criterios configurables.
- Sistemas embebidos y dispositivos con recursos limitados: desplegar los pesos INT8 ONNX en entornos donde no cabe un modelo generativo, usando los bindings en C.
- Clasificación multilingüe: no aplica de forma general; el modelo declara únicamente inglés, por lo que su uso en otros idiomas requeriría validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos combinados ocupan menos de 90 MB en INT8, por lo que la huella de memoria es del orden de cientos de MB incluyendo runtime y buffers.
- GPU recomendadas: no disponible; por tamaño, es viable en CPU y en GPU de consumo, pero no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño reducido; no se especifican modelos concretos.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), con bindings oficiales en Rust, Node.js, Python y C; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weavetab/gate-2 | Clasificador NLI zero-shot multimodal (ONNX INT8) | no disponible (<= 90 MB INT8) | no disponible | Apache-2.0 | Hugging Face, npm, PyPI, crates.io |
| MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33 | Clasificador NLI zero-shot (texto) | no disponible | no disponible | MIT | Hugging Face |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 | Clasificador NLI zero-shot (texto) | no disponible | no disponible | MIT | Hugging Face |
| wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M | Encoder multimodal CLIP ligero | 8M (vision) + 3M (texto) | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se garantiza comportamiento en castellano ni en otros idiomas.
- Al ser un clasificador NLI zero-shot, puede producir decisiones erróneas o poco calibradas ante entradas ambiguas o dominios alejados de los datos de entrenamiento; no genera explicaciones.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- El rendimiento real de la cuantización INT8 frente a los pesos originales no se documenta; puede haber pérdida de precisión.
- La información disponible no detalla sesgos conocidos, número de tokens de entrenamiento ni composición del dataset; conviene auditar antes de uso en producción.
- Licencia Apache-2.0 permite uso comercial, pero el archivo `NOTICE` incluye atribuciones a modelos upstream (MIT y Apache-2.0) que deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/weavetab/gate-2
- GitHub: https://github.com/Weavetab/gate
- npm: https://www.npmjs.com/package/@weavetab/gate
- PyPI: https://pypi.org/project/weavetab-gate/
- crates.io: https://crates.io/crates/weavetab-gate
- Web: https://weavetab.dev
- Modelo upstream texto: https://huggingface.co/MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33
- Modelo upstream texto (large): https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
- Modelo upstream vision: https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M

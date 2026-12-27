# Xylolabs/Llama-3.2-1B-Instruct-DX-M1

## Resumen

Llama-3.2-1B-Instruct-DX-M1 es un empaquetado cuantizado del modelo meta-llama/Llama-3.2-1B-Instruct, preparado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el ecosistema dxrt / dx-open-runtime. No es un modelo entrenado desde cero: se trata de un derivado cuantizado que conserva los pesos y la licencia originales de Llama 3.2, pero los reorganiza en formatos propietarios DXNN v9 (packs y grafos) optimizados para el acelerador de borde de DEEPX.

El paquete ofrece dos variantes, una de 8 bits (W8) y otra de 6 bits (W6), con grafos de prefill (prefill_s16) y de decodificación. El modelo base es un transformer denso de 1.180 millones de parámetros con 128.000 tokens de contexto en su configuración original; en este empaquetado la inferencia se ejecuta con contextos configurados a partir de 512 tokens en el ejemplo de arranque. El repositorio ocupa 4,5 GB.

Su relevancia radica en que permite ejecutar un LLM instructivo de 1B en una NPU de bajo consumo (DX-M1 en formato M.2), sirviendo como referencia para despliegue en borde con cuantización de 6 y 8 bits. La model card publica métricas de fidelidad frente a FP32 (KL-divergence sobre WikiText-2 y un conjunto de chat) y cifras de rendimiento en tok/s, lo que permite evaluar el compromiso entre precisión y velocidad en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2) con codificación cuantizada DXNN v9 para NPU DX-M1 |
| Parametros totales | 1.180 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible para el empaquetado; el ejemplo de arranque usa 512 tokens. El modelo base soporta 128.000 tokens |
| Tipos de cuantizacion | 8 bits (W8) y 6 bits (W6) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (con Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | Packs y grafos DXNN v9 (formato dxrt); no safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 4,5 GB |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f5) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2-1B-Instruct de Meta, un transformer denso de 1.180 millones de parámetros. Xylolabs no ha entrenado ni afinado el modelo: ha realizado un proceso de cuantización (los tags incluyen "int8", "6-bit" y una referencia al proyecto tensix-bfp-gptq del autor) y ha compilado los pesos cuantizados en packs y grafos DXNN v9 para el runtime dx-open-runtime sobre NPU DX-M1.

No se dispone, en la información proporcionada, de detalles sobre datos de entrenamiento, número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones de la fase de entrenamiento original. Tampoco se especifican detalles del procedimiento de cuantización más allá de las variantes W8 y W6 y de las métricas de degradación reportadas. La model card documenta un cambio el 2026-12-24 en el que se reemplazaron 83 ficheros de pesos y la KL sobre WikiText-2 pasó de 0,0160 a 0,0021.

## Capacidades

- Generación de texto y respuesta a instrucciones, heredadas del modelo base Llama 3.2-1B-Instruct.
- Conversación multi-turno mediante aplicación del chat template del modelo (la model card indica que para una respuesta de chat hay que aplicar el template antes de codificar).
- Ejecución en NPU DX-M1 con opciones de prefill y decodificación optimizadas (--fast, --fast-math, --threads).
- Elección entre dos perfiles de cuantización: W8 (mayor fidelidad) y W6 (menor huella de memoria y mayor velocidad).
- Compatibilidad con el runtime de código abierto dx-open-runtime (v0.5.0) que incluye el binario dx_open_llm.
- Capacidades avanzadas del modelo base (tool calling, visión, razonamiento específico) no están documentadas en la información proporcionada para este empaquetado.

## Casos de uso

- Inferencia en borde en NPU DX-M1: despliegue del modelo en un dispositivo M.2 con 1,18 GiB (W8) o 0,89 GiB (W6) de memoria NPU para generar respuestas de chat con contextos cortos (por ejemplo, 512 tokens), aprovechando el consumo reducido de una NPU dedicada frente a una GPU.
- Asistentes locales embebidos: integrar dx_open_llm en aplicaciones de escritorio o rover de borde que necesiten un asistente de texto generativo sin conexión a la nube, aplicando el chat template antes de codificar.
- Prototipado de pipelines de cuantización: usar las métricas W8 frente a W6 (KL, top-1, aciertos sobre el conjunto de 33 preguntas) como referencia para comparar estrategias de cuantización de 8 y 6 bits en otras arquitecturas.
- Evaluación de fidelidad frente a FP32: reproducir las comparaciones sobre WikiText-2 (4.088 filas) y el conjunto de chat (484 filas) para caracterizar la pérdida de precisión en NPU frente al modelo original en punto flotante.
- Generación de respuestas de baja latencia en aplicaciones interactivas: con un primer token de 0,48-0,52 s y 28,2-34,1 tok/s de decodificación, es adecuado para interfaces donde la latencia percibida debe ser inferior a un segundo.
- Integración en flujos automatizados de agentes de código: la model card propone una instrucción para que un agente descargue y ejecute el paquete en dx-open-runtime, por lo que el modelo sirve como objetivo de pruebas de despliegue automatizado en CI sobre DX-M1.

## Benchmarks y rendimiento

La model card publica resultados medidos en DX-M1 M.2 con Ryzen 5 9600X. Se comparan las dos variantes del paquete (W8 y W6); no se ofrecen comparativas con otros modelos.

| Metrica | W8 | W6 |
|---|---:|---:|
| Decodificacion | 28,2 tok/s (35,47 ms) | 34,1 tok/s (29,37 ms) |
| Primer token, prompt de 128 tokens | 0,52 s | 0,48 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0021 / 96,9% | 0,0081 / 94,7% |
| Chat KL / top-1 (484 filas) | 0,0149 / 94,0% | 0,0424 / 93,4% |
| Aciertos (FP32: 22/33) | 23/33, ninguno perdido | 21/33, uno perdido |
| Memoria NPU con grafos de prompt | 1,18 GiB | 0,89 GiB |

La model card señala además que el runtime propio de DEEPX decodifica más rápido que la variante W8, con 32,4 ms por token según sus propias cifras.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2), requisito obligatorio del paquete DXNN v9.
- Memoria NPU estimada: 1,18 GiB con grafos de prompt en W8 y 0,89 GiB en W6.
- CPU de host en el ejemplo de referencia: Ryzen 5 9600X, con 6 hilos (--threads 6).
- El proceso de compilación del runtime se realiza con Cargo/Rust (cargo build --release --locked) y requiere compilar dx_open_llm en runtime/Cargo.toml.
- No es compatible con GPU ni con ejecución en consumer GPU mediante formatos estándar: los pesos están empaquetados para DXNN, no en safetensors ni GGUF.
- Opciones de despliegue: dx-open-runtime (v0.5.0) mediante el binario dx_open_llm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento reportado: 28,2 tok/s (W8) y 34,1 tok/s (W6) de decodificación; 0,52 s y 0,48 s hasta el primer token con un prompt de 128 tokens.

## Comparativa con modelos similares

La información disponible solo permite comparar las dos variantes internas del propio empaquetado; no hay datos de otros modelos con pesos DXNN para DX-M1.

| Modelo / variante | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct-DX-M1 (W8) | 1,18B (denso) | No disponible en el pack (base: 128k) | 28,2 tok/s, KL WikiText-2 0,0021 | Llama 3.2 Community License |
| Llama-3.2-1B-Instruct-DX-M1 (W6) | 1,18B (denso) | No disponible en el pack (base: 128k) | 34,1 tok/s, KL WikiText-2 0,0081 | Llama 3.2 Community License |
| Llama-3.2-1B-Instruct (FP32 original) | 1,18B (denso) | 128.000 tokens | No medido en DX-M1 en la model card | Llama 3.2 Community License |

No disponible: comparativas con otras arquitecturas o modelos de 1B autorespondidos en NPU DEEPX.

## Limitaciones y advertencias

- Proyecto comunitario independiente: la model card indica explícitamente que no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Dependencia de hardware cerrado: los pesos solo se ejecutan en NPU DX-M1 con el runtime dx-open-runtime; no hay compatibilidad documentada con GPU ni con otros formatos de inferencia.
- Fidelidad reducida en W6: la KL sobre WikiText-2 pasa de 0,0021 a 0,0081 y se pierde un acierto sobre 33 en el conjunto de respuestas; los errores son mayores en chat que en texto general (KL 0,0424 frente a 0,0149).
- Contexto limitado en el ejemplo de arranque: se usa --ctx 512 y --max-new 128; no se documenta el contexto máximo efectivo del empaquetado DXNN.
- Idiomas soportados no documentados en el paquete, a pesar de que el modelo base es multilingüe.
- Riesgo de alucinación inherente a un modelo de 1B parámetros; la model card no reporta evaluaciones de seguridad o robustez.
- Licencia: los pesos siguen bajo la Llama 3.2 Community License y la Llama 3.2 Acceptable Use Policy, con las obligaciones de atribución ("Built with Llama") y las restricciones de uso comercial que impone la licencia.
- Cambio de pesos el 2026-12-24: la model card pide redescargar si la copia es anterior, porque se reemplazaron 83 ficheros con mejora significativa de KL.
- Paso obligatorio de chat template: la model card advierte que si no se aplica el chat template antes de codificar, la salida no será una respuesta de conversación válida.
- Dependencia de la versión del paquete tokenizers (<1) indicada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 3.2 Acceptable Use Policy: https://www.llama.com/llama3_2/use-policy
- Ficheros de referencia en el repositorio: BENCHMARKS.md, MANIFEST.json, LICENSE, USE_POLICY.md, NOTICE

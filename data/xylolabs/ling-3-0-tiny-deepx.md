# Xylolabs/Ling-3.0-tiny-DEEPX

## Resumen

Ling-3.0-tiny-DEEPX es un paquete de grafos DXNN del modelo inclusionAI/Ling-3.0-tiny, preparado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime v0.7.0+. El modelo base es un MoE de la familia Ling 3.0, cuantizado a 4-bit GPTQ en sus capas de expertos (capas 1 a 23, con 128 expertos enrutados cada una) y a 6-bit (con algunas filas a 8-bit) en el resto de pesos que van a la NPU. Las embeddings, el enrutamiento, las normalizaciones y la atención se ejecutan en el host.

El paquete está pensado para despliegue en edge con aceleración NPU: ocupa 3,84 GiB en la tarjeta, decodifica a 29,3 tok/s con un host Ryzen 5 9600X y lee un prompt de 128 tokens en 4,4 s. Es relevante ahora porque permite ejecutar localmente un MoE con modo de razonamiento (etiquetas think) sobre hardware de bajo consumo, sin GPU dedicada, con runtime open source y traza de verificación frente al simulador del compilador dx-open-compiler.

El repo ocupa 4,7 GB y se distribuye en formato safetensors dentro de un flujo de librería propia (`dx-open-runtime`), no como checkpoint estándar de transformers: la tokenización se hace por separado con el tokenizador del subdirectorio `hf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 128 expertos enrutados por capa en capas 1 a 23; embeddings, routing, norms y atención en host) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (valor usado en el comando de ejemplo; máximo no disponible) |
| Tipos de cuantizacion | GPTQ 4-bit en expertos enrutados (capas 1-23); 6-bit en el resto de pesos NPU; algunas filas a 8-bit |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | safetensors + grafos DXNN (librería dx-open-runtime); tokenizador en subdirectorio `hf` |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, un MoE de la familia Ling 3.0. En esta versión, solo las capas 1 a 23 (con 128 expertos enrutados cada una) se ejecutan en la NPU DX-M1 en 4-bit GPTQ; el resto de pesos del grafo NPU está en 6-bit, con algunas filas a 8-bit. Las embedding, el enrutamiento de expertos, las normalizaciones y el bloque de atención permanecen en el host (CPU con AVX2/FMA), lo que explica la naturaleza híbrida host+NPU del runtime.

No hay información en la ficha sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la model card de inclusionAI/Ling-3.0-tiny y no se incluyen aquí. La innovación destacable de este paquete es de despliegue: grafos DXNN verificados contra el simulador de dx-open-compiler (igualdad en las 3.060 llamadas NPU de una ejecución), más una emulación GPU de referencia que reporta divergencia KL de 0,0574 frente a FP32 en 16.276 tokens y coincidencia del token top-1 en el 89,1% de los casos.

## Capacidades

- Generación de texto en inglés y coreano.
- Modo de razonamiento activable/desactivable (etiquetas think) mediante el parámetro `enable_thinking` del chat template.
- Ejecución en NPU con planificador de memoria (`--ling3-plan`) para estimar el consumo de la tarjeta.
- Decodificación por lotes empaquetados (`--batch-packed`, `--batch-tails`) para procesar prompts de distinta longitud.
- Compatible con chat templates de transformers mediante el tokenizador extraído del subdirectorio `hf`.
- No se declara soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en edge con NPU DX-M1: el paquete está construido específicamente para ejecutar el MoE en una tarjeta M.2 de 3,84 GiB de consumo, lo que permite desplegar generación de texto en dispositivos embebidos sin GPU.
- Asistentes de razonamiento en dispositivo: con `enable_thinking` activado, el modelo obtiene 7 de 7 en preguntas de razonamiento según la benchmark del autor; útil en aplicaciones donde no se puede enviar tráfico a la nube.
- Cuestionarios y respuesta breve de baja latencia: la evaluación de preguntas cortas con thinking desactivado obtiene 24 de 33 frente a 25 de 33 del BF16 en GPU, suficiente para tareas de Q&A cerradas con contexto de hasta 1024 tokens.
- Procesamiento de prompts fijos en pipelines embebidos: la lectura de un prompt de 128 tokens en 4,4 s y la decodificación a 29,3 tok/s permiten integrar el modelo en flujos de resumen o clasificación de mensajes en IoT industrial.
- Prototipado de modelos MoE en runtime propio: al ser compatible con dx-open-runtime y estar verificado contra el simulador de dx-open-compiler, sirve como referencia para validar grafos NPU antes de pasar a hardware.
- Soporte multilingüe inglés-coreano: aplicaciones de atención o automatización documental orientadas a mercados con esos dos idiomas.
- Verificación de cuantización: los datos de divergencia KL frente a FP32 permiten usar el pack como caso de estudio para calibrar esquemas GPTQ 4/6/8-bit en aceleradores NPU.

## Benchmarks y rendimiento

Los datos publicados en la model card son pruebas de patrón y métricas de fidelidad frente a FP32, no benchmarks estándar (MMLU, HumanEval, GSM8K). No hay valores de esos benchmarks en la información disponible.

| Test | Este paquete | BF16 (GPU) |
| --- | ---: | ---: |
| Preguntas cortas, thinking off | 24 de 33 | 25 de 33 |
| Preguntas de razonamiento, thinking on | 7 de 7 | 7 de 7 |
| Token siguiente de FP32 en primera posición (7 prompts) | 91,5% a 99,3% | no disponible |
| Divergencia KL frente a FP32 (16.276 tokens) | 0,0574 | no disponible |
| Mismo token top-1 que FP32 (16.276 tokens) | 89,1% | no disponible |

Medidas de ejecución en tarjeta DX-M1 M.2, firmware 2.8.1, host Ryzen 5 9600X, driver dxm1-open, decodificación greedy, runtime v0.7.0 sobre driver 3.2.3: 29,3 tok/s de decodificación, 4,4 s de lectura de un prompt de 128 tokens y 3,84 GiB de memoria en tarjeta. El autor advierte que la prueba de patrón puntúa solo resultados finales y que una respuesta correcta identificó erróneamente la luz azul como la longitud de onda más larga. La verificación en simulador coincide con la tarjeta en las 3.060 llamadas NPU de una ejecución.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2), firmware 2.8.1, driver dxm1-open; consumo de memoria en tarjeta de 3,84 GiB.
- Host x86-64 con Ubuntu 26.04, AVX2/FMA y curl; la atención, el enrutamiento, las normas y las embedding se ejecutan en CPU host.
- Host de referencia medido: Ryzen 5 9600X con 6 hilos (`--threads 6`).
- No está soportado en GPU de consumo (RTX 4090, etc.) ni en Apple Silicon según la información disponible: los grafos son DXNN específicos de la NPU DX-M1.
- Despliegue con dx-open-runtime v0.7.0+ (instalación vía script `install.sh --prebuilt --version v0.7.4`), más `uv`/`uvx` y huggingface-hub para descarga. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento conocido: 29,3 tok/s de decodificación y 4,4 s para un prompt de 128 tokens con `--steps 256 --ctx 1024 --batch-packed --batch-tails`.
- No se han publicado requisitos de VRAM ni latencias para despliegues alternativos.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-DEEPX | DXNN + safetensors (dx-open-runtime) | GPTQ 4-bit expertos, 6/8-bit resto | 1024 tokens en ejemplo (máximo no disponible) | MIT | Hugging Face, uso con NPU DX-M1 |
| inclusionAI/Ling-3.0-tiny | Modelo base (formato no disponible) | FP16/BF16 en GPU según referencia del autor | no disponible | no disponible | Hugging Face |
| Otros MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar rendimiento (benchmarks estándar) con alternativas de la misma categoría.

## Limitaciones y advertencias

- La ventana de contexto usada en los comandos de ejemplo es de 1024 tokens; no se indica un máximo superior, lo que limita conversaciones largas y documentos extensos.
- Solo se declaran idiomas inglés y coreano (en, ko), pese a que el modelo base puede tener otros; la evaluación multilingüe no está publicada.
- Riesgo de alucinación: la propia model card documenta un error en una respuesta correcta (identificar la luz azul como la longitud de onda más larga), y recomienda usar las pruebas de patrón solo como verificación superficial.
- La decodificación medida es greedy; no hay datos de muestreo, temperatura ni evaluación de robustez en producción.
- Restricción de hardware: el paquete depende de la NPU DX-M1 y del runtime dx-open-runtime; no es portable a GPU o CPU sin el simulador del compilador.
- Fidelidad frente a FP32 limitada: 89,1% de coincidencia en token top-1 y divergencia KL de 0,0574 en 16.276 tokens, con la cautela de que la emulación GPU puede diferir en el último bit.
- Licencia MIT heredada del upstream (ver NOTICE), sin afiliación ni respaldo de DEEPX Co., Ltd.; los nombres DEEPX y DX-M1 son marcas de esa compañía y su uso comercial debe respetar esas marcas.
- Métricas medidas sobre una build de desarrollo del runtime (v0.4.0 documentada en la sección "on the card") frente a v0.7.0 en el quickstart; conviene validar en la versión desplegada.
- Repositorio sin descargas ni likes en el momento de la consulta, con madurez de proyecto comunitario independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-DEEPX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión del base citada: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Guía del model zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Compilador dx-open-compiler: https://github.com/XylolabsInc/dx-open-compiler
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalación (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de uv 0.14.0: https://astral.sh/uv/0.14.0/install.sh

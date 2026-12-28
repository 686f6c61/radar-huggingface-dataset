# Xylolabs/Ling-3.0-tiny-DEEPX

## Resumen

Ling-3.0-tiny-DEEPX es un paquete de grafos DXNN preparado por Xylolabs para ejecutar el modelo InclusionAI Ling-3.0-tiny sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime (v0.7.0 o superior). No es un modelo entrenado desde cero, sino una cuantización y compilación del modelo base inclusionAI/Ling-3.0-tiny para aceleración en el borde (edge NPU), con pesos en formato safetensors y grafos listos para el hardware DX-M1.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de generación de texto y razonamiento. En este paquete, las capas 1 a 23 utilizan 128 expertos enrutados cada una, cuantizados en 4 bits con GPTQ, mientras que el resto de pesos de la NPU usan 6 bits (algunas filas, 8 bits). Las embeddings, el enrutamiento, las normas y la atención se ejecutan en el host (CPU), no en la NPU.

Es relevante para desarrolladores que quieran desplegar modelos MoE de forma local sobre hardware de bajo consumo con NPU dedicada: el paquete reporta 29,3 tok/s de decodificación y 3,84 GiB de memoria en tarjeta con un host Ryzen 5 9600X. La licencia es MIT, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), empaquetado como grafos DXNN para NPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 128 expertos enrutados en las capas 1-23) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de ejecucion usa --ctx 1024 |
| Tipos de cuantizacion | GPTQ 4 bits en expertos (capas 1-23), 6 bits en el resto de pesos NPU, algunas filas en 8 bits |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors + grafos DXNN (runtime dx-open-runtime) |

## Arquitectura y entrenamiento

El paquete deriva de inclusionAI/Ling-3.0-tiny, un modelo MoE de generacion de texto. La adaptacion a DX-M1 reparte la ejecucion entre NPU y host: las capas MoE (1 a 23) con 128 expertos enrutados se cuantizan con GPTQ a 4 bits y se compilan como grafos DXNN para la NPU; el resto de pesos de la NPU usan 6 bits, con algunas filas a 8 bits. Las capas de embedding, el router de expertos, las normalizaciones y la atencion permanecen en el host.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base. El empaquetado incluye un simulador (dx-open-compiler) que coincide con la tarjeta en las 3.060 llamadas a NPU de una ejecucion, y se reportan metricas de fidelidad respecto a FP32 (KL 0,0574; 89,1% de coincidencia de token top-1 en 16.276 tokens).

## Capacidades

- Generacion de texto en ingles y coreano.
- Modo de razonamiento (thinking): la plantilla de chat soporta la opcion enable_thinking, activable o desactivable.
- Razonamiento de multiples pasos: el autor reporta 7 de 7 aciertos en preguntas de razonamiento con thinking activado.
- Capacidad MoE con 128 expertos enrutados por capa en las capas 1-23.
- Ejecucion en NPU DX-M1 con decodificacion codiciosa (greedy) en el ejemplo proporcionado.
- Soporte de planificacion de memoria del dispositivo mediante --ling3-plan.
- No se mencionan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistencia en el borde (edge) con NPU: desplegar generacion de texto en un dispositivo con DX-M1 M.2 a 29,3 tok/s, adecuado para asistentes locales que no dependen de la nube.
- Generacion de texto en ingles y coreano: atender consultas bilingues en aplicaciones locales (por ejemplo, soporte en dispositivos coreanos o comunidades bilingues).
- Razonamiento con modo thinking: activar el modo de razonamiento para preguntas complejas en entornos sin conexion donde se necesita una respuesta razonada y verificable.
- Automatizacion de pipelines en el host: usar el runtime dx-open-runtime y el formato de ids como entrada para integrar la generacion en scripts o servicios locales.
- Evaluacion y simulacion de rendimiento: ejecutar el modelo en el simulador de dx-open-compiler para validar fidelidad frente a FP32 antes de desplegar en la tarjeta real.
- Despliegue de bajo consumo en hardware limitado: con 3,84 GiB en tarjeta y ejecucion repartida NPU/host, encaja en sistemas embebidos o mini-PC con Ryzen 5 9600X.
- Prototipado de modelos MoE en edge: estudiar el comportamiento de un MoE cuantizado con 128 expertos por capa bajo cuantizacion GPTQ 4 bits.

## Benchmarks y rendimiento

Resultados reportados por el autor en la tarjeta (DX-M1 M.2, firmware 2.8.1, Ryzen 5 9600X, decodificacion greedy):

| Test | Este paquete | BF16 (GPU) |
|---|---:|---:|
| Preguntas cortas, thinking off | 24 de 33 | 25 de 33 |
| Preguntas de razonamiento, thinking on | 7 de 7 | 7 de 7 |

Metricas de fidelidad en el simulador (dx-open-compiler):

| Metrica | Valor |
|---|---:|
| Siguiente token de FP32 en primera posicion (siete prompts) | 91,5 a 99,3% |
| Divergencia KL respecto a FP32 (16.276 tokens) | 0,0574 |
| Mismo token top-1 que FP32 (16.276 tokens) | 89,1% |

Rendimiento en tarjeta: 29,3 tok/s en decodificacion, 4,4 s para leer un prompt de 128 tokens, 3,84 GiB de memoria en tarjeta.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2), firmware 2.8.1, con driver dxm1-open.
- Host con Ubuntu 26.04 x86-64, AVX2/FMA y curl.
- 3,84 GiB de memoria en la tarjeta NPU (medicion del autor).
- Host de referencia del autor: Ryzen 5 9600X.
- No cabe en GPU de consumo en este formato: es un paquete compilado para NPU DX-M1 y ejecutado por dx-open-runtime; el host requiere una CPU compatible.
- Opciones de despliegue: dx-open-runtime v0.7.0+ (ejecucion en tarjeta) y dx-open-compiler (simulador). El ejemplo usa 6 threads y un contexto de 1024.
- Latencia y throughput estimados: 29,3 tok/s de decodificacion y 4,4 s para un prompt de 128 tokens segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-DEEPX | MoE, 128 expertos en capas 1-23 (total no disponible) | no disponible | 24/33 cortas; 7/7 razonamiento (tarjeta) | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | 25/33 cortas; 7/7 razonamiento (GPU BF16) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta compilado exclusivamente para la NPU DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU o CPU sin el modelo base.
- Las embeddings, el enrutamiento, las normas y la atencion se ejecutan en el host, por lo que el requisito de CPU (AVX2/FMA) es critico.
- El benchmark de preguntas cortas marca 24/33 frente a 25/33 del BF16, y el autor advierte de una respuesta erronea sobre la longitud de onda de la luz azul en la comprobacion de patrones; existe riesgo de alucinacion.
- Los idiomas soportados son solo ingles y coreano; no hay soporte documentado de espanol u otros idiomas.
- El paquete tiene 0 descargas y 0 likes en el momento de la ficha, y el proyecto se declara independiente y no afiliado a DEEPX Co., Ltd.
- La licencia MIT se mantiene igual que el modelo base; revisar NOTICE para atribuciones.
- No se documentan sesgos especificos del modelo base ni datos de entrenamiento en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-DEEPX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Compilador y simulador: https://github.com/XylolabsInc/dx-open-compiler
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalador del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh

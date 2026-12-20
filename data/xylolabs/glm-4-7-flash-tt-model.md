# Xylolabs/GLM-4.7-Flash-tt-model

## Resumen

GLM-4.7-Flash-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que empaqueta el modelo base zai-org/GLM-4.7-Flash, un transformer de tipo Mixture of Experts (MoE), para ejecutarse íntegramente en un único chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero por Xylolabs, sino de una conversión y empaquetado del checkpoint original en formato BFP4 (block floating point de 4 bits) junto con el código de servidor y los kernels necesarios para inferencia en hardware Tensix.

El paquete resuelve un problema concreto de despliegue: llevar un modelo MoE de gran tamaño a aceleradores Tenstorrent sin GPU convencional, exponiendo un endpoint compatible con la API de chat de OpenAI (`/v1/chat/completions`). Es relevante porque demuestra la viabilidad de servir modelos MoE cuantizados a 4 bits en hardware alternativo de IA, con una pila de software abierta (`tt-model-manager`, `tensix-runner`, `tensix-kernels`).

La información disponible no detalla el número exacto de parámetros ni la longitud de contexto del modelo base, por lo que esos datos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (block floating point 4 bits, checkpoint `bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (codigo del bundle) |
| Formato de pesos | checkpoint BFP4 empaquetado para Tenstorrent; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-4.7-Flash, de zai-org, con arquitectura MoE según las etiquetas del repositorio (`moe`, `glm4`). El paquete de Xylolabs no reentrena el modelo: parte del checkpoint `bfp4-packed` publicado en el repositorio `Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix` (commit `f0291d6bd1c6`) y lo adapta para ejecutarse en un solo chip Blackhole. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La innovación técnica del bundle reside en la pila de ejecución: al arrancar, el servidor empaqueta los pesos de los expertos y realiza un warmup del dispositivo; una vez que `/health` devuelve 200, atiende peticiones en `/v1/chat/completions`. El lanzador utiliza `tensix-runner` y `tensix-kernels`, y la instalación fija TT-NN 0.83.0 y SFPI 7.96.0 sobre x86-64 Linux.

## Capacidades

- Generación de texto y conversación mediante endpoint de chat compatible con la API de OpenAI.
- Razonamiento y cálculo aritmético básico (el ejemplo de la model card consulta `17 * 24`).
- Ejecución de modelos MoE cuantizados a BFP4 en un único chip Blackhole.
- Servicio local con comprobación de salud (`/health`) y endpoint `/v1/chat/completions`.
- Soporte de tool calling: no confirmado; la model card usa la opción `--no-tools` en el comando de verificación, lo que sugiere que existe una ruta con herramientas, pero no se detalla.
- Capacidades multimodales, de visión o de audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar GLM-4.7-Flash en una máquina x86-64 con un chip Blackhole para servir chat sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve`.
- Prototipado de aplicaciones de chat: exponer el endpoint `/v1/chat/completions` y conectar clientes compatibles con OpenAI para pruebas de conversación multi-turno.
- Evaluación de cuantización BFP4: comparar la calidad de salida del checkpoint `bfp4-packed` frente al modelo base en tareas de razonamiento y aritmética.
- Integración en pipelines de CI para verificación de despliegue: automatizar `tt-model check --no-tools` como prueba de humo tras cada actualización del bundle.
- Investigación en aceleradores alternativos: estudiar el rendimiento de kernels Tensix (`tensix-runner`, `tensix-kernels`) con cargas MoE reales.
- Servicio de asistencia técnica interna con requisitos de soberanía de hardware: ejecutar el modelo en infraestructura propia basada en Blackhole cuando no se dispone de GPUs convencionales.
- Benchmarking de latencia y throughput en Blackhole: medir tiempos de warmup, empaquetado de expertos y respuesta por petición en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: un único chip Tenstorrent Blackhole (requisito explícito del bundle).
- CPU y sistema operativo: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`.
- VRAM: no aplica; la inferencia se ejecuta en memoria del chip Blackhole, no en GPU. No se indica el consumo de memoria del chip.
- GPU consumer: no compatible; el paquete está orientado exclusivamente a hardware Tenstorrent.
- Despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), con `tensix-runner` y `tensix-kernels` como componentes de ejecución.
- Latencia y throughput: no disponibles; la model card solo indica que el arranque incluye empaquetado de expertos y warmup del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-tt-model (Xylolabs) | no disponible (MoE) | no disponible | 1 chip Tenstorrent Blackhole | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face, 0 descargas |
| zai-org/GLM-4.7-Flash (modelo base) | no disponible (MoE) | no disponible | GPU convencional | no disponible en esta ficha | Hugging Face |
| Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent | no disponible en esta ficha | Hugging Face (checkpoint `bfp4-packed`) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en un chip Tenstorrent Blackhole sobre x86-64 Linux; no es desplegable en GPU NVIDIA, AMD ni CPU.
- Versiones de software fijadas (TT-NN 0.83.0, SFPI 7.96.0): cualquier incompatibilidad de entorno puede impedir el arranque.
- Cuantización BFP4: la precisión de salida puede degradarse frente al modelo base en tareas sensibles; no se publican evaluaciones comparativas.
- Sin datos de benchmarks, contexto ni número de parámetros: no es posible estimar calidad ni límites de ventana de contexto a partir de la ficha.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia: los pesos son MIT y el código del bundle Apache-2.0, lo que permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base zai-org/GLM-4.7-Flash, no detalladas aquí.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Checkpoint BFP4: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/tree/f0291d6bd1c6a5ef094dc0cc34059d6b6bccf778/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

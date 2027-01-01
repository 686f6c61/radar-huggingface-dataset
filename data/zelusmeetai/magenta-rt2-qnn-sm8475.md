# zelusmeetai/Magenta-RT2-QNN-SM8475

## Resumen

Magenta-RT2-QNN-SM8475 es un paquete de binarios de contexto QNN (Qualcomm Neural Network) para el HTP (Hexagon Tensor Processor) del SoC Snapdragon SM8475, compilados a partir de Magenta RealTime 2 de Google DeepMind. Lo publica el usuario zelusmeetai y su propósito es ejecutar generación de música directamente en dispositivos móviles con hardware Qualcomm, sin necesidad de servidor ni de reentrenamiento.

El repositorio contiene los binarios correspondientes a los módulos encoder, temporal, depth y codec del modelo, en precisión FP16 y compilados con QAIRT 2.52. El punto de partida de la conversión es la versión GGUF publicada por audio-cpp en Hugging Face. Al ser un artefacto de despliegue derivado y no un modelo original, no aporta arquitectura, número de parámetros ni datos de entrenamiento propios.

Su relevancia radica en que demuestra un flujo de conversión de un modelo de generación musical de código abierto a un runtime de bajo nivel para móvil (QNN HTP), habilitando inferencia local en un chip concreto del ecosistema Snapdragon. El tamaño total del repositorio es de 0,6 GB y la licencia es CC-BY-4.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (binarios QNN de los módulos encoder, temporal, depth y codec de Magenta RealTime 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | binarios de contexto QNN (QNN HTP context binaries, QAIRT 2.52) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado de forma independiente, sino artefactos compilados para QNN HTP a partir de Magenta RealTime 2 de Google DeepMind. La conversión parte de la versión GGUF de audio-cpp y se compila con QAIRT 2.52 en precisión FP16, dirigida concretamente al Snapdragon SM8475. El autor indica explícitamente que no hubo reentrenamiento.

Los módulos empaquetados son encoder, temporal, depth y codec, que corresponden a los componentes de un sistema de generación musical en tiempo real. No se proporcionan en la información disponible detalles sobre el tipo de red interna de cada módulo, el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas del pipeline de compilación más allá del uso de QNN HTP con QAIRT 2.52.

## Capacidades

- Generación de música en tiempo real, según la descripción del modelo fuente (Magenta RealTime 2).
- Ejecución en dispositivo (on-device) sobre el HTP del Snapdragon SM8475 mediante binarios QNN.
- Procesamiento en FP16 en el acelerador Hexagon.
- Integración en la aplicación Túi AI, según indica el autor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No se documenta soporte multilingüe ni modo de razonamiento.

## Casos de uso

- Generación musical local en móviles con Snapdragon SM8475: el paquete permite ejecutar los módulos de Magenta RealTime 2 en el HTP sin conexión a la nube, reduciendo latencia y evitando el envío de datos a servidores.
- Integración en aplicaciones de creación musical para Android: el desarrollador de la app Túi AI puede cargar los binarios QNN directamente en el runtime de Qualcomm para ofrecer síntesis musical en el dispositivo.
- Prototipado de pipelines de audio on-device: sirve como referencia para evaluar el rendimiento de un modelo de generación musical compilado con QAIRT 2.52 en hardware Qualcomm.
- Investigación sobre despliegue de modelos de audio en aceleradores NPU/HTP: los binarios permiten medir latencia y consumo energético de cada módulo (encoder, temporal, depth, codec) en el SM8475.
- Aplicaciones de acompañamiento musical en tiempo real sin red: al ejecutarse localmente, es adecuado para escenarios de baja conectividad o con requisitos de privacidad.
- Base para portar Magenta RealTime 2 a otros SoC Qualcomm: el flujo GGUF → QNN documentado por el autor puede replicarse para distintas plataformas Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm Snapdragon SM8475 con HTP compatible con QAIRT 2.52.
- Precisión: FP16 en el HTP.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,6 GB, pero no se desglosa el consumo en memoria de cada módulo en tiempo de ejecución.
- GPU de escritorio (A100, H100, RTX 4090): no aplica; los binarios QNN están compilados para el HTP de Qualcomm, no para GPU convencionales.
- Opciones de despliegue: runtime QNN de Qualcomm (QAIRT 2.52) sobre el HTP del SM8475; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Magenta-RT2-QNN-SM8475 | Binarios QNN (FP16) | Snapdragon SM8475 (HTP) | CC-BY-4.0 | Hugging Face (zelusmeetai) |
| Magenta RealTime 2 (Google DeepMind) | no disponible | no disponible | CC-BY-4.0 (según el autor) | no disponible |
| Magenta-RealTime-2-GGUF (audio-cpp) | GGUF | CPU/GPU genéricas | no disponible | Hugging Face (audio-cpp) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un artefacto de despliegue derivado, no un modelo original: no incluye información sobre arquitectura, entrenamiento ni evaluación.
- Dependencia estricta de hardware: los binarios están compilados para el Snapdragon SM8475 y QAIRT 2.52; no funcionarán en otros SoC ni en versiones distintas del runtime sin recompilación.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma del modelo fuente en esta ficha.
- La licencia CC-BY-4.0 exige atribución; al ser heredada del modelo fuente, deben respetarse también las condiciones de Magenta RealTime 2 de Google DeepMind.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de los binarios.
- No se proporcionan instrucciones de uso, API ni ejemplos de integración en la model card.
- Al tratarse de generación musical, el uso comercial debe verificar adicionalmente los derechos sobre el material de entrenamiento del modelo fuente, no detallados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Magenta-RT2-QNN-SM8475
- Modelo GGUF de origen: https://huggingface.co/audio-cpp/Magenta-RealTime-2-GGUF

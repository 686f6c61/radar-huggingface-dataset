# Xylolabs/Qwen3-8B-tt-model

## Resumen

Qwen3-8B-tt-model es un paquete de despliegue publicado por Xylolabs que empaqueta el modelo Qwen/Qwen3-8B en formato bfp8 (bloque de punto flotante de 8 bits) para ejecutarse sobre un único chip Tenstorrent Blackhole. El bundle incluye pesos cuantizados a 8 bits, lanzador compatible con la API de chat de OpenAI y scripts de instalación que fijan las versiones de TT-NN (0.83.0) y SFPI (7.96.0). Se distribuye mediante el gestor `tt-model` de Tenstorrent y apunta a plataformas de la familia QuietBox.

El modelo base, Qwen3-8B, es un transformer denso de 8.000 millones de parámetros de la familia Qwen3 de Alibaba, con ventana de contexto larga y modo de razonamiento opcional (etiquetas think). El paquete está orientado a desarrolladores que quieren servir Qwen3-8B localmente sobre hardware de aceleración tenstorrent sin depender de GPUs NVIDIA.

Su interés actual radica en que demuestra inferencia real de un LLM de 8B sobre un acelerador no-GPU con medidas publicadas: 3.622 tok/s de prefilling, 52,7 tok/s de decodificación hasta 128 tokens y 47,4 tok/s tras 4.096 tokens de contexto, con 77 W de consumo medio (1,41 J por token) sobre un chip Blackhole p300c de un TT-QuietBox 2. La licencia del paquete y de los pesos es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-8B; el bundle añade cuantización bfp8 para Tenstorrent) |
| Parametros totales | 8.000 millones (modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la ficha; el rendimiento se mide hasta 4.096 tokens |
| Tipos de cuantizacion | bfp8 (bloque bfp8-packed; no se detallan otros formatos) |
| Idiomas soportados | no disponible en la ficha (los idiomas del paquete figuran como no disponibles) |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | bfp8-packed (artefacto propietario de Xylolabs/Tenstorrent; no GGUF ni safetensors estándar) |

## Arquitectura y entrenamiento

El modelo es Qwen3-8B de Alibaba, un transformer denso de aproximadamente 8.000 millones de parámetros. Sobre esa base, Xylolabs produce una conversión cuantizada a bfp8 (bloque de coma flotante de 8 bits), formato nativo de los núcleos Tensix de Tenstorrent, que reduce la huella de memoria y permite ejecutar la inferencia en un solo chip Blackhole. El bundle incluye los kernels y el runner específicos (`tensix-runner` y `tensix-kernels`) con commits fijados en `install.sh`, y expone la inferencia mediante la API de chat de OpenAI.

Los datos de entrenamiento de Qwen3-8B no se detallan en la ficha; el paquete de despliegue hereda íntegramente los pesos entrenados por Alibaba y no documenta reentrenamiento ni fine-tuning adicional. La innovación técnica del paquete es la conversión y optimización para Tenstorrent: cuantización bfp8, kernels Tensix propios y dependencias bloqueadas (TT-NN 0.83.0, SFPI 7.96.0) para asegurar reproducibilidad. El modo de razonamiento está desactivado por defecto y se activa pasando `"chat_template_kwargs": {"enable_thinking": true}` en la petición.

## Capacidades

- Generación de texto en modo conversacional a través de la API de chat compatible con OpenAI.
- Modo de razonamiento opcional mediante etiquetas think, activable por petición (`enable_thinking: true`).
- Soporte de tool calling: según el changelog del paquete (2026-12-30), las llamadas a herramientas conservan los tipos de argumento; también hay comando `tt-model check --no-tools` para desactivar el uso de herramientas.
- Soporte de streaming con listas y ocultación de cadenas de parada.
- Capacidades multilingües: no documentadas en la ficha del paquete.
- Matemáticas y razonamiento básicos: el comando de comprobación usa el ejemplo "What is 17 * 24?".
- Informe de errores operativos: notifica puerto ocupado antes de cargar el modelo.

## Casos de uso

- Inferencia local de Qwen3-8B en hardware Tenstorrent: despliegue de un LLM de 8B en un único chip Blackhole sin GPU NVIDIA, pensado para equipos de investigación con QuietBox 2.
- Asistentes conversacionales locales: el lanzador expone la API de chat de OpenAI, de modo que clientes existentes (SDKs, interfaces tipo ChatGPT) pueden apuntarse al puerto 20000 sin cambios de código.
- Razonamiento paso a paso bajo demanda: activar `enable_thinking: true` en peticiones concretas para tareas que requieren cadena de pensamiento, y mantenerlo desactivado en el resto para ahorrar tokens.
- Agentes y tool calling en entornos aislados: el paquete conserva los tipos de argumento en las llamadas a herramientas y permite conectar funciones locales (calculadoras, consultas a bases de datos) en escenarios sin conexión a la nube.
- Automatización de CI/CD de validaciones de modelo: el comando `tt-model check --no-tools "What is 17 * 24?"` sirve como smoke test tras `tt-model pull`, comprobando que el entorno Tenstorrent carga y responde.
- Evaluación de cuantización bfp8: investigadores pueden comparar las respuestas de Qwen3-8B bfp8 frente al modelo original para medir la degradación de calidad introducida por la cuantización de 8 bits.
- Prototipado de aplicaciones con contexto medio: con rendimiento estable hasta 4.096 tokens (47,4 tok/s de decodificación), es adecuado para resúmenes, extracción de información y clasificación de documentos de tamaño moderado.
- Despliegue con presupuesto energético restringido: 77 W de consumo medio y 1,41 J/token lo hacen viable en entornos con límites térmicos o de alimentación estrictos.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-28 sobre un chip Blackhole p300c de un TT-QuietBox 2 (límite de 180 W) con `tensix-runner` y `tensix-kernels` v0.4.0, `ttnn` 0.83.0, un usuario, decodificación trazada y turbo de CPU desactivado. Mediana de tres ejecuciones sobre tres textos en prosa; entre paréntesis, el valor más bajo y el más alto:

| Prueba | tok/s |
|---|---:|
| Prefill, 512 tokens | 3.622 (3.600 a 3.622) |
| Decodificación, 128 tokens desde el inicio | 52,7 (52,7 a 52,8) |
| Decodificación, 128 tokens tras 4.096 tokens | 47,4 (47,4 a 47,4) |

Consumo medio durante una decodificación de 512 tokens: 77 W; equivalente a 1,41 J por token.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador: un único chip Tenstorrent Blackhole (medido sobre p300c en un TT-QuietBox 2).
- Uso de GPU: no utiliza GPU; el hardware objetivo es un chip Blackhole con su entorno de firmware y drivers.
- Consumo medido: 77 W de media durante la decodificación de 512 tokens (límite de 180 W en el chip usado para las pruebas).
- Sistema operativo y entorno: x86-64 Linux; `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- Concurrencia: la configuración por defecto atiende una generación cada vez.
- Despliegue: `tt-model pull Xylolabs/Qwen3-8B-tt-model --with-weights` seguido de `tt-model serve Xylolabs/Qwen3-8B-tt-model --port 20000`; expone API compatible con OpenAI.
- Compatibilidad con opciones como vLLM, llama.cpp, Ollama o TGI: no disponible en la ficha.

## Comparativa con modelos similares

No se dispone, en la información proporcionada, de una comparativa con otros bundles de Qwen3-8B ni con alternativas para Blackhole; se indica como no disponible. Como referencia estructural, el paquete se apoya en Qwen/Qwen3-8B (modelo base) y en el artefacto de pesos Xylolabs/Qwen3-8B-Tenstorrent-Tensix (`bfp8-packed`, commit `4eca84ad295d`), que son los únicos elementos relacionados citados en la ficha.

## Limitaciones y advertencias

- Es un proyecto comunitario independiente: la propia ficha declara que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Solo está documentado para x86-64 Linux con chip Blackhole y versiones fijadas de TT-NN (0.83.0) y SFPI (7.96.0); otros entornos, versiones o chips no están garantizados.
- La cuantización bfp8 puede introducir degradación de calidad frente al modelo original; no se publican métricas de evaluación que la cuantifiquen.
- La ficha no documenta idiomas soportados; la cobertura multilingüe debe heredarse de Qwen3-8B, pero no está verificada en el paquete.
- No se publican resultados de benchmarks de calidad, solo mediciones de velocidad.
- La configuración por defecto procesa una generación simultánea; el rendimiento en carga concurrente no está documentado.
- Los pesos y el código están bajo Apache-2.0, lo que permite uso comercial, siempre que se cumplan las obligaciones de la licencia.
- Las dependencias están fijadas a commits concretos; el changelog indica que el bundle se actualiza, por lo que conviene volver a descargarlo si se detectan problemas.
- El modo de razonamiento está desactivado por defecto; esperar cadenas de pensamiento sin activar `enable_thinking` puede dar respuestas más directas de lo deseado.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Qwen3-8B-tt-model
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Pesos cuantizados (Qwen3-8B-Tenstorrent-Tensix, carpeta bfp8-packed, commit 4eca84ad295d): https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/tree/4eca84ad295dd9110861d335910935da0b76580b/bfp8-packed
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tt-model/
- Gestor tt-model (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio bfp-gptq (assets e información): https://github.com/XylolabsInc/tensix-bfp-gptq

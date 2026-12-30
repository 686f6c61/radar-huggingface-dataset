# Xylolabs/Qwen3-32B-tt-model

## Resumen
Qwen3-32B-tt-model es un paquete de inferencia publicado por Xylolabs para ejecutar Qwen3-32B en un único chip Tenstorrent Blackhole (etiquetado para plataformas como P150 y QuietBox2). No es un modelo entrenado desde cero: es un bundle que combina los pesos del modelo base Qwen/Qwen3-32B, cuantizados en BFP4 (formato de coma flotante de bloque propio del hardware Tensix), con scripts de despliegue y arranque del servidor.

Resuelve un problema concreto de infraestructura: desplegar un modelo de 32.000 millones de parámetros en aceleradores Tenstorrent en lugar de GPUs NVIDIA o AMD. Incluye caché y catálogo de modelos (tt-model-cache, tt-model-catalog) y se gestiona mediante tt-model-manager, con launcher sobre tensix-runner y tensix-kernels, que instalan TT-NN 0.83.0 y SFPI 7.96.0.

Su relevancia radica en que amplía las opciones de hardware real para inferencia de modelos grandes de código abierto con licencia Apache-2.0. La ficha no aporta datos de entrenamiento del modelo base más allá de su origen en Qwen3-32B, y tampoco datos de rendimiento medido en este bundle.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B; detalles de capas no disponibles) |
| Parametros totales | 32.000 millones (modelo base Qwen3-32B; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card indica conservar el ajuste de contexto suministrado en el servidor) |
| Tipos de cuantizacion | BFP4 (cuantizacion en bloque propia de Tenstorrent); pesos empaquetados en bfp4-packed |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | Paquete BFP4 empaquetado (bfp4-packed), servido con tt-model; safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen3-32B, un transformer denso de 32.000 millones de parámetros. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde a la ficha del modelo base y no está recogida aquí. Tampoco se confirma si en Qwen3-32B se emplea mezcla de expertos (la etiqueta de especificación se deja como no aplica en ausencia de datos, aunque debe verificarse en la ficha del modelo base).

La innovación de este bundle es de inferencia, no de entrenamiento. Los pesos se cuantizan en BFP4, un formato de coma flotante con exponente compartido por bloques diseñado para las unidades tensoriales Tensix. El launcher carga el directorio bfp4-packed/ desde el repositorio de pesos Xylolabs/Qwen3-32B-Tenstorrent-Tensix (commit fijado ac2c93de02e1), ejecuta calentamiento de prefill y decode antes de admitir peticiones, y depende de tensix-runner y tensix-kernels con commits fijados en install.sh. El modo de razonamiento (etiquetas think) está desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}`. El changelog del 30 de diciembre de 2026 documenta que las llamadas a herramientas conservan los tipos de argumento, que los streams mantienen listas y ocultan cadenas de parada, y que se notifica un puerto ocupado antes de cargar los pesos.

## Capacidades
- Generación de texto en chat de un solo turno y multiturno.
- Modo de razonamiento opcional mediante etiquetas think, activable por petición.
- Llamada a herramientas (tool calling) con conservación de tipos de argumento.
- Streaming de respuestas con gestión de listas y cadenas de parada.
- Aritmética básica y consultas simples (el ejemplo oficial es el cálculo 17 * 24).
- Capacidades multilingües: no se especifican idiomas en la información disponible.
- No se documentan visión, audio ni capacidades multimodales en este bundle.

## Casos de uso
- Servir Qwen3-32B en un único chip Blackhole sin GPUs NVIDIA o AMD: el bundle se instala con tt-model pull y se lanza con tt-model serve, y está pensado expresamente para despliegues de un solo chip con entorno limpio sobre x86-64 Linux.
- Asistentes de código en entornos on-premise: el soporte de tool calling y el modo de razonamiento opcional permiten integrar el modelo en agentes de programación que llaman a funciones con argumentos tipados.
- Evaluación de hardware alternativo para grupos de investigación: proporciona un punto de referencia reproducible para comparar latencia y calidad de Qwen3-32B en Tenstorrent frente a despliegues en GPU.
- Automatización de procesos internos con requisitos de privacidad: al ejecutarse en local sobre un equipo de escritorio con chip Blackhole (por ejemplo QuietBox2), evita enviar datos a APIs externas.
- Chat interactivo en streaming: los cambios del 30 de diciembre de 2026 aseguran que las listas y las cadenas de parada se gestionen correctamente en respuestas en flujo.
- Pruebas de integración y CI de aplicaciones de IA: tt-model check --no-tools valida el servidor con una consulta simple, adecuado como prueba de humo tras el despliegue.
- Prototipos de agentes multi-paso: la combinación de modo think y tool calling permite razonamiento encadenado con invocación de herramientas.
- Despliegues gestionados con catálogo de modelos: las etiquetas tt-model-cache y tt-model-catalog indican integración con el gestor de modelos de Tenstorrent para versionado de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni medidas de tokens por segundo.

## Requisitos de hardware
- Acelerador: un único chip Tenstorrent Blackhole. Las etiquetas mencionan P150 y QuietBox2 como plataformas compatibles.
- CPU y sistema operativo: x86-64 Linux. No se documenta soporte para ARM ni otros sistemas.
- VRAM/gas de memoria: no disponible. Los pesos están empaquetados en BFP4, lo que reduce la huella frente a representaciones de 16 bits, pero la model card no cuantifica la memoria necesaria.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por install.sh.
- Despliegue: tt-model-manager (tt-model pull, tt-model serve, tt-model check), con launcher sobre tensix-runner y tensix-kernels. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El servidor hace calentamiento de prefill y decode antes de admitir peticiones, lo que indica tiempos de arranque relevantes.
- No es compatible con GPUs de consumo como RTX 4090: el formato BFP4 y el software Tensix son específicos de Tenstorrent.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-tt-model | 32.000 millones (base Qwen3-32B) | no disponible | BFP4 empaquetado | Apache-2.0 | Chip Tenstorrent Blackhole |
| Qwen/Qwen3-32B | 32.000 millones | no disponible en esta ficha | Safetensors (formato estándar del modelo base) | Apache-2.0 | GPU convencional |
| Xylolabs/Qwen3-32B-Tenstorrent-Tensix | 32.000 millones (base Qwen3-32B) | no disponible | Safetensors + directorio bfp4-packed | Apache-2.0 | Chip Tenstorrent Blackhole |

La comparativa se limita a estos tres porque no hay datos de contexto, benchmarks ni alternativas Tenstorrent documentadas en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo original: la calidad de generación depende íntegramente de Qwen/Qwen3-32B, y la cuantización BFP4 puede degradar frente al modelo base en precisión; no hay datos publicados que la cuantifiquen.
- Licencia Apache-2.0 en código del bundle y pesos, según la model card; conviene verificar también la licencia y condiciones del modelo base y de los componentes de Tenstorrent.
- Proyecto comunitario independiente: la model card declara no estar afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole son de esa empresa.
- Dependencias con commits fijados en install.sh (TT-NN 0.83.0, SFPI 7.96.0, tensix-runner, tensix-kernels): actualizar cualquiera de ellas puede romper el paquete.
- Solo en x86-64 Linux y solo en Blackhole: no hay rutas de despliegue en GPU ni en otras arquitecturas.
- Sesgos o riesgos de alucinación específicos: no disponibles. Al ser Qwen3-32B hereda los del modelo base, que no están documentados aquí.
- Idiomas soportados: no disponibles.
- Cero descargas y cero «likes» en el momento de la consulta: paquete recién publicado (20 de diciembre de 2026) con poco rodaje; la versión de 30 de diciembre corrige errores de streaming y puertos.
- El servidor notifica un puerto ocupado antes de cargar los pesos: en scripts hay que gestionar el puerto 20000 del ejemplo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/tree/ac2c93de02e167128df2685a03c08358aad9bf30/bfp4-packed
- Model base: https://huggingface.co/Qwen/Qwen3-32B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-32b-tt-model/
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

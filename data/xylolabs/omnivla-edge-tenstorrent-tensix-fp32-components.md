# Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components

## Resumen

OmniVLA-Edge para Tenstorrent Tensix es una redistribución de componentes del modelo de navegación robótica NHirose/omnivla-edge, preparada por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje, sino de un conjunto de pesos de política visomotora (visuomotor policy) empaquetados en FP32 para integración en pipelines de inferencia sobre hardware Tensix.

El paquete contiene tres ramas EfficientNet con las capas BatchNorm plegadas en las convoluciones, proyecciones FiLM, el decodificador y las cabezas de salida. El repositorio ocupa 0,4 GB y los pesos se distribuyen en safetensors float32. La validación numérica frente a la referencia FP32 original en CPU reporta un RMSE normalizado máximo de 2,51e-06 en la rama CNN, 6,32e-07 en FiLM y 0 en el decodificador, con un coeficiente de correlación de Pearson mínimo superior a 0,999999999996.

Es relevante porque permite desplegar una política de navegación visual-lenguaje-acción (VLA) en NPUs de Tenstorrent sin depender de GPU, un caso de uso creciente en robótica embebida y edge computing donde el consumo energético y la latencia determinista importan más que el rendimiento bruto en FLOPs. La licencia MIT del checkpoint original facilita su uso comercial, aunque el código del cargador de Xylolabs se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visomotora VLA: tres ramas EfficientNet (con BatchNorm plegado), proyecciones FiLM, decodificador y cabezas de salida |
| Parametros totales | no disponible (el repo declara 0,36 GB de pesos FP32 en components-fp32/) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 únicamente en esta release (el repo base Xylolabs/omnivla-edge-Tenstorrent-Tensix incluye otros formatos) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | MIT (checkpoint original); código del cargador Apache 2.0 |
| Formato de pesos | safetensors (float32), con component.json para layouts matemáticos y límites de entrada |

## Arquitectura y entrenamiento

La arquitectura subyacente es OmniVLA-Edge, una política VLA orientada a navegación robótica que combina un backbone visual EfficientNet con modulación FiLM para condicionamiento multimodal y un decodificador que produce acciones. En esta release de Xylolabs, las tres ramas EfficientNet se han exportado con las capas BatchNorm plegadas en las convoluciones, lo que elimina operaciones separadas en inferencia y simplifica el grafo para su mapeo a Tensix. Las proyecciones FiLM y el decodificador se distribuyen como componentes independientes, cada uno con sus propios safetensors y metadatos de layout.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el modelo base NHirose/omnivla-edge es el que contiene esa información. La innovación técnica de esta release es el plegado de BatchNorm y la separación en componentes con validación numérica explícita (RMSE y PCC) frente a la referencia FP32, lo que garantiza equivalencia funcional tras la exportación. El cargador `load_components.py` permite reconstruir el grafo completo desde los safetensors.

## Capacidades

- Navegación visual: procesa observaciones visuales y produce acciones de navegación para agentes robóticos.
- Condicionamiento por instrucciones: las proyecciones FiLM permiten modular la política según entradas de alto nivel (instrucciones o contexto de tarea).
- Percepción con backbone EfficientNet: tres ramas visuales independientes para extracción de características.
- Inferencia en NPU Tensix: preparado para Wormhole y Blackhole de Tenstorrent.
- Ejecución en CPU: el cargador y los pesos FP32 funcionan también en PyTorch sobre CPU para validación.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje generativo.
- Capacidades multilingües: limitadas a inglés según la model card; no hay soporte declarado de otros idiomas.
- No dispone de modo thinking, visión generativa, audio ni generación de texto libre.

## Casos de uso

- Navegación autónoma de robots móviles en interiores: la política consume observaciones visuales y emite acciones de desplazamiento; el despliegue en NPU Tensix reduce el consumo y permite ciclos de control deterministas.
- Validación numérica de exportaciones: el paquete incluye métricas RMSE y PCC frente a la referencia FP32, útil para pipelines de CI que verifiquen la fidelidad de conversiones a hardware específico.
- Investigación en VLA sobre hardware no-GPU: permite reproducir experimentos de OmniVLA-Edge en plataformas Tenstorrent sin reescribir el modelo.
- Prototipado de robótica embebida: los 0,36 GB de pesos FP32 caben en memoria de NPUs de gama edge y en GPUs consumer modestas, facilitando iteración rápida.
- Integración en stacks ROS 2: el cargador en Python puede envolverse como nodo que recibe imágenes de cámara y publica comandos de velocidad.
- Benchmarking de compiladores Tensix: sirve como carga de trabajo de referencia para medir latencia y throughput de toolchains de Tenstorrent sobre un modelo real de robótica.
- Educación y docencia: ejemplo compacto de separación en componentes, plegado de BatchNorm y validación numérica de exportaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la comparación numérica frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado máximo | PCC mínimo |
|---|---|---|
| CNN (EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decoder | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,36 GB en FP32 para los pesos; el pico de memoria en inferencia depende del tamaño de las imágenes de entrada y de los buffers intermedios, no disponible.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para pruebas; RTX 3060, RTX 4090 o A100 son suficientes y sobradas para el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más.
- NPUs objetivo: Tenstorrent Wormhole y Blackhole (Tensix).
- Opciones de despliegue: PyTorch con safetensors y el cargador `load_components.py` incluido; toolchain de Tenstorrent para NPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components | no disponible (0,36 GB FP32) | no disponible | MIT | Tensix, CPU | Hugging Face |
| NHirose/omnivla-edge (base) | no disponible | no disponible | no disponible en esta ficha | GPU/CPU genérico | Hugging Face |
| OpenVLA | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | GPU | Hugging Face |

La comparación con OpenVLA u otras políticas VLA no puede completarse con rigor porque la información proporcionada no incluye sus especificaciones; se indica como referencia cualitativa únicamente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier expectativa en ese sentido es incorrecta.
- Solo inglés declarado: el condicionamiento por instrucciones en otros idiomas no está garantizado.
- Sesgos: no documentados en la información disponible; al ser una política entrenada con datos de navegación, puede heredar sesgos de los entornos de entrenamiento del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas en entornos fuera de distribución.
- Restricciones de licencia: el checkpoint original es MIT, pero el código del cargador de Xylolabs es Apache 2.0; hay que respetar ambas licencias y conservar el NOTICE con los límites de componentes.
- Dependencia de hardware: la release está pensada para Tensix; en otras plataformas se ejecuta como PyTorch estándar, pero sin las optimizaciones específicas.
- Validación numérica limitada a la comparación FP32-CPU; no se reportan métricas de éxito de navegación ni de robustez en simulación o en robot real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy reducidos.
- Fecha de creación futura respecto a la fecha habitual de consulta (2026-11-14): verificar la vigencia y posibles actualizaciones antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Repositorio OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
- Cargador de componentes: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix/blob/main/components-fp32/load_components.py
- Licencia: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix/blob/main/LICENSE
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de toolchain Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

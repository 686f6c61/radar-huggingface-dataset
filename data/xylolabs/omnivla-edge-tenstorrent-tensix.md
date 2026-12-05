# Xylolabs/omnivla-edge-Tenstorrent-Tensix

## Resumen

OmniVLA-Edge for Tenstorrent Tensix es una redistribución de componentes del modelo de navegación robótica NHirose/omnivla-edge, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos de política (policy) para robótica y navegación visual-lenguaje-acción (VLA), empaquetados en formato FP32 listos para cargar en el hardware Tensix.

El repositorio incluye únicamente componentes seleccionados del modelo original: tres ramas EfficientNet con las capas BatchNorm plegadas, las proyecciones FiLM, y el decodificador con sus cabezas de salida. El tamaño total es de 0,36 GB en `components-fp32/`, lo que refleja que se distribuyen solo partes de la política, no el checkpoint completo del modelo base.

La relevancia de esta publicación es de nicho: sirve a desarrolladores que quieran desplegar la política OmniVLA-Edge sobre NPUs de Tenstorrent, con garantías de fidelidad numérica verificadas frente a la referencia FP32 en CPU (RMSE normalizado máximo de 2,51e-06 en la rama CNN y correlación de Pearson mínima superior a 0,999999999996). La licencia es MIT y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA basada en EfficientNet (3 ramas) con proyecciones FiLM y decodificador con cabezas; no es un transformer de lenguaje |
| Parametros totales | no disponible (solo se distribuyen componentes; el repo ocupa 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 únicamente (los pesos se publican en float32) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (código del loader de Xylolabs bajo Apache 2.0) |
| Formato de pesos | safetensors (float32), más `component.json` con layouts matemáticos y `load_components.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la política OmniVLA-Edge original, un modelo de navegación visual-lenguaje-acción. Los componentes redistribuidos incluyen tres ramas EfficientNet con BatchNorm plegada en las convoluciones, proyecciones FiLM para modulación condicionada por instrucciones, y un decodificador con cabezas de predicción de acciones. El archivo `component.json` documenta los layouts matemáticos y los límites de entrada de cada componente.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO en esta publicación. La model card solo indica que se trata de un finetune de NHirose/omnivla-edge y que los pesos se han verificado numéricamente contra la referencia FP32 en CPU, con RMSE normalizado máximo de 2,5115232e-06 para la rama CNN, 6,31850881e-07 para FiLM y 0 para el decodificador. La innovación técnica destacable es el empaquetado para NPUs Tensix con fidelidad numérica prácticamente exacta.

## Capacidades

- Navegación robótica visual-lenguaje-acción: la política toma observaciones visuales e instrucciones en lenguaje para producir acciones de navegación.
- Procesamiento de entrada visual mediante tres ramas EfficientNet independientes.
- Modulación condicionada por instrucciones mediante proyecciones FiLM.
- Decodificación de acciones a través de un decodificador con cabezas de salida.
- Ejecución sobre NPUs Tenstorrent Wormhole y Blackhole.
- No soporta tool calling ni function calling: no es un modelo de lenguaje conversacional.
- No soporta agentes multi-step en el sentido de LLM; su "agencia" es la navegación robótica.
- Capacidades multilingües limitadas al inglés declarado.
- No dispone de modo thinking, visión general, audio ni otras capacidades de LLM.

## Casos de uso

- Navegación de robots móviles en interiores: la política procesa imágenes de cámara e instrucciones en inglés para generar comandos de movimiento, adecuada para plataformas con NPU Tenstorrent a bordo.
- Despliegue en hardware de borde con Wormhole o Blackhole: al estar empaquetada para Tensix en FP32, permite ejecutar la política en aceleradores de bajo consumo sin GPU convencional.
- Investigación en VLA sobre hardware alternativo: sirve como referencia para comparar el rendimiento de la política original en CPU/GPU frente a la NPU Tensix.
- Validación de fidelidad numérica: los componentes permiten reproducir la salida del modelo original con RMSE despreciable, útil para pipelines de verificación de despliegues.
- Integración en simuladores de robótica: los componentes pueden cargarse en un entorno de simulación para probar políticas de navegación antes de desplegarlas en robot físico.
- Desarrollo de loaders y tooling para Tensix: el `load_components.py` y `component.json` sirven de base para construir pipelines de carga de modelos VLA en NPUs de Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad numérica frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado máximo | PCC mínimo |
|---|---|---|
| CNN (EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decoder | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el paquete de componentes ocupa 0,36 GB en FP32.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (arquitectura Tensix).
- GPU convencionales: no se documenta soporte específico; los pesos pueden cargarse en CPU con PyTorch y safetensors para inspección.
- Cabe en GPU de consumo: los 0,36 GB de componentes caben en cualquier GPU consumer, pero el objetivo declarado es Tensix.
- Opciones de despliegue: loader propio `load_components.py` con PyTorch y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix | Componentes de política VLA para Tensix | no disponible | no disponible | MIT | Hugging Face |
| NHirose/omnivla-edge | Política VLA original | no disponible | no disponible | no disponible | Hugging Face |
| OmniVLA (upstream) | Política VLA de referencia | no disponible | no disponible | no disponible | GitHub |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni responde a prompts conversacionales.
- Solo se distribuyen componentes seleccionados, no el checkpoint completo; no puede ejecutarse como política autónoma sin el resto del modelo base.
- Idioma limitado al inglés declarado.
- Riesgo de alucinación no aplica en el sentido de LLM, pero la política puede producir acciones erróneas fuera de su distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT para los pesos; el código del loader de Xylolabs es Apache 2.0; se incluye el aviso de copyright upstream en `LICENSE` y los cambios en `NOTICE`.
- Sin descargas ni likes en el momento de la consulta; ecosistema muy incipiente.
- Verificar compatibilidad con la versión concreta de firmware y toolchain de Tenstorrent antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Repositorio OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de tooling Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

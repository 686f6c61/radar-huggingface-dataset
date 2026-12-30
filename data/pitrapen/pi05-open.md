# pitrapen/pi05-open

## Resumen

`pitrapen/pi05-open` es un modelo de visión-lenguaje-acción (VLA) publicado en Hugging Face bajo la librería `openpi`, orientado a robótica. La nomenclatura y las etiquetas (`pi0.5`, `openpi`, `yam`, `servo`) indican que se trata de una variante o adaptación del paradigma pi0.5 de Physical Intelligence, empaquetada para su uso con el framework openpi. El repositorio ocupa 12,4 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp32) de un modelo de escala media-grande.

El modelo resuelve el problema de traducir instrucciones en lenguaje natural e imágenes de cámara en comandos motores de bajo nivel, lo que permite controlar brazos robóticos y otras plataformas sin programar políticas específicas por tarea. Su relevancia radica en que los modelos VLA abiertos siguen siendo escasos: la mayoría de las políticas robóticas publicadas son propietarias o solo se distribuyen como demos.

La ficha se ha elaborado exclusivamente con los metadatos disponibles en Hugging Face. No hay model card pública con detalles de arquitectura, entrenamiento ni benchmarks, por lo que numerosos campos figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer; detalles concretos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 12,4 GB; probable safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna más allá de la etiqueta `vision-language-action` y la referencia a `pi0.5`. Por la nomenclatura, se espera un modelo que combina un codificador visual, un backbone de lenguaje y un cabezal de acciones que emite comandos motores a partir de observaciones e instrucciones de texto. Tampoco se conocen el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o si se aplicó ajuste por preferencias (RLHF/DPO).

Las etiquetas `yam` y `servo` apuntan a integraciones específicas con plataformas o actuadores concretos, pero no hay documentación pública que permita confirmar a qué hardware se dirige el checkpoint ni qué formatos de observación (RGB, profundidad, estado conjunto) espera en la entrada.

## Capacidades

- Control robótico guiado por lenguaje: generación de acciones motoras a partir de instrucciones en texto e imágenes.
- Percepción visual: procesamiento de observaciones de cámara como parte de la entrada.
- Integración con el framework openpi, que define las interfaces de inferencia y despliegue para políticas VLA.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Manipulación de objetos con un brazo robótico: el modelo recibe una instrucción del tipo "coge la taza roja" junto con la imagen de la cámara y emite una secuencia de comandos articulares que el controlador ejecuta.
- Servido de objetos en entornos de laboratorio (`servo` en las etiquetas): aplicable a tareas repetitivas de pick-and-place donde se requiere adaptación a posiciones variables sin reprogramación de la política.
- Integración en plataformas tipo YAM: las etiquetas sugieren compatibilidad con esta familia de manipuladores, lo que facilita desplegar el checkpoint directamente sobre el hardware correspondiente.
- Prototipado de investigación en VLA: al ser Apache 2.0 y estar empaquetado para openpi, sirve como base para experimentos de fine-tuning sobre tareas nuevas.
- Evaluación comparativa de políticas robóticas: permite reproducir pipelines de openpi frente a checkpoints propietarios en entornos simulados o reales.
- Teleoperación asistida: el modelo puede generar trayectorias candidatas que un operador supervisa antes de ejecutarlas en aplicaciones de bajo riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior aproximada; los pesos de la política y del codificador visual pueden consumir significativamente más en inferencia.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, se espera GPU con al menos 24 GB de memoria (RTX 3090/4090, A10G) o profesional (A100/H100) para precisión completa.
- Cabe en GPU consumer: probablemente en tarjetas de 24 GB o más si se cuantiza; sin confirmación por parte del autor.
- Opciones de despliegue: la librería indicada es `openpi`; no hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. En modelos VLA de este tipo la latencia por paso de control suele ser crítica y requiere medición propia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pitrapen/pi05-open` | VLA (openpi) | no disponible | no disponible | Apache 2.0 | Hugging Face, acceso restringido (gated) |
| OpenVLA | VLA | no disponible en la información proporcionada | no disponible | no disponible | fuentes públicas |
| pi0 / pi0.5 (Physical Intelligence) | VLA | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar rendimiento numérico; la comparativa se limita al ámbito de licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que conviene tener en cuenta en pipelines automatizados.
- Ausencia de model card: no se documentan arquitectura, datos de entrenamiento, ni hardware objetivo, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación en texto y de acciones erróneas en robótica: al emitir comandos motores, un fallo puede causar daños físicos; se recomienda supervisión y límites de seguridad en el controlador.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de copyright y licencia; conviene verificar que los componentes de terceros (codificador visual, backbone) no impongan restricciones adicionales.
- 0 descargas y 0 likes en el momento de la consulta: modelo sin validación pública por la comunidad.
- Idiomas soportados desconocidos: la instrucción en lenguaje natural podría estar limitada al inglés si hereda el comportamiento de pi0.5, sin confirmación.

## Enlaces

- Hugging Face: https://huggingface.co/pitrapen/pi05-open
- Framework openpi (referencia en las etiquetas): https://github.com/Physical-Intelligence/openpi
- Physical Intelligence (proyecto pi0.5): https://www.physicalintelligence.company/

# we-dream/pretrain-latent-10kh

## Resumen

pretrain-latent-10kh es un modelo de tipo vision-language-action (VLA) desarrollado por we-dream, orientado a robótica y etiquetado por sus autores como world-action-model. Se distribuye en Hugging Face con pesos en safetensors y una licencia MIT, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en la plataforma. Su propósito es el preentrenamiento con acciones latentes, un enfoque en el que el modelo aprende representaciones internas de la acción en lugar de depender únicamente de comandos motores explícitos.

Con 22.924.107.603 parámetros totales (aproximadamente 22,9 mil millones) y un repositorio de 91,7 GB, se sitúa en la gama de modelos grandes para robótica, lo que condiciona fuertemente su despliegue en hardware. El identificador del modelo sugiere un preentrenamiento sobre 10.000 horas de datos (la terminación "10kh" es coherente con esa lectura), si bien esta cifra no está confirmada de forma explícita en la información disponible.

Su relevancia actual radica en la creciente línea de investigación de modelos fundacionales para control robótico que combinan percepción visual, instrucciones en lenguaje natural y generación de acciones. No obstante, la información pública disponible es escasa: no se detallan la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja únicamente lo verificable en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con acciones latentes; detalle interno no disponible |
| Parametros totales | 22.924.107.603 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un vision-language-action model con preentrenamiento basado en acciones latentes, según indican las etiquetas del repositorio (vla, latent-action, world-action-model, pretraining, robotics). Esto sugiere una arquitectura que procesa observaciones visuales e instrucciones en lenguaje natural y produce acciones en un espacio latente aprendido, en lugar de regresar directamente comandos motores de bajo nivel. Sin embargo, no se especifica en la información disponible si se trata de un transformer denso, un modelo híbrido ni cómo se integran los módulos de visión, lenguaje y acción.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, la posible existencia de fases de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El nombre del modelo apunta a un preentrenamiento sobre un volumen de datos del orden de 10.000 horas, pero esta interpretación no está confirmada en la documentación accesible.

## Capacidades

- Procesamiento conjunto de visión, lenguaje y acción, propio de los modelos VLA para robótica.
- Generación de acciones en un espacio latente aprendido (latent action), orientada a control de robots.
- Interpretación de instrucciones en lenguaje natural en inglés.
- Preentrenamiento como world-action-model, lo que sugiere modelado de dinámicas del entorno, aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Control de manipuladores robóticos en laboratorio: el modelo puede recibir observaciones visuales e instrucciones en inglés y emitir acciones latentes que un controlador de bajo nivel traduzca a comandos motores, aprovechando su naturaleza VLA.
- Investigación en aprendizaje por imitación: sirve como punto de partida preentrenado para ajuste fino sobre datasets propios de demostraciones robóticas, reduciendo la necesidad de entrenar desde cero.
- Evaluación de representaciones latentes de acción: útil para estudiar si las acciones latentes aprendidas generalizan entre tareas y morfologías de robot distintas.
- Prototipado de políticas visuales en simulación: puede integrarse en entornos simulados para generar trayectorias a partir de instrucciones en lenguaje natural antes de transferir a hardware real.
- Benchmarking de modelos fundacionales de robótica: como modelo de 22,9 mil millones de parámetros, permite comparar enfoques de acción latente frente a políticas que predicen acciones explícitas.
- Generación de datos sintéticos de interacción: el componente de world-action-model podría emplearse para modelar transiciones y aumentar datasets de entrenamiento, siempre que se valide su fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,9 mil millones de parámetros en safetensors, se requiere aproximadamente 46 GB en precisión de 16 bits solo para los pesos, más memoria para activaciones y buffers de visión; en cuantización de 8 bits rondaría los 23 GB y en 4 bits unos 12 GB, aunque no se confirman formatos cuantizados disponibles.
- GPU recomendadas: A100 de 80 GB o H100 para inferencia en precisión completa sin fragmentar; A100 de 40 GB podría ser insuficiente según el tamaño de las activaciones.
- GPU de consumo: una RTX 4090 de 24 GB no permite cargar los pesos en FP16; requeriría cuantización agresiva no documentada, por lo que no se puede garantizar su viabilidad.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica con salidas de acción, es probable que requiera un runtime propio, no disponible en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| we-dream/pretrain-latent-10kh | 22,9 mil millones | no disponible | VLA con acciones latentes | MIT | Restringido (gated) |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos.
- Documentación mínima: no se detallan arquitectura, datos de entrenamiento ni evaluación, lo que dificulta validar su comportamiento en producción.
- Idioma: solo se declara soporte de inglés, lo que limita su uso con instrucciones en castellano sin ajuste adicional.
- Riesgo de alucinación y acciones inseguras: en robótica, una acción incorrecta puede causar daños físicos; se requiere supervisión y límites de seguridad externos.
- Sesgos: no documentados, pero al no conocerse la composición del dataset no se pueden descartar sesgos visuales o de instrucciones.
- Licencia MIT: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de desplegar.
- Tamaño: 22,9 mil millones de parámetros y 91,7 GB de repositorio implican costes de infraestructura elevados y excluyen el despliegue en hardware de consumo sin cuantización no documentada.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento que respalde afirmaciones de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/we-dream/pretrain-latent-10kh
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

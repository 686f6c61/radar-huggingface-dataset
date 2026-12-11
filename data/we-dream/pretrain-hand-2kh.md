# we-dream/pretrain-hand-2kh

## Resumen

pretrain-hand-2kh es un modelo de visión-lenguaje-acción (VLA, vision-language-action) orientado a robótica, publicado por la organización we-dream bajo el paraguas conceptual de los "world-action models". El modelo se distribuye como un checkpoint de preentrenamiento especializado en acciones de mano (hand-action), lo que sugiere que su propósito es generar comandos motores para manipuladores robóticos a partir de observaciones visuales e instrucciones en lenguaje natural, más que producir texto conversacional.

Con 22.924.205.923 parámetros (aproximadamente 22,9 mil millones) y un repositorio de 91,7 GB en formato safetensors, se trata de un modelo de gran tamaño que probablemente combina un codificador visual con un backbone de lenguaje y una cabeza de acciones. El sufijo "2kh" en el identificador podría referirse a 2.000 horas de datos de demostración o a una variante de horizonte de acción, aunque esta interpretación no está confirmada en la información disponible.

Su relevancia actual radica en el auge de los modelos fundacionales para robótica, donde se busca reutilizar representaciones de modelos de lenguaje y visión preentrenados a gran escala para control motor de propósito general. La licencia MIT y el acceso restringido (gated) condicionado a aceptar términos en Hugging Face son los dos datos operativos más relevantes para quien quiera evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como VLA / world-action-model; no se detalla el backbone) |
| Parametros totales | 22.924.205.923 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | robotics |
| Tamano del repositorio | 91,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Las etiquetas del repositorio indican "vla" (vision-language-action), "world-action-model" y "pretraining", lo que apunta a un modelo que mapea observaciones visuales e instrucciones de lenguaje a secuencias de acciones motrices, probablemente mediante un transformer que fusiona tokens visuales, tokens de texto y tokens de acción. El término "hand-action" sugiere que el espacio de acciones está centrado en la mano o efector final de un manipulador, y no en la locomoción de una base móvil.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por imitación supervisada. El carácter de "pretrain" del checkpoint implica que no está necesariamente optimizado para una tarea concreta y que requerirá ajuste fino sobre el robot objetivo. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos de acción discreta frente a continua.

## Capacidades

- Generación de acciones motrices para manos robóticas a partir de entradas visuales y de lenguaje, según el pipeline "robotics" declarado.
- Interpretación de instrucciones en lenguaje natural en inglés como condicionamiento de la política de acción.
- Preentrenamiento de propósito general: sirve como base para ajuste fino en tareas de manipulación específicas.
- Procesamiento de observaciones visuales, implícito en la etiqueta "vla" (no se detalla resolución, número de cámaras ni frecuencia).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, razonamiento multi-paso en texto, modo thinking, audio o generación de texto conversacional.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Ajuste fino para manipulación de objetos en laboratorio: el checkpoint de preentrenamiento puede adaptarse con un conjunto reducido de demostraciones teleoperadas para una tarea concreta de agarre y colocación, aprovechando las representaciones visuales y de lenguaje ya adquiridas.
- Investigación en políticas de mano diestra: útil como inicialización para experimentos con manos antropomórficas donde el espacio de acciones es de alta dimensión y el aprendizaje desde cero resulta costoso en datos y cómputo.
- Evaluación comparativa de modelos VLA: al ser un checkpoint de 22,9 mil millones de parámetros con licencia MIT, permite reproducir y contrastar resultados frente a otras políticas fundacionales en un mismo banco de pruebas.
- Generación de datos sintéticos de acción: en un bucle de "world-action model", el modelo puede proponer trayectorias candidatas que luego se filtran con un simulador físico antes de usarse para entrenamiento adicional.
- Prototipado en entornos simulados: integración en simuladores tipo MuJoCo o Isaac Sim para validar la política antes de transferirla a hardware real, reduciendo el riesgo de dañar el robot.
- Docencia y formación en robótica: por su licencia permisiva, puede emplearse en cursos de posgrado para ilustrar el pipeline completo de un VLA, desde la tokenización de observaciones hasta la decodificación de acciones.
- Investigación en control asistido: adaptación a tareas de asistencia donde una mano robótica debe ejecutar instrucciones verbales del usuario en un entorno doméstico controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): en torno a 46 GB solo para pesos, más memoria para activaciones y buffers visuales; se recomienda un mínimo de 80 GB para operar con margen.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precisión completa; configuraciones multi-GPU para servir varias cámaras o lotes grandes.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión nativa. Sería necesaria cuantización agresiva (4 bits, ~12-13 GB de pesos) o descarga parcial a CPU, con la consiguiente penalización de latencia, y no hay GGUF publicado que facilite este camino.
- Opciones de despliegue: al no haber formatos GGUF ni cuantizaciones publicadas, el despliegue realista pasa por vLLL o TGI solo si el modelo expone una interfaz de texto, algo no confirmado; para robótica lo habitual sería cargar los safetensors con PyTorch y un servidor de políticas propio (por ejemplo, ROS 2 con un nodo de inferencia).
- Latencia y throughput: no disponibles. En un VLA de este tamaño, la latencia por paso de control suele ser el cuello de botella, por lo que se recomienda medirla en el hardware objetivo antes de comprometerse con una frecuencia de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| pretrain-hand-2kh (we-dream) | 22,9 B | no disponible | MIT | VLA de mano, preentrenamiento | Hugging Face, gated |
| OpenVLA | 7 B | no disponible en esta ficha | MIT | VLA de manipulación general | Hugging Face, abierto |
| RT-2 (Google DeepMind) | no disponible | no disponible | propietaria | VLA de robot | no público |
| Octo | 93 M | no disponible | Apache 2.0 | política de manipulación | Hugging Face, abierto |

La comparación con OpenVLA, Octo y RT-2 se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa directa. Los datos de los modelos alternativos deben verificarse en sus respectivas fichas antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar pipelines automatizados.
- Sesgos: no documentados. Al entrenarse presumiblemente con demostraciones humanas, es esperable un sesgo hacia configuraciones de mesa, iluminación y objetos presentes en el dataset, pero no hay información que lo confirme.
- Alucinación motriz: en modelos VLA, el equivalente a la alucinación es la generación de acciones plausibles pero físicamente inválidas; se requiere validación en simulador y límites de par y velocidad en el controlador de bajo nivel.
- Idioma: solo inglés declarado; las instrucciones en castellano pueden degradar el rendimiento.
- Contexto: no disponible, lo que impide planificar tareas de horizonte largo con garantías.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar los términos adicionales del acceso gated, que pueden imponer condiciones complementarias.
- Producción: al ser un checkpoint de preentrenamiento, no debe desplegarse directamente en un robot sin ajuste fino y sin un sistema de seguridad independiente.
- Reproducibilidad: con 2 descargas y 0 likes en el momento de la consulta, no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/we-dream/pretrain-hand-2kh
- Repositorio de la organización: https://huggingface.co/we-dream
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.

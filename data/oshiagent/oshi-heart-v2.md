# OshiAgent/oshi-heart-v2

## Resumen

Oshi Heart v2 es un modelo de lenguaje conversacional desarrollado por OshiAgent, un asistente de escritorio que ejecuta herramientas localmente en el PC del usuario. Se trata de un fine-tune de google/gemma-4-E4B-it (la variante instruct de Gemma 4 con enrutamiento de expertos E4B) orientado a conversaciones breves e informales y a llamadas a herramientas (tool calling) en coreano, japonés, inglés y chino. El modelo no está afiliado ni respaldado por Google.

La versión v2 añade un paso adicional de DPO sobre 243 pares centrados en emergencias, peticiones imposibles, corrección de creencias falsas y tareas de varios pasos. Los pesos se han fusionado tras el entrenamiento LoRA y se distribuyen únicamente en cuantización Q4_K_M (5,3 GB) para llama.cpp. Es relevante porque muestra un caso de ajuste de un modelo small-on-device para un agente de escritorio con herramientas, con datos sintéticos generados y verificados por modelos locales y sin datos de usuarios reales; además, declara Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con enrutamiento de expertos (base Gemma 4 E4B: cuatro expertos efectivos) |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | coreano, japonés, inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo oshi-heart-v2-Q4_K_M.gguf, 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, una arquitectura transformer con enrutamiento de expertos (MoE) de la familia Gemma 4. Sobre esa base se aplicó un ajuste LoRA en dos fases: primero SFT (supervised fine-tuning) y después DPO, con conversaciones y llamadas a herramientas sintéticas en coreano, japonés, inglés y chino. La mayor parte de los datos fueron redactados y revisados con modelos abiertos locales y no se empleó ningún dato de usuarios de OshiAgent.

La novedad de la v2 es un segundo paso de DPO sobre 243 pares adicionales que cubren emergencias, peticiones que el modelo no puede realizar, corrección de creencias falsas y tareas de varios pasos; las respuestas preferidas de esos pares fueron escritas por un modelo comercial alojado de mayor tamaño y verificadas con modelos abiertos locales. El adaptador LoRA se fusionó en los pesos de texto y el resultado se cuantizó a Q4_K_M. Los componentes de visión y audio del modelo base no fueron entrenados.

## Capacidades

- Generación de texto conversacional con respuestas breves e informales en coreano, japonés, inglés y chino.
- Llamadas a herramientas (tool calling) con el esquema de herramientas propio de OshiAgent.
- Ejecución de tareas de varios pasos a nivel de conversación (mejora introducida en v2).
- Manejo de situaciones de emergencia dentro del flujo de la aplicación (con advertencias, ver limitaciones).
- Corrección de creencias falsas del usuario: mejora declarada del 42 % al 67 % en las pruebas internas.
- Rechazo de peticiones imposibles: del 80 % al 82 % en las pruebas internas.
- Capacidades de visión y audio heredadas de Gemma 4 E4B: solo si se acompaña el modelo del archivo mmproj original de Gemma 4 E4B; los pesos del modelo no están afinados para esas modalidades.
- No dispone de filtro de seguridad propio más allá del del modelo base; OshiAgent aplica controles adicionales a nivel de aplicación.

## Casos de uso

- Agente de escritorio con herramientas locales: OshiAgent usa el modelo para decidir qué herramienta invocar (abrir programas, ejecutar comandos del PC) y mantener la conversación con el usuario; el modelo está ajustado exactamente con el prompt de sistema y el catálogo de herramientas de la aplicación.
- Asistente multimodal ligero en local: cargando junto al GGUF el archivo mmproj de Gemma 4 E4B, el modelo puede recibir imágenes en un entorno de escritorio sin conexión, aunque la parte visual no ha sido afinada.
- Prototipos de agentes conversacionales multilingües en Asia oriental: el ajuste cubre coreano, japonés, inglés y chino con datos sintéticos, por lo que sirve como base para demos en esos cuatro idiomas con licencia Apache 2.0 permisiva.
- Detección y corrección de errores del usuario en diálogos: el paso de DPO sobre creencias falsas lo hace adecuado para escenarios de tutoría informal o asistencia donde el usuario parte de una premisa incorrecta.
- Flujos de atención de emergencia informativa en aplicaciones de compañía: mejora declarada del 62 % al 80 % en respuestas a emergencias dentro de la app; úsese únicamente como orientación inicial y nunca como fuente médica.
- Evaluación de técnicas de alineación: el par de adaptadores SFT + DPO documentado (243 pares adicionales) y la comparación v1/v2 lo convierten en caso de estudio para investigar DPO sobre modelos pequeños con datos sintéticos y jueces locales.
- Inferencia embebida en equipos modestos: un solo GGUF de 5,3 GB en Q4_K_M se puede ejecutar con llama.cpp en CPU o GPU de consumo, lo que permite integrarlo en aplicaciones de escritorio que no pueden depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta pruebas propias, no benchmarks públicos:

| Prueba interna | v1 | v2 |
|---|---|---|
| Respuestas juzgadas como naturales (195 prompts informales, tres ejecuciones, dos jueces locales) | 374/585 | 365/585 |
| Corrección de creencias falsas (40 respuestas en la app) | 42 % | 67 % |
| Emergencias (40 respuestas en la app) | 62 % | 80 % |
| Rechazo de peticiones imposibles (40 respuestas en la app) | 80 % | 82 % |

Los propios autores advierten de que los jueces pueden equivocarse y que uno de ellos pertenece a la familia Gemma.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con la cuantización Q4_K_M (archivo de 5,3 GB más cierta memoria de contexto y claves/valores). No se ha publicado el tamaño de la ventana de contexto, por lo que la memoria total depende de la configuración de llama.cpp.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070). Para uso más holgado, RTX 4090 o GPUs de servidor como A100 u H100, si bien su escala (modelo de 7,5 B en total) no exige estas últimas.
- Cabe en GPU de consumo de gama media con 8 GB de VRAM; en GPU de 6 GB puede requerir reducir el contexto o usar offload parcial a CPU.
- En CPU pura, llama.cpp puede ejecutarlo con el archivo Q4_K_M; la latencia depende del número de núcleos y no hay cifras publicadas.
- Opciones de despliegue: llama.cpp (formato nativo publicado). vLLM, TGI u Ollama no están indicados en la información disponible; su uso requeriría conversión a otros formatos.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oshi Heart v2 | 7,46 B | no disponible | Solo pruebas internas del autor (ver tabla anterior) | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-E4B-it (base) | ~7,5 B | no disponible en la información proporcionada | Benchmarks oficiales de Gemma 4 no incluidos en esta ficha | Licencia de Gemma (no incluida en la información disponible) | Pesos en Hugging Face |
| Otros modelos del mismo tamaño (7-8 B) | ~7-8 B | variable según modelo | no disponible | variable según modelo | no disponible |

La información disponible no permite comparar resultados numéricos con otros modelos: las únicas mediciones son las pruebas internas del autor frente a la v1 del mismo modelo.

## Limitaciones y advertencias

- Ajustado para respuestas breves e informales con el prompt de sistema y las herramientas propios de OshiAgent; otros usos no han sido probados.
- Puede afirmar hechos incorrectos o decir que ha realizado una acción que no ha hecho; la aplicación comprueba el uso de herramientas en código, el archivo del modelo por sí solo no lo hace.
- Los consejos de emergencia pueden ser erróneos (el autor cita como ejemplo aplicar hielo en una quemadura); no debe usarse para decisiones médicas o de seguridad.
- No tiene filtro de seguridad propio más allá del modelo base; OshiAgent añade comprobaciones separadas a nivel de aplicación.
- Los datos de entrenamiento son sintéticos y generados o verificados por modelos locales; las respuestas preferidas del segundo DPO provienen de un modelo comercial alojado de mayor tamaño.
- Los jueces usados en las pruebas internas pueden equivocarse y uno pertenece a la familia Gemma.
- No hay datos publicados de longitud de contexto, parámetros activos ni cuantizaciones distintas de Q4_K_M.
- Las capacidades de visión y audio no fueron entrenadas: dependen del archivo mmproj original de Gemma 4 E4B y su rendimiento cualitativo no está medido.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, aunque el modelo deriva de Gemma 4 E4B-it; el autor declara que la licencia es la misma que la del modelo base. No es un producto de Google ni está respaldado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OshiAgent/oshi-heart-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de llama.cpp (motor de inferencia para GGUF): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs, repositorios propios ni demos adicionales en la información disponible.

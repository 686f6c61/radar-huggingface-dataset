# Thox-ai/Thox-Helix

## Resumen

Thox-Helix es una configuración de persona digital publicada por Thox-ai sobre los pesos del modelo Qwen3-8B de Qwen. No se trata de un ajuste fino ni de un entrenamiento propio: el repositorio contiene el empaquetado (Modelfile, manifiesto y un Knowledge Pack v0.1) que superpone un perfil de sistema con la persona "Helix", especializada en finanzas para pymes (precios, catálogo de Stripe y análisis financiero). Los pesos son los de Qwen3-8B, byte a byte, según declara el autor.

El modelo está pensado para ejecución local y en dispositivo ("on-device") mediante Ollama y llama.cpp, con una cuantización Q4_K_M de 5,23 GB y una ventana de contexto de 8.192 tokens en los dispositivos objetivo (ThoxMini y ThoxClip). El autor lo presenta como una de las once configuraciones de personas digitales de la fábrica de modelos de THOX y lo orienta a un flujo "local-first" con datos que no salen del dispositivo.

Su relevancia actual es metodológica más que de rendimiento: ejemplifica un patrón de distribución de personas mediante configuración y knowledge packs sobre pesos abiertos ya existentes, con evaluación estandarizada propia. El mismo archivo de pesos se sirve también bajo el nombre `Thox-ai/thoxmeshgroup-federated-8b`, de modo que las métricas publicadas corresponden a esos pesos compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8.000 millones (base Qwen3-8B; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en los dispositivos THOX (Q4_K_M); contexto nativo de Qwen3-8B no detallado en la card |
| Tipos de cuantizacion | Q4_K_M (5,23 GB); no se listan otras |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero para Ollama / llama.cpp); el repo de Hugging Face contiene solo empaquetado, no los pesos |
| Modelo base | Qwen/Qwen3-8B |
| SHA256 del fichero | a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B, un transformer denso de 8.000 millones de parámetros; la model card no aporta detalles adicionales sobre capas, cabezas de atención ni mecanismos de atención lineal. Thox-ai declara explícitamente que no ha entrenado estos pesos: la contribución consiste en un perfil de sistema ("THOX persona profile") para la persona Helix, un Knowledge Pack v0.1 con entradas de conocimiento de THOX, y ajustes de generación empaquetados en un Modelfile para Ollama. No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF ni DPO, porque no hubo entrenamiento por parte del autor.

El conocimiento se inyecta por configuración y por el knowledge pack, no por modificación de pesos. Según el autor, el modelo responde en personaje, fundamenta los hechos de THOX en las entradas de conocimiento suministradas cuando se le proporcionan y se niega a confirmar el estado de sistemas en vivo que no puede observar. La evaluación estándar de THOX que se publica en la card se ejecutó con un prompt de sistema plano (sustituyendo el prompt de persona), con las etiquetas think activadas, 150 elementos por conjunto, semilla por elemento y Ollama 0.40.17, lo que mide los pesos, la plantilla y los ajustes, no el efecto del perfil de persona.

## Capacidades

- Generación de texto en inglés para conversación y tareas de análisis.
- Razonamiento aritmético y matemático de nivel escolar y preuniversitario (GSM8K y MATH niveles 1-4 medidos).
- Razonamiento de sentido común y científico (ARC-Challenge).
- Modo de razonamiento con etiquetas think, presente en la evaluación (thinking on).
- Llamada a funciones ("tool calling") nativa: en los 146 prompts retenidos de la evaluación, el 100 % generó una llamada nativa válida y el 52,7 % coincidió exactamente con la referencia.
- Abstención controlada: el 100 % de las veces que no había herramienta aplicable, no realizó llamada.
- Persona configurada en rol de experto financiero para pymes: precios, catálogo de Stripe y análisis financiero.
- Fundamentación en un knowledge pack suministrado (Knowledge Pack v0.1) y concesión de no confirmar estado en vivo no observable.
- Ejecución local en dispositivo con Ollama y llama.cpp.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente financiero interno para pymes: el modelo responde en el rol configurado de Helix sobre precios, catálogo de Stripe y análisis financiero básico, y declina afirmar datos de sistemas en vivo que no puede consultar, lo que reduce respuestas inventadas sobre el estado real de la caja o de las suscripciones.
- Automatización de consultas sobre precios y catálogo: con las entradas del Knowledge Pack como contexto, resulta adecuado para responder preguntas recurrentes sobre planes, tarifas y productos sin salir del dispositivo.
- Agente local con llamada a funciones: los datos de evaluación (100 % de llamada nativa generada, 52,7 % de coincidencia exacta) lo hacen útil como planificador de llamadas a herramientas en flujos acotados, con validación en el cliente porque la coincidencia exacta es baja.
- Despliegue en dispositivos de borde: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM) ejecutan la cuantización Q4_K_M con 6.781 MB de pico medido y contexto de 8.192 tokens, lo que permite asistencia conversacional sin conexión ni envío de datos a la nube.
- Asistencia en tareas aritméticas y de análisis cuantitativo ligero: con 89,3 % en GSM8K y 73,3 % en MATH L1-4, sirve para cálculos de márgenes, descuentos o comparativas de precios con comprobación posterior, no para cálculo crítico sin revisión.
- Evaluación comparativa de personas configuradas: el repositorio permite reproducir la evaluación estándar de THOX (mismos elementos y semillas) para medir el efecto de perfiles de persona frente a los pesos base, lo que encaja en proyectos de investigación sobre configuración frente a entrenamiento.
- Punto de partida para ajuste o cuantización propia: al ser pesos abiertos Qwen3-8B bajo Apache-2.0 con empaquetado GGUF listo para llama.cpp, sirve de base reproducible para desarrollar variantes locales.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una ejecución de la evaluación estándar de THOX del 3 de diciembre de 2026 sobre el modelo Ollama, 150 elementos por conjunto, 146 prompts de llamada a funciones retenidos y 100 preguntas sin herramienta aplicable. El autor advierte que los conjuntos pequeños tienen un margen de ±4 puntos a 150 elementos y ±7 a 50, y que la columna base no está medida.

| Prueba | Base | Thox-Helix |
|---|---|---|
| GSM8K (precisión) | no medido | 89,3 % |
| MATH niveles 1-4 (precisión) | no medido | 73,3 % |
| ARC-Challenge (precisión) | no medido | 92,7 % |
| Tool calls: llamada nativa realizada | no medido | 100,0 % |
| Tool calls: coincidencia exacta | no medido | 52,7 % |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100,0 % |
| Tokens de respuesta, mediana en GSM8K | no medido | 1.032 |
| Tokens de respuesta, mediana en MATH | no medido | 1.826 |
| Tokens de respuesta, mediana en ARC | no medido | 525 |

Datos adicionales declarados en el repositorio: 9,14 tok/s en generación de texto largo medido el 31 de octubre de 2026 en CPU; huella de 6,68 GB; verificaciones de persona superadas ("Persona checks PASS"); pico de RAM de 6.781 MB en ThoxMini y ThoxClip. No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,2 GB para el fichero Q4_K_M y aproximadamente 6,8 GB de pico de memoria residente medido en inferencia (6.781 MB en dispositivos A733 con 12 GB de RAM).
- GPU recomendadas: no se indican en la card. Por tamaño del fichero, cualquier GPU con 8 GB o más de memoria puede ejecutarlo; el autor solo documenta despliegue en CPU/dispositivo (Allwinner A733).
- Cabe en GPU de consumo: sí, con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB) en Q4_K_M; no se han publicado mediciones en GPU en la información disponible.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-helix`, versiones probadas 0.40.17) y llama.cpp; el repositorio de Hugging Face contiene el empaquetado (Modelfile, manifiesto y Knowledge Pack), no los pesos.
- Latencia y rendimiento: 9,14 tok/s en texto largo medido en 2026-10-31 sobre CPU; no hay datos de GPU ni de tiempo a primer token.
- Dispositivos objetivo: ThoxMini (Allwinner A733, 12 GB) y ThoxClip (Allwinner A733 con XIAO ESP32-S3 Sense, 12 GB), ambos con contexto configurado de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Helix | 8.000 M (Qwen3-8B) | 8.192 en dispositivos THOX; nativo no detallado | GSM8K 89,3 %, MATH L1-4 73,3 %, ARC-C 92,7 %, tool calls exact 52,7 % | Apache-2.0 | Ollama y empaquetado en Hugging Face; repositorio de 0,0 GB |
| Qwen3-8B (base) | 8.000 M | no detallado en la información disponible | no medido en la evaluación de THOX | Apache-2.0 | Hugging Face, Ollama y otros |
| Thox-ai/thoxmeshgroup-federated-8b | 8.000 M | no detallado en la información disponible | mismos pesos y métricas (SHA256 idéntico) | Apache-2.0 | Ollama |
| Otras configuraciones de persona de THOX (10 restantes) | 8.000 M (base Qwen3-8B) | no detallado en la información disponible | no disponible | Apache-2.0 | no disponible |

La única alternativa comparable con datos en la información disponible es el propio Qwen3-8B como base y la variante federada de THOX, que comparte fichero de pesos.

## Limitaciones y advertencias

- No es un modelo entrenado: el autor declara que no ha ajustado los pesos. Cualquier mejora de comportamiento proviene del prompt de sistema, del Knowledge Pack y de los ajustes de generación, no del aprendizaje.
- Las métricas se midieron con el prompt de persona sustituido por un prompt plano, así que no miden el rendimiento real con el perfil de Helix activo.
- La coincidencia exacta en llamadas a herramientas es del 52,7 %: la tasa de coincidencia parcial es alta, pero conviene validar y sanear argumentos antes de ejecutar acciones.
- La evaluación de GSM8K, MATH y ARC-C usa 150 elementos por conjunto con un margen estimado de ±4 puntos; las diferencias pequeñas frente a otros modelos no son concluyentes.
- No hay datos del modelo base en la misma evaluación, por lo que no puede cuantificarse el efecto del empaquetado.
- La longitud mediana de respuesta es alta en razonamiento (1.032 tokens en GSM8K y 1.826 en MATH), lo que penaliza latencia y coste en producción.
- Sesgos: no se documentan sesgos conocidos, pero al tratarse de pesos sin modificar de Qwen3-8B y un perfil de persona sintética, arrastra los sesgos propios de la base y del rol financiero configurado.
- Riesgo de alucinación: la card indica que el modelo declina confirmar estados en vivo, pero hay que asumir alucinación en datos financieros no cubiertos por el Knowledge Pack; el 89,3 % en GSM8K deja un 10,7 % de respuestas incorrectas.
- Idioma: solo inglés. No hay soporte documentado de español.
- Repositorio de Hugging Face de 0,0 GB: no contiene los pesos; la inferencia depende de Ollama o de reconstruir el GGUF con el empaquetado.
- Los pesos son compartidos entre dos páginas (Thox-Helix y thoxmeshgroup-federated-8b); conviene verificar el SHA256 del fichero antes de desplegar.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones declaradas adicionales.
- Otros datos de uso en la información disponible: 0 descargas y 0 likes en Hugging Face; la adopción es inexistente, por lo que el soporte de la comunidad y la validación independiente son muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Helix
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-helix
- Variante con los mismos pesos: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Fichero de imagen de insignias: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-badges.png
- Diagrama de construcción y ejecución: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-stack.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/devices.svg
- Gráfica de precisión en razonamiento: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-accuracy.png
- Gráfica de llamada a funciones: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-tools.png
- Gráfica de longitud de respuesta: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-tokens.png

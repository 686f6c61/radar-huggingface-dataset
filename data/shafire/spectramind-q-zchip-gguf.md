# shafire/SpectraMind-Q-ZChip-GGUF

## Resumen

SpectraMind-Q-ZChip-GGUF es la exportación en formato GGUF del modelo SpectraMind-Q-ZChip (Fit 3), un ajuste fino de la arquitectura Qwen4 35B-A3B orientado a respuestas cortas en inglés, matemáticas, razonamiento lógico y simulación cuántica. Lo publica el usuario shafire bajo licencia Apache 2.0 y está pensado para ejecución local mediante llama.cpp y un entorno complementario llamado ZChip/ZMath.

El modelo parte de SpectraMind-Q y añade un entrenamiento de atención de bajo rango (rank-8) sobre diez bloques, junto con escalas de salida aprendidas a partir de circuitos simulados de tres qubits. Según la model card, en una comparativa emparejada respondió correctamente 152 de 200 preguntas frente a las 142 de su modelo padre, y mejoró de 27/80 a 36/80 en tres paneles adicionales de matemáticas y lógica con puntuación exacta.

La relevancia de esta ficha radica en que es un ejemplo de ajuste fino sobre un modelo MoE grande (Qwen4 35B-A3B) distribuito como GGUF cuantizado de 30,13 GB, con instrucciones muy concretas de despliegue en Windows x64 y verificaciones de integridad de pesos. No obstante, el repositorio presenta 0 descargas y 0 likes en la fecha de creación, y la información publicada sobre benchmarks es limitada y de ámbito experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4 35B-A3B, con ajuste de atención de bajo rango (rank-8) en diez bloques |
| Parametros totales | 35B (según la denominación de la arquitectura base Qwen4 35B-A3B; no verificado en el repositorio) |
| Parametros activos | A3B, es decir, 3B activos (según la denominación de la arquitectura base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ3_S (recetas mixtas); las 40 matrices de atención entrenadas se mantienen en FP16 y los 8.192 valores de escala finales en FP32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama-cpp), compatible con endpoints; tamaño del repo 30,2 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4 35B-A3B, una arquitectura de mezcla de expertos. El ajuste Fit 3 entrenó 1.720.320 parámetros de atención de bajo rango distribuidos en diez bloques, con 1.016 ejemplos de entrenamiento, utilizando dos GPU Tesla T4 en Kaggle. En un paso separado se aprendieron 6.144 ángulos en 1.024 grupos simulados de tres qubits; ZMath reprodujo de forma independiente los valores de escala finales. La model card indica que el GGUF conserva ocho expertos activos, aunque el programa complementario para Windows usa cuatro y un presupuesto corto de razonamiento interno.

La cuantización UD-IQ3_S combina recetas mixtas: las 40 matrices de atención entrenadas permanecen en FP16 y los 8.192 valores de escala finales en FP32, mientras que el resto de pesos se comprime con su propia receta. El autor advierte de que una receta de compresión distinta puede cambiar tanto la salida como la velocidad. En la model card se indica que la mejora de puntuación proviene de la actualización de atención: las escalas del ZChip cambiaron dos respuestas sin modificar sus calificaciones.

## Capacidades

- Generación de texto en inglés para respuestas cortas y preguntas directas.
- Razonamiento lógico y matemático elemental, con evaluación exacta en paneles reducidos.
- Simulación de circuitos cuánticos de tres qubits como parte del proceso de ajuste de escalas.
- Cálculos enteros acotados y divisiones exactas mediante el complemento ZMath (no integrado en el GGUF).
- Ejecución local sin API ni dependencias de Python en el entorno Windows proporcionado.
- Conversación de un solo intercambio: cada pregunta comienza con una conversación vacía según la documentación.
- Soporte de lectura mediante cualquier runtime GGUF actual con soporte para la arquitectura MoE de Qwen4 y su plantilla de chat.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento en múltiples pasos.

## Casos de uso

- Pruebas locales de matemáticas básicas: el binario ZChip resuelve operaciones como `38 * 57` con ZMath antes de cargar el modelo, útil para validar la instalación y obtener resultados exactos en operaciones acotadas.
- Asistente de preguntas cortas en escritorio: el modelo responde preguntas simples en inglés con ejecución totalmente local una vez descargado el GGUF de 30,13 GB.
- Evaluación de ajustes finos de bajo rango: investigadores pueden reproducir las comparativas de 200 preguntas emparejadas entre SpectraMind-Q y Fit 3 para medir el efecto del entrenamiento de atención rank-8.
- Experimentos de simulación cuántica didáctica: las escalas aprendidas a partir de circuitos de tres qubits permiten estudiar cómo se incorporan señales físicas al ajuste de un modelo MoE.
- Despliegue en Windows sin infraestructura de nube: el ZIP portable de ZChip evita instalar Python o claves de API, adecuado para entornos aislados.
- Verificación de integridad de pesos en producción: el programa compara las escalas entrenadas y las matrices antes de mostrar respuestas, útil para auditar despliegues con requisitos de integridad de artefactos.
- Integración en pipelines GGUF existentes: cualquier runtime compatible con Qwen4 MoE y su plantilla de chat puede cargar el archivo, aunque sin las comprobaciones en vivo de ZChip.

## Benchmarks y rendimiento

| Comparativa emparejada en vivo | Correctas / 200 | Matemáticas / 40 | Lógica / 40 |
|---|---:|---:|---:|
| SpectraMind-Q | 142 | 17 | 29 |
| Fit 3 atención sola | 152 | 20 | 33 |
| Fit 3 atención con escalas ZChip | 152 | 20 | 33 |

| Panel adicional (puntuación exacta) | SpectraMind-Q | Fit 3 |
|---|---:|---:|
| Matemáticas / 40 | 6 | 11 |
| Lógica / 40 | 21 | 25 |
| Total / 80 | 27 | 36 |

| Rendimiento en GeForce RTX 3050 | Valor |
|---|---:|
| Throughput con ocho expertos activos | 7,11 tokens/s |
| Throughput con cuatro expertos activos | 11,16 tokens/s |

El autor señala que la versión original archivada obtuvo 146/200 con una disposición de GPU distinta. Las mediciones de throughput se realizaron sobre seis prompts con historiales de tokens fijos, excluyen las comprobaciones de arranque y no predicen el tiempo de respuesta completo de la aplicación. En una prueba de transferencia más difícil, ambas versiones fallaron todos los totales de coste de empaquetado.

## Requisitos de hardware

- Tamaño del archivo GGUF: 30,13 GB (GB decimales), que excluye memoria de trabajo, contexto y búferes de inferencia.
- VRAM estimada: no disponible de forma explícita; por el tamaño del archivo y los pesos en FP16/FP32 conservados, se requiere memoria suficiente para alojar el modelo cuantizado más los búferes de contexto.
- GPU utilizadas en entrenamiento: dos Tesla T4 en Kaggle.
- GPU de referencia para throughput: GeForce RTX 3050, con 7,11 tokens/s (ocho expertos activos) y 11,16 tokens/s (cuatro expertos activos).
- Compatibilidad con GPU de consumo: sí, la RTX 3050 es una GPU de consumo; no se especifican otros modelos probados.
- Opciones de despliegue: llama.cpp/GGUF, el binario ZChip para Windows x64 (portable, sin Python), y cualquier runtime GGUF actual con soporte de la arquitectura MoE de Qwen4 y su plantilla de chat.
- Latencia y throughput: solo los valores de la RTX 3050 indicados arriba; no se publican latencias de extremo a extremo.
- Espacio en disco: además de los 30,13 GB del archivo, se debe reservar espacio para el sistema operativo, el contexto y los búferes de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind-Q-ZChip-GGUF (Fit 3) | 35B totales / 3B activos (según Qwen4 35B-A3B) | no disponible | 152/200 en comparativa emparejada; 36/80 en paneles de matemáticas y lógica | Apache 2.0 | GGUF en Hugging Face, 30,13 GB |
| SpectraMind-Q | no disponible | no disponible | 142/200; 27/80 | no disponible | modelo base en Hugging Face |
| Qwen4 35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |

No se dispone de datos de benchmarks de Qwen4 35B-A3B en la información proporcionada, por lo que la comparación de rendimiento con el modelo base de arquitectura no puede establecerse.

## Limitaciones y advertencias

- Los benchmarks publicados proceden de preguntas cortas en inglés reutilizadas durante el desarrollo, con un presupuesto de respuesta de 24 tokens y sin herramientas en la comparación principal; no representan el rendimiento de todos los archivos exportados ni del programa portable.
- El modelo falló todos los totales de coste de empaquetado en la prueba de transferencia más difícil, lo que indica una limitación en razonamiento aritmético compuesto.
- ZMath solo resuelve cálculos enteros acotados y divisiones exactas; no puede resolver problemas verbales arbitrarios.
- Las comprobaciones de integridad del programa ZChip cubren pesos concretos, pero no verifican la veracidad de las respuestas.
- Cada pregunta comienza con una conversación vacía, lo que limita el uso conversacional multi-turno.
- El modelo solo declara soporte de inglés.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el alcance del recuento de parámetros figura como no verificado.
- Una receta de compresión distinta puede alterar tanto las salidas como la velocidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda verificar de forma independiente las respuestas importantes.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF
- Modelo base: https://huggingface.co/shafire/SpectraMind-Q
- Arquitectura base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Descarga del GGUF UD-IQ3_S: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/resolve/main/SpectraMind-Q-ZChip-Fit3-UD-IQ3_S.gguf?download=true
- ZIP portable para Windows x64: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/resolve/main/ZChip-Windows-x64.zip?download=true
- Artículo de investigación (PDF): https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/paper.pdf
- Texto accesible del artículo: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/paper.md
- Sumas de comprobación: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/SHA256SUMS
- Manifiesto de verificación: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/verification-manifest.json
- Perfil ORCID del autor: https://orcid.org/0009-0003-3420-7544
- TalkToAI: https://talktoai.org/
- Repositorio ZChip: https://github.com/ResearchForumOnline/ZChip
- Repositorio ZMath Code: https://github.com/ResearchForumOnline/ZMath-Code

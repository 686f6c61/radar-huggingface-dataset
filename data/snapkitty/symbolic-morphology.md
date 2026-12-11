# Snapkitty/symbolic-morphology

## Resumen

Symbolic Morphology Engine es un proyecto de aprendizaje simbólico desarrollado por Snapkitty que aprende morfología verbal latina a partir de secuencias crudas de caracteres, sin utilizar ningún framework de machine learning. El sistema mapea formas verbales latinas como `AMO`, `AMABAT` o `REGUNT` a vectores booleanos de rasgos gramaticales que codifican persona, número, tiempo, modo, voz y clase de conjugación. No se trata de un modelo de lenguaje generativo al uso, sino de un experimento de ingeniería que implementa una red neuronal completa desde primitivas matemáticas, con derivadas calculadas a mano mediante la regla de la cadena y operaciones aritméticas implementadas desde cero.

El proyecto destaca por su enfoque pedagógico y de verificación: proporciona seis implementaciones independientes del mismo motor en Rust, C#, F#, Python (aritmética de coma flotante) y Python (simulación a nivel de puertas NAND), todas sin dependencias externas más allá de la biblioteca estándar de cada lenguaje. El autor ha publicado una verificación independiente que confirma que las cifras de precisión y pérdida coinciden entre las implementaciones de Rust y Python.

Es relevante ahora como referencia para quienes investigan alternativas a los frameworks convencionales, para la docencia de fundamentos de redes neuronales y para estudiar la convergencia de representaciones continuas hacia representaciones booleanas en tareas de morfología computacional. No es un modelo preentrenado ni un artefacto de inferencia listo para producción: es un repositorio de código con pesos entrenados sobre un corpus cerrado de verbos latinos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con embeddings de caracteres, mean pooling, capa oculta con tanh y salida sigmoide; sin framework de ML |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de longitud variable por palabra; corpus de verbos latinos) |
| Tipos de cuantización | no disponible (no se distribuyen pesos cuantizados) |
| Idiomas soportados | latín (la), inglés (en) para documentación |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (código fuente y artefactos del repositorio; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura sigue una separación estricta en tres capas: observación, aprendizaje y simbólica. En la capa de observación, cada palabra latina se convierte en un array de caracteres y luego en índices enteros (por ejemplo, `AMO` se convierte en `[65, 77, 79]`). En la capa de aprendizaje, cada carácter se proyecta a un embedding aprendible de 16 dimensiones, se aplica mean pooling sobre la secuencia para obtener un vector de 16 dimensiones, se pasa por una capa oculta con activación tanh y finalmente por una capa de salida con sigmoide que produce valores continuos en [0, 1]. En la capa simbólica, esos valores se umbralizan a 0,5 para obtener predicciones booleanas de rasgos gramaticales.

El entrenamiento utiliza entropía cruzada binaria contra objetivos conocidos y retropropagación calculada a mano mediante la regla de la cadena, con actualización de parámetros por descenso de gradiente. No se emplean autodiferenciación, PyTorch, TensorFlow ni scikit-learn. El corpus de entrenamiento es un conjunto cerrado de formas verbales latinas; el autor reporta 96/96 aciertos en entrenamiento y un 83,2 % en ejemplos no vistos, con una pérdida final de 9,1009e-5 tanto en Rust como en Python. La variante NAND alcanza un 83,8 % en ejemplos no vistos. La innovación técnica principal es la implementación del mismo motor en seis runtimes, incluida una simulación a nivel de puertas NAND, lo que permite comparar paradigmas de programación y verificar la reproducibilidad de los resultados.

## Capacidades

- Clasificación morfológica de formas verbales latinas: identifica persona, número, tiempo, modo, voz y clase de conjugación a partir de secuencias de caracteres.
- Aprendizaje desde cero sin reglas codificadas a mano: descubre patrones posicionales, raíces y sufijos mediante optimización por gradiente.
- Convergencia hacia representaciones booleanas: las salidas continuas se umbralizan para producir rasgos gramaticales discretos.
- Ejecución multiplataforma en Rust, C#, F#, Python (coma flotante) y Python (simulación NAND), sin dependencias externas.
- Verificación independiente de resultados entre implementaciones (Rust y Python coinciden en precisión y pérdida).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multilingües más allá del latín como dominio de entrada y el inglés en la documentación.
- No incluye modo de pensamiento, visión, audio ni decodificación especulativa.

## Casos de uso

- Docencia de fundamentos de redes neuronales: el código permite a estudiantes seguir cada derivada y cada operación aritmética desde las primitivas, sin cajas negras de frameworks, para comprender retropropagación y descenso de gradiente en un caso concreto.
- Investigación en morfología computacional: sirve como banco de pruebas para estudiar cómo un modelo simbólico adquiere paradigmas flexivos latinos y generaliza a formas no vistas con un 83,2 % de acierto.
- Verificación de reproducibilidad en ingeniería de ML: las seis implementaciones permiten comprobar que el mismo algoritmo produce cifras idénticas en distintos lenguajes, útil para auditar pipelines de entrenamiento.
- Estudio de convergencia continuo-a-booleano: investigadores interesados en representaciones discretas pueden analizar cómo las salidas sigmoides se saturan hacia 0 y 1 durante el entrenamiento.
- Enseñanza de programación comparada: el mismo motor en Rust, C#, F#, Python y NAND permite comparar paradigmas (sistemas, funcional, imperativo, scripting, puertas lógicas) con un caso de estudio único.
- Prototipado de etiquetadores morfológicos para corpus latinos pequeños: con un corpus cerrado y sin dependencias, puede integrarse en scripts de anotación lingüística para textos latinos acotados.
- Referencia para implementaciones sin framework en entornos restringidos: útil cuando no se permite instalar PyTorch o TensorFlow y se necesita un clasificador entrenable con solo la biblioteca estándar.

## Benchmarks y rendimiento

| Métrica | Rust | Python (float) | Python (NAND) |
|---|---|---|---|
| Precisión en entrenamiento | 96/96 | 96/96 | no disponible |
| Precisión en ejemplos no vistos | 83,2 % | 83,2 % | 83,8 % |
| Pérdida final | 9,1009e-5 | 9,1009e-5 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM generativo sino un clasificador morfológico específico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un clasificador pequeño que se ejecuta en CPU sin GPU.
- GPU recomendadas: no aplica; no se requiere GPU para ninguna de las implementaciones.
- Cabe en cualquier ordenador de consumo: el entrenamiento y la inferencia se ejecutan en CPU con la biblioteca estándar de cada lenguaje.
- Opciones de despliegue: ejecución directa de los binarios o scripts de Rust, C#, F#, Python y la simulación NAND; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el corpus es reducido y el modelo es de pequeña escala.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbolic Morphology Engine | Clasificador morfológico simbólico | no disponible | no aplica | AGPL-3.0 | Hugging Face y GitHub |
| Modelos de morfología latina basados en reglas (p. ej., analizadores flexivos) | Basados en reglas | no aplica | no aplica | variable | variable |
| LLMs multilingües pequeños para latín | Generativos | miles de millones | miles de tokens | variable | Hugging Face |

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica morfología verbal latina sobre un corpus cerrado; no generaliza a otras lenguas ni a otras categorías gramaticales.
- No es un modelo generativo: no produce texto, no responde preguntas y no soporta conversación.
- Riesgo de sobreajuste al corpus de entrenamiento: el 83,2 % en ejemplos no vistos indica que una parte de las formas queda mal clasificada.
- La licencia AGPL-3.0 impone obligaciones de copyleft fuerte: el uso comercial en servicios en red requiere liberar el código fuente derivado.
- Sin cuantizaciones ni pesos en formatos estándar (safetensors, GGUF): la integración en pipelines convencionales de inferencia no es directa.
- Documentación y comentarios mayoritariamente en inglés; el soporte de latín se limita a las formas del corpus.
- No hay datos publicados sobre sesgos, latencia en producción ni comportamiento fuera de distribución.
- El proyecto tiene cero descargas y cero likes en Hugging Face en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/symbolic-morphology
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/symbolic-morphology
- Verificación independiente: https://huggingface.co/Snapkitty/symbolic-morphology/blob/main/VERIFICATION.md
- Discusiones: https://huggingface.co/Snapkitty/symbolic-morphology/discussions/new
- Colección de lanzamientos: https://huggingface.co/collections/Snapkitty/flagship-releases-october-2026-6acd83199105403d2fc0a4f2

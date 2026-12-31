# prabanta-dev/K2-Horizon-MoVA-36B-A4B-JNS

## Resumen

K2-Horizon-MoVA-36B-A4B-JNS es una conversión al formato JNS del modelo IFM/K2-Horizon-MoVA-36B-A4B, un transformer de mezcla de expertos (MoE) desarrollado por IFM y empaquetado por prabanta-dev para su uso con Janas-LLM, el motor de inferencia en C del proyecto Janas, orientado a equipos de consumo con o sin GPU. La conversión no reentrena ni poda: toma el GGUF Q4_K_M publicado por IFM y lo reescribe en el orden de lectura que espera Janas-LLM, manteniendo los metadatos y la licencia Apache 2.0.

El interés práctico de esta ficha reside en que JNS es un formato propietario de Janas-LLM: el archivo solo puede abrirse con ese motor, no con llama.cpp, vLLM ni Ollama. El autor documenta una verificación de equivalencia numérica frente a llama.cpp sobre el mismo GGUF: los tokens más probables coinciden en 288 de 300 posiciones con decodificación token a token en CPU, en 244 de 256 en bloques de 64 y en 249 de 256 con el pase completo de GPU, medido en un Intel Core Ultra 9 185H con Arc GPU y AI Boost NPU.

El modelo base es un MoE de 36B parámetros totales con 4B activos, con 100 expertos por capa (8 por token) más uno compartido, y enrutado adicional de valores de atención entre 64 expertos de valor (4 por token) en 45 de sus 48 capas. Su relevancia radica en el diseño para inferencia local en CPU y memoria no dedicada, con los expertos de feed-forward leídos del disco y las matrices de atención y los expertos de valor residentes en memoria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutado de valores de atención (Mixture of Value Experts); 3 capas densas + 45 capas MoE de 100 expertos (8 activos) más 1 compartido, y 64 expertos de valor con 4 activos por token |
| Parametros totales | 36B (según el identificador del modelo; no se detalla el desglose) |
| Parametros activos | 4B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el archivo JNS deriva de esa cuantización |
| Idiomas soportados | No disponibles en la model card; la verificación del tokenizador menciona texto en nueve escrituras, emoji y marcas combinantes |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); 1 archivo `k2-horizon-mova-36b-a4b-q4km.jns` de 22,37 GB |

## Arquitectura y entrenamiento

La arquitectura `k2-horizon` consta de 3 capas densas iniciales seguidas de 45 capas de mezcla de expertos con 100 expertos por capa, de los que cada token selecciona 8, además de un experto compartido. En esas mismas 45 capas se aplica un segundo mecanismo de enrutado sobre los valores de la atención: 64 expertos de valor con 4 activos por token. Janas-LLM explota esta estructura manteniendo en disco los expertos de feed-forward y leyendo por demanda solo los que necesita cada texto, mientras que las matrices de atención y los expertos de valor permanecen residentes en memoria.

No se han publicado en la información disponible datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si se emplearon técnicas como RLHF o DPO. El modelo base incluye plantilla de chat propia compatible con Jinja2 y soporte de razonamiento en tres niveles (alto, medio, bajo) o desactivado, y de llamada a herramientas en notación propia del modelo. Conviene señalar que el modelo estaba entrenado y la conversión a JNS se realizó con la herramienta `gguf2jns` de Janas-LLM sin modificar los pesos.

## Capacidades

- Generación de texto en modo conversacional mediante plantilla de chat propia, con soporte de roles y multi-turno.
- Razonamiento configurable en tres niveles (alto, medio, bajo) o desactivado, implementado con etiquetas think en el flujo de generación.
- Llamada a herramientas (tool calling) en la notación propia del modelo, con parseo en Janas-LLM.
- Ejecución por capas de atención con enrutado de valores, lo que permite inferencia con los expertos de feed-forward en disco.
- Inferencia en CPU, GPU con productos parciales y NPU (48 de 48 capas en FP16), según las verificaciones del autor.
- Soporte de múltiples escrituras en el tokenizador, verificado contra llama.cpp en nueve escrituras, emoji, rayas de espacios y marcas combinantes.

## Casos de uso

- Inferencia local en portátiles sin GPU dedicada: el enrutado MoE con expertos leídos de disco permite ejecutar un modelo de 36B totales con 4B activos en un Intel Core Ultra 9 185H, con 22,37 GB de pesos Q4_K_M accesibles por memoria no dedicada.
- Despliegue en mini-PC o equipos con NPU (como AI Boost): el autor verificó que las 48 capas completas en FP16 sobre NPU coinciden con llama.cpp en 249 de 256 posiciones por bloques de 64 tokens, lo que abre la puerta a pipelines de texto en dispositivos de bajo consumo.
- Prototipado de asistentes con razonamiento configurable: los tres niveles de razonamiento (alto, medio, bajo) permiten ajustar el coste de generación al escenario sin cambiar de modelo.
- Agentes con llamada a herramientas: el soporte de tool calling en notación propia permite construir flujos multi-paso en los que el modelo invoca funciones y consumen su salida, siempre que el cliente use Janas-LLM.
- Evaluación y benchmarking de motores de inferencia: el archivo sirve como caso de prueba de fidelidad numérica frente a llama.cpp usando el mismo GGUF de IFM y la herramienta `llm_eval`.
- Generación de texto en entornos sin CUDA: la versión en C de Janas-LLM compila para CPU, lo que permite desplegar el modelo en servidores Linux sin aceleradores dedicados.
- Flujos de conversión GGUF a formato propio: el repositorio documenta el pipeline `gguf2jns` y puede usarse como referencia para reproducir conversiones de otros modelos de la familia K2-Horizon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí proporciona medidas de fidelidad numérica frente a llama.cpp, que no son benchmarks de capacidad sino comprobaciones de coincidencia de tokens más probables:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Coincidencia con llama.cpp |
|---|---:|
| CPU, token a token | 288 de 300 |
| CPU, bloques de 64 | 244 de 256 |
| GPU con productos parciales, bloques de 64 | 243 de 256 |
| GPU, pase completo, bloques de 64 | 249 de 256 |
| GPU, pase completo, token a token | 289 de 300 |
| GPU como tarjeta con memoria propia, token a token | 291 de 300 |
| NPU, 48 de 48 capas completas (FP16), bloques de 64 | 249 de 256 |
| GPU + NPU combinadas, bloques de 64 | 247 de 256 |

Las diferencias se atribuyen a empates de logits: en 67 de las 300 posiciones los dos tokens más probables difieren en menos de 0,6 de logit, y en todas las posiciones discrepantes la diferencia no supera 0,37. El tokenizador coincide en 595 de 595 tokens con llama.cpp, y la plantilla de chat coincide con la renderización de Jinja2 en 36 de 36 conversaciones.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 22,37 GB; al mantener los expertos de feed-forward en disco y solo las matrices de atención y los expertos de valor en memoria, el pico de memoria es inferior al tamaño del modelo, aunque la cifra exacta no está publicada.
- GPU recomendadas: el autor verificó en un Intel Core Ultra 9 185H con Arc GPU y AI Boost NPU; no se han publicado requisitos para A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: el diseño de lector de expertos desde disco está pensado para hardware sin memoria dedicada suficiente; no se documenta cuántos GB de VRAM requiere.
- Opciones de despliegue: exclusivamente Janas-LLM (`prabanta-dev/janas`, compilado en C) leyendo archivos JNS. No es compatible con llama.cpp, Ollama, vLLM ni TGI, y requiere la rama `develop` del motor o una versión posterior a la del 28 de diciembre de 2026.
- Latencia y throughput: no se publicaron medidas de velocidad del autor ("no speed figures were measured for this model yet").

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B-JNS (este) | 36B | 4B | No disponible | Apache 2.0 | JNS, solo Janas-LLM |
| IFM/K2-Horizon-MoVA-36B-A4B | 36B | 4B | No disponible | Apache 2.0 | Hugging Face, pesos originales |
| IFM/K2-Horizon-MoVA-36B-A4B-GGUF | 36B | 4B | No disponible | Apache 2.0 | GGUF Q4_K_M, consumible por llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que no hay en la información disponible datos sobre alternativas de la misma categoría (MoE de ~36B con ~4B activos). Las tres versiones comparten arquitectura y licencia; la diferencia es el formato de pesos y el motor de ejecución compatible.

## Limitaciones y advertencias

- Formato propietario: los archivos JNS solo los lee Janas-LLM. No son compatibles con llama.cpp, Ollama, vLLM ni otras herramientas estándar, lo que restringe la portabilidad.
- Requiere la rama `develop` de Janas: la versión publicada de Janas y Brebus (28 de diciembre de 2026) o anteriores no soporta la arquitectura `k2-horizon`, por lo que el modelo no se carga hasta la siguiente release o usando una build de la rama de desarrollo.
- No se han publicado benchmarks de capacidad (MMLU, HumanEval, GSM8K) ni pruebas de calidad de generación; solo se documenta la fidelidad numérica frente a llama.cpp.
- Las comprobaciones se hicieron sobre conversaciones generadas por el propio modelo (K2-Horizon-3.7B) y con un único tipo de hardware Intel; no consta validación en otras plataformas.
- No hay información sobre sesgos del modelo, datos de entrenamiento, riesgo de alucinación ni idiomas soportados más allá de las pruebas del tokenizador.
- La longitud de contexto no está documentada, lo que impide planificar casos de uso con ventanas largas.
- No se publicaron medidas de latencia o throughput; la afirmación de idoneidad para CPU y NPU se apoya en coincidencia de tokens, no en velocidad.
- Licencia Apache 2.0 del modelo base y del archivo JNS; el motor Janas es GPL-3.0-or-later y, según el autor, su licencia no se contagia a los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/K2-Horizon-MoVA-36B-A4B-JNS
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- GGUF de origen: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF
- Repositorio Janas-LLM: https://github.com/prabanta-dev/janas
- Rama `develop` requerida: https://github.com/prabanta-dev/janas/tree/develop
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

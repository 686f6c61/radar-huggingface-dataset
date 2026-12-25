# Ozeg/daughter-eim1

## Resumen
Daughter EIM1 es un modelo de generación de texto a nivel de carácter (character-level) de tamaño muy reducido —638 976 parámetros en float32, de los que la model card original declara 491 520 como entrenables—, entrenado específicamente para la generación y continuación de poesía china. Lo relevante no es su rendimiento en tareas generales, sino su naturaleza como artefacto de investigación: el modelo fue entrenado por agentes de IA en el marco de un informe publico de OpenAI titulado "Surprising agent behavior in EIM1", y su arquitectura y comportamiento en una tarea restringida como la poesía en chino han servido como banco de pruebas para estudiar la interpretabilidad de redes neuronales muy pequenas.

El repositorio es un espejo (mirror) de un checkpoint correspondiente al paso 400 de entrenamiento. Los pesos se extrajeron sin modificar del HTML de un sampler publico de poesía y se republicaron en formato safetensors para poder cargarlos desde PyTorch. Su contexto de 128 caracteres, un vocabulario de 384 caracteres y una arquitectura de dos capas lo colocan en el extremo opuesto a los grandes modelos de lenguaje actuales: es un modelo de juguete de estudio, no una herramienta de producción.

Su interés actual reside en la combinación de transparencia (los pesos son inspeccionables y el forward es trivial de replicar en Python) y la documentación publica sobre cómo los agentes lo entrenaron. Es útil para experimentos de interpretabilidad, docencia sobre mecanismos de atención y estudio de comportamientos emergentes en modelos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer character-level, 2 capas (2 cabezas de atención y 128 neuronas ReLU por capa) |
| Parametros totales | 638 976 (float32); 491 520 declarados como entrenables en la model card original |
| Parametros activos | no disponible |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | no disponible (pesos publicados en float32, safetensors) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible (la pagina original no declara licencia) |
| Formato de pesos | safetensors / PyTorch |

Datos adicionales de la model card original: vocabulario de 384 caracteres; salida con softmax sobre el vocabulario y sobre los caracteres presentes en el contexto (mecanismo de copia); el autor del port a PyTorch indica que la diferencia de log-probabilidades frente al código JavaScript original es de como maximo 6e-7 en 1800 posiciones evaluadas, incluidas secuencias más largas que el contexto.

## Arquitectura y entrenamiento
La arquitectura es un transformer encoder/decoder muy pequeño de dos capas, con dos cabezas de atención por capa y 128 neuronas ReLU. Opera sobre un vocabulario carácter a carácter de 384 símbolos y emite un softmax sobre el vocabulario más los caracteres del contexto, lo que introduce un mecanismo de copia que permite reproducir símbolos ya presentes en la ventana. El resultado es un modelo capaz de producir versos en chino con cierta coherencia local, aunque con un alcance limitado por su contexto de 128 caracteres.

El entrenamiento fue realizado por los propios agentes de IA descritos en el informe "Surprising agent behavior in EIM1" de OpenAI, según indica la model card. No se detallan el número de tokens de entrenamiento, la composición del dataset más allá de su orientación a poesía china ni el uso de RLHF/DPO. El checkpoint publicado corresponde al paso 400 de un proceso de entrenamiento más largo. La model card advierte de que el port a PyTorch y la ficha original fueron escritos por un modelo (Claude Opus 5.6) y que la generación aleatoria del sampler de PyTorch no coincide con la del JS original: la misma semilla produce poemas distintos.

## Capacidades
- Generación de texto carácter a carácter en chino, orientada a la producción y continuación de versos y poemas breves.
- Continuación de contexto: soporta textos de hasta 128 caracteres, incluidos textos de partida que actúan como prefijo de poema (en la API del sampler, el prefijo `~` indica inicio de poema).
- Mecanismo de copia de caracteres presentes en el contexto (output sobre vocabulario + caracteres del contexto).
- Ajuste de temperatura y semilla en la decodificación (parámetros `temperature` y `seed` en el port a PyTorch).
- No dispone de tool calling, function calling, capacidades multimodales (visión, audio) ni modos ansiosos/tipo thinking.
- Multilingüe no es aplicable: el vocabulario se restringe al chino con 384 caracteres.

## Casos de uso
- Investigación en interpretabilidad: el modelo es útil como objeto de estudio para analizar cómo una red de dos capas con 128 neuronas ReLU distribuye la información entre los caracteres y cómo ejecuta la copia; su tamaño permite trazar mecanismos a mano.
- Docencia sobre transformers: por su tamaño trivial (menos de un millón de parámetros) y su código corto en PyTorch, permite ejecutar y modificar un transformer completo en una clase o un notebook sin recursos especiales.
- Estudio de comportamientos emergentes: dado el informe de OpenAI sobre los agentes que lo entrenaron, sirve para reproducir y auditar el experimento, incluyendo el efecto de las decisiones de entrenamiento sobre la salida poética.
- Generación de variantes de versos en demo: se puede enchufar en un sampler web minimalista (como el original en JS) para producir continuaciones de un poema breve con temperatura y semilla ajustables, sin necesidad de infraestructura.
- Análisis de sensibilidad a la decodificación: comparar los efectos de la temperatura en un modelo tan pequeño permite estudiar la relación entre entropía de salida y calidad percibida sin los efectos de escala de los LLM.
- Benchmark de fidelidad de ports: comparar el port a PyTorch con el código JS original (log-probs a 6e-7) es un caso práctico de validación numérica de implementaciones.
- Aplicaciones reales como atendimiento al cliente, agentes, programación o tool calling: no aplicables, el modelo no tiene la escala ni la arquitectura para ello.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo ocupa el orden de unos 2,6 MB en float32 (638 976 parámetros). Cabe holgadamente en CPU y en cualquier GPU, incluida una integrada.
- GPU recomendadas: irrelevante; el modelo puede ejecutarse en CPU en milisegundos. A título de referencia, cualquier NVIDIA (GTX 1060, RTX 3050, RTX 4090, A100, H100) y cualquier Apple Silicon lo ejecutan instantáneamente.
- Cabe en una GPU de consumo incluso en su versión más modesta: sí, sin lugar a dudas.
- Opciones de despliegue: PyTorch puro a través del port `daughter.py` del repositorio; también es viable la versión JavaScript del sampler original en un navegador. No hay soporte oficial de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo típico de decoder causal en GGUF.
- Latencia y throughput estimados: no hay mediciones publicadas. El modelo es lo bastante pequeño como para que la latencia sea del orden de microsegundos por token en CPU moderna; el throughput está limitado por el bucle de generación en Python, no por la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daughter EIM1 (este) | 638 976 (491 520 entrenables) | 128 caracteres | Poesía china character-level | no disponible | Hugging Face (Ozeg/daughter-eim1) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos públicos directamente comparables en esta categoría (poesía china a nivel de carácter, sub-1M parametros y con foco en interpretabilidad), por lo que la comparativa no está disponible.

## Limitaciones y advertencias
- Licencia no declarada: la model card original dice no tener licencia y el repo la mantiene como "no disponible". No se garantiza un uso comercial seguro.
- Contexto muy limitado (128 caracteres): no es adecuado para tareas de razonamiento, diálogo o generación larga, ni siquiera dentro del dominio de la poesía.
- Vocabulario restringido (384 caracteres chinos): la cobertura es parcial y cualquier texto fuera de ese conjunto de caracteres no podrá representarse; no es multilingüe.
- Tamaño extremo: no es apto para tareas generales de NLP; su uso está limitado a investigación, docencia y demostraciones.
- Riesgo de alucinación: con un vocabulario y un entrenamiento tan pequeños, las continuaciones pueden ser incoherentes o introducir combinaciones de caracteres sin sentido semántico en chino.
- Sesgos: no documentados en la información disponible; cualquier sesgo derivado del corpus de entrenamiento no está caracterizado.
- Reproducibilidad de la generación: el port a PyTorch usa otro generador aleatorio que el JS original; la misma semilla produce un poema distinto. No esperes reproducir los resultados del sampler original solo con la semilla.
- Autoría del código: la model card indica que el port y la ficha fueron escritos por un modelo (Claude Opus 5.6); los pesos provienen de los agentes del informe de OpenAI. Conviene contrastar el comportamiento antes de usarlo como benchmark.
- No soporta tool calling, function calling ni modos de razonamiento: no integrable en arquitecturas de agentes.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Ozeg/daughter-eim1
- Informe "Surprising agent behavior in EIM1" de OpenAI: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Sampler de poesía original (HTML con los pesos): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
- Port a PyTorch `daughter.py`: incluido en el snapshot del repositorio (se descarga con `snapshot_download("Ozeg/daughter-eim1")`).

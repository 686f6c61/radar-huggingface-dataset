# Thox-ai/ThoxEdge-RustCoder-0.5B

## Resumen

ThoxEdge-RustCoder-0.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-0.5B-Instruct desarrollado por THOX.ai, orientado a la completación de código en Rust y pensado para ejecutarse en dispositivos de borde (on-device) de su propia línea de hardware ThoxEdge. Se trata de un modelo transformer denso de aproximadamente 494 millones de parámetros, entrenado mediante un LoRA de rango 32 fusionado en los pesos base sobre un corpus público de 74.606 ejemplos filtrados de código Rust con licencia Apache-2.0.

El modelo ocupa el escalón más bajo de la infraestructura ThoxRoute y su propósito declarado es ofrecer completación de Rust barata en local, no competir con modelos de código de mayor tamaño. La model card es explícita al respecto: el autor lo describe como un modelo de 0,5B que "no es un buen programador de Rust", y presenta sus métricas como una medición diferencial con el mismo arnés de evaluación, no como un resultado absoluto.

Su relevancia actual radica en el ecosistema de despliegue: se distribuye tanto en safetensors como en GGUF (Q8_0 de 532 MB), está publicado en Ollama y está validado sobre placas Allwinner A733 con 4 y 12 GB de RAM, lo que lo sitúa en el segmento de inferencia local de muy bajo consumo. La licencia Apache-2.0 y el origen en Qwen2.5 lo hacen reutilizable comercialmente sin fricción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2, familia Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en ThoxAir (4 GB); 32.768 tokens en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | Q8_0 (GGUF); safetensors en precision completa |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (988 MB) y GGUF Q8_0 (532 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer denso con atención causal estándar de la familia Qwen2. El ajuste se realizó mediante LoRA de rango 32 sobre 74.606 ejemplos filtrados de un corpus público de código Rust con licencia Apache-2.0, y los adaptadores se fusionaron posteriormente en los pesos base, de modo que el artefacto distribuido es un modelo denso convencional sin adaptadores separados. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

Un detalle técnico relevante para el despliegue es que una proporción considerable de los parámetros reside en la matriz de embeddings, que no se cuantiza de forma tan agresiva como el resto de capas. Por eso la escalera de cuantizaciones GGUF del modelo abarca solo unos 260 MB de rango y el autor advierte que no cabe en los dispositivos más pequeños de su línea. No se documentan innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto y completación de código, con sesgo específico hacia Rust.
- Razonamiento aritmético básico y resolución de problemas matemáticos elementales (niveles 1 a 4 de MATH).
- Respuesta a preguntas de conocimiento general en formato de opción múltiple (ARC-Challenge).
- Soporte parcial de tool calling o function calling: la model card reporta un 23,3% de llamadas nativas emitidas, pero un 0,0% de coincidencia exacta con la llamada esperada.
- Capacidad de abstenerse de llamar a una herramienta cuando ninguna encaja, con un 29,0% de acierto en ese escenario.
- Conversación multi-turno heredada del modelo base instruct.
- Multilingüismo limitado: solo inglés declarado.
- Sin modo de razonamiento explícito (la evaluación se ejecutó sin thinking mode), sin visión y sin audio.

## Casos de uso

- Autocompletado de Rust en editor local: el modelo puede sugerir fragmentos de código mientras se escribe, ejecutándose en la propia máquina o en una placa ThoxEdge sin conexión a la nube, gracias a su huella de 532 MB en Q8_0.
- Asistente de código en dispositivos empotrados: sobre una placa Allwinner A733 con 4 GB de RAM (ThoxAir), el modelo ocupa 850 MB de pico con contexto de 8.192 tokens, lo que permite integrarlo en herramientas de desarrollo sobre hardware de bajo coste.
- Generación de esqueletos y plantillas de Rust: para producir estructuras repetitivas (definiciones de structs, implementaciones de traits, bloques de manejo de errores) en pipelines de generación de código donde la latencia importa más que la corrección perfecta.
- Enrutado de bajo coste en un sistema multi-modelo: como primer escalón de ThoxRoute, puede atender peticiones triviales de completación y delegar en modelos mayores las consultas complejas, reduciendo el coste por token.
- Experimentación académica con ajuste fino de código: su tamaño reducido y su licencia Apache-2.0 lo hacen útil como banco de pruebas para estudiar el efecto de LoRA sobre modelos de 0,5B en dominios específicos.
- Evaluación de tool calling en el borde: sirve para medir la viabilidad de function calling en dispositivos con recursos limitados, aunque los resultados reportados (0,0% de coincidencia exacta) aconsejan no usarlo en producción para esa tarea.
- Pruebas de integración con Ollama y llama.cpp: al estar publicado como modelo de Ollama, permite validar cadenas de despliegue local-first antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos provienen de una única ejecución de la evaluación estándar de THOX el 2026-12-03, con el modelo publicado en Ollama, 150 elementos por conjunto, ollama 0.40.17, sin modo de razonamiento y con semilla por elemento. El autor advierte que los conjuntos pequeños implican márgenes de ±4 puntos a 150 elementos y ±7 a 50, por lo que las diferencias estrechas deben tratarse como empates. La columna del modelo base figura como no medida.

| Test | Base | ThoxEdge-RustCoder-0.5B |
|---|---|---|
| GSM8K (exactitud) | no medido | 9,3% |
| MATH niveles 1-4 (exactitud) | no medido | 16,0% |
| ARC-Challenge (exactitud) | no medido | 32,0% |
| Tool calls: llamada nativa emitida | no medido | 23,3% |
| Tool calls: coincidencia exacta | no medido | 0,0% |
| Sin llamada cuando ninguna herramienta encaja | no medido | 29,0% |
| GSM8K: mediana de tokens de respuesta | no medido | 240 |
| MATH: mediana de tokens de respuesta | no medido | 325 |
| ARC: mediana de tokens de respuesta | no medido | 63 |

Adicionalmente, la model card reporta un resultado de MultiPL-E HumanEval-Rust de 28,21% en modo chat frente al 25,64% del modelo base, sobre 156 problemas ejecutados. Esta cifra procede de una versión anterior de la tarjeta y el autor indica que no fue re-medida para la página actual.

## Requisitos de hardware

- VRAM/RAM estimada: 850 MB de pico en ThoxAir (4 GB, contexto 8.192) y 1.134 MB de pico en ThoxMini, ThoxClip y ThoxKey (12 GB u 8 GB asumidos, contexto 32.768), medidos con la build Q8_0.
- GPU recomendadas: no se especifican GPU de datacenter; el modelo está diseñado para CPU y aceleradores de borde sobre placas Allwinner A733. Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060 o RTX 4090, aunque no se publican cifras de rendimiento en esas tarjetas.
- Cabe en GPU de consumo: sí, con margen amplio, dado que los pesos en Q8_0 ocupan 532 MB.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxedge-rustcoder-0.5b`), llama.cpp mediante el GGUF Q8_0, transformers con safetensors y text-generation-inference (el modelo declara endpoints compatibles).
- Latencia y throughput: no disponibles. La model card solo publica mediciones de memoria pico, no de velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxEdge-RustCoder-0.5B | 494 M | 8.192-32.768 según dispositivo | Apache-2.0 | Hugging Face, Ollama | Especializado en Rust, validado en hardware de borde |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | 32.768 (típico en la familia) | Apache-2.0 | Hugging Face, Ollama | Modelo base; el fine-tune reporta 28,21% frente a 25,64% en HumanEval-Rust |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 M aprox. | 32.768 (típico en la familia) | Apache-2.0 | Hugging Face, Ollama | Mayor capacidad a costa de más memoria; no evaluado en la información disponible |
| Modelos de código de 0,5B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación con alternativas de otros fabricantes no está cubierta por la documentación disponible; las cifras de contexto de la familia Qwen2.5 para modelos distintos del base no aparecen en la model card y deben verificarse en sus propias tarjetas.

## Limitaciones y advertencias

- El propio autor califica el modelo como "no un buen programador de Rust": la mejora sobre el base en HumanEval-Rust es de 2,57 puntos porcentuales, un margen modesto.
- Tool calling no fiable en producción: 0,0% de coincidencia exacta en 146 prompts retenidos, pese a emitir llamadas nativas en el 23,3% de los casos.
- Razonamiento matemático muy limitado: 9,3% en GSM8K y 16,0% en MATH niveles 1-4.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación; en modelos de este tamaño el riesgo es alto, especialmente fuera del dominio Rust.
- Sesgos: no se publica ninguna evaluación de sesgos ni de toxicidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-0.5B-Instruct, que también es Apache-2.0 según la información disponible.
- Limitación de despliegue: una parte importante de los parámetros está en los embeddings, lo que impide reducir la cuantización por debajo de cierto umbral y excluye los dispositivos THOX más pequeños.
- Los benchmarks se midieron en un único equipo y con conjuntos de 150 elementos, con márgenes de ±4 a ±7 puntos; las diferencias pequeñas no son estadísticamente significativas.
- La sección "About this model" de la tarjeta proviene de una versión anterior y sus afirmaciones no fueron re-medidas para la página actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Ejecución en Ollama: `ollama run Thox-ai/thoxedge-rustcoder-0.5b`
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/assets/thoxedge-rustcoder-0.5b-badges.png
- Diagrama de construcción y ejecución: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/assets/thoxedge-rustcoder-0.5b-stack.png
- Gráfico de exactitud en razonamiento: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/assets/thoxedge-rustcoder-0.5b-accuracy.png
- Gráfico de tool calling: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/assets/thoxedge-rustcoder-0.5b-tools.png
- Gráfico de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/assets/thoxedge-rustcoder-0.5b-tokens.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/assets/devices.png

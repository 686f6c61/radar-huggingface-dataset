# russellwmy/qwen3.6-35b-a3b-ternary

## Resumen

Qwen3.6-35B-A3B ternary es un paquete de cuantización del modelo Qwen/Qwen3.6-35B-A3B publicado por el usuario russellwmy. No es un checkpoint ejecutable de forma autónoma: es un *bundle* que contiene los expertos enrutados del modelo original cuantizados a ternario ({-a, 0, a}) mediante GPTQ, junto con el resto del checkpoint (incluido el codificador de visión) heredado de la versión de 4 bits de mlx-community. Está diseñado específicamente para ironbark, un motor de inferencia MoE para Apple Silicon que puede hacer streaming de expertos desde SSD.

El interés del modelo reside en la reducción de tamaño: los expertos pasan de 18,1 GB en 4 bits a 9,1 GB en ternario (11,4 GB de descarga total frente a 20,4 GB), lo que permite ejecutar un MoE de gran tamaño en Macs con memoria unificada modesta. El autor reporta ~109 tok/s de decodificación y 9,5 GB de huella máxima en un M1 Max de 64 GB con todos los expertos en caché.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face. Los datos de parámetros del modelo base (35B totales, A3B activos) proceden del nombre del modelo; el recuento real de safetensors del bundle (2.894.927.216) corresponde solo a los tensores no-experto empaquetados, no al total del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe), con codificador de visión |
| Parámetros totales | 35B (según nombre del modelo base; no verificado en la información disponible) |
| Parámetros activos | A3B, ~3B activos (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados en ternario 2-bit (4 códigos por byte, escalas bf16 por grupo de 64); resto del modelo en 4-bit MLX; también disponible el checkpoint base en 8-bit |
| Idiomas soportados | Inglés, chino (tradicional y simplificado), japonés, coreano, tailandés, vietnamita, filipino y ruso (uso general); evaluación parcial en 29 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`experts.safetensors` ternario-2bit + `model.safetensors` 4-bit), empaquetable a formato `pack/` propietario de ironbark |
| Librería | mlx |
| Tamaño del repo | 34,0 GB |
| Descargas / likes | 91 / 0 |

## Arquitectura y entrenamiento

El modelo base es un MoE transformer con 40 capas y 256 expertos por capa (top-k enrutado), más un codificador de visión que lo habilita para tareas image-text-to-text. En este bundle solo se cuantizan los expertos enrutados; el resto de pesos (atención, router, embeddings, visión) se mantiene sin cambios respecto a mlx-community/Qwen3.6-35B-A3B-4bit.

El proceso de cuantización a ternario combina GPTQ con varias mejoras: cálculo de hessianas por experto con contracción hacia la media de la capa según el número de tokens enrutados, ordenación de columnas en orden GAR (grupos por su mayor `diag(H)`), dos pasadas de descenso por coordenadas sobre los códigos tras GPTQ con reajuste de escalas por mínimos cuadrados, reagrupación de canales en `down` por tamaño y ajuste de `down` hacia la salida del experto en precisión completa usando las activaciones del gate/up ternario (objetivo tipo GPTAQ). La calibración usó ~474K tokens en formato chat de Qwen capturados a través del modelo de 4 bits: transcripciones de asistente en inglés, casos de formato e instrucciones, ejercicios de código autogenerados (mitad Rust) y código open source con licencias permisivas. Posteriormente se destilaron las escalas de grupo de las capas 27-39 durante una época contra la distribución next-token del modelo de 8 bits (o del 4 bits para los ejercicios de código), con 1.873 secuencias de 512 tokens.

## Capacidades

- Generación de texto conversacional en inglés, chino (tradicional y simplificado), japonés, coreano, tailandés, vietnamita, filipino y ruso.
- Razonamiento de múltiples pasos y tareas de investigación (8/11 en la evaluación del autor).
- Tool calling / function calling: 46/46 casos correctos, a la par del modelo de 4 bits.
- Seguimiento de instrucciones y formato: IFEval prompt 80,2% strict / 84,1% loose; instrucciones de formato 44/48.
- Generación de código en Python y Rust (HumanEval pass@1: 140/164 en Python, 108/156 en Rust).
- Capacidades de visión (image-text-to-text) heredadas del checkpoint base, ya que el codificador de visión se incluye sin cambios.
- Capacidades multilingües amplias: 93/95 respuestas en el idioma solicitado para los 8 idiomas principales; 33/42 en una prueba de 29 idiomas.
- Streaming de expertos desde SSD mediante ironbark (`--experts DIR --cache 64`), lo que permite ejecución con memoria limitada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno en los 8 idiomas principales con una huella de ~9,5 GB, adecuado para uso personal en un M1 Max o superior sin depender de la nube.
- Automatización de tool calling en flujos de trabajo: con 46/46 casos correctos, puede integrarse como planificador que invoca APIs y funciones en pipelines de agentes sobre Apple Silicon.
- Generación de código en producción para Python: HumanEval pass@1 de 140/164 permite usarlo como asistente de código en editores o scripts de CI/CD, aceptando una pérdida moderada frente al modelo de 4 bits.
- Investigación multi-paso asistida: tareas de research con 8/11 aciertos lo hacen viable para resúmenes y búsquedas encadenadas donde el contexto no sea extremadamente largo.
- Procesamiento de documentos con imagen: al conservar el codificador de visión, puede describir o extraer información de imágenes y capturas en un flujo image-text-to-text local.
- Despliegue en dispositivos con memoria unificada limitada: el streaming de expertos desde SSD (`--cache 64` de 256 por capa) permite ejecutar el modelo en Macs con menos RAM que la necesaria para el checkpoint de 4 bits.
- Prototipado de agentes multilingües: cobertura de 8 idiomas con alta fidelidad de respuesta idiomática para asistentes de atención al cliente o soporte en mercados asiáticos y rusohablantes.

## Benchmarks y rendimiento

Datos reportados por el autor (razonamiento desactivado, todos los expertos en memoria, Mac Apple Silicon). Comparación con mlx-community/Qwen3.6-35B-A3B-4bit:

| Benchmark | 4-bit MLX | Ternario (este modelo) |
|---|---|---|
| Respuestas en el idioma solicitado, 8 idiomas (95) | 90/95 | 93/95 |
| Respuestas en el idioma solicitado, 29 idiomas (42) | 42/42 | 33/42 |
| Tool calls (46 casos) | 46/46 | 46/46 |
| Tareas de asistente (80 held-out) | 79/80 | 76/80 |
| Investigación multi-paso (11) | – | 8/11 |
| IFEval prompt strict / loose | 84,3% / 87,4% | 80,2% / 84,1% |
| IFEval instruction strict / loose | 89,6% / 91,7% | 86,5% / 89,3% |
| Instrucciones de formato (48) | 44/48 | 44/48 |
| HumanEval pass@1, Python (164) | 153/164 | 140/164 |
| HumanEval pass@1, Rust (156, MultiPL-E) | 142/156 | 108/156 |
| Perplejidad de respuesta | 1,102 | 1,227 |

Velocidad en M1 Max (64 GB), todos los expertos en caché, prompt corto: ~109 tok/s de decodificación, 9,5 GB de huella máxima.

## Requisitos de hardware

- VRAM/memoria unificada: ~9,5 GB de huella máxima en inferencia con todos los expertos en caché (medido en M1 Max de 64 GB). Con streaming de expertos (`--cache 64` de 256 por capa) la memoria necesaria se reduce, a costa de latencia por acceso a SSD.
- Hardware: exclusivamente Apple Silicon (M1, M2, M3, M4 y sucesores). No hay soporte para GPU NVIDIA o AMD en la información disponible.
- Cabe en GPUs de consumo de Apple: sí, en Macs con memoria unificada suficiente; el autor lo probó en M1 Max de 64 GB. No se especifica el mínimo exacto de memoria.
- Despliegue: ironbark (Rust, `cargo build --release`), con comandos `ironbark download`, `ironbark pack` y `ironbark gen`; también accesible desde Rust vía `ironbark::Session::open(DIR, Options::default())` y desde una app para iPhone mencionada en la model card.
- Latencia y throughput: ~109 tok/s de decodificación en M1 Max con prompt corto y todos los expertos en caché. No se reportan datos para streaming desde SSD ni para otros chips.
- Almacenamiento: descarga de 11,4 GB; el repo ocupa 34,0 GB (incluye variantes y metadatos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este bundle (ternario) | 35B totales / ~3B activos | no disponible | Expertos ternario 2-bit + resto 4-bit | Apache-2.0 | Hugging Face, requiere ironbark |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales / ~3B activos | no disponible | 4-bit MLX | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 / 8-bit | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE ternario para Apple Silicon) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un checkpoint ejecutable de forma autónoma: requiere empaquetarlo con ironbark (`ironbark pack`) antes de usarlo; el formato `pack/` es versionado y puede cambiar entre versiones de ironbark.
- Dependencia exclusiva de Apple Silicon: no funciona en GPU NVIDIA, AMD ni en CPU convencional según la información disponible.
- Pérdida de rendimiento en idiomas menos comunes: 33/42 en la prueba de 29 idiomas frente a 42/42 del modelo de 4 bits.
- Degradación en código: HumanEval Python cae 13 problemas y Rust 34 respecto al modelo de 4 bits; no recomendable para generación de código en producción sin validación.
- Instrucciones estrictas: IFEval prompt strict está 4,1 puntos por debajo del 4-bit; puede fallar en requisitos de formato muy rígidos.
- Perplejidad superior (1,227 frente a 1,102), lo que indica mayor deriva en la distribución de salida.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización ternaria de los expertos; las tareas de investigación pierden hechos en 3 de 11 casos.
- Sesgos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base Qwen3.6-35B-A3B.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero la licencia del modelo base debe verificarse en el enlace proporcionado por el autor.
- El recuento de parámetros del bundle (2.894.927.216) no refleja el total del modelo; no debe interpretarse como el tamaño real del MoE.

## Enlaces

- Hugging Face: https://huggingface.co/russellwmy/qwen3.6-35b-a3b-ternary
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint 4-bit de referencia: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Repositorio ironbark: https://github.com/russellwmy/ironbark
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE

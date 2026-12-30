# shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF

## Resumen

Muse Q ZChip Glimmer 1.5 30B GGUF es una cuantización en formato GGUF de un ajuste fino experimental del modelo base Muse Q (a su vez derivado de Meta Muse Glimmer 1.5 30B), publicado por el usuario shafire con licencia Apache 2.0. El modelo está orientado a simulación cuántica, matemáticas y razonamiento lógico en un contexto de ejecución 100 % local sobre llama.cpp y Vulkan. El propio autor lo etiqueta como «experimental» y advierte de que el resultado del entrenamiento no se trasladó a respuestas cortas.

El ajuste continuó un adaptador LoRA previo sobre dos GPU Kaggle Tesla T4, actualizando las proyecciones de query, key, value y output de los bloques 40 a 51 (3 391 488 parámetros de atención) y aprendiendo 4 992 ángulos de circuito para 832 grupos de ocho valores de escala finales. En la prueba de reproducción de 200 preguntas, la versión anterior Q5 obtuvo 144/200 aciertos frente a 139/200 de esta actualización, por lo que el autor recomienda usar la versión anterior si ese test representa el caso de uso.

El paquete se distribuye junto a ZChip, una aplicación portable para Windows x64 que incorpora ZMath (calculadora determinista que se ejecuta antes de cargar el modelo) y comprobaciones de integridad de pesos en tiempo de ejecución. El repositorio ocupa 150,6 GB e incluye ocho variantes GGUF con tamaños de descarga entre 12,04 GB y 30,26 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Muse Glimmer 1.5), ajuste LoRA de proyecciones de atención en bloques 40-51 |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ3_S, Q4_K_M, IQ4_XS, Q5_K_M, Q6_K, Q8_0; 48 matrices de atención en FP16 y 6 656 valores de escala en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más ZIP portable Windows x64 con ZMath |

## Arquitectura y entrenamiento

El punto de partida es Meta Muse Glimmer 1.5 30B, una arquitectura transformer de 30 000 millones de parámetros sobre la que se aplicó un adaptador LoRA continuado desde el modelo Muse Q anterior. El ajuste se ejecutó en dos GPU Tesla T4 (Kaggle) y afectó a las proyecciones de query, key, value y output de los bloques 40 a 51, además de 4 992 ángulos de circuito asociados a 832 grupos de ocho valores de escala finales. Es decir, el cambio es estructuralmente localizado en las capas altas del modelo y en las escalas finales.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El dato más relevante del entrenamiento es negativo: la loss de desarrollo bajó pero la precisión también, algo que el autor documenta explícitamente como el hallazgo principal del experimento. El paquete incluye un paper (PDF y versión en texto) con los detalles de la metodología, y un manifiesto de verificación con hashes SHA-256 de los pesos fuente.

## Capacidades

- Generación de texto en inglés con plantilla de chat conversacional (tag `conversational`).
- Razonamiento matemático orientado a preguntas cortas y a simulación cuántica (tags `zmath`, `quantum-simulation`, `mathematics`).
- Razonamiento lógico y multi-paso (tag `logical-reasoning`).
- Integración con la calculadora determinista ZMath de ZChip, que resuelve operaciones aritméticas (por ejemplo `38 * 57`) antes de invocar al modelo.
- Comprobación de integridad de pesos entrenados en cada carga de sesión: verifica escalas y matrices y recarga desde la copia verificada si detecta cambios.
- Ejecución totalmente local en Windows x64 mediante el binario ZChip.exe portable, sin Python ni claves de API.
- Compatible con la API de endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Resolución de problemas matemáticos en escritorio local: ZChip ejecuta ZMath antes del modelo, de modo que las operaciones aritméticas exactas se resuelven de forma determinista y el modelo se limita a interpretar y explicar el resultado.
- Simulación cuántica educativa: el modelo está etiquetado para «quantum-simulation» y puede plantear circuitos o explicar estados; es útil en entornos docentes donde no se quiere salida a la nube.
- Práctica de razonamiento lógico: con 3/40 en la parte lógica de la prueba de 200 preguntas del autor, su uso realista es exploratorio, no como oráculo de razonamiento.
- Despliegue offline en estaciones de trabajo con GPU de consumo: las variantes Q2_K (12 GB) y IQ3_S (13,6 GB) permiten cargar el modelo en tarjetas de 16 GB o 24 GB con llama.cpp y Vulkan.
- Comparación experimental de ajustes finos: el repositorio publica la comparativa 144/200 frente a 139/200, lo que lo convierte en un caso de estudio sobre cómo una loss menor no implica mayor exactitud, útil para investigadores que documentan resultados negativos.
- Auditoría y verificación de artefactos: los checksums SHA-256 y el manifiesto de verificación permiten integrar el modelo en pipelines que exijan reproducibilidad de los pesos descargados.
- Prototipado de asistentes conversacionales en inglés con contexto aislado por pregunta: la aplicación ZChip inicia cada pregunta con conversación vacía, lo que encaja con consultas puntuales y no con diálogos largos.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor proceden de una prueba de reproducción de 200 preguntas sobre la variante Q5_K_M:

| Comparativa Q5 | Aciertos / 200 | Matemáticas / 40 | Lógica / 40 |
|---|---:|---:|---:|
| Muse Q anterior | 144 | 15 | 3 |
| Muse Q ZChip (esta versión) | 139 | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12 GB (Q2_K) y 30 GB (Q8_0) solo en pesos; hay que añadir memoria de trabajo para contexto y buffers de inferencia.
- GPU recomendadas: cualquier GPU con soporte Vulkan y VRAM suficiente; el autor entrenó sobre Tesla T4, por lo que 16 GB son el mínimo práctico (Q2_K, IQ3_S, Q3_K_M).
- Cabe en GPU de consumo de 24 GB (RTX 3090/4090) con Q4_K_M (18,16 GB) o Q5_K_M (20,77 GB); en tarjetas de 16 GB, con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura Muse Glimmer y su plantilla de chat, o bien el paquete ZChip Windows x64 que aporta ZMath y verificación de integridad.
- Latencia y throughput: no disponibles. El aviso del autor indica que una receta de compresión distinta puede cambiar tanto la salida como la velocidad.
- Las 48 matrices de atención permanecen en FP16 y los 6 656 valores de escala finales en FP32, lo que fija un suelo de memoria no comprimible en todas las variantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Q ZChip Glimmer 1.5 30B GGUF | 30B (nombre, sin verificar) | No disponible | en | Apache-2.0 | GGUF en HF, app ZChip Windows x64 |
| shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF | 30B (nombre, sin verificar) | No disponible | en | No disponible | GGUF en HF |
| Meta Muse Glimmer 1.5 30B | 30B (nombre, sin verificar) | No disponible | No disponible | No disponible | Enlace citado en la model card |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables en la información proporcionada. Obsérvese que esta variante rinde por debajo del Muse Q anterior (139/200 frente a 144/200), según el propio autor.

## Limitaciones y advertencias

- El autor declara el modelo como experimental y advierte de que la mejora en loss de desarrollo no se tradujo en más aciertos: recomienda usar la versión anterior Q5 si la prueba de 200 preguntas es representativa del caso de uso.
- La parte de razonamiento lógico de la prueba puntuó 3/40 en la versión anterior, lo que sugiere un rendimiento muy bajo en esa categoría.
- Riesgo de alucinación no evaluado; las comprobaciones de integridad del paquete verifican los pesos, no la veracidad de las respuestas.
- Solo soporta inglés; no hay cobertura multilingüe documentada.
- Longitud de contexto no disponible; la aplicación ZChip inicia cada pregunta con conversación vacía, lo que limita el uso conversacional multi-turno.
- Las cuantizaciones Q2_K y Q3_K_M, aunque reducen el tamaño, pueden degradar la calidad; cada variante usa su propia fuente comprimida y puede alterar salida y velocidad.
- Tamaño del repositorio elevado (150,6 GB) por incluir ocho variantes; conviene descargar únicamente la cuantización requerida.
- La licencia Apache-2.0 permite uso comercial, pero el ajuste depende del modelo base Meta Muse Glimmer 1.5 30B, cuyas condiciones no se recogen en la información disponible y deberían verificarse antes de uso comercial.
- Un lector GGUF genérico ejecuta solo el modelo: pierde la calculadora ZMath y las comprobaciones de integridad en tiempo de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF
- Arquitectura de partida: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper (PDF): https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/paper.pdf
- Paper (texto): https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/paper.md
- Checksums: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Manifiesto de verificación: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/verification-manifest.json
- Paquete Windows x64 con ZMath: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/resolve/main/ZChip-Windows-x64.zip?download=true
- ZChip (GitHub): https://github.com/ResearchForumOnline/ZChip
- ZMath Code (GitHub): https://github.com/ResearchForumOnline/ZMath-Code
- TalkToAI: https://talktoai.org/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544

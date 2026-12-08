# Synapsr/troer-mini-v0.1

## Resumen

Troer Mini v0.1 es un adaptador LoRA para traducción automática entre bretón (incluida la variante vannetais o gwenedeg) y gallo, por un lado, y francés por el otro. Lo desarrolla Synapsr, un proyecto centrado en tecnologías del lenguaje para lenguas minoritarias de Bretaña. El modelo parte de Qwen3-4B-Instruct-2507 (en su versión cuantizada a 4 bits para MLX) y se distribuye como adaptador PEFT, no como pesos completos, con un paquete de aproximadamente 31 MB.

El problema que aborda es la escasez de traductores de calidad para bretón y gallo: las herramientas comerciales (Google Translate, DeepL) o no cubren estas lenguas o lo hacen con calidad muy limitada, y las alternativas open source como MADLAD-400 o M2M-100 rinden de forma discreta en el par br-fr. Troer Mini se posiciona como una solución ligera y ejecutable en local, orientada a entornos Apple Silicon mediante MLX.

Esta versión v0.1.2 está marcada por el propio autor como legacy: se mantiene por reproducibilidad, pero recomienda migrar a Troer Mini v0.2 (484M, licencia MIT) o a las variantes Pro y Max. La relevancia actual del modelo es, por tanto, histórica y de referencia, no como opción de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parámetros totales | 4B (modelo base); adaptador LoRA de tamaño reducido (paquete de ~31 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 4 bits (versión MLX del modelo base: mlx-community/Qwen3-4B-Instruct-2507-4bit) |
| Idiomas soportados | bretón (br, incluida gwenedeg/vannetais), gallo, francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA para MLX (librería mlx); modelo base en formato MLX cuantizado a 4 bits |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se entrena sobre la versión cuantizada a 4 bits para MLX, lo que permite ejecución local en hardware Apple Silicon. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El autor menciona un corpus denominado Mega-Corpus v6 (590.449 filas) en el contexto de la auditoría de fugas de datos (LeakageFirewall) empleada para construir la suite de evaluación BrezhBench v1, con cero solapamiento entre entrenamiento y evaluación. La innovación destacable es el enfoque en dialectos: el modelo cubre no solo el bretón estándar (peurunvan) sino también el vannetais (gwenedeg) y el gallo, con tracks de evaluación específicos para mutaciones, sintaxis, terminología y toponimia.

## Capacidades

- Traducción bidireccional bretón-francés, incluyendo la variante vannetais (gwenedeg).
- Traducción bidireccional gallo-francés.
- Manejo de mutaciones consonánticas y sintaxis bretona (track específico de evaluación).
- Traducción de terminología y toponimia.
- Registro oral/radio en bretón KLT.
- Al ser un ajuste de Qwen3-4B-Instruct, conserva potencialmente capacidades de instrucción general del modelo base, aunque el adaptador está especializado en traducción.
- No se documenta soporte de tool calling, agentes ni multimodalidad en la información disponible.

## Casos de uso

- Traducción de documentación administrativa al bretón: el modelo puede traducir textos institucionales fr→br, útil para oficinas públicas de Bretaña que necesitan versiones bilingües, aunque con la cautela de revisión humana por su calidad moderada.
- Localización de sitios web y aplicaciones: integración en pipelines de localización para generar versiones en bretón y gallo de contenidos digitales, aprovechando la licencia Apache 2.0.
- Subtitulado y transcripción de medios en bretón: traducción de contenido oral/radio (track KLT) para subtítulos en francés.
- Preservación lingüística y corpus paralelos: generación de pares de traducción para enriquecer corpus de lenguas minoritarias, dado el interés académico del proyecto.
- Investigación en traducción de lenguas de bajos recursos: punto de comparación reproducible (con evaluación auditada y sin fugas) para estudiar técnicas LoRA en lenguas minoritarias.
- Prototipado en local sobre Apple Silicon: al ejecutarse con MLX en 4 bits, permite experimentar en un Mac sin GPU dedicada, adecuado para desarrolladores que exploran traducción de lenguas minoritarias.
- Herramientas de aprendizaje del bretón: apoyo a estudiantes con traducciones de referencia, siempre con supervisión docente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre BrezhBench v1, suite auditada de 48 ítems y 6 tracks (40 bretón + 8 gallo), sin fugas de datos:

| Métrica | Valor |
|---|---|
| chrF++ (global, 6 tracks, 48 ítems) | 30,45 |
| BLEU (global, 48 ítems) | 10,36 |
| Fidelidad gramatical simbólica | 97,18 |
| chrF++ (peurunvan, estándar) | 27,84 |
| chrF++ (mutaciones y sintaxis) | 38,06 |
| chrF++ (oral radio / KLT) | 20,01 |
| chrF++ (vannetais / gwenedeg) | 18,20 |
| chrF++ (terminología y topónimos) | 42,01 |
| chrF++ (gallo, Alta Bretaña) | 39,24 |

El propio autor sitúa estos resultados por debajo de sus versiones posteriores: Troer Mini v0.2 alcanza 48,44 chrF++ en la misma suite, y Troer Pro v0.2 llega a 50,02. La comparativa de la model card incluye también Google Translate (50,09), OPAB (54,29) y Troer Max v0.5 (59,42) en la suite de 48 ítems.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en 4 bits ocupa aproximadamente 2-3 GB; el adaptador LoRA añade unos 31 MB.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060/4060 en adelante), aunque el formato nativo es MLX para Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada de 8 GB o superior para MLX; en CUDA, cualquier GPU con 8 GB+ mediante conversión del adaptador.
- Opciones de despliegue: MLX (nativo), y potencialmente llama.cpp/Ollama si se convierte el adaptador a GGUF (no documentado en la información disponible); vLLM y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles para esta versión; el autor reporta 0,04 s/frase en GPU para Troer Mini v0.2, no para v0.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura | chrF++ (BrezhBench 48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Mini v0.1 (este) | 4B + LoRA | br/gwenedeg/gallo ↔ fr | 30,45 | Apache 2.0 | Hugging Face (legacy) |
| Troer Mini v0.2 | 484M | br/gallo ↔ fr | 48,44 | MIT | Hugging Face |
| Troer Pro v0.2 | 3B (T5) | br/gallo ↔ fr | 50,02 | Apache 2.0 | Hugging Face |
| Google MADLAD-400 3B | 3B | br→fr (sin gallo) | 26,73 | Open weights | Hugging Face |
| lgrobol/m2m100_418M_br_fr | 418M | br→fr solo | 30,08 | Open weights | Hugging Face |
| Google Translate | propietario | br (sin gallo) | 50,09 | propietaria | Cloud |

## Limitaciones y advertencias

- Versión legacy: el autor recomienda explícitamente no usarla en producción y migrar a v0.2, Pro o Max.
- Calidad moderada: 30,45 chrF++ global y 10,36 BLEU, por debajo de Google Translate y de las versiones posteriores del propio proyecto.
- Rendimiento desigual por dialecto: el vannetais (18,20 chrF++) y el registro oral (20,01) son los tracks más débiles.
- Riesgo de alucinación inherente a los modelos generativos; requiere revisión humana en contextos sensibles.
- Dependencia de MLX: el adaptador está empaquetado para MLX, lo que limita su uso directo fuera de Apple Silicon sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero la calidad actual desaconseja producción sin validación.
- Idiomas limitados a bretón, gallo y francés; no cubre otras lenguas.
- Sin datos publicados sobre sesgos específicos ni sobre el dataset de entrenamiento completo.
- Contexto máximo no documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-mini-v0.1
- Troer Mini v0.2 (recomendado): https://huggingface.co/Synapsr/troer-mini-v0.2
- Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base MLX 4 bits: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Dataset de evaluación BOUQuET: https://huggingface.co/datasets/facebook/bouquet

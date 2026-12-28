# Xylolabs/Hy4-MLX-4bit

## Resumen

Hy4-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Hy4 de Tencent, un modelo multimodal de tipo mixture-of-experts (MoE) con 770.000 millones de parámetros totales y 49.000 millones activos por token. Lo publica Xylolabs, un tercero que convierte los pesos originales a MLX y añade soporte de decodificación especulativa mediante un drafter denominado DFly2, además de mantener la torre de visión en archivos BF16 separados.

El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto, con soporte para inglés y chino. Su relevancia práctica radica en que reduce un modelo de 770.000 millones de parámetros a un conjunto de pesos de 447,6 GB en solo texto (456,6 GB incluyendo torre de visión y drafter), lo que permite ejecutarlo en hardware Apple Silicon mediante mlx-lm con pérdidas de fidelidad medidas frente a BF16 (KL de 0,1425 en WikiText-2 y 88,55 % de acuerdo top-1).

La ficha se basa únicamente en la información de la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 770B (según model card) |
| Parametros activos | 49B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos de texto); torre de visión y drafter DFly2 en BF16 separados |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other") |
| Formato de pesos | safetensors (formato MLX); librería mlx |

## Arquitectura y entrenamiento

Hy4 es un modelo de arquitectura Mixture-of-Experts con 770.000 millones de parámetros totales de los que 49.000 millones permanecen activos por token, lo que lo sitúa en la categoría de modelos de muy gran escala con activación dispersa. La model card no detalla el número de expertos, la configuración de capas ni la integración exacta de la torre de visión, más allá de indicar que esta última se distribuye como archivos BF16 separados del cuerpo de pesos cuantizado.

En cuanto al entrenamiento, no se ha publicado en la información disponible el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La innovación técnica destacable del repositorio es la conversión a MLX en 4 bits con decodificación especulativa: Xylolabs incluye un drafter DFly2 y un módulo `speculative_v4` que permite generar con verificación especulativa, y publica métricas de fidelidad de la cuantización frente a BF16 sobre WikiText-2, conversación y texto reservado.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y chino.
- Comprensión de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento y generación de contenido general, con el rendimiento propio de un modelo MoE de 49.000 millones de parámetros activos.
- Decodificación especulativa mediante drafter DFly2, con API específica (`dfly_v4`, `speculative_v4`) para streaming acelerado.
- Servidor local con `mlx_lm.server`, lo que habilita endpoints HTTP para integración en aplicaciones.
- Soporte de tool calling, agentes, matemáticas, código y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con mlx-lm en un Mac de gama alta con memoria unificada amplia, permitiendo conversaciones multilingües sin conexión gracias a pesos 4-bit de 447,6 GB en texto.
- Descripción y análisis de imágenes: al aceptar entradas image-text-to-text, puede generar descripciones, resúmenes o respuestas basadas en imágenes recibidas por API local mediante `mlx_lm.server`.
- Traducción y asistencia bilingüe inglés-chino: el modelo cubre ambos idiomas declarados, lo que permite tareas de traducción, reescritura y generación de contenido bilingüe.
- Investigación sobre cuantización y decodificación especulativa: el repositorio publica métricas KL y top-1 frente a BF16 y un drafter DFly2, lo que lo convierte en un banco de pruebas realista para estudiar el compromiso entre memoria y fidelidad.
- Prototipado de pipelines multimodales en equipos pequeños: al funcionar sobre MLX en hardware de consumo profesional (Mac Studio, MacBook Pro con memoria unificada alta), evita depender de clústeres de GPU para experimentar con un modelo de 770B totales.
- Evaluación de requisitos de despliegue a gran escala: permite medir en un entorno controlado la forma en que un MoE de 49B activos se comporta en latencia y memoria antes de invertir en infraestructura de servidores con GPU.
- Integración en agentes de programación: la model card incluye un flujo de inicio rápido pensado para que un agente ejecute el modelo, lo que es útil para asistentes de código que orquestan modelos locales.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por Xylolabs, medidas con MLX 0.32.4 frente a BF16:

| Cuantización | Tamano pesos texto | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 447,6 GB | 0,1425 | 88,55 % | 0,1930 | 90,13 % | 0,0662 | 92,36 % |
| Xylolabs MLX 8-bit | 819,6 GB | 0,0386 | 94,12 % | 0,1198 | 93,56 % | 0,0165 | 96,09 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de texto 4-bit ocupan 447,6 GB; con torre de visión y drafter DFly2 el conjunto suma 456,6 GB, por lo que se necesita memoria de al menos esa cifra más margen para caché KV y activaciones.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon con memoria unificada; no se especifican GPU NVIDIA concretas en la model card, aunque las métricas se midieron "on CUDA", lo que sugiere ejecución de referencia en hardware NVIDIA.
- Encaje en GPU de consumo: no cabe en GPUs de consumo con 24-48 GB; requiere equipos con memoria unificada de 512 GB o superiores (Mac Studio de gama alta) o configuraciones multi-GPU de servidor.
- Opciones de despliegue: `mlx-lm` (generate, chat y server local) con `--trust-remote-code`; el servidor `mlx_lm.server` expone una API HTTP local.
- Latencia y throughput: no disponibles; la model card no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Cuantizacion | Tamano pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-MLX-4bit | 770B / 49B | 4-bit MLX | 447,6 GB (texto) | no disponible | Tencent Hy License 1.0 | Hugging Face |
| Hy4-MLX-8bit | 770B / 49B | 8-bit MLX | 819,6 GB (texto) | no disponible | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4 (base) | 770B / 49B | BF16 | no disponible | no disponible | Tencent Hy License 1.0 | Hugging Face |

Frente a otros MoE públicos de escala comparable, no hay datos en la información proporcionada para construir una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; el modelo solo declara cobertura de inglés y chino.
- Riesgo de alucinación: inherente a los modelos generativos de gran escala; la cuantización 4-bit introduce una pérdida medida de 0,1425 KL en WikiText-2 y 88,55 % de acuerdo top-1, menor fidelidad que la variante de 8 bits (0,0386 KL y 94,12 %).
- Limitaciones de idioma: solo inglés y chino; el resto de idiomas no están garantizados.
- Restricciones de licencia: Tencent Hy License, Version 1.0; hay que revisar `LICENSE` antes de cualquier uso comercial.
- Requisito de código remoto: la ejecución con mlx-lm requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio (incluye código de Transformers y mlx-lm); conviene auditar `hy_v4.py` antes de usar en producción.
- Requisitos de memoria extremos: 456,6 GB de pesos hacen inviable el despliegue en estaciones de trabajo convencionales y limitan el uso a Apple Silicon con memoria unificada muy alta o servidores especializados.
- Contexto y herramientas: la longitud de contexto y el soporte de tool calling no están documentados, por lo que no deben asumirse en diseños de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/hy4-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Detalles de benchmarks: ./BENCHMARKS.md (relativo al repositorio)
- Licencia: ./LICENSE (relativo al repositorio)

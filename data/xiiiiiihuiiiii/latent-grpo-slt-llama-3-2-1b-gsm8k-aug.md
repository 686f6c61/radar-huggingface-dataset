# xiiiiiihuiiiii/Latent-GRPO-SLT-Llama-3.2-1B-GSM8K-Aug

## Resumen

Latent-GRPO-SLT-Llama-3.2-1B-GSM8K-Aug es un ajuste fino con aprendizaje por refuerzo del modelo Llama-3.2-1B-Instruct de Meta, desarrollado por el usuario xiiiiiihuiiiii como implementación experimental de Selective Latent Thinking (SLT) dentro del framework Latent-GRPO. El modelo entrena una política que, en cada paso de razonamiento, decide mediante una compuerta aprendida si el paso se mantiene como una mezcla latente de los embeddings de los 10 tokens más probables o se escribe como un token explícito, comprimiendo así las cadenas de razonamiento.

La relevancia radica en su enfoque de compresión adaptativa de cadenas de pensamiento: en lugar de generar todos los tokens intermedios de forma explícita, el modelo aprende a razonar en un espacio latente cuando la compuerta lo considera adecuado, reduciendo la longitud de la cadena de razonamiento sin sacrificar precisión en tareas aritméticas. Está entrenado específicamente sobre el conjunto GSM8k-Aug y se publica junto con cabezas auxiliares (routed_head.pt y gate_head.pt) necesarias para la inferencia.

Con 1.498.482.688 parámetros y un tamaño de repositorio de 3,1 GB, el modelo está orientado a investigación en razonamiento latente y compresión de cadenas de pensamiento, no a despliegue generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2-1B-Instruct) con capa de razonamiento latente y compuerta de compresión aprendida |
| Parametros totales | 1.498.482.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (formato Hugging Face), más cabezas en PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B-Instruct, un transformer decoder-only de 1B parámetros de Meta. Sobre esta base se aplica Latent-GRPO con Selective Latent Thinking: en cada paso de pensamiento, una compuerta aprendida (gate_head.pt) decide si el paso se representa como una mezcla latente de los top-10 embeddings de tokens o como un token explícito. Las cabezas enrutadas por k (routed_head.pt) generan las representaciones latentes correspondientes. El entrenamiento se realiza con aprendizaje por refuerzo (GRPO) sobre el dataset GSM8k-Aug, orientado a tareas de razonamiento aritmético.

La innovación técnica principal es la compresión selectiva de cadenas de razonamiento: el modelo no genera todos los tokens intermedios de forma explícita, sino que aprende a mantener pasos intermedios en espacio latente cuando la compuerta lo determina, reduciendo la longitud media de la cadena de razonamiento (según la model card, 15,50 tokens en GSM8k, 8,00 en SVAMP y 8,60 en MultiArith). No se documentan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo DPO o RLHF adicional más allá del propio GRPO.

## Capacidades

- Generacion de texto y razonamiento aritmetico en tareas de matematicas de primaria (GSM8k y variantes).
- Razonamiento con compresion latente: pasos intermedios representados como mezcla de top-10 embeddings en lugar de tokens explicitos.
- Cadena de pensamiento adaptativa controlada por una compuerta aprendida por paso.
- Soporte de conversacion (hereda el formato conversacional de Llama-3.2-1B-Instruct).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion disponible.
- Capacidades multilingues: no disponibles (los idiomas no se especifican en la model card).

## Casos de uso

- Investigacion en compresion de cadenas de razonamiento: el modelo sirve como referencia reproducible para estudiar como la compuerta SLT decide entre pasos latentes y explicitos, comparando longitud de cadena y precision frente a Latent-GRPO sin compresion selectiva.
- Evaluacion de razonamiento aritmetico en benchmarks controlados: uso en los cuatro conjuntos de test (GSM8k, GSM-Hard, SVAMP, MultiArith) para medir precision y longitud de razonamiento con el script eval.sh del repositorio SLT.
- Experimentos de ablacion sobre el numero de tokens top-k en la mezcla latente: el modelo permite variar la representacion latente y medir el impacto en tareas de aritmetica.
- Desarrollo de tecnicas de inferencia eficiente en tokens: como caso de estudio para reducir el coste de generacion en cadenas de pensamiento largas manteniendo precision en problemas de varios pasos.
- Base para ajustes posteriores en dominios aritmeticos especificos: al partir de Llama-3.2-1B-Instruct y estar entrenado en GSM8k-Aug, puede servir como punto de partida para RL sobre otros datasets de razonamiento.
- Docencia e investigacion sobre GRPO y razonamiento latente: el repositorio incluye codigo de evaluacion y cabezas auxiliares que facilitan reproducir el pipeline completo en un entorno controlado.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision en % / longitud de razonamiento en tokens):

| Benchmark | Precision (%) | Longitud de razonamiento |
|---|---|---|
| GSM8k | 77,07 | 15,50 |
| GSM-Hard | 17,97 | 15,40 |
| SVAMP | 61,54 | 8,00 |
| MultiArith | 99,07 | 8,60 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en fp16 para los pesos del modelo (1,5B parametros), mas memoria para las cabezas auxiliares y el contexto; en cuantizacion de 8 bits o 4 bits el requisito baja aproximadamente a 1,5-2 GB y 1 GB respectivamente (estimacion, no documentada oficialmente).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o superior (RTX 3060, RTX 4070, RTX 4090) para inferencia en fp16; A100 o H100 no son necesarias para un modelo de 1B.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: el flujo oficial usa el entorno de evaluacion del repositorio SLT con transformers==4.51.1 y el script eval.sh; los tags del Hub indican compatibilidad con text-generation-inference y endpoints compatibles. No se documenta soporte oficial para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Latent-GRPO-SLT-Llama-3.2-1B-GSM8K-Aug | 1,5B | no disponible | Razonamiento latente con compuerta SLT sobre Llama-3.2-1B-Instruct | llama3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | no disponible en la informacion | Modelo base conversacional de Meta | llama3.2 | Hugging Face (oficial) |
| Latent-GRPO (framework base) | depende del modelo base | no disponible | Razonamiento latente sin compresion selectiva | no disponible | GitHub (DJC-GO-SOLO/Latent-GRPO) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion con 28 descargas y 0 likes; no hay evidencia de validacion en produccion.
- Entrenado especificamente sobre GSM8k-Aug; el rendimiento en GSM-Hard cae a 17,97 %, lo que indica poca generalizacion a problemas aritmeticos mas dificiles.
- Requiere las cabezas auxiliares (routed_head.pt y gate_head.pt) y el entorno de evaluacion del repositorio SLT; no es un modelo desplegable directamente solo con los pesos del Hub.
- Dependencia de una version concreta de transformers (4.51.1), lo que puede complicar la integracion en entornos actualizados.
- Licencia llama3.2: restricciones de uso comercial segun los terminos de la licencia de Llama 3.2 de Meta; es necesario revisar las condiciones antes de cualquier uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada; no se recomienda asumir la ventana nativa de Llama-3.2 sin verificacion.
- Riesgo de alucinacion inherente a modelos de 1B parametros, especialmente fuera del dominio aritmetico de entrenamiento.
- La compuerta aprendida puede introducir comportamientos no interpretables en la seleccion de pasos latentes frente a explicitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiiiiiihuiiiii/Latent-GRPO-SLT-Llama-3.2-1B-GSM8K-Aug
- Paper (arXiv): https://arxiv.org/abs/2605.25745
- Codigo (repositorio SLT, carpeta latent_grpo_slt): https://github.com/hunshi34/SLT/tree/main/latent_grpo_slt
- Pagina del proyecto: https://hunshi34.github.io/SLT/
- Framework Latent-GRPO: https://github.com/DJC-GO-SOLO/Latent-GRPO
- Dataset de evaluacion (Latent-Reasoning-Data): https://huggingface.co/datasets/DJCheng/Latent-Reasoning-Data
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

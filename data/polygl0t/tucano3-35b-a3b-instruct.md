# Polygl0t/Tucano3-35B-A3B-Instruct

## Resumen

Tucano3-35B-A3B-Instruct es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Polyglot (Universidad de Bonn), afinado para instrucciones y conversación en portugués como idioma principal. Se construye sobre Tucano3-35B-A3B-Base mediante ajuste supervisado (SFT) sobre aproximadamente 3,8 millones de conversaciones y posterior optimización de preferencias con APO sobre unas 340 000 parejas.

El modelo emplea una arquitectura híbrida Transformer con atención completa en 10 capas y atención lineal en las otras 30, con 256 expertos enrutados por capa y top-8 por token. De sus 33,85 mil millones de parámetros totales solo unos 2,65 mil millones están activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Su ventana de contexto alcanza los 131 072 tokens.

Su relevancia radica en ser una alternativa abierta (licencia Apache 2.0) orientada al portugués con un tokenizador diseñado específicamente para ese idioma, lo que mejora la eficiencia de tokenización respecto a tokenizadores genéricos. No es un modelo de razonamiento: no emite trazas de pensamiento ni etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido con mezcla de expertos (`Qwen3_5MoeForCausalLM`); atención completa en 10 capas (cada cuarta) y atención lineal en 30 |
| Parametros totales | 33 854 190 208 (33,85 B) |
| Parametros activos | ~2,65 B por token |
| Longitud de contexto | 131 072 tokens (RoPE lineal, factor 8, `rope_theta` 10 000 000, factor rotatorio parcial 0,25) |
| Tipos de cuantizacion | BF16 (pesos originales), FP8 (variante separada), GGUF BF16, Q8_0 y Q4_K_M (variante separada) |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only híbrido con 40 capas y tamaño oculto de 2048. La atención usa 16 cabezas de consulta y 2 cabezas KV (GQA) con dimensión de cabeza 256; 10 capas emplean atención completa y 30 atención lineal. La mezcla de expertos consta de 256 expertos enrutados por capa con enrutamiento top-8 por token, tamaño de experto 512, más un experto compartido de tamaño 512. El vocabulario es de 51 440 tokens con el tokenizador Tucano, con embeddings de entrada y salida no atados.

El entrenamiento parte de Tucano3-35B-A3B-Base y aplica SFT sobre ~3,8 M de conversaciones (dataset `Polygl0t/gigaverbo-v3-sft`) seguido de optimización de preferencias APO sobre ~340 000 parejas (`Polygl0t/gigaverbo-v3-preferences`). Los pesos se entrenaron en precisión mixta BF16 con matmuls TF32. El modelo se probó con `transformers>=5.14.0` y `vllm>=0.28.0`. La plantilla de chat es de estilo ChatML (`<|im_start|>role` ... `<|im_end|>`) y el modelo no tiene modo de razonamiento.

## Capacidades

- Generación de texto y conversación multi-turno en portugués e inglés.
- Seguimiento de instrucciones y uso como asistente conversacional.
- Generación de código (el modelo declara soporte de código entre sus idiomas).
- Tokenización eficiente para portugués gracias al tokenizador Tucano.
- Ventana de contexto extendida de 131 072 tokens para documentos largos.
- No dispone de modo de razonamiento: no genera trazas de pensamiento ni etiquetas think.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Asistente conversacional en portugués: atención al cliente automatizada con conversaciones multi-turno gracias a la ventana de 131 072 tokens y a la plantilla ChatML.
- Procesamiento de documentos largos en portugués: resumen o extracción de información sobre textos que superan la ventana típica de modelos más pequeños.
- Generación de código en pipelines de desarrollo: el modelo soporta código y puede integrarse vía Transformers o vLLM en herramientas de autocompletado o revisión.
- Chatbot de soporte para mercados lusófonos: el tokenizador específico para portugués reduce el número de tokens por palabra y abarata la inferencia.
- Despliegue en GPU de gama alta con vLLM: la variante FP8 permite servir el modelo en GPUs con soporte nativo de FP8.
- Despliegue en entornos con llama.cpp: la variante GGUF Q4_K_M permite ejecutar el modelo en hardware más modesto.
- Fine-tuning adicional sobre dominio específico: al estar bajo Apache 2.0 y publicarse registros de entrenamiento, es viable adaptarlo a tareas concretas.

## Benchmarks y rendimiento

La model card incluye una comparativa con 7 modelos abiertos (modo razonamiento desactivado) evaluados en BF16 sobre nueve benchmarks en portugués con la misma configuración de harness. La tabla completa no está disponible en la información proporcionada; solo se confirma que la comparativa existe y que la media es la media simple de los nueve benchmarks. Los modelos comparados mencionados incluyen S5-nano, Tucano3-4B-Instruct, Qwen3-4B, lumi-4b y AMALIA-9B-0626-DPO.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 68 GB para los pesos, más memoria para KV cache y activaciones; se recomienda al menos 80 GB.
- VRAM estimada en FP8: alrededor de 34 GB para pesos, apto para GPUs con soporte FP8 nativo.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 20-25 GB, apto para GPUs consumer de gama alta como RTX 4090 (24 GB) con margen ajustado.
- GPUs recomendadas: A100 80 GB, H100 80 GB para BF16; GPUs con FP8 nativo para la variante FP8; RTX 4090 para cuantizaciones GGUF bajas.
- Opciones de despliegue: Transformers (>=5.14.0), vLLM (>=0.28.0), llama.cpp y aplicaciones compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tucano3-35B-A3B-Instruct | 33,85 B totales / ~2,65 B activos | 131 072 | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| Tucano3-4B-Instruct | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-4B | no disponible | no disponible | no disponible | no disponible |
| AMALIA-9B-0626-DPO | no disponible | no disponible | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada. La model card indica que Tucano3-35B-A3B-Instruct se compara con siete modelos abiertos en nueve benchmarks en portugués, pero no se incluyen los resultados numéricos.

## Limitaciones y advertencias

- No es un modelo de razonamiento: no genera trazas de pensamiento ni etiquetas think, lo que limita tareas que requieren razonamiento explícito multi-paso.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación.
- Limitaciones de idioma: el modelo está orientado al portugués y al inglés; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft.
- El modelo se probó con versiones específicas de Transformers (>=5.14.0) y vLLM (>=0.28.0); versiones anteriores pueden no ser compatibles.
- El repositorio principal contiene pesos BF16 de 67,7 GB; para despliegues con menos memoria hay que usar las variantes FP8 o GGUF publicadas por separado.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct-FP8
- Variante GGUF: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Instruct-GGUF
- Dataset SFT: Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: Polygl0t/gigaverbo-v3-preferences
- Paper (arXiv): 2603.03543

# OpenVINO/Llama-3.1-8B-Instruct-int4-gq-ov

## Resumen

OpenVINO/Llama-3.1-8B-Instruct-int4-gq-ov es una version cuantizada a int4 en formato OpenVINO del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el proyecto OpenVINO de Intel. Su proposito es ofrecer el modelo Llama 3.1 de 8 mil millones de parametros en un formato optimizado para inferencia en hardware Intel, incluyendo aceleracion por NPU en plataformas Intel Core Ultra 200V y Core Ultra Series 3.

El modelo conserva las capacidades del Llama 3.1 8B Instruct original (generacion de texto, razonamiento, codigo, tool calling y soporte multilingue en ocho idiomas) pero con pesos cuantizados a 4 bits mediante cuantizacion de grupo (GQ, group quantization), lo que reduce el tamano del repositorio a 4,7 GB y permite ejecutarlo en equipos con recursos limitados. La cuantizacion reduce la huella de memoria y acelera la inferencia en CPU y NPU, a costa de una ligera perdida de precision respecto al modelo en BF16.

Es relevante porque facilita el despliegue local de un modelo de 8B con ventana de contexto de 128K tokens en portatiles y equipos de escritorio con procesadores Intel, sin necesidad de GPU dedicada, usando el runtime de OpenVINO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | int4 con cuantizacion de grupo (int4-gq) en formato OpenVINO |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | OpenVINO IR (modelo convertido con OpenVINO) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only con normalizacion RMSNorm, atencion con RoPE (Rotary Position Embeddings) y activacion SwiGLU en las capas feed-forward. Llama 3.1 amplia la ventana de contexto a 128K tokens respecto a Llama 3 y utiliza un tokenizador con vocabulario de 128.256 tokens. El modelo Instruct se ha alineado mediante fine-tuning supervisado y RLHF (preferencia humana) segun la documentacion oficial de Meta.

Esta version concreta no ha sido reentrenada: OpenVINO aplica un proceso de cuantizacion post-entrenamiento (PTQ) a int4 con cuantizacion de grupo sobre los pesos del modelo original, generando un artefacto en formato OpenVINO IR optimizado para ejecucion en CPU y NPU de Intel. No se dispone de informacion detallada en la ficha sobre el algoritmo exacto de cuantizacion (calibracion, tamano de grupo) ni sobre la perdida de precision medida.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Matematicas y calculo basico-intermedio.
- Soporte de tool calling / function calling (heredado de Llama 3.1 Instruct).
- Razonamiento multi-paso y uso en flujos de agentes.
- Capacidades multilingues en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ventana de contexto larga de hasta 128K tokens (segun el modelo base).
- Ejecucion optimizada en NPU Intel Core Ultra 200V y Core Ultra Series 3, ademas de CPU.

## Casos de uso

- Asistente local en portatiles Intel: el modelo puede ejecutarse en la NPU de un Core Ultra 200V, permitiendo un asistente conversacional sin conexion a la nube y con bajo consumo energetico.
- Atencion al cliente automatizada: con 128K tokens de contexto puede gestionar conversaciones multi-turno largas y mantener el historial de la sesion, aunque la cuantizacion int4 puede afectar a la calidad en contextos muy extensos.
- Generacion de codigo en entornos de desarrollo locales: soporta tool calling y puede integrarse en asistentes de IDE o pipelines de revision de codigo en equipos sin GPU dedicada.
- Procesamiento de documentos largos: resumen, extraccion de informacion y preguntas sobre documentos extensos aprovechando la ventana de 128K tokens.
- Chatbot multilingue para mercados europeos: cubre espanol, aleman, frances, italiano y portugues, adecuado para despliegues en tiendas o aplicaciones de atencion al publico.
- Prototipado e investigacion en IA en el borde (edge AI): permite experimentar con un modelo instruct de 8B en hardware consumer Intel para validar ideas antes de escalar a infraestructura mayor.
- Clasificacion y etiquetado de texto en lote: ejecucion en CPU con OpenVINO para tareas de procesamiento por lotes donde no se requiere baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,7 GB en disco; la inferencia en int4 requiere aproximadamente 5-6 GB de memoria (pesos mas overhead de activaciones y KV cache). Con contexto de 128K tokens, la KV cache puede incrementar considerablemente el consumo de memoria.
- GPU recomendadas: no se indica soporte GPU en la ficha; el modelo esta orientado a CPU y NPU de Intel.
- NPU: optimizado para Intel Core Ultra 200V (Lunar Lake) y Core Ultra Series 3.
- Cabe en hardware consumer: si, en equipos con CPU Intel y al menos 8 GB de RAM; en NPU de Core Ultra 200V.
- Opciones de despliegue: runtime de OpenVINO (Python, C++), OpenVINO GenAI, integracion con Optimum-Intel y herramientas de Intel para NPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVINO/Llama-3.1-8B-Instruct-int4-gq-ov | 8B | 128K | int4-gq (OpenVINO) | llama3.1 | Hugging Face (gated) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | BF16/FP16 | llama3.1 | Hugging Face (gated) |
| Llama-3.1-8B-Instruct GGUF (comunidad) | 8B | 128K | Q4_K_M, Q5_K_M, etc. | llama3.1 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | BF16, GGUF | Apache 2.0 | Hugging Face |

La principal diferencia frente al modelo original y las versiones GGUF es el formato OpenVINO IR y la optimizacion especifica para NPU Intel. Frente a Mistral-7B-Instruct-v0.3, Llama 3.1 8B ofrece mayor contexto (128K frente a 32K) y mas idiomas oficiales, pero con licencia mas restrictiva (llama3.1 frente a Apache 2.0).

## Limitaciones y advertencias

- La cuantizacion int4 introduce perdida de precision respecto al modelo en BF16; puede degradar el rendimiento en tareas de razonamiento complejo, matematicas y generacion de codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no debe usarse como fuente de verdad sin verificacion.
- Acceso restringido (gated): requiere aceptar las condiciones de la licencia Llama 3.1 en Hugging Face antes de descargar.
- Licencia llama3.1: impone restricciones de uso comercial (politica de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia comercial adicional) y obligaciones de atribucion.
- El modelo esta optimizado para hardware Intel; en otras plataformas puede requerir conversion o no aprovechar la aceleracion NPU.
- La ventana de 128K tokens es teorica; en la practica, la calidad puede degradarse en contextos muy largos y el consumo de memoria de la KV cache crece con la longitud.
- Soporte multilingue oficial limitado a ocho idiomas; el rendimiento en idiomas no listados puede ser pobre.
- No se dispone de datos publicados de benchmarks especificos para esta version cuantizada, por lo que no se puede verificar la magnitud de la perdida de precision.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Llama-3.1-8B-Instruct-int4-gq-ov
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Documentacion de OpenVINO: https://docs.openvino.ai
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/

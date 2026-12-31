# Xylolabs/Qwen3.5-2B-NPU40

## Resumen

Qwen3.5-2B-NPU40 es una version cuantizada y empaquetada del decoder de texto de Qwen/Qwen3.5-2B, distribuida por Xylolabs para su ejecucion en tarjetas NPU PCIe mediante su compilador xylo-npu-compiler. El modelo base es un modelo de lenguaje causal de 2.000 millones de parametros con arquitectura hibrida de Gated Delta Networks y atencion con compuerta, con 262.144 tokens de contexto nativo y capacidad de vision en su version original. Esta variante concreta conserva unicamente el decoder de texto, cuantizado en W8A16 (Global8) y empaquetado en el formato propietario n40pack.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un artefacto de despliegue para hardware NPU especifico de Xylolabs. El paquete pesa 2,94 GB y esta pensado para cargarse con npu40-rt, no con los runners habituales de Hugging Face Transformers, vLLM, llama.cpp u Ollama. La licencia del artefacto compilado es propietaria (Xylolabs Proprietary License 1.0), mientras que el modelo original de Qwen se mantiene bajo Apache 2.0.

Para desarrolladores e investigadores, el interes esta en evaluar si esta ruta de despliegue encaja en su infraestructura: exige hardware NPU compatible, acepta el formato n40pack y asume una licencia propietaria sobre los pesos reempaquetados. Ademas, la model card advierte de que los archivos usan el layout de contenedor anterior, por lo que npu40-rt solo podra cargarlos despues de sustituirlos por copias convertidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) y Gated Attention, con FFN; layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE en el modelo base de 2B) |
| Longitud de contexto | 262.144 tokens nativamente |
| Tipos de cuantizacion | W8A16 (Global8) |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | xylolabs-proprietary-1.0 (artefacto compilado); el modelo base Qwen/Qwen3.5-2B bajo Apache 2.0 |
| Formato de pesos | n40pack (archivo `qwen35_2b_w8a16o16_global8.n40pack`, 2,94 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida: 24 capas organizadas en 6 bloques que alternan tres subbloques de Gated DeltaNet (atencion lineal, con 16 cabezas para V y 16 para QK, dimension de cabeza 128) y un subbloque de Gated Attention (8 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64). La dimension oculta es 2048, el FFN tiene dimension intermedia 6144 y el embedding de tokens (emparejado con la salida LM) es de 248.320 entradas. Se entreno con MTP (multi-token prediction) en varios pasos. En su version original incluye un codificador de vision, pero este paquete NPU40 contiene solo el decoder de texto.

Segun la model card de Qwen, el entrenamiento combino preentrenamiento y postentrenamiento, con enfasis en aprendizaje multimodal temprano, RL escalado a entornos de millones de agentes y cobertura de 201 idiomas y dialectos. La informacion proporcionada no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset para esta variante. La cuantizacion W8A16 y el empaquetado n40pack, junto con la compilacion para NPU, son obra de Xylolabs (Jiyong Youn, hletrd) mediante su herramienta xylo-npu-compiler.

## Capacidades

- Generacion de texto en modo instructivo y, segun el modelo base, con etiquetas think para razonamiento.
- Razonamiento, codigo, matematicas y comprension visual en el modelo original; esta variante NPU40 solo incluye el decoder de texto.
- Capacidad de 262.144 tokens de contexto, adecuada para documentos largos y conversaciones extensas.
- Soporte multilingue amplio: la model card del base cita 201 idiomas y dialectos; las etiquetas de este repo enumeran en, zh, ko y multilingual.
- Cabe esperar soporte de tool calling y uso agente heredado del modelo base, aunque la informacion proporcionada no lo detalla para esta compilacion.
- Ejecucion exclusiva en tarjetas NPU PCIe compatibles mediante npu40-rt y xylo-npu-compiler.

## Casos de uso

- Atencion al cliente multiusuario: el contexto de 262.144 tokens permite arrastrar historiales e historicos de tickets largos en una sola ventana, con el modelo ejecutandose en NPU si la infraestructura del centro de datos ya dispone de esas tarjetas.
- Extraccion y analisis de documentos extensos: el contexto nativo permite procesar informes, contratos o expedientes completos sin troceado agresivo, siempre que el pipeline de inferencia use npu40-rt.
- Prototipado de agentes en entornos NPU: al estar compilado con xylo-npu-compiler, encaja en pruebas de arquitecturas de agentes donde ya se trabaja con hardware Xylolabs.
- Evaluacion de cuantizacion W8A16: sirve para medir la perdida de calidad de W8A16 (Global8) frente al modelo base en tareas de generacion y razonamiento.
- Despliegue en nodos con NPU y bajo consumo: con 2,94 GB de pesos, se puede colocar en tarjetas de borde o servidores de perfil reducido compatibles con NPU40.
- Generacion multilingue en ingles, chino y coreano: util para herramientas internas que atiendan mercados en esos idiomas sobre hardware NPU ya instalado.

## Benchmarks y rendimiento

La model card incluida en el repo muestra una tabla de resultados para el modelo base Qwen3.5-2B (comparado con Qwen3-4B-2507, Qwen3-1.7B y Qwen3.5-0.8B) en modo Instruct (Non-Thinking), pero el extracto disponible esta truncado y no incluye cifras completas. La informacion proporcionada tampoco incluye mediciones de rendimiento (latencia o throughput) de la variante NPU40.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; el paquete ocupa 2,94 GB en disco en formato n40pack W8A16.
- GPU recomendadas: no disponible. Este artefacto esta compilado para tarjetas NPU PCIe compatibles con npu40-rt, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se indica soporte en RTX 4090, A100, H100 u otras.
- Opciones de despliegue: npu40-rt tras convertir las copias al layout de contenedor actual, y xylo-npu-compiler para recompilacion. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI para este formato n40pack.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NPU40 | 2B | 262.144 | n40pack, W8A16 | Propietaria (xylolabs-proprietary-1.0) | HF, requiere NPU y npu40-rt |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Transformers (safetensors) | Apache 2.0 | HF; compatible con Transformers, vLLM, SGLang, KTransformers |
| Qwen3-1.7B | 1,7B | no disponible en la info | Transformers | no disponible en la info | HF |
| Qwen3-4B-2507 | 4B | no disponible en la info | Transformers | no disponible en la info | HF |

El paquete NPU40 es una ruta de despliegue especializada del mismo modelo base; para la mayoria de equipos de desarrollo, Qwen/Qwen3.5-2B en safetensors resulta mas portable y su licencia Apache 2.0 es menos restrictiva.

## Limitaciones y advertencias

- Licencia propietaria (xylolabs-proprietary-1.0) sobre el artefacto compilado; las condiciones de uso comercial no se detallan en la informacion proporcionada y deben revisarse en el archivo LICENSE del repo.
- Solo contiene el decoder de texto: no hay capacidad de vision aunque el modelo base incluya codificador visual.
- El layout de contenedor es el anterior; npu40-rt solo podra cargar los archivos tras sustituirlos por copias convertidas.
- Dependencia de hardware NPU de Xylolabs; no es ejecutable en GPU convencionales segun la informacion disponible.
- Riesgo de alucinacion tipico de modelos de 2B, acentuado por la cuantizacion W8A16 en tareas de razonamiento complejo.
- Cobertura de idiomas en las etiquetas de este repo limitada a en, zh, ko y multilingual, aunque el base cite 201 idiomas.
- Modelo base orientado a prototipado, fine-tuning y research, no a despliegues criticos sin validacion previa.
- Sin datos publicados de benchmarks completos ni de latencia o throughput para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Repositorio del compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai

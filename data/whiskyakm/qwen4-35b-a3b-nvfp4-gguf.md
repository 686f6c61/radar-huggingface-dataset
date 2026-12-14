# WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). El autor de esta conversión es WhiskyAKM, que publica los pesos listos para su uso con llama.cpp y otros runtimes compatibles con GGUF. El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros en el tronco principal y 3B parámetros activos por token, al que se añade una capa PLE (probablemente "parallel layer experts" o similar) de 20B parámetros adicionales, alcanzando un total de 55.518.086.624 parámetros según los metadatos del Hub.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de 55B parámetros en hardware de consumo, gracias a la cuantización NVFP4 (formato de 4 bits con escalado por bloques) combinada con la posibilidad de descargar la capa PLE a SSD. El modelo soporta entradas de imagen y texto (pipeline image-text-to-text) y está etiquetado como multilingüe. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El repositorio ocupa 116,1 GB e incluye múltiples variantes de cuantización, un proyector multimodal (`mmproj.gguf`) y módulos MTP (multi-token prediction) para decodificación especulativa. La fecha de creación es el 5 de diciembre de 2026 y la última actualización el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa PLE adicional; incluye componentes SSM (state space model) según la tabla de capas del README |
| Parametros totales | 55.518.086.624 (55,5B) según metadatos del Hub; el autor indica 35B en el tronco + 20B en la capa PLE |
| Parametros activos | 3B (según model card) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de llama-cli y llama-server; no se especifica el máximo nativo) |
| Tipos de cuantizacion | NVFP4 (4 bits), Q8_0, Q5_K, IQ4_NL, F8_E4M3 (mezclas por capa); variantes: `iq4_nl-nvfp4`, `iq4_nl-nvfp4-xl`, `iq4_nl-f8-nvfp4` |
| Idiomas soportados | Multilingüe (sin listado específico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un modelo MoE de 35B parámetros con 3B activos, al que se añade una capa PLE de 20B parámetros adicionales (55B total). La tabla de capas del README menciona explícitamente capas de atención (Attn) y capas SSM (state space model), lo que sugiere una arquitectura híbrida que combina atención transformer con mecanismos de espacio de estados, aunque no se detalla la proporción ni la disposición exacta. La capa PLE puede descargarse a SSD, lo que reduce los requisitos de VRAM a costa de latencia de disco.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incluye módulos MTP (multi-token prediction) que permiten decodificación especulativa, y un proyector multimodal (`mmproj.gguf`) para el procesamiento de imágenes. La cuantización NVFP4 utiliza escalado por bloques para mantener la precisión en 4 bits, con capas sensibles (atención, SSM, FFN down) en Q8_0, Q5_K o F8_E4M3 según la variante.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Procesamiento de imágenes y texto combinados (pipeline `image-text-to-text`, proyector `mmproj.gguf`).
- Razonamiento y matemáticas: no se detalla explícitamente, pero es esperable en un modelo Qwen4 de esta escala.
- Generación de código: no se detalla explícitamente.
- Soporte multilingüe (etiqueta `multilingual`, sin listado de idiomas).
- Decodificación especulativa mediante módulos MTP (`mtp.gguf`, `mtp-nvfp4.gguf`).
- Compatibilidad con API OpenAI a través de `llama-server` (etiqueta `endpoints_compatible`).
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente multimodal en local: usar `llama-server` con `--mmproj mmproj.gguf` para responder preguntas sobre imágenes (capturas, diagramas, fotos) en un equipo con GPU de consumo, gracias a la cuantización NVFP4 que reduce el peso a ~33-37 GB.
- Procesamiento de documentos con OCR y descripción: el modelo puede recibir imágenes de páginas escaneadas y generar texto descriptivo o resúmenes, adecuado para digitalización de archivos en entornos con requisitos de privacidad (todo local).
- Chat multi-turno con contexto de 32K tokens: atención al cliente o asistencia técnica donde se necesita mantener el hilo de una conversación larga, usando `llama-cli` o `llama-server` con `-c 32768`.
- Generación de código asistida en local: aunque no se detalla el rendimiento en código, el modelo puede integrarse en editores mediante la API compatible con OpenAI de `llama-server`, con la ventaja de no enviar datos a la nube.
- Experimentación en investigación: la disponibilidad de variantes con diferentes mezclas de cuantización (KLD entre 0,085 y 0,088) permite estudiar el impacto de la cuantización en la calidad, así como probar la decodificación especulativa con MTP.
- Despliegue en entornos con VRAM limitada: la posibilidad de descargar la capa PLE a SSD permite ejecutar el modelo en GPUs con 24 GB (por ejemplo, RTX 4090) manteniendo el tronco principal en VRAM, a costa de mayor latencia.
- Traducción y contenido multilingüe: al estar etiquetado como multilingüe, puede usarse para traducción o generación de contenido en varios idiomas, aunque no se especifica la lista exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye valores de KLD (divergencia KL) para las variantes de cuantización: 0,088 para `iq4_nl-nvfp4`, 0,086 para `iq4_nl-f8-nvfp4` y 0,085 para `iq4_nl-nvfp4-xl`. No se proporcionan métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo principal `iq4_nl-nvfp4.gguf` ocupa 33,0 GB; las variantes `xl` y `f8` ocupan 37,0 GB. Si se descarga la capa PLE a SSD, la VRAM necesaria se reduce considerablemente (no se especifica la cifra exacta, pero el tronco principal de 35B en NVFP4 podría ocupar del orden de 15-20 GB).
- GPU recomendadas: para ejecución completa en VRAM, se necesita una GPU con al menos 40 GB (A100 40GB, A6000 48GB, H100). Para ejecución con PLE en SSD, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podría ser suficiente, aunque no se confirma.
- Cabe en GPU de consumo: sí, con la variante que descarga PLE a SSD y usando `llama.cpp` con offloading parcial; no cabe entera en VRAM de 24 GB sin esa técnica.
- Opciones de despliegue: `llama-cli`, `llama-server` (API compatible con OpenAI), y cualquier runtime compatible con GGUF (llama.cpp, Ollama, etc.). El README solo documenta llama.cpp.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que el modelo base Qwen/Qwen4-35B-A3B es la referencia directa, pero no se han encontrado datos de rendimiento de alternativas de la misma categoría (MoE multimodal de ~35B-55B) en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | 55,5B totales / 3B activos | 32.768 (usado en ejemplos) | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo multilingüe entrenado con datos web, es probable que herede sesgos de esos datos, pero no hay información concreta.
- Riesgo de alucinación: no se cuantifica; como todo modelo generativo, puede producir información falsa, especialmente en tareas de razonamiento o con imágenes ambiguas.
- Limitaciones de contexto: el contexto usado en los ejemplos es de 32.768 tokens; no se especifica si el máximo nativo es mayor. La ventana efectiva puede verse reducida por la cuantización.
- Limitaciones de idioma: aunque se etiqueta como multilingüe, no se lista qué idiomas están soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y se atribuya al autor original. No hay restricciones adicionales conocidas.
- Caveats para producción: la cuantización NVFP4 introduce pérdida de precisión (KLD ~0,085-0,088), que puede afectar a tareas sensibles. La descarga de la capa PLE a SSD incrementa la latencia y requiere almacenamiento rápido (NVMe). El modelo no ha sido validado en benchmarks estándar en esta ficha, por lo que se recomienda evaluarlo en el caso de uso concreto antes de desplegarlo. La fecha de creación (diciembre de 2026) y la ausencia de datos de entrenamiento impiden verificar su procedencia completa.

## Enlaces

- Hugging Face: https://huggingface.co/WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp

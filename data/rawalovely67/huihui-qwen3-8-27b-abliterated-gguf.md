# Rawalovely67/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen
Huihui-Qwen3.8-27B-abliterated-GGUF es una cuantizacion en formato GGUF de una version "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Rawalovely67 y derivada del trabajo original de huihui-ai. La abliteracion es una tecnica de intervencion sobre los pesos que elimina la direccion de activacion asociada a las respuestas de rechazo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. El resultado es un modelo conversacional multimodal (pipeline image-text-to-text) de aproximadamente 27.320 millones de parametros.

El repositorio agrupa multiples variantes de cuantizacion, desde BF16 hasta esquemas ternarios de 2 bits (serie Ternary, basada en prism-ml/Ternary-Bonsai-2), pasando por series UD/UD-DW de unsloth, GSQ-RCO de ISTA-DASLab, Swift y Underdog-Saluki. Incluye tambien un parche (patch-unsloth) que permite aplicar la abliteracion sobre las cuantizaciones oficiales de unsloth sin duplicar almacenamiento, y un fichero mmproj para el codificador visual.

Es relevante para quienes necesitan un modelo de 27B sin filtros de rechazo, con contexto muy largo (hasta 1.048.576 tokens mediante RoPE escalado tipo YaRN) y opciones de despliegue en hardware de consumo mediante llama.cpp. La licencia declarada es Apache 2.0. El repositorio ocupa 865,3 GB por la acumulacion de todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (hybrid-attention) y MTP; derivada de Qwen3.8-27B |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con RoPE YaRN (escala 4) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S a BF16 (unsloth), GSQ-RCO, ternario 2-bit (PTQ1/Q2_K/Q3_K), series Swift y Underdog-Saluki |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para vision); repo tambien etiquetado como transformers |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida y modulo MTP (multi-token prediction), segun los tags y las notas de la model card. La abliteracion se aplica seleccionando y modificando los pesos de determinadas capas: en las versiones mas recientes solo se abliteran las capas 17 a 52 (indexacion 0-based), mientras que las 15 primeras se mantienen intactas; en las series Swift, Underdog-Saluki, Ternary, GSQ-RCO y UD-DW solo se abliteran las capas 22 a 52. Las cabezas MTP y el modulo visual no se modifican.

El proceso de cuantizacion es no estandar: los pesos objetivo de la abliteracion (token_embd, output, ffn_down, ssm_out, attn_output) se convierten a Q8_0 en las variantes inferiores a Q8_0 (sufijo K_L) y a BF16 en la version Q8_0_L, para preservar la calidad de respuesta. Por ello, algunos ficheros Q2_K_L pueden resultar mayores que los Q3_K o Q4_K. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1M tokens con YaRN).
- Procesamiento de imagen y texto (image-text-to-text) mediante el fichero mmproj.
- Razonamiento y respuesta sin rechazos ante peticiones que el modelo base filtraria (abliterated/uncensored).
- Soporte de decodificacion con llama.cpp, con flags para Flash Attention, cache K/V en BF16 y rope-scaling YaRN.
- Compatibilidad con endpoints (tag endpoints_compatible) y plantillas Jinja (--jinja).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion y rechazos: permite estudiar como la abliteracion afecta al comportamiento del modelo comparando las variantes abliteradas con el Qwen3.8-27B original en tareas controladas.
- Procesamiento de documentos largos: con 1M tokens de contexto via YaRN se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes y texto combinados: el mmproj permite tareas de descripcion, extraccion de informacion o VQA en pipelines locales.
- Despliegue en hardware de consumo: las cuantizaciones ternarias de 2 bits y las series UD-IQ1_S reducen el peso para ejecucion on-device con llama.cpp (CUDA o Metal).
- Generacion creativa sin filtros: escritura de ficcion o guiones donde el modelo base aplicaria rechazos por contenido sensible.
- Prototipado de asistentes conversacionales: integracion via llama-server con API compatible con endpoints y plantillas Jinja.
- Evaluacion de cuantizaciones: el repositorio sirve como banco de pruebas para comparar calidad entre Q2_K_L, Q4_K_L, GSQ-RCO y esquemas ternarios sobre el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: BF16 requiere aproximadamente 55 GB solo para pesos (27,3B x 2 bytes), mas cache K/V; la configuracion de referencia usa 2x RTX 6000 Pro para BF16 con contexto de 1M.
- Cuantizaciones Q4_K_L: en torno a 15-17 GB de pesos; Q2_K_L y ternarias: aproximadamente 7-9 GB, aunque el tamano real puede diferir del nominal por la conversion de pesos a Q8_0/BF16.
- GPU recomendadas: RTX 6000 Pro (BF16, contexto largo), A100/H100 para produccion; RTX 4090 (24 GB) para Q4_K_L con contexto moderado; GPUs de 8-12 GB para cuantizaciones ternarias o IQ1_S.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas (Q2_K_L, ternario, UD-IQ1_S) con llama.cpp.
- Despliegue: llama.cpp / llama-server (incluido el fork PrismML-Eng/llama.cpp para los ficheros ternarios; el llama.cpp estandar no los ejecuta), con soporte CUDA y Metal. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | 262K nativo / 1M con YaRN | Apache 2.0 | Sin rechazos, multimodal, multiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3B | 262K nativo | Apache 2.0 | Modelo original con alineacion y rechazos |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | 262K nativo | Apache 2.0 | Cuantizaciones UD estandar, sin abliteracion |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27,3B | no disponible | no disponible | Esquema ternario de 2 bits, requiere fork de llama.cpp |

## Limitaciones y advertencias
- La abliteracion es una implementacion "cruda" y de prueba de concepto segun el propio autor; puede degradar capacidades del modelo base y aumentar la probabilidad de contenido danino o inexacto.
- Riesgo elevado de alucinacion y de respuestas sin salvaguardas; no recomendado para produccion orientada al usuario final sin moderacion externa.
- Las variantes con solo ciertas capas abliteradas (17-52 o 22-52) pueden presentar comportamiento inconsistente entre rechazos y respuestas.
- Los ficheros ternarios requieren el fork PrismML-Eng/llama.cpp; el llama.cpp estandar no los ejecuta.
- El tamano de algunas cuantizaciones no sigue el orden habitual (Q2_K_L puede superar a Q3_K) por la conversion de pesos a Q8_0/BF16.
- Idiomas soportados y soporte de tool calling no documentados; verificar antes de usarlos en produccion.
- Aunque la licencia declarada es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B y de las fuentes derivadas (unsloth, ISTA-DASLab, ConwayResearch, prism-ml) antes de uso comercial.
- Repositorio de 865,3 GB: la descarga completa es inviable para muchos entornos; seleccionar solo la variante necesaria.

## Enlaces
- Hugging Face: https://huggingface.co/Rawalovely67/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Patch unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Swift 1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Ternary Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp para ternario: https://github.com/PrismML-Eng/llama.cpp
- Tecnica de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers

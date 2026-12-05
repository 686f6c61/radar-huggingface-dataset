# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo meta-llama/Llama-3.1-8B realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de una cuantizacion generica para GPU, sino de pesos empaquetados en formatos de coma flotante por bloques (block floating point) que el hardware Tensix consume de forma nativa a traves de tt-metal y ttnn. El objetivo es ejecutar un transformer de 8.000 millones de parametros en aceleradores de inferencia de bajo consumo en lugar de GPUs convencionales.

El modelo conserva la arquitectura original de Llama 3.1 8B (transformer decoder-only denso, 32 capas, contexto de 128.000 tokens) y solo modifica la representacion numerica de los pesos. La variante BFP4 empaqueta atencion y las proyecciones gate/up del MLP en bfloat4_b, la proyeccion down del MLP en bfloat8_b y deja el resto en bf16, reduciendo el peso empaquetado a 6,967 GB frente a los 16,06 GB del BF16. La variante BFP8 usa bfloat8_b en atencion y MLP y ocupa 9,517 GB.

Es relevante porque demuestra una ruta practica para desplegar Llama 3.1 en hardware no-GPU con perdida de calidad medida y documentada: la divergencia KL media respecto a BF16 es 0,03860 para BFP4 y 0,00095 para BFP8, frente a 0,03478 de la referencia Q4_K_M de llama.cpp. El repositorio incluye scripts de empaquetado y verificacion para Tensix, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), cuantizado en block floating point para Tensix |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para el resto de tensores |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (un directorio por formato: bfp4/, bfp8/), mas scripts Python de empaquetado |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin cambios estructurales: 32 capas, atencion con RoPE, normalizacion RMSNorm y MLP con activacion SwiGLU. Lo que cambia es el esquema de cuantizacion. En el directorio bfp4/ las matrices de atencion y las proyecciones gate y up del MLP se almacenan como bfloat4_b, la proyeccion down del MLP como bfloat8_b y el resto de tensores permanece en bf16. En bfp8/ atencion y MLP completos van en bfloat8_b. Los formatos block floating point agrupan valores en bloques con un exponente compartido, lo que encaja con la unidad de computo matricial de Tensix y permite que tt-metal consuma los pesos directamente.

No hay reentrenamiento ni ajuste fino: es una cuantizacion post-entrenamiento del checkpoint original. El autor no documenta el metodo exacto de calibracion ni el numero de tokens de calibracion en la model card; solo reporta la metrica de divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M. El repositorio incluye quant4.json, que mapea cada tensor a su formato, y los scripts pack_tensix.py y verify_grid.py para empaquetar y verificar los pesos en la NPU.

## Capacidades

- Generacion de texto autoregresiva; es el checkpoint preentrenado, sin plantilla de chat ni ajuste por instrucciones.
- Razonamiento y conocimiento general heredados de Llama 3.1 8B, con la degradacion propia de la cuantizacion BFP4.
- Capacidad multilingue para los ocho idiomas declarados: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Soporte de contexto largo de hasta 128.000 tokens a nivel de arquitectura.
- Ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal, con conversion directa de tensores a bfloat4_b y bfloat8_b.
- Verificacion de ida y vuelta de pesos empaquetados con --device en verify_grid.py.
- No incluye capacidades de vision, audio ni tool calling especificas; al ser preentrenado puro, no hay modo thinking ni formato de function calling.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: desplegar Llama 3.1 8B en tarjetas Wormhole o Blackhole usando el directorio bfp4/ para maximizar densidad por dispositivo, con 6,967 GB de pesos empaquetados.
- Servicio de generacion de texto en entornos con restricciones termicas o energeticas: la NPU Tensix permite sostener carga continua sin el consumo de una GPU de datacenter, adecuado para edge o appliances.
- Prototipado de pipelines de cuantizacion: usar pack_tensix.py y verify_grid.py como referencia para portar otros checkpoints de Llama a formatos block floating point.
- Evaluacion comparativa de calidad de cuantizacion: la metrica KL publicada frente a Q4_K_M permite decidir entre bfp4/ y bfp8/ segun la tolerancia a degradacion.
- Fine-tuning ligero sobre el checkpoint base: al ser el modelo preentrenado, sirve como punto de partida para adaptaciones con LoRA antes de reempaquetar a Tensix.
- Investigacion en hardware alternativo: banco de pruebas para medir throughput y latencia de un transformer de 8B en NPU frente a GPU, con pesos ya validados para el backend ttnn.
- Generacion de texto multilingue en produccion para los ocho idiomas soportados, con especial utilidad en espanol, portugues e hindi dentro de despliegues en hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ | 6,967 | 0,03860 |
| bfp8/ | 9,517 | 0,00095 |
| BF16 (unsloth/Llama-3.1-8B) | 16,06 | 0 |
| Q4_K_M (llama.cpp) | 4,921 | 0,03478 |

La KL se calcula sobre 8.184 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano) en texto plano.

## Requisitos de hardware

- VRAM o memoria de dispositivo: 6,967 GB para bfp4/ y 9,517 GB para bfp8/ en pesos empaquetados; el resto de tensores en bf16 anade overhead.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, via tt-metal y ttnn.
- No esta pensado para GPU consumer; el ejemplo de la model card usa transformers con dtype bfloat16 y device_map="auto", pero los formatos bfloat4_b y bfloat8_b solo se materializan de forma nativa en Tensix.
- Despliegue: ttnn (ttnn.open_device, ttnn.as_tensor con TILE_LAYOUT y DRAM_MEMORY_CONFIG), scripts pack_tensix.py y verify_grid.py; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4 (este) | 8,03 B | 128k | BFP4 / BFP8 | Llama 3.1 | NPU Tensix |
| meta-llama/Llama-3.1-8B | 8,03 B | 128k | bf16 | Llama 3.1 | GPU / CPU |
| Q4_K_M de llama.cpp (referencia) | 8,03 B | 128k | Q4_K_M (4,921 GB) | Llama 3.1 | CPU / GPU |
| unsloth/Llama-3.1-8B (BF16) | 8,03 B | 128k | bf16 (16,06 GB) | Llama 3.1 | GPU |

La diferencia clave frente a las alternativas no es de calidad sino de destino de hardware: este checkpoint solo aporta ventaja en NPU Tensix, mientras que las versiones bf16 y Q4_K_M cubren GPU y CPU.

## Limitaciones y advertencias

- Es un modelo preentrenado: no sigue instrucciones ni mantiene conversacion sin un ajuste posterior; no tiene plantilla de chat.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03860, superior a la de Q4_K_M (0,03478); puede degradar tareas sensibles a precision como matematicas o codigo.
- La metrica KL solo cubre ingles y coreano; no hay validacion publicada para espanol, hindi ni tailandes, pese a estar en la lista de idiomas.
- Los pesos estan empaquetados para Tensix; fuera de ese hardware pierden su ventaja y requieren conversion.
- Riesgo de alucinacion y sesgos heredados de Llama 3.1 8B, agravados por la cuantizacion agresiva.
- Licencia Llama 3.1 Community License: uso comercial permitido con condiciones, incluidas obligaciones de atribucion ("Built with Llama") y la Acceptable Use Policy; revisar antes de produccion.
- Los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0, distinta de la del modelo.
- No hay datos publicados de latencia, throughput ni benchmarks de tarea; la evaluacion en produccion requiere medicion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Referencia BF16: https://huggingface.co/unsloth/Llama-3.1-8B
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE

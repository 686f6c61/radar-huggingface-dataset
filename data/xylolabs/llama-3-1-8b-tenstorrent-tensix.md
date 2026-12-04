# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Llama 3.1 8B de Meta, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio empaqueta el modelo base en dos formatos de bloque en coma flotante (BFP4 y BFP8), cada uno en su propia carpeta, junto con herramientas para cargar y verificar los pesos en el runtime tt-metal/ttnn.

El modelo resuelve un problema concreto de despliegue: los formatos bfloat4_b y bfloat8_b son nativos del hardware Tensix pero no son directamente compatibles con el ecosistema estandar de PyTorch/Hugging Face. Xylolabs proporciona los pesos ya reempaquetados, scripts de carga (pack_tensix.py, verify_grid.py) y una tabla de divergencia KL frente a BF16, lo que permite ejecutar Llama 3.1 8B en aceleradores Tenstorrent sin necesidad de reconvertir el modelo desde cero.

Al tratarse de una cuantizacion del modelo base (no de una variante instruct), conserva la arquitectura original de Llama 3.1 8B: transformer decoder de 8.030 millones de parametros, ventana de contexto de 128.000 tokens y soporte para ocho idiomas. Es relevante para equipos que evaluan hardware alternativo a GPU y necesitan un checkpoint listo para producir en NPU con perdida de calidad medible y controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1 8B original) |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b), BFP8 (bfloat8_b), BF16 para capas residuales |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors (empaquetado BFP para tt-metal/ttnn) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original de Meta: un transformer decoder denso con atención por grupos (GQA) y ventana de contexto extendida a 128.000 tokens. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento con un esquema de bloque en coma flotante (block floating point) compatible con las unidades de matriz de Tensix. En la carpeta bfp4, las proyecciones de atención y las puertas gate/up del MLP se almacenan en bfloat4_b, la proyección down del MLP en bfloat8_b y el resto de tensores en bf16. En la carpeta bfp8, atención y MLP completos van en bfloat8_b con el resto en bf16.

La innovacion tecnica principal es la integracion directa con el runtime tt-metal/ttnn: los pesos se empaquetan en el layout TILE con memoria DRAM del dispositivo y se verifican mediante round-trip contra PyTorch. La model card reporta la divergencia KL media frente a BF16 calculada sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,03860 para BFP4 y 0,00095 para BFP8. Como referencia, Q4_K_M de llama.cpp obtiene 0,03478, y el limite aceptado es 1,5 veces esa referencia. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata del checkpoint preentrenado.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados de Llama 3.1 8B.
- Generacion de codigo y matematicas propias del modelo base.
- Capacidades multilingues en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Contexto largo de hasta 128.000 tokens para documentos extensos.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante ttnn.
- No incluye tool calling ni modo thinking nativo (es un checkpoint preentrenado, no instruct).
- No dispone de vision ni audio.

## Casos de uso

- Despliegue en hardware Tenstorrent: equipos que ya operan aceleradores Wormhole o Blackhole pueden cargar la carpeta bfp4 o bfp8 y ejecutar inferencia sin recompilar el modelo, usando los scripts proporcionados.
- Evaluacion de hardware alternativo a GPU: permite comparar latencia, throughput y calidad (via KL) de Llama 3.1 8B en Tensix frente a A100 o RTX 4090 con las mismas metricas.
- Prototipado de bajo consumo energetico: el formato BFP4 reduce el peso empaquetado a 6,967 GB frente a 16,06 GB en BF16, lo que encaja en escenarios con restricciones de memoria DRAM en el dispositivo.
- Generacion de texto por lotes en ingles y multilingue: al ser un modelo base, sirve para tareas de continuacion, resumen extractivo o generacion de datos sinteticos en los ocho idiomas soportados.
- Investigacion en cuantizacion: la tabla de KL y los scripts de verificacion permiten estudiar el impacto de BFP4 frente a BFP8 y Q4_K_M en un mismo modelo.
- Base para fine-tuning posterior: al conservar los pesos en safetensors y bf16 en las capas residuales, puede servir como punto de partida para adaptaciones que luego se recuantizan para Tensix.
- Procesamiento de documentos largos: los 128.000 tokens de contexto permiten analizar contratos o informes extensos en una sola pasada, siempre que el runtime lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica reportada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 6,967 | 0,03860 |
| bfp8 | 9,517 | 0,00095 |
| BF16 (referencia) | 16,06 | 0 |
| Q4_K_M (llama.cpp) | 4,921 | 0,03478 |

## Requisitos de hardware

- NPU Tenstorrent Wormhole o Blackhole (requisito principal; el formato BFP es nativo de Tensix).
- Memoria DRAM del dispositivo: al menos 6,967 GB para bfp4 y 9,517 GB para bfp8 (pesos empaquetados).
- No esta pensado para ejecutarse en GPU consumer; la carga via transformers funciona en bf16 pero no aprovecha el formato BFP.
- Despliegue mediante tt-metal/ttnn y tt-forge; los scripts pack_tensix.py y verify_grid.py gestionan el empaquetado y la verificacion.
- VRAM estimada en GPU equivalente: unos 16 GB en bf16, no aplicable al caso de uso principal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (bfp4) | 8B | 128k | BFP4/BFP8 safetensors | Llama 3.1 | Hugging Face, 154 descargas |
| meta-llama/Llama-3.1-8B | 8B | 128k | BF16 safetensors | Llama 3.1 | Hugging Face (oficial) |
| Q4_K_M de llama.cpp (referencia) | 8B | 128k | GGUF | Llama 3.1 | Amplia, via llama.cpp |
| unsloth/Llama-3.1-8B | 8B | 128k | BF16 safetensors | Llama 3.1 | Hugging Face |

La diferencia clave frente a las alternativas es el empaquetado BFP especifico para Tensix; el resto de opciones requieren conversion previa para ejecutarse en NPU Tenstorrent.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no es adecuado para conversacion directa sin fine-tuning.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03860, superior a la de BFP8 (0,00095) y ligeramente por encima de Q4_K_M (0,03478); puede degradar tareas sensibles a precision.
- Dependencia de hardware Tenstorrent: el formato no es portable a GPU sin reconversion.
- Riesgo de alucinacion y sesgos heredados del modelo base de Meta, no evaluados en esta distribucion.
- La licencia Llama 3.1 impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); debe revisarse la Acceptable Use Policy.
- El repositorio ocupa 30 GB y contiene dos carpetas de formato; conviene descargar solo la variante necesaria.
- No se documentan evaluaciones de calidad mas alla de la KL ni pruebas de produccion.
- El coreano aparece en la evaluacion KL pero no figura en la lista de idiomas soportados del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Referencia BF16: https://huggingface.co/unsloth/Llama-3.1-8B
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE

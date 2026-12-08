# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una version cuantizada del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs y optimizada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo conserva la estructura y los pesos del Phi-4-mini-reasoning original, un transformer denso de aproximadamente 4.450 millones de parametros orientado a tareas de razonamiento, pero sustituye parte de los tensores por formatos de coma flotante en bloque (block floating point) propios del hardware Tensix: bfloat4_b para las capas MLP y bfloat8_b para la atencion, manteniendo el resto en bf16.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra una via practica para desplegar un modelo de razonamiento de tamano medio en hardware no-GPU (las NPU Tensix de Tenstorrent), con un empaquetado de pesos de 3,444 GB y una divergencia media medida de KL de 1,162884 respecto al modelo BF16 de referencia, calculada sobre 16.192 posiciones de texto en ingles y coreano. El repositorio incluye ademas scripts de empaquetado y verificacion (pack_tensix.py y verify_grid.py) para validar la ida y vuelta de los valores cuantizados en el dispositivo.

La ficha cubre tanto el modelo base (capacidades, contexto, licencia) como las particularidades de esta variante cuantizada, que solo declara soporte de ingles y que esta pensada, en la practica, para flujos de trabajo con tt-metal/ttnn y tt-forge. El numero de descargas (205) y la ausencia de likes indican un uso todavia muy nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Phi-4-mini-reasoning); pesos empaquetados para Tensix con block floating point |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | MLP en bfloat4_b (BFP4); atencion en bfloat8_b (BFP8); resto en bf16 |
| Idiomas soportados | en (segun model card); el calculo de KL incluye tambien texto en coreano |
| Licencia | MIT (pesos); scripts pack_tensix.py y verify_grid.py bajo Apache-2.0 |
| Formato de pesos | safetensors (carpeta bfp4/, con quant4.json e index.json); no se publican GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini, disenado por Microsoft para razonamiento de cadena de pensamiento en un tamano que cabe en entornos de inferencia modestos. Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento (estilo GPTQ, segun el nombre del repositorio de codigo tensix-bfp-gptq) que convierte los tensores de las capas MLP a bfloat4_b y los de atencion a bfloat8_b, dejando el resto de pesos en bf16. El resultado es un conjunto de pesos que ocupa 3,444 GB empaquetado y que se carga en el dispositivo Tensix mediante ttnn.as_tensor con layout TILE_LAYOUT y memoria DRAM.

La innovacion tecnica reside en el uso de block floating point (bfloat4_b/bfloat8_b), un formato nativo de los cores Tensix que comparte exponente entre bloques de valores, lo que reduce el ancho de banda de memoria y el coste de las operaciones matriciales en la NPU. El repositorio proporciona utilidades para empaquetar una matriz concreta, verificar la rejilla de cuantizacion y hacer un round-trip de los valores empaquetados contra el tensor original. No se documentan en la informacion disponible detalles sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del Phi-4-mini-reasoning (modo de razonamiento con etiquetas think).
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo, en linea con la familia Phi-4-mini.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque la evaluacion KL incluye coreano.
- No se documenta soporte de tool calling, function calling ni vision en la informacion proporcionada.
- No se documenta soporte de audio ni de agentes autonomos.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un modelo de razonamiento de 4,4B en NPU Tensix (Grayskull, Wormhole) usando tt-metal/ttnn, aprovechando el formato BFP4 para reducir el uso de memoria DRAM del dispositivo.
- Razonamiento asistido en el borde: al ocupar solo 3,444 GB empaquetado, puede integrarse en entornos con presupuesto de memoria ajustado para tareas de resolucion de problemas paso a paso.
- Generacion de codigo en pipelines internos: el modelo base esta orientado a codigo y matematicas, por lo que puede usarse para autocompletado o explicacion de fragmentos en herramientas de desarrollo.
- Prototipado de inferencia cuantizada: los scripts pack_tensix.py y verify_grid.py permiten validar la fidelidad de la cuantizacion BFP4/BFP8 antes de desplegar en produccion.
- Educacion e investigacion: util para estudiar el impacto de la cuantizacion en bloque sobre la calidad del razonamiento, comparando la KL media (1,162884) frente al modelo BF16.
- Evaluacion de portabilidad de modelos: sirve como referencia para portar otros modelos Phi a la pila tt-forge y medir la degradacion introducida por BFP4 en las capas MLP.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 3,444 GB |
| KL media respecto a BF16 | 1,162884 |
| Cobertura del calculo de KL | 16.192 posiciones (WikiText-2 test, Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es la divergencia KL frente al modelo BF16 de referencia.

## Requisitos de hardware

- Inferencia en GPU: el repositorio se puede cargar con transformers en bfloat16 y device_map="auto"; el peso del modelo base ronda los 8,9 GB en el repo, por lo que una GPU consumer con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) es suficiente para bf16, y menos si se aplica cuantizacion adicional.
- Inferencia en NPU Tensix: requiere un dispositivo Tenstorrent (Grayskull o Wormhole) y la pila tt-metal/ttnn; los pesos bfp4/ estan pensados para cargarse en DRAM del dispositivo con ttnn.as_tensor.
- Opciones de despliegue: transformers (GPU/CPU), ttnn/tt-metal (NPU Tensix), tt-forge. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| Phi-4-mini-reasoning-Tensix-BFP4-MLP (este) | 4,45B | no disponible | safetensors BFP4/BFP8 para Tensix | MIT |
| microsoft/Phi-4-mini-reasoning (base) | 4,45B | no disponible | safetensors bf16 | MIT |
| Phi-4-mini-instruct | 3,8B | no disponible | safetensors bf16 | MIT |

La comparativa se limita a la familia Phi-4-mini porque no se dispone de datos de benchmarks de esta variante frente a alternativas de otros autores. La diferencia clave frente al modelo base es el formato de pesos (BFP4/BFP8 para Tensix) y el tamano empaquetado (3,444 GB frente a los 8,9 GB del repo en bf16), a costa de una divergencia KL de 1,162884.

## Limitaciones y advertencias

- La cuantizacion BFP4 en las capas MLP introduce una divergencia medible (KL media 1,162884) respecto al modelo BF16; no es un reemplazo exacto del modelo original.
- La model card declara solo ingles como idioma soportado; el uso en castellano no esta validado y puede degradar la calidad.
- Los pesos estan empaquetados para Tensix; cargarlos fuera de esa pila requiere usar la carpeta bfp4/ con transformers y aceptar la semantica de cuantizacion, o bien reconvertir.
- El modelo base es propenso a alucinaciones en razonamiento de cadena larga, caveat que se hereda y puede amplificarse con la cuantizacion.
- No se documentan evaluaciones de sesgo ni de seguridad para esta variante.
- Licencia MIT para los pesos, lo que permite uso comercial, pero los scripts auxiliares son Apache-2.0 y deben citarse conforme a su NOTICE.
- El ecosistema es muy nicho (205 descargas, 0 likes) y la documentacion de soporte es escasa; conviene validar el despliegue antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/LICENSE

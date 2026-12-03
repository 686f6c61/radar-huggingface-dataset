# VeroLM/NoTokenLM-CodeGen-5.5

## Resumen

NoTokenLM-CodeGen-5.5 es un modelo de lenguaje especializado en generación de código desarrollado por VeroLM, derivado mediante ajuste fino del modelo base NoTokenLM-Gen-5.5. Su característica principal es que prescinde por completo de tokenizador: opera directamente sobre bytes UTF-8 (rango 0-255), de modo que la entrada y la salida son bytes crudos sin vocabulario ni BPE intermedio. Para evitar el coste de un pase completo por cada byte, agrupa los bytes en parches de longitud variable (unos 5 bytes de media en código) y ejecuta el tronco principal una vez por parche.

Se trata de un modelo de investigación de tamano reducido, con 168,9 M de parámetros totales, de los cuales 19,9 M corresponden a una tabla de embeddings de n-gramas hasheados y 4,5 M a un patcher de entropía congelado. La ventana de contexto es de 4.096 bytes, equivalente al tamano de la ventana de entrenamiento. El modelo es capaz tanto de completar código como de seguir una plantilla de instrucciones en texto plano con las marcas `### Instruction:` y `### Response:`.

Su relevancia radica en explorar una arquitectura híbrida sin tokenizador (RWKV-7 combinado con atención con compuerta) aplicada a código, un enfoque poco habitual frente a los transformers estándar con BPE. No obstante, el propio autor advierte de que se trata de un modelo pequeno cuyas salidas suelen tener la forma correcta pero con frecuencia son erróneas, por lo que deben tratarse como no fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida jerárquica byte-level: encoder local convolucional, patching por entropía, tronco de 20 capas con 5 bloques [RWKV-7, atención con compuerta, RWKV-7, RWKV-7] y decoder local |
| Parametros totales | 168,9 M (incluye tabla de embeddings hasheados de 19,9 M y patcher de entropía congelado de 4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 bytes |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; se recomienda ejecutar en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (con nota del autor sobre licencias de los datos de entrenamiento) |
| Formato de pesos | safetensors (fp32, pesos EMA del checkpoint final) |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la del modelo base NoTokenLM-Gen-5.5. Los bytes de entrada pasan por un embedding de byte, un embedding de n-gramas hasheados (órdenes 3 a 8) y características de coincidencia de sufijos ROSA, y luego por un encoder local (dos convoluciones y atención con ventana, d = 256). A continuación, un mecanismo de patching basado en entropía (máximo 16 bytes por parche) agrupa los bytes y aplica attention pooling. El tronco, de d = 768 y con SwiGLU, recorre 20 capas organizadas en 5 bloques de la forma [RWKV-7, atención con compuerta sin posición (NoPE), RWKV-7, RWKV-7]. Finalmente, un decoder local con 4 bloques de atención con ventana (d = 256) produce logits de 256 vías para el siguiente byte. Solo los parches cerrados pasan del tronco al decoder, lo que abarata la generación.

El patcher de entropía no se reentrenó para esta variante: un pequeno modelo convolucional causal congelado predice el siguiente byte y abre un nuevo parche cuando su entropía supera un umbral calibrado almacenado en `config.json`. Por eso los parches son algo más cortos en código (unos 5 bytes de media) que en texto general (unos 6). El ajuste fino se realizó durante 7.662 pasos en TPU v5e-8 sobre aproximadamente 8 GB de texto, con un presupuesto de 5,5 GB para archivos de código y 3,5 GB para datos de instrucciones de código. Los conjuntos de datos incluyen OpenCoder-LLM/opc-sft-stage2, OpenCoder-LLM/opc-annealing-corpus, nvidia/OpenCodeInstruct, m-a-p/CodeFeedback-Filtered-Instruction, ise-uiuc/Magicoder-OSS-Instruct-75K, ise-uiuc/Magicoder-Evol-Instruct-110K, bigcode/self-oss-instruct-sc2-exec-filter-50k, bigcode/the-stack-dedup y bigcode/starcoderdata. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación y completado de código en crudo, sin plantilla, a partir de un prefijo de código.
- Seguimiento de instrucciones mediante una plantilla de texto plano (`### Instruction:` / `### Response:`), sin tokens especiales.
- Soporte de conversaciones multi-turno repitiendo los bloques de instrucción y respuesta, y bloque opcional `### System:` para mensajes de sistema.
- Generación byte a byte con control de muestreo: temperatura, top-k, top-p, greedy y semilla.
- Parada de generación al emitir el byte 0 (fin de documento).
- Capacidad de copia mediante las características ROSA de coincidencia de sufijos.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada: solo se declara inglés.

## Casos de uso

- Autocompletado de código en editores: el modelo puede continuar un prefijo de función o clase directamente sobre bytes, lo que resulta útil para prototipos de herramientas de completado sin dependencia de un tokenizador concreto.
- Generación de esqueletos de funciones: dada una instrucción en la plantilla `### Instruction:`, produce la estructura de una función (firma, docstring, cuerpo), aprovechable como borrador que el desarrollador revisa y corrige.
- Experimentación en investigación sobre modelos sin tokenizador: sirve como banco de pruebas para estudiar el patching por entropía y las arquitecturas híbridas RWKV-7 con atención en tareas de código.
- Generación de ejemplos sintéticos para pruebas: puede producir fragmentos de código de forma masiva para alimentar suites de tests o datos de aumento, siempre con validación posterior.
- Docencia y demostraciones: su plantilla simple y su bajo requisito de recursos permiten ilustrar el funcionamiento de modelos byte-level en entornos académicos.
- Tareas de relleno de plantillas de código repetitivo: generación de fragmentos boilerplate (imports, definiciones de clases, estructuras de control) que luego se validan manualmente.
- No es adecuado para producción sin supervisión: dado que el autor advierte que las salidas son frecuentemente erróneas, cualquier uso debe ir acompanado de verificación automática (compilación, tests) y revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 168,9 M de parámetros en fp32, los pesos ocupan aproximadamente 0,7 GB; con overhead de activaciones y contexto de 4.096 bytes, cabe holgadamente en GPUs de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes o experimentación, una A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` y `safetensors`, requiriendo `trust_remote_code=True` porque la arquitectura se distribuye con los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y su arquitectura personalizada probablemente no sea compatible con ellos sin adaptación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoTokenLM-CodeGen-5.5 | 168,9 M | 4.096 bytes | Byte-level sin tokenizador, híbrido RWKV-7 + atención | Apache-2.0 | Hugging Face |
| NoTokenLM-Gen-5.5 (base) | No disponible | No disponible | Byte-level sin tokenizador, híbrido | No disponible | Hugging Face |
| Alternativas de código de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Calidad limitada: el autor indica explícitamente que, aunque el código suele tener la forma correcta, con frecuencia es erróneo; toda salida debe tratarse como no fiable.
- Riesgo de alucinación: al ser un modelo pequeno de investigación, puede generar APIs, funciones o sintaxis inexistentes.
- Contexto reducido: la ventana de 4.096 bytes limita el tamano de los archivos o conversaciones que puede manejar de una vez.
- Solo inglés: no se declara soporte de otros idiomas, lo que incluye instrucciones en castellano.
- Corte de caracteres multibyte: al operar sobre bytes, una generación puede terminar a mitad de un carácter UTF-8; debe decodificarse con `errors="replace"`.
- Licencia de datos: aunque los pesos son Apache-2.0, el autor remite a una nota sobre las licencias de los conjuntos de datos de entrenamiento (the-stack-dedup, starcoderdata, entre otros), que conviene revisar antes de un uso comercial.
- Dependencia de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código de la arquitectura distribuido con los pesos.
- Sin soporte documentado de tool calling, agentes ni cuantización: no se ofrecen recetas para estos escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeroLM/NoTokenLM-CodeGen-5.5
- Modelo base: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5

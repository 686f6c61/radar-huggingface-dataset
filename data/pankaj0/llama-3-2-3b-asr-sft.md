# pankaj0/llama-3.2-3b-asr-sft

## Resumen

`pankaj0/llama-3.2-3b-asr-sft` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre Llama-3.2-3B-Instruct, desarrollado por el usuario `pankaj0` y entrenado con Unsloth. Su proposito es corregir transcripciones ruidosas generadas por motores de reconocimiento automatico del habla (ASR) en dominios de ingenieria de sistemas embebidos y firmware, donde los motores genericos fallan sistematicamente con jerga tecnica, registros de hardware, direcciones de memoria y comandos de consola.

El problema que resuelve es concreto: los ASR convencionales confunden homofonos tecnicos ("cereal port" por "serial port", "COULD bus" por "CAN bus", "link reg is ter" por "link register") y destrozan identificadores como `esptool.py`, `0x1000` o `UART3`. Este adaptador toma la transcripcion cruda y devuelve texto limpio, con terminologia normalizada y con registros, direcciones hex, perifericos y comandos envueltos en retrocomillas Markdown.

Se trata de un adaptador PEFT de aproximadamente 1,3 GB sobre una base de 3B parametros, con licencia no declarada y orientado exclusivamente al ingles. Es relevante ahora por su nicho muy especifico (post-procesado ASR para documentacion tecnica) y porque demuestra un caso de uso practico de SFT con Unsloth sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2) con adaptador LoRA/PEFT |
| Parametros totales | 3B (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama-3.2-3B, no declarada en la model card) |
| Tipos de cuantizacion | El modelo base referenciado esta en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una version cuantizada a 4 bits del Llama-3.2-3B-Instruct de Meta, y se entrena mediante SFT con la libreria Unsloth. No se documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; solo se indica que el ajuste es supervisado y que el dominio objetivo son transcripciones ASR de sistemas embebidos y firmware.

La innovacion tecnica del modelo no esta en la arquitectura (que hereda integra de Llama-3.2) sino en la tarea: normalizacion de homofonos tecnicos, formateo automatico de identificadores de hardware (registros como `RCC_AHB1ENR`, `WWDG_CR`, `DMA_SxCR`, `CFSR`; direcciones como `0xE000ED28`; perifericos como `SPI1`, `UART3`, `GPIOC`; herramientas CLI como `esptool.py`, `nrfjprog`, `west build`) y conversion de registro coloquial a estilo de documentacion tecnica. La evaluacion reportada se hizo sobre un conjunto de test retenido de 30 muestras.

## Capacidades

- Correccion de errores ASR por homofonia y fonetica en dominio tecnico ("cereal stored data bus" a "serial data bus", "real thyme" a "real-time", "COULD bus" a "CAN bus").
- Formateo automatico en Markdown de registros de hardware, bitfields, direcciones hexadecimales, perifericos y comandos CLI.
- Normalizacion gramatical y de terminologia hacia estilo de documentacion de ingenieria, preservando la intencion tecnica exacta.
- Generacion de texto conversacional (pipeline `text-generation`).
- Especializacion en dominios de firmware, microcontroladores (STM32, NRF, NuttX, FreeRTOS) y depuracion con herramientas como OpenOCD.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Post-procesado de dictado tecnico en ingenieria de firmware: el modelo limpia transcripciones de reuniones o notas de voz donde aparecen nombres de registros y perifericos, devolviendo texto listo para pegar en documentacion o tickets.
- Generacion de documentacion a partir de notas de voz: un ingeniero dicta el procedimiento de configuracion de un periferico y el adaptador produce texto con `UART3`, `SPI1_CR1` y direcciones hex correctamente formateadas.
- Transcripcion de sesiones de depuracion: convierte descripciones habladas de fallos (HardFault, CFSR, bus fault) en parrafos tecnicos coherentes para informes de post-mortem.
- Asistencia en soporte tecnico: normaliza las consultas dictadas por usuarios o tecnicos antes de pasarlas a un sistema de busqueda o a un LLM mayor, reduciendo ruido de transcripcion.
- Pipeline de subtitulado o actas de charlas tecnicas: se aplica como etapa de correccion sobre la salida de un ASR generico para contenido sobre sistemas embebidos.
- Preprocesado para RAG sobre documentacion de hardware: al normalizar terminos y formatear identificadores, mejora la calidad de las consultas y de los fragmentos indexados.
- Limpieza de transcripciones de comandos de consola dictados (`nrfjprog --program s140.hex`, `west build -b nucleo_f401re`) antes de ejecutarlos o archivarlos.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre un conjunto de test retenido de 30 muestras de transcripciones ASR ruidosas de sistemas embebidos:

| Metrica | Resultado |
|---|---|
| Word Error Rate (WER) | 0,1755 (17,55 %) |
| Character Error Rate (CER) | 0,1136 (11,36 %) |
| BERTScore (F1) | 0,9787 (97,87 %) |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 3B, la huella depende de la cuantizacion de la base. En 4 bits (como la base referenciada) cabe en torno a 2-3 GB; en fp16 rondaria los 6-7 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 3070, 4060, 4070, 4090) es suficiente en 4 bits; para fp16 se recomienda 8-12 GB. Para despliegue por lotes, A100 o H100 aportan mayor throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas usando cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp/Ollama (tras fusionar el adaptador y convertir a GGUF), vLLM y TGI (fusionando el adaptador con la base), o directamente con PEFT/Transformers cargando el adaptador sobre la base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en Llama-3.2-3B-Instruct (3B parametros, licencia Llama 3.2 Community License en la base, si bien la licencia del adaptador no esta declarada). Alternativas de la misma categoria (modelos pequenos para correccion ASR o post-procesado) no estan documentadas en la informacion disponible, por lo que no se ofrece tabla comparativa con cifras.

## Limitaciones y advertencias

- La evaluacion se realizo sobre solo 30 muestras, lo que limita la robustez estadistica de las metricas reportadas.
- El modelo esta entrenado exclusivamente para ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia no declarada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Riesgo de alucinacion: al ser un modelo generativo, puede alterar identificadores tecnicos (registros, direcciones, nombres de funciones) si la transcripcion de entrada es ambigua; requiere validacion en contextos criticos.
- Es un adaptador PEFT, no un modelo autonomo: necesita cargarse junto con la base `unsloth/Llama-3.2-3B-Instruct-bnb-4bit` o una compatible.
- La model card no documenta sesgos conocidos, composicion del dataset ni proceso de filtrado; el comportamiento fuera del dominio de embebidos y firmware puede degradarse.
- No se documentan capacidades de tool calling, agentes ni contexto largo especifico del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/pankaj0/llama-3.2-3b-asr-sft
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth

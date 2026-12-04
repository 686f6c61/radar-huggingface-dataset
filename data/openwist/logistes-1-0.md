# Openwist/Logistes-1.0

## Resumen

Logistes 1.0 es un modelo de lenguaje causal especializado en tareas de contabilidad y gestion empresarial, desarrollado por Openwist. Se trata de un fine-tune con LoRA del modelo LiquidAI/LFM2.5-1.2B-Instruct, posteriormente fusionado en los pesos base para distribuirse como un unico modelo listo para inferencia en dispositivo. Con aproximadamente 1.170 millones de parametros, esta disenado para ejecutarse localmente en hardware modesto y para operar hojas de calculo mediante llamadas a herramientas.

El modelo resuelve un nicho concreto: la automatizacion de operaciones contables basicas (partida doble, calculo de IVA, margenes, conciliaciones simples) y la manipulacion programatica de hojas de calculo a traves de cinco herramientas definidas (`read_range`, `write_cells`, `add_formula`, `create_table`, `create_report`). Su relevancia actual radica en que ofrece capacidades de tool calling estructurado en un tamano de 1.2B, lo que permite despliegues en local sin depender de APIs externas.

La arquitectura subyacente es LFM2, la familia de modelos de Liquid AI optimizada para inferencia en dispositivo. El modelo se distribuye en formato Transformers (safetensors) y tambien como GGUF Q8_0 para su uso con Ollama y llama.cpp. Su licencia es la LFM Open License v1.0, que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (causal language model), fine-tune con LoRA fusionado sobre LiquidAI/LFM2.5-1.2B-Instruct |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos originales); GGUF Q8_0 disponible en repositorio separado |
| Idiomas soportados | ingles (principal) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (Transformers); GGUF Q8_0 en Logistes-1.0-GGUF |

## Arquitectura y entrenamiento

Logistes 1.0 parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo causal de la familia LFM2 de Liquid AI orientada a inferencia en dispositivo. Sobre esa base se aplico un fine-tune supervisado con LoRA de rango 16 y alpha 32 en precision fp16, centrado en tareas contables y de gestion de hojas de calculo. Los adaptadores LoRA se fusionaron posteriormente en los pesos base, de modo que el repositorio contiene un unico conjunto de pesos sin adaptadores separados.

El entrenamiento se realizo con supervision (SFT) y no se documenta en la model card el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion principal del modelo no reside en la arquitectura, sino en el formato de tool calling aprendido: las herramientas se declaran en el turno de sistema entre las etiquetas tool_list y el modelo responde con llamadas delimitadas por etiquetas tool_call, con argumentos en sintaxis tipo Python que la aplicacion debe parsear y ejecutar.

## Capacidades

- Generacion de texto y razonamiento aplicado a dominios de negocio y contabilidad.
- Calculos contables: totales por partida doble, IVA, porcentajes, margenes y conciliaciones simples.
- Tool calling estructurado con cinco herramientas: `read_range`, `write_cells`, `add_formula`, `create_table` y `create_report`.
- Manipulacion de hojas de calculo: lectura de rangos, escritura de bloques 2D, insercion de formulas y creacion de tablas formateadas.
- Generacion de informes estructurados a partir de cifras proporcionadas en la conversacion.
- Declaracion explicita de supuestos y senalizacion de entradas faltantes.
- Conversacion multi-turno con formato de chat basado en plantilla (`apply_chat_template`).
- Capacidades multilingues: limitadas al ingles como idioma principal.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de libros contables: el modelo recibe asientos en lenguaje natural y genera las llamadas necesarias para escribir debitos y creditos equilibrados en una hoja, verificando que el balance cuadre.
- Calculo de impuestos y margenes: a partir de cifras de facturacion y costes, produce formulas de IVA, porcentajes y margenes que se insertan directamente en celdas mediante `add_formula`.
- Generacion de informes financieros: con los datos de un rango leido previamente, el modelo compone un informe estructurado con titulo y secciones usando `create_report`, limitandose a las cifras de origen.
- Asistente de escritorio para pymes: al ejecutarse en local con 1.2B parametros y GGUF Q8_0, puede integrarse en una aplicacion de escritorio sin conexion a la nube, manteniendo los datos contables en el dispositivo.
- Validacion y conciliacion de extractos: el modelo lee rangos de dos hojas y propone escrituras de ajuste para cuadrar diferencias, senalando los supuestos cuando faltan datos.
- Creacion de plantillas de seguimiento: genera tablas de presupuestos, gastos o inventario con cabeceras y filas mediante `create_table`, listas para su posterior edicion manual.
- Formacion y prototipado contable: sirve como asistente didactico en entornos de aprendizaje donde se explica la logica de partida doble y se generan ejemplos de asientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB en fp16 para los pesos (1,17B parametros); en torno a 1,3-1,5 GB con GGUF Q8_0.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues en servidor, A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: Transformers (con `device_map="auto"`), llama.cpp y Ollama mediante el GGUF Q8_0 del repositorio Logistes-1.0-GGUF, que incluye un `Modelfile` listo para usar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logistes 1.0 | 1,17B | no disponible | Contabilidad y hojas de calculo con tool calling | LFM Open License v1.0 | Hugging Face (safetensors y GGUF) |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | Instrucciones generales, on-device | LFM Open License v1.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Instrucciones generales, on-device | Apache 2.0 | Hugging Face |

Frente a su modelo base, Logistes 1.0 anade el formato de tool calling especifico para hojas de calculo y el sesgo contable, a costa de perder generalidad. Frente a alternativas de tamano similar como Qwen2.5-1.5B o SmolLM2-1.7B, ofrece una especializacion vertical que estos no tienen, pero con menor cobertura idiomatica (solo ingles) y una licencia mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; su uso en castellano u otros idiomas no esta soportado y producira resultados poco fiables.
- Riesgo de alucinacion en cifras: aunque la model card indica que los resumenes deben usar solo cifras del documento fuente, no hay garantia mecanica de ello; toda salida numerica debe validarse.
- No apto para contabilidad estatutaria, declaraciones fiscales o auditoria sin revision profesional, segun la propia model card (out of scope).
- La licencia LFM Open License v1.0 no es de codigo abierto plena; deben revisarse las condiciones para uso comercial antes de integrarlo en un producto.
- El tool calling requiere que la aplicacion parsee y ejecute las llamadas; el modelo no ejecuta herramientas por si mismo y un parseo incorrecto puede provocar fallos silenciosos.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar conversaciones con documentos largos.
- El modelo depende de un system prompt especifico para comportarse correctamente; omitirlo puede degradar la calidad y la seguridad de las respuestas.
- Fine-tune de un unico autor con 435 descargas y sin benchmarks publicados; la validacion en produccion corre por cuenta del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Logistes-1.0
- Version GGUF: https://huggingface.co/Openwist/Logistes-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Perfil del autor: https://huggingface.co/Openwist
- Licencia LFM Open License v1.0: incluida en el repositorio como archivo LICENSE

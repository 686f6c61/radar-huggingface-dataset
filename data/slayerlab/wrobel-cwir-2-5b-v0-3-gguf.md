# SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF

## Resumen

Wrobel-Cwir-2.5B-v0.3-GGUF es la distribucion cuantizada en formato GGUF del modelo SlayerLab/Wrobel-Cwir-2.5B-v0.3, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo de lenguaje de 2,46 mil millones de parametros orientado a polaco como idioma principal, disenado para operar como agente autonomo de programacion y uso de herramientas dentro de Oh-My-Pi (OMP v19.7.1+), LM Studio y llama-server con la opcion --jinja.

El modelo emplea una arquitectura hibrida de 36 capas que combina ShortConv y Grouped-Query Attention, y se ha construido mediante depth up-scaling con inicializacion de bloques de identidad, seguido de preentrenamiento continuado (CPT) con presupuesto de computo equiparado y ajuste supervisado multi-turno verificado por ejecucion sobre ventanas de 32K tokens. Esta version GGUF anade unicamente el bloque de plantilla de chat Jinja embebido: enable_thinking es false por defecto (emitiendo un prefijo think cerrado) y los argumentos de llamadas a herramientas en JSON se parsean mediante fromjson, lo que permite bucles de tool calling compatibles con OpenAI sin flags adicionales en el cliente.

Su relevancia actual reside en que ofrece una alternativa local, compacta y ejecutable en CPU o GPU de consumo para flujos de agentes de codigo en un contexto de 65536 tokens, con dos cuantizaciones (Q8_0 y Q4_K_M) y un modelo base de 2,46B parametros. Requiere un runtime llama.cpp con soporte LFM3 (release b11960 o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 36 capas de ShortConv + Grouped-Query Attention |
| Parametros totales | 2.458.992.960 (2,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65536 tokens (ejemplo de despliegue con -c 65536; SFT multi-turno verificado a 32K) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0, licencia "other") |
| Formato de pesos | GGUF (convertido desde bf16 con llama.cpp b13561) |

Detalles adicionales de los artefactos:

| Fichero | Cuantizacion | Tamano | SHA256 | Uso previsto |
|---|---|---:|---|---|
| cwir-2.5b-v0.3-Q8_0.gguf | Q8_0 | 2,44 GiB (2.622.628.992 B) | be8b9ef0db1c19dd9a8ed48f43718d0edc285a345a4008efd55ca9ca99715ed9 | Uso multi-turno en OMP, codigo y tool calling |
| cwir-2.5b-v0.3-Q4_K_M.gguf | Q4_K_M | 1,43 GiB (1.536.427.136 B) | dd9621ac88b34fbb0dad4c16fc84385486b75b546f035c8e25c5cb2a401e5f1a | Portatiles, subagentes concurrentes, inferencia en CPU |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 36 capas que alterna bloques ShortConv con atencion Grouped-Query (GQA). El modelo se deriva del checkpoint base mediante depth up-scaling con inicializacion de bloques de identidad, una tecnica que amplia la profundidad sin reiniciar el apredizaje de los bloques anadidos. El preentrenamiento continuado se ejecuto con un control de coste computacional equiparado, de forma que las mejoras atribuidas al up-scaling no se confundan con mayor computo de entrenamiento.

El post-entrenamiento incluye SFT multi-turno de 32K tokens verificado por ejecucion, orientado a que el modelo decida cuando invocar herramientas y cuando responder directamente. En la cuantizada GGUF solo cambia el bloque Jinja chat_template: enable_thinking es false por defecto, emitiendo un prefijo think cerrado, y los argumentos de herramienta serializados como cadena JSON se parsean con fromjson. El numero exacto de tokens de entrenamiento, la composicion del dataset y la presencia o no de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en polaco (idioma principal) e ingles.
- Uso de herramientas y function calling compatible con la API de OpenAI, con argumentos JSON parseados via fromjson.
- Operacion como agente autonomo de programacion: decision de invocacion de herramientas en bucle multi-turno sobre el sistema OMP.
- Razonamiento multi-paso mediado por llamadas a herramientas y ejecucion de tareas en repositorio.
- Modo de pensamiento (thinking) configurable mediante la plantilla; desactivado por defecto en esta cuantizacion.
- Soporte de subagentes concurrentes (tareas paralelas) gracias a su huella reducida en Q4_K_M.

## Casos de uso

- Agente de codigo local en repositorio: el modelo decide que herramienta (lectura de ficheros, glob, grep) invocar y ejecuta bucles multi-turno sobre la API compatible de llama-server con contexto de 65536 tokens, lo que permite explorar proyectos medianos en una sola sesion.
- Sustituto local de agentes en flujos Oh-My-Pi (OMP): la cuantizacion Q8_0 se ha convertido para el bucle de decisiones de OMP v19.7.1+, y en la model card se cita una precision de decision en held-out del 60,87% (frente al 24,64% de referencia).
- Asistente de codificacion en portatil sin GPU dedicada: la variante Q4_K_M de 1,43 GiB permite inferencia en CPU o en GPUs integradas, adecuada para edicion asistida y generacion de parches en un entorno sin servidor remoto.
- Lanzamiento de subagentes concurrentes: por su tamano (1,43 GiB en Q4_K_M) puede orquestarse con varias instancias simultaneas que reciban tareas independientes del agente principal.
- Atencion en polaco y tareas de documento: el modelo esta entrenado con polaco como idioma primario, adecuado para clasificacion, resumen o generacion de texto en ese idioma.
- Integracion con LM Studio: la cuantizacion funciona en LM Studio con soporte LFM3, sirviendo como backend local para clientes de chat y automatizaciones compatibles con OpenAI.
- Evaluacion comparativa de razonamiento en tareas IFEVAL-PL y NARZĘDZIA-PL: la model card del modelo base detalla tablas de evaluacion que sirven como referencia metodologica (ver model card base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del modelo base menciona las siguientes cifras:

| Metrica | Valor | Contexto |
|---|---:|---|
| Precision de decision en OMP v19.7.1 (held-out) | 24,64% -> 60,87% | Referencia vs modelo; sin comparativa externa detallada en el README |
| NARZĘDZIA-PL | no disponible | Mencionada como evaluacion en el modelo base |
| IFEVAL-PL v4 | no disponible | Mencionada como evaluacion en el modelo base |

## Requisitos de hardware

- VRAM estimada en Q4_K_M: 1,43 GiB de pesos; con KV cache y contexto 65536 conviene prever overhead adicional (no disponible cifra exacta).
- VRAM estimada en Q8_0: 2,44 GiB de pesos; contexto largo incrementa la memoria del KV cache (no disponible cifra exacta).
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 4 GiB o mas de VRAM, y en CPUs modernas con 8 GiB o mas de RAM en Q4_K_M.
- GPUs recomendadas: RTX 3060/4060 o superiores por margen; A100 y H100 soportan el modelo sin problema pero estan sobredimensionadas.
- Opciones de despliegue: llama-server (build b11960 o posterior con soporte LFM3), llama.cpp b13561 o superior, LM Studio (con soporte LFM3) y OMP v19.7.1+ como capa de agentes. Comando de ejemplo de la model card: llama-server -m cwir-2.5b-v0.3-Q8_0.gguf --jinja -c 65536 --n-gpu-layers 99 --host 127.0.0.1 --port 1234.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de parametros de contexto de modelos comparables de tamano equivalente (2-3B) en polaco. Se indica como no disponible una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte inspiracion con la familia LFM (por el tag lfm3 y la licencia lfm1.0), pero las cifras de esos modelos no se incluyen en la informacion disponible y no se comparan aqui.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion: las salidas y las llamadas a herramientas requieren ejecucion en sandbox y no se consideran asesoramiento profesional.
- Licencia LFM Open License v1.0: el uso comercial solo se autoriza a personas o entidades juridicas que no superen 10 millones de USD de ingresos anuales (seccion 5). Revisar LICENSE para el resto de obligaciones.
- Requiere un runtime llama.cpp con soporte LFM3 (release b11960 o posterior); versiones antiguas de LM Studio informan "unsupported architecture".
- Riesgo de alucinacion en generacion y en argumentos de llamadas a herramientas; el bucle de ejecucion debe validar los argumentos JSON antes de aplicarlos.
- El modelo solo cubre polaco e ingles como idiomas de entrenamiento; en castellano el rendimiento no esta verificado.
- Recomendacion de la model card de lanzar OMP dentro del repositorio objetivo y no en %TEMP%, para acotar los escaneos de glob y grep.
- No se publican metricas de seguridad, sesgos ni robustez frente a prompt injection en el contexto de herramientas.
- Los datos de evaluacion del modelo base (NARZĘDZIA-PL, IFEVAL-PL v4) no se incluyen en el README de la cuantizacion; deben consultarse en la model card del modelo base.

## Enlaces

- Repositorio HF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Licencia (LFM Open License v1.0): fichero LICENSE dentro del repositorio
- Aviso de cambios de cuantizacion: fichero MODIFIED.txt dentro del repositorio
- Atribucion de datos de terceros: fichero THIRD_PARTY_DATA_ATTRIBUTION.md dentro del repositorio

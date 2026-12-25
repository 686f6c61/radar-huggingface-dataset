# ryugyosoft/llm-jp-4.2-8b-thinking-onw

## Resumen

`ryugyosoft/llm-jp-4.2-8b-thinking-onw` es una conversión del modelo de razonamiento japonés `llm-jp/llm-jp-4.2-8b-thinking` (desarrollado por LLM-jp, proyecto del Instituto Nacional de Informática de Japón, NII) para el motor **onw**, un runtime que ejecuta modelos de lenguaje exclusivamente sobre la NPU de Intel, sin depender de GPU. El modelo mantiene la arquitectura Llama, 8.000 millones de parámetros y un vocabulario de 197.000 tokens, pero reempaqueta los pesos en grafos estáticos cuantizados en INT4 (con la capa de salida en INT8) pensados para compilarse a la NPU de procesadores Intel Core Ultra.

La relevancia de esta versión es práctica: permite ejecutar un modelo de 8B con modo de pensamiento y soporte de *tool calling* en portátiles con NPU, con un tamaño de descarga de 5,1 GB y un uso de memoria de proceso de unos 7,0 GB. El autor reporta entre 5,6 y 9,7 tokens por segundo con decodificación especulativa EAGLE-3 activada en una NPU 3720 (Core Ultra 9 285HX), frente a 2,8-3,7 tok/s sin ella.

La ficha describe únicamente lo declarado en la model card y los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas), con cuantizacion GPTQ y grafos estaticos por segmentos |
| Parametros totales | 8B (aproximadamente; el detalle exacto no esta disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (grupo de 128) en las 32 capas; capa de salida en INT8; embebidos INT4. Existen variantes INT8 (8,8 GB) y NF4 del mismo autor |
| Idiomas soportados | Japones y ingles (ja, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos onw (`.xml` + `.bin`) compatibles con OpenVINO para NPU de Intel; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso tipo Llama de 32 capas y vocabulario de 197.000 tokens. Esta versión concreta **no se ha entrenado**: es una reconversión de los pesos del modelo base `llm-jp/llm-jp-4.2-8b-thinking`, que según la model card fue entrenado desde cero por LLM-jp con preentrenamiento similar al de la versión 4.1 y un posterior reentrenamiento de las fases siguientes. No hay Fase de RLHF/DPO documentada en esta ficha.

La innovación técnica central es la empaquetación para NPU: las 32 capas se dividen en cuatro segmentos de 8 capas más un segmento de salida; cada segmento es un grafo estático con cuantización de grupo 128 en INT4, cuantizado mediante GPTQ para compensar el error de redondeo. La capa de salida, de 197.000 tokens, es un segmento independiente en INT8 que se omite durante el procesamiento del prompt cuando no se necesitan logits. El repositorio también incluye el modelo de borrador **EAGLE-3** (`llm-jp/llm-jp-4.2-8b-thinking-eagle3`, 1 capa de atención, unos 490 millones de parámetros, Apache 2.0), que predice tres tokens a partir de las salidas de las capas 2, 16 y 29, y sirve para decodificación especulativa en gráficos de 4 tokens.

El ajuste de calidad reportado frente al modelo base en bf16, medido sobre 400 posiciones de 10 textos, es: 93,0 % de coincidencia en el token más probable y KL medio de 0,036 para la versión INT4; 96,0 % / 0,017 para NF4; y 98,3 % / 0,003 para INT8.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento obligatorio (etiquetas think en la model card, en inglés): el contenido de pensamiento se devuelve en `reasoning_content` solo cuando el modo de pensamiento está activo, y su volumen se controla con `reasoning_effort` (low/medium/high; onw usa low fuera del modo de pensamiento).
- Soporte de *tool calling* mediante la API compatible con OpenAI (`tools`), incluyendo llamadas paralelas.
- Uso como agente y razonamiento multi-paso; según la model card, la mejora principal respecto a la versión 4.1 fue en el dominio de agentes (+19,89) y razonamiento (+15,85).
- Cumplimiento de instrucciones evaluado como superior a Qwen3.5-9B, y razonamiento inferior a ese mismo modelo, según los datos del autor.
- Formato de mensajes *harmony* al estilo de gpt-oss para separar pensamiento, respuesta y llamadas a herramientas.
- Texto como única modalidad de entrada; no hay visión ni audio documentados.

## Casos de uso

- **Asistente local en portátiles con NPU:** ejecutar un modelo de 8B con modo de pensamiento íntegramente en la NPU Intel Core Ultra, sin GPU dedicada, con un consumo de memoria de proceso de unos 7 GB. Apto para entornos donde no se permite salir a la nube.
- **Servicio de chat con API compatible con OpenAI:** exponer el modelo en `http://localhost:8000/v1` y conectar aplicaciones existentes que ya consumen la API de OpenAI (clientes Python, herramientas con `base_url` configurable).
- **Agentes y automatización con herramientas:** usando `tools` y llamadas paralelas, integrar el modelo en flujos de *function calling* locales (por ejemplo, consultar ficheros, ejecutar comandos del sistema o componer respuestas a partir de resultados de herramientas).
- **Resumen y procesamiento de documentos en japonés:** procesar prompts largos con procesamiento de bloques de 64 tokens; la model card muestra un caso de resumen de 3.200 tokens con procesamiento de prompt de unos 45 segundos.
- **Generación de código y explicaciones técnicas:** la tabla de rendimiento incluye un escenario de código con 9,7 tok/s con EAGLE-3; útil para autocompletado y explicación de fragmentos en editores locales.
- **Preguntas de razonamiento en entornos sin conexión:** preguntas que requieren pensamiento previo, con la velocidad medida de 8,5 tok/s con EAGLE-3 en NPU 3720.
- **Evaluación y desarrollo de motores de inferencia:** al ser un paquete con grafos OpenVINO, sirve como caso de referencia para probar EAGLE-3 y cuantización INT4 sobre NPU.

## Benchmarks y rendimiento

La model card no incluye tablas de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) del modelo base; solo reporta un dato agregado: la media de cinco áreas (conocimiento, razonamiento, código, seguimiento de instrucciones y agentes) sube de 55,45 en la versión 4.1 a 67,14 en la 4.2, frente a 67,02 de Qwen3.5-9B. No se desglosan por benchmark individual.

Sí hay datos de rendimiento de inferencia medidos por el autor en una NPU 3720 (Core Ultra 9 285HX, Windows):

| Escenario (temperatura 0, onw 3.21.0, NPU 3720) | Sin EAGLE-3 (tok/s) | Con EAGLE-3 (tok/s) |
|---|---|---|
| Explicación en japonés | 3,6 | 7,1 |
| Código | 3,7 | 9,7 |
| Pregunta con razonamiento | 3,6 | 8,5 |
| Resumen de un texto de 3.200 tokens | 2,8 | 5,6 |

Otros datos de proceso: procesamiento de prompt de unos 71 tok/s (3.200 tokens en aproximadamente 45 s; una pregunta corta en aproximadamente 1,3 s), uso de memoria de proceso de unos 7,0 GB tras prompts largos (7,3 GB), descarga de 5,1 GB y compilación inicial de aproximadamente 6 minutos (aproximadamente 20 s en arranques posteriores).

| Calidad frente al modelo base bf16 | Coincidencia del token más probable | KL medio | KL mediana |
|---|---|---|---|
| INT4 (este modelo) | 93,0 % | 0,036 | 0,008 |
| NF4 | 96,0 % | 0,017 | 0,006 |
| INT8 | 98,3 % | 0,003 | 0,001 |

## Requisitos de hardware

- **Hardware obligatorio:** NPU de Intel Core Ultra de series 1/2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake); sistema operativo Windows 11 o Ubuntu 22.04 o superior.
- **Memoria:** el motor onw ocupa aproximadamente 7,0 GB de memoria de trabajo de proceso (7,3 GB tras prompts largos); el autor recomienda la variante NF4 en placas Lunar Lake o posteriores. No se indica capacidad de RAM mínima del sistema.
- **GPU:** no aplica; el modelo está empaquetado para ejecutarse en NPU mediante OpenVINO. No hay instrucciones para ejecutarlo en GPU en la información disponible.
- **Opciones de despliegue:** motor onw (instalación con un script de PowerShell en Windows o instalación vía curl en Ubuntu), ejecutable `onw serve <carpeta>` para modo avanzado, y servidor local con API compatible con OpenAI en `http://localhost:8000/v1`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y rendimiento:** compilación inicial de grafos para NPU de unos 6 minutos; arranques posteriores de unos 20 segundos. Generación de 5,6-9,7 tok/s con EAGLE-3 y de 2,8-3,7 tok/s sin ella en NPU 3720. Procesamiento de prompt de aproximadamente 71 tok/s.
- **Decodificación especulativa:** EAGLE-3 está activada por defecto en onw 3.10.0 o posterior en NPU 3720/4000/5010 y se desactiva con `ONW_EAGLE=0`; no se usa en modo de ahorro de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llm-jp-4.2-8b-thinking` (base, bf16) | 8B | no disponible | Media 67,14 en cinco áreas | Apache 2.0 | Hugging Face; requiere GPU o CPU con cuantizacion estandar |
| `ryugyosoft/llm-jp-4.2-8b-thinking-onw` (INT4) | 8B | no disponible | 93,0 % de coincidencia con el base, KL 0,036; 5,6-9,7 tok/s en NPU 3720 | Apache 2.0 | Hugging Face + motor onw (5,1 GB) |
| `ryugyosoft/llm-jp-4.2-8b-thinking-int8-onw` | 8B | no disponible | 98,3 % de coincidencia, KL 0,003 | Apache 2.0 | Hugging Face + motor onw (8,8 GB) |
| `ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw` | 8B | no disponible | 96,0 % de coincidencia, KL 0,017 | Apache 2.0 | Hugging Face + motor onw; recomendado en Lunar Lake y posteriores |
| Qwen3.5-9B | 9B | no disponible | Media 67,02 en cinco areas (dato citado por el autor) | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma:** el modelo está orientado a japonés e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- **Formato de pensamiento:** la model card indica que el modelo siempre piensa antes de responder y que el pensamiento se hace en inglés. El pensamiento consume parte de `max_tokens`, por lo que se recomienda fijar un límite de al menos 300 tokens; un límite bajo puede truncar la respuesta.
- **Soporte limitado de motores:** los pesos solo funcionan con el motor onw y la NPU de Intel; no son conversiones universales (safetensors, GGUF) para vLLM, llama.cpp u Ollama.
- **Calidad reducida por cuantización:** la versión INT4 pierde un 7 % de coincidencia en el token más probable respecto al modelo base (93,0 % frente a 100 %), con un KL medio de 0,036. Si se necesita mayor fidelidad, el autor ofrece las variantes NF4 e INT8.
- **Riesgo de alucinación:** no hay datos de evaluación de alucinación en la model card; como cualquier modelo generativo, puede producir contenido verosímil incorrecto, y no se documentan sesgos medidos.
- **Software y mantenimiento:** el proyecto parece de autor individual (0 descargas y 0 *likes* en el momento de la ficha). Requiere onw 3.10.0 o posterior solo para EAGLE-3; la versión recomendada y el comportamiento de compilación dependen del motor.
- **Dependencia del hardware:** el rendimiento publicado se ha medido en una NPU 3720; el autor advierte que depende de la NPU y de la memoria del equipo. No hay mediciones para otras NPU ni para Linux en la documentación disponible.
- **Uso comercial:** la licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución a LLM-jp y al autor de la conversión. La model card no incluye cláusulas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Modelo de borrador EAGLE-3: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-eagle3
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante INT8: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-int8-onw
- Variante NF4: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw
- Script de instalación (Windows): https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1

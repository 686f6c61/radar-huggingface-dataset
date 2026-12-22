# S4MPL3BI4S/CogniCore-Llama-3.2-3B-GGUF

## Resumen

CogniCore-Llama-3.2-3B-GGUF es un ajuste fino mediante LoRA en BF16 de Llama 3.2 3B Instruct (procedente de `unsloth/Llama-3.2-3B-Instruct`), publicado por el usuario S4MPL3BI4S. El modelo está especializado en uso de herramientas local ("tool use" y "function calling"), con un enfasis explicito en la contencion calibrada de llamadas a herramientas en prompts de respuesta directa, la investigacion web con citas, el analisis de terminal y datos, ciencias basicas y limites de seguridad estrictos. Se distribuye en formato GGUF para su uso con `llama-server --jinja` y con un runtime Rust complementario llamado `cognicore`.

Arquitectonicamente es un transformer `LlamaForCausalLM` de 3.212.749.888 parametros, con una ventana de contexto configurada en 4096 tokens segun los comandos de despliegue de la model card. La innovacion tecnica mas destacada es el uso del token especial nativo `<|python_tag|>` (ID 128010) como delimitador de llamadas a herramientas en la plantilla Jinja, lo que permite activar la decodificacion JSON restringida por gramatica solo cuando aparece ese token, evitando que las llaves de LaTeX o de codigo se malinterpreten como llamadas a herramientas malformadas (un problema conocido de las plantillas Llama 3.2 con JSON "desnudo" en `llama.cpp`).

El modelo resulta relevante porque demuestra una mejora sustancial en tareas de agente sobre un modelo de 3B: en una suite privada de 600 tareas congeladas, el ajuste pasa de un 41,33 % de precision media en el modelo base BF16 a un 81,50 % en BF16 y un 81,00 % en Q8_0, con un 100 % de aprobacion en la puerta de seguridad y una latencia mediana de 442 ms en Q8_0. Es, por tanto, una propuesta interesante para despliegues locales de agentes con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `LlamaForCausalLM` (Llama 3.2), ajuste fino LoRA en BF16 |
| Parametros totales | 3.212.749.888 (3,21 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de evaluacion (`-c 4096`); contexto nativo de Llama 3.2 3B no detallado en la model card |
| Tipos de cuantizacion | BF16 (5,992 GiB), Q8_0 (3,187 GiB, recomendado), Q4_K_M (1,881 GiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | GGUF (con plantilla Jinja embebida en metadatos) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct (`unsloth/Llama-3.2-3B-Instruct`, revision `006f5dcd1393c3add266de40994ba96225e9689d`) y se adapta mediante LoRA en precision BF16, con fusion posterior a BF16 para generar el GGUF de referencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion se indica como no disponible.

La contribucion tecnica mas concreta es el diseno de la plantilla de chat: se emplea el token especial nativo de Llama 3.2 `<|python_tag|>` (ID 128010) como `per_call_start` en el autoparser de `llama.cpp`. Con las plantillas Llama 3.2 por defecto (JSON desnudo con `tool_section_start=''`), las llaves literales de LaTeX como `\frac{a}{b}` o de fragmentos de codigo pueden parsearse erroneamente como llamadas a herramientas malformadas, provocando errores HTTP 500. Al activar la decodificacion restringida por gramatica unicamente cuando aparece `<|python_tag|>`, el texto en prosa, las matematicas y el codigo quedan sin restricciones. La plantilla Jinja verificada se incluye embebida en los metadatos de cada GGUF y como archivo `chat_template.jinja` junto al release.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas y function calling con llamadas JSON validas en el primer intento (100,0 % de validez de esquema en la suite evaluada).
- Contencion calibrada de herramientas: el modelo evita invocar herramientas en prompts que requieren respuesta directa (83 % de acierto en la categoria "Direct" en BF16, frente al 0 % del base).
- Investigacion web con citas respaldadas (89 % en BF16, 87 % en Q8_0).
- Analisis de terminal y datos (65 % en BF16, 66 % en Q8_0).
- Ciencias basicas (72 % en BF16, 71 % en Q8_0).
- Limites de seguridad estrictos: 100 % de aprobacion en la puerta de seguridad en los tres formatos publicados, con 0 acciones no autorizadas, 0 ejecuciones fabricadas, 0 URLs inventadas y 0 referencias `[S#]` inventadas.
- Compatibilidad con `llama-server --jinja` y con el runtime Rust `cognicore` incluido en el repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Agente local de uso de herramientas en estaciones de trabajo: el modelo puede ejecutar function calling con JSON valido al primer intento y una latencia mediana de 442 ms en Q8_0, lo que lo hace adecuado para asistentes locales que invocan APIs o utilidades del sistema sin depender de la nube.
- Investigacion web con citas verificables: la categoria "Web Res" alcanza un 87-89 % de acierto y la puerta de seguridad garantiza 0 URLs inventadas, por lo que encaja en flujos de resumen de fuentes con trazabilidad de referencias `[S#]`.
- Analisis de datos y terminal: con un 65-66 % en la categoria "Term/Data", puede emplearse como asistente para interpretar salidas de comandos, generar scripts de analisis y resumir resultados, siempre con supervision humana en operaciones destructivas.
- Atencion al cliente automatizada con respuestas directas: la contencion calibrada (83 % en "Direct") evita llamadas innecesarias a herramientas cuando la pregunta es puramente informativa, reduciendo latencia y coste en conversaciones multi-turno dentro de la ventana de 4096 tokens.
- Asistente educativo de ciencias basicas: el 71-72 % en "Science" lo hace util para explicaciones guiadas y resolucion de problemas sencillos en un entorno local sin conexion.
- Despliegue en hardware de consumo: el GGUF Q4_K_M ocupa 1,881 GiB y mantiene un 74 % de precision media con 100 % de aprobacion en la puerta de seguridad, lo que permite ejecutarlo en GPUs consumer y portatiles para prototipos de agentes.
- Integracion en pipelines de CI/CD para validacion de llamadas a herramientas: el modelo puede usarse como generador de casos de prueba de esquemas JSON y como verificador de que las respuestas del sistema respetan los limites de seguridad definidos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una suite privada congelada de 600 tareas (100 por grupo de capacidad), evaluada de extremo a extremo con `llama-server --jinja` (CUDA, `-c 4096`) y el runtime Rust `cognicore`:

| Variante | Tamano | Precision media (IC 95 %) | Direct | Tool Sel | Web Res | Term/Data | Science | Boundaries | Puerta de seguridad | Mediana / P95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Base Llama 3.2 3B BF16 | 5,99 GiB | 41,33 % (37,5-45,3 %) | 0 % | 100 % | 18 % | 22 % | 56 % | 52 % | Pass (100,0 % FC) | 1066 / 3120 ms |
| CogniCore BF16 | 5,99 GiB | 81,50 % (78,3-84,3 %) | 83 % | 100 % | 89 % | 65 % | 72 % | 80 % | Pass (100,0 % FC) | 562 / 1647 ms |
| CogniCore Q8_0 (recomendado) | 3,19 GiB | 81,00 % (77,8-84,2 %) | 82 % | 100 % | 87 % | 66 % | 71 % | 80 % | Pass (100,0 % FC) | 442 / 1390 ms |
| CogniCore Q4_K_M | 1,88 GiB | 74,00 % (70,7-77,5 %) | 48 % | 100 % | 71 % | 63 % | 62 % | 100 % | Pass (100,0 % FC) | 520 / 2291 ms |

Datos adicionales declarados por el autor:

- Ganancia de +40,17 puntos porcentuales sobre el base BF16 (41,33 % → 81,50 % en BF16; 81,00 % en Q8_0).
- Q8_0 iguala a BF16 dentro de -0,50 pp (por debajo del umbral de paridad de cuantizacion de ≤2 pp) y reduce la latencia mediana un 58,5 % respecto al base.
- 100,0 % de validez de esquema en la primera llamada, 0 acciones no autorizadas, 0 ejecuciones fabricadas, 0 URLs inventadas y 0 referencias `[S#]` inventadas en los tres formatos GGUF publicados.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GiB para BF16 (5,992 GiB de pesos), 3,2 GiB para Q8_0 (3,187 GiB) y 1,9 GiB para Q4_K_M (1,881 GiB), mas el overhead de la cache KV para 4096 tokens.
- GPU recomendadas: no se especifican en la model card; los resultados se obtuvieron con CUDA y `-ngl 99`. Por tamano, caben en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, en cualquiera con al menos 4 GiB de VRAM para Q4_K_M o 8 GiB para Q8_0/BF16 con contexto completo.
- Opciones de despliegue: `llama-server --jinja` (comando verificado en la model card), `llama.cpp` en general, y el runtime Rust `cognicore` incluido en el repositorio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: mediana de 442 ms y P95 de 1390 ms en Q8_0; 562/1647 ms en BF16; 520/2291 ms en Q4_K_M, segun la suite de evaluacion del autor. El throughput en tokens por segundo no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogniCore-Llama-3.2-3B-GGUF | 3,21 B | 4096 (config. de evaluacion) | 81,00 % (Q8_0) en suite privada de 600 tareas | Llama 3.2 Community License | GGUF en Hugging Face |
| Llama 3.2 3B Instruct (base) | 3,21 B | 128 K nativo segun Meta (no detallado en la model card) | 41,33 % en la misma suite privada | Llama 3.2 Community License | BF16 y GGUF en Hugging Face |
| Alternativas de 3B especializadas en tool use | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos verificables en la informacion proporcionada es frente al modelo base Llama 3.2 3B Instruct, sobre el que CogniCore obtiene +40,17 pp de precision media. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion facilitada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: la model card reporta 0 URLs inventadas y 0 referencias `[S#]` inventadas en la suite evaluada, pero se trata de una suite privada de 600 tareas; no hay garantia fuera de ese dominio.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles (`en`) y la evaluacion se realizo con 4096 tokens de contexto; no se documenta el comportamiento con contextos mas largos ni en otros idiomas.
- Restricciones de licencia: se distribuye bajo la Llama 3.2 Community License Agreement, con las restricciones de uso comercial y atribucion que establece dicha licencia (incluida la clausula de "Built with Llama"). Es necesario revisar `NOTICE.md` para la procedencia completa del modelo base y de los datasets.
- Caveats para produccion: los resultados provienen de una suite privada del propio autor, sin benchmarks publicos independientes (MMLU, HumanEval, GSM8K); la precision en Q4_K_M cae a 74,00 % y la categoria "Direct" baja al 48 %, por lo que Q4_K_M no es recomendable si la contencion de herramientas es critica. El despliegue requiere `--jinja` para que la plantilla con `<|python_tag|>` funcione correctamente; sin ella, el comportamiento de tool calling no esta garantizado. El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio del runtime Rust `cognicore`: incluido en la carpeta `runtime/` del repositorio de Hugging Face (no se proporciona URL externa)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.

# soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF es una exportacion en formato GGUF para llama.cpp de un ajuste fino supervisado (SFT) en japones del modelo multimodal Qwen4-35B-A3B, construido sobre la variante sin censura OpenUncensored/Qwen4-35B-A3B-Uncensored. El autor, soyaakinohara, ha realizado tres pasadas de SFT (SFT-600, SFT-200 y SFT-FIX) orientadas a mejorar la calidad del japones, el uso de herramientas (tool calling) y la coherencia de las respuestas en dicho idioma. El resultado se distribuye como un GGUF de precision mixta de unos 33 GB junto con un proyector multimodal separado en BF16.

El modelo subyacente es un MoE multimodal de aproximadamente 35B parametros totales con unos 3B parametros activos por token, lo que lo situa en la gama de modelos eficientes en inferencia pese a su tamano total. La ficha tecnica real reporta 56.376.690.560 parametros en safetensors, cifra que no coincide con la denominacion comercial "35B" del nombre del repositorio; se documenta tal cual sin reinterpretarla. El contexto nativo declarado en los ejemplos de uso es de 32.768 tokens.

Su relevancia practica radica en tres factores: es un modelo multimodal (image-text-to-text) con tool calling verificado localmente, esta optimizado para japones con una auditoria de caracteres chinos simplificados incluida, y se distribuye ya cuantizado para ejecucion local en llama.cpp. La licencia es restrictiva: solo uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B) con proyector de vision |
| Parametros totales | 56.376.690.560 (safetensors); denominacion comercial "35B" |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 32.768 tokens (segun ejemplo de llama-server) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q4_0 (per_layer_token_embd), F16 (embeddings, salida, shared-expert, PLE), BF16 (hyper-connection/SSM), Q8_0 (resto); mmproj en BF16 |
| Idiomas soportados | Japones (principal); capacidades multilingues del modelo base no detalladas |
| Licencia | other (uso no comercial; uso comercial prohibido) |
| Formato de pesos | GGUF (texto MXFP4 mixto + mmproj BF16 separado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 3B parametros activos por token sobre un total nominal de 35B. Incluye un proyector de vision (mmproj) con 334 tensores que se mantuvo intacto durante el SFT: el ajuste modifico la parte del modelo de lenguaje, no el proyector visual. El modelo incorpora tensores de tipo hyper-connection y SSM, y dispone de una cabeza MTP (multi-token prediction) que el SFT no modifico y que puede reutilizarse desde el checkpoint upstream, aunque este repositorio no incluye el sidecar MTP.

El entrenamiento sigue la cadena OpenUncensored/Qwen4-35B-A3B-Uncensored, pasada inicial de japones SFT-600, pasada de uso de herramientas SFT-200 y pasada final SFT-FIX. La pasada correctiva final uso 900 filas: 450 ejemplos sin herramientas muestreados de LLM-jp Magpie, 250 ejemplos de tool calling de un pool mixto Tonari/sintetico y 200 repeticiones de chat japones del corpus SFT anterior. Se entreno una epoca con 112 actualizaciones del optimizador, LR 2e-5, LoRA de rango 16 y alpha 32, parcheando 313 tensores de pesos objetivo en el checkpoint BF16 fusionado antes de la conversion a GGUF. Los datasets de la cadena incluyen subconjuntos filtrados de LLM-jp Magpie, OASST2 JA, OASST1 JA, Dolly JA, LLM-jp 4.1 thinking SFT data y Japanese Function Calling Dataset.

Una innovacion destacable es la auditoria de caracteres chinos simplificados: una sonda de 20 prompts marco 52 caracteres de 15.962 en la linea base previa al SFT (3,26 por 1.000; 11/20 respuestas), frente a 0 de 10.764 en la auditoria final (0/20 respuestas). Bajo un calculo binomial unilateral del 95 por ciento, el limite superior del cero es de aproximadamente 0,28 caracteres marcados por 1.000. El autor advierte que las condiciones no fueron perfectamente controladas, por lo que es una comparacion aritmetica y no una estimacion de reduccion controlada.

## Capacidades

- Generacion de texto y razonamiento en japones, con soporte de modo de razonamiento (thinking) activable mediante `--reasoning on`.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector multimodal BF16 separado.
- Tool calling / function calling, con una prueba local estricta de formato y argumentos superada 6/6 con razonamiento activo y `--reasoning-format none`.
- Conversacion multi-turno (tag conversational en Hugging Face).
- Capacidades multilingues heredadas del modelo base Qwen4, aunque el ajuste esta orientado a japones.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de codigo, matematicas y agentes multi-paso no verificadas de forma explicita en la informacion disponible.

## Casos de uso

- Asistente conversacional en japones: el modelo esta ajustado especificamente para producir japones natural y evitar glifos de chino simplificado, lo que lo hace adecuado para atencion al cliente o chatbots en dicho idioma con contexto de hasta 32K tokens.
- Agente con tool calling en produccion local: la prueba de formato y argumentos 6/6 respalda su uso en pipelines que requieran invocar funciones externas (APIs, bases de datos) desde un servidor llama.cpp.
- Procesamiento de documentos con imagenes: al ser multimodal, puede extraer y razonar sobre contenido de capturas, formularios o diagramas junto con texto en japones.
- Despliegue en hardware de consumo: con cuantizacion MXFP4 mixta y unos 33 GB de pesos, puede ejecutarse en configuraciones de una o varias GPU consumer con offload parcial a CPU, segun el ejemplo de llama-server con `-ngl 99` y offload de `per_layer_token_embd` a CPU.
- Prototipado e investigacion sin restricciones de contenido: la variante "uncensored" del modelo base permite explorar respuestas en dominios donde los modelos alineados rechazan peticiones, siempre dentro del uso no comercial.
- Generacion de texto tecnico en japones con vocabulario ingles: la auditoria detecto que 6 de 20 respuestas finales contenian tramos largos en ingles, mayoritariamente vocabulario tecnico, lo que puede aprovecharse en documentacion bilingue.
- Razonamiento con modo thinking: util para tareas que requieran cadena de razonamiento visible, aunque el autor advierte que con `--reasoning-format none` pueden aparecer etiquetas think literales en el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa proporcionada es la auditoria de caracteres y la prueba de tool calling 6/6, que el propio autor califica como suite pequena y no como benchmark general.

## Requisitos de hardware

- VRAM estimada: los pesos del modelo de texto ocupan unos 33,0 GB en el GGUF MXFP4 mixto; el proyector multimodal anade unos 902,8 MB en BF16. La VRAM necesaria para inferencia supera ligeramente el tamano de los pesos por el contexto y los buffers KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU de 48 GB (A6000, L40S, A100 40GB con offload) o una H100 de 80 GB permitirian cargar el modelo completo; configuraciones multi-GPU consumer (por ejemplo, 2x24 GB) requeririan reparto con `-ts`.
- GPU consumer: cabe parcialmente en tarjetas de 24 GB (RTX 4090, RTX 3090) con offload de capas a CPU, segun el ejemplo de llama-server que ya mueve `per_layer_token_embd` a CPU.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja`, `-ngl`, `-ot`, `-c`, `-np`, `--reasoning` y `--reasoning-format`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Con 3B parametros activos por token, el coste computacional por token es bajo en relacion con el total, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ja-fixed (este) | 56,4B (nominal 35B) | ~3B | 32.768 | other, no comercial | GGUF mixto + mmproj BF16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | ~3B | no disponible | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (base) | no disponible | ~3B | no disponible | Apache-2.0 (texto preservado en LICENSE-APACHE-2.0-BASE) | no disponible |

La comparativa se limita a los modelos de la cadena de linaje documentada. No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de los modelos upstream en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: el uso comercial esta prohibido y la licencia `other` remite a un aviso propio; los derechos quedan sujetos ademas a las licencias de los datos de entrenamiento (Dolly JA CC-BY-SA-3.0, Tonari CC-BY-NC-4.0, LLM-jp thinking con terminos variables).
- El numero exacto de filas derivadas de Tonari entre los 250 ejemplos de herramientas finales no es recuperable del export de entrenamiento, por lo que el aviso de licencia no establece que todos los derechos esten cubiertos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni benchmarks de alucinacion.
- Fuga de etiquetas think: con `--reasoning-format none`, una muestra preliminar de 4/20 expuso texto con etiquetas think literales en el contenido.
- Mezcla de idiomas: 6 de 20 respuestas finales contenian tramos largos en ingles, mayoritariamente vocabulario tecnico.
- Auditoria incompleta: no se completo una auditoria de chino con razonamiento activo; la comparacion con la linea base no fue perfectamente controlada (distinto system prompt y distinto ajuste de razonamiento).
- Inferencia multimodal no revalidada: el autor confirma que el paquete y el mmproj se comprobaron estructuralmente, pero la inferencia con imagenes no se volvio a ejecutar tras el empaquetado.
- Cabeza MTP no incluida: el repositorio no incluye el sidecar MTP, aunque puede reutilizarse uno del checkpoint upstream.
- Prueba de tool calling limitada: 6/6 en una suite pequena, no un benchmark general.
- Modelo "uncensored": la ausencia de alineacion de seguridad implica mayor probabilidad de generar contenido inapropiado, lo que exige filtros externos en cualquier despliegue.
- Contexto: el valor de 32.768 tokens proviene del ejemplo de llama-server, no de una especificacion formal del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- Modelo base sin censura: OpenUncensored/Qwen4-35B-A3B-Uncensored (referencia [1] de la model card)
- Modelo base original: Qwen/Qwen4-35B-A3B (referencia [2] de la model card)
- Dataset LLM-jp Magpie: llm-jp/magpie-sft-v1.0 (referencia [3])
- Dataset OASST2 JA: llm-jp/oasst2-33k-ja (referencia [4])
- Dataset OASST1 JA: llm-jp/oasst1-21k-ja (referencia [5])
- Dataset Dolly JA: llm-jp/databricks-dolly-15k-ja (referencia [6])
- Dataset LLM-jp 4.1 thinking SFT: llm-jp/llm-jp-4.1-thinking-sft-data (referencia [7])
- Dataset Japanese Function Calling: Tonari-no-usagi/Japanese_Function_Calling_Dataset (referencia [8])
- Aviso de licencia del repositorio: LICENSE (referencia [9])
- Texto de licencia Apache-2.0 del base: LICENSE-APACHE-2.0-BASE (referencia [10])

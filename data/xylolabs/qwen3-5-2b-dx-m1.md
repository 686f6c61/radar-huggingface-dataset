# Xylolabs/Qwen3.5-2B-DX-M1

## Resumen

Qwen3.5-2B-DX-M1 es una exportacion cuantizada de Qwen/Qwen3.5-2B, un modelo vision-lenguaje de 2.000 millones de parametros, preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime y el formato de grafos DXNN. El repositorio no contiene pesos en safetensors ni GGUF, sino grafos precompilados en 6 bits para las capas feed-forward y el LM head, INT8 para atencion y proyecciones DeltaNet, y un encoder de vision de 99 grafos para entradas de 448x448.

Su relevancia radica en que demuestra la inferencia de un modelo multimodal de 2B sobre hardware de borde con aceleracion NPU dedicada: en su propia medicion, alcanza 21,3 tokens/s de decodificacion y 1.329 ms de TTFT con contexto de 512 tokens en un modulo DX-M1 M.2 conectado por PCIe 3.0 x4. La ficha original no ha recibido descargas ni valoraciones en el momento de la consulta y fue creada el 14 de diciembre de 2026.

La licencia Apache 2.0 se hereda del modelo base. El proyecto es independiente de DEEPX Co., Ltd. y no cuenta con su respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con modulos DeltaNet en las proyecciones; graficos DXNN compilados para NPU |
| Parametros totales | 2.000 millones (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; las ejecuciones de referencia usan --ctx 512 y --ctx 1024 |
| Tipos de cuantizacion | 6 bits en feed-forward y LM head; INT8 en atencion, proyecciones DeltaNet y encoder de vision |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | Grafos DXNN para DEEPX DX-M1; paquete pack/ (tokenizer.json, ffn.txt, prefill.txt) y directorio vision/ (323 MiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estructural del Qwen3.5-2B original orientada a la NPU DX-M1. Las capas feed-forward y la cabeza de lenguaje se compilan en 6 bits, mientras que la atencion, las proyecciones DeltaNet y el encoder de vision trabajan en INT8. El paquete incluye 104 grafos de decodificacion, 96 grafos de prefill de 16 tokens y un encoder de vision compuesto por 99 grafos para resolucion 448x448. Segun la model card, el host ejecuta las embeddings, las normalizaciones, la recurrencia DeltaNet, la atencion y el muestreo; la NPU se encarga del resto de las operaciones matriciales.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO, ya que el modelo reutiliza los pesos del Qwen3.5-2B y solo aplica conversion a DXNN con cuantizacion post-entrenamiento. La model card indica que no se pierde calidad frente a BF16 en la comprobacion de respuestas (21/33 tanto en cuantizado como en BF16) y reporta una similitud coseno de 0,962-0,970 en el encoder de vision frente a PyTorch FP32.

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno.
- Razonamiento de uso general, matematicas y codigo (capacidades heredadas del Qwen3.5-2B).
- Comprension de imagen y texto (pipeline image-text-to-text): recibe imagenes de 448x448 a traves del encoder de vision y las integra como embeddings mediante la sustitucion del token 248056.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card, si bien el modelo base Qwen3.5 lo suele incluir.
- Ejecucion local en hardware de borde con NPU dedicada, sin GPU discreta.
- Uso interactivo en tiempo casi real con throughput de 21,3 tokens/s en DX-M1.

## Casos de uso

- Atencion al cliente en dispositivos de borde: el modelo puede ejecutarse sobre una caja con NPU DX-M1 sin depender de la nube, manteniendo conversaciones multi-turno con contexto de hasta 512-1024 tokens y latencia de primer token de alrededor de 1,3 s.
- Asistente visual en camaras o terminales industriales: la comprobacion de imagenes 448x448 tarda unos 190 ms de NPU y 1,27 s de tiempo de pared, lo que permite integrar descripcion de escenas o lectura de etiquetas en flujos de inspeccion.
- Procesamiento de documentos escaneados en local: lectura de facturas, tickets o formularios en un equipo sin GPU externa, aprovechando el encoder de vision y el bajo consumo energetico del modulo M.2.
- Chatbot embebido en dispositivos kiosco o cajeros: el modelo cabe en 2,72 GiB de grafos NPU y ejecuta a 21 tokens/s, lo que permite respuestas fluidas en una maquina domestica o de punto de venta.
- Prototipado de agentes ligeros con tool calling: para tareas de automatizacion en domotica o dispositivos IoT donde el modelo base Qwen3.5-2B pueda invocar herramientas definidas por el desarrollador.
- Evaluacion y ensayo de modelos multimodales sobre NPU de bajo coste: util para investigadores que quieren comparar el comportamiento cuantizado frente a BF16 con el procedimiento de comprobacion de respuestas incluido en la model card (21/33 en ambos casos).

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron sobre un modulo DX-M1 M.2 (PCIe 3.0 x4), CPU Ryzen 5 9600X, dxm1-open 3.2.2, firmware 2.8.1, dx-open-runtime v0.5.0, con temperatura inferior a 70 grados, prompt de 128 tokens sobre WikiText-2 y 128 tokens generados en modo greedy, media de dos ejecuciones.

| Metrica | Valor |
|---|---|
| Decode | 21,3 tokens/s (47,01 ms por token) |
| Time to first token (TTFT) | 1.329 ms con --ctx 512 (828 ms en una serie anterior con --ctx 1024) |
| Memoria de grafos NPU | 2,72 GiB (104 grafos de decodificacion, 96 de prompt) |
| WikiText-2 KL / top-1 | 0,0102 / 94,8 % |
| Chat KL / top-1 | 0,0077 / 96,8 % |
| Comprobacion de respuestas | 21/33 (identico a BF16) |
| Encoder de vision 448x448 | 190 ms en NPU / 1,27 s de pared; similitud coseno 0,962-0,970 frente a FP32 |

No se aportan resultados de referencia para MMLU, HumanEval, GSM8K u otros benchmarks estandar, ni comparaciones numericas frente a modelos similares mas alla de la comprobacion BF16 mencionada.

## Requisitos de hardware

- NPU DEEPX DX-M1 (modulo M.2, PCIe 3.0 x4) obligatoria; el modelo no tiene una ruta de ejecucion para GPU generica descrita en la model card.
- Memoria de grafos: 2,72 GiB reservados en la NPU, mas el directorio vision/ (323 MiB) y el paquete pack/ en disco.
- CPU anfitriona: Ryzen 5 9600X en las mediciones de referencia; el host ejecuta embeddings, normalizacion, recurrencia DeltaNet, atencion y muestreo, por lo que se recomienda una CPU moderna de escritorio.
- No cabe en una GPU de consumo en su forma actual porque los grafos son especificos de DXNN; para RTX 4090 u otras GPU habria que recurrir al modelo Qwen/Qwen3.5-2B original en safetensors o GGUF.
- Opciones de despliegue: dx-open-runtime (binario dx_open_vlm compilado con cargo en Linux), driver dxm1-open y el paquete dxm1-open 3.2.2. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 47 ms/token y TTFT entre 0,83 y 1,33 s segun configuracion y firmware, medido en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-DX-M1 | 2.000 M | No disponible (ejecuciones con 512 y 1024 tokens) | Grafos DXNN para NPU DX-M1 | Apache 2.0 | Publicado en Hugging Face; 0 descargas y 0 likes en la consulta |
| Qwen/Qwen3.5-2B (base) | 2.000 M | No disponible | Safetensors / BF16; GPU o CPU | Apache 2.0 | Publico en Hugging Face |
| Otras cuantizaciones del Qwen3.5-2B en GGUF o INT4 | 2.000 M | No disponible | GGUF, safetensors cuantizado; llama.cpp, Ollama, GPU de consumo | Apache 2.0 (segun variante) | Depende del repositorio comunitario; no verificado en esta ficha |
| Modelos vision-lenguaje de borde similares (por ejemplo, 1B-3B en NPU) | 1.000-3.000 M | Variable | No disponible | Variable | No confirmado en la informacion disponible |

La comparativa se limita al modelo base y a categorias generales porque la model card no enumera alternativas concretas ni facilita cifras comparativas adicionales.

## Limitaciones y advertencias

- El repositorio es una cuantizacion especifica para DX-M1; no es portable a GPU sin volver al Qwen3.5-2B original.
- Las cuantizaciones en 6 bits (feed-forward y LM head) e INT8 (atencion y encoder) introducen degradacion frente al BF16: la model card reporta una KL de 0,0102 en WikiText-2 y 0,0077 en chat, con 94,8 % y 96,8 % de coincidencia top-1 respectivamente.
- La comprobacion de respuestas obtiene 21/33, es decir, un tercio de las preguntas no se resuelven correctamente, aunque el resultado sea identico al BF16 segun el autor.
- El idioma y la cobertura multilingue no estan documentados en la model card; no se garantiza calidad en castellano.
- La longitud maxima de contexto no figura en la ficha; las pruebas solo llegan a 512-1024 tokens, por lo que no se recomienda superar ese rango.
- Riesgo de alucinacion propio de un modelo de 2.000 millones de parametros, mayor si se usa en tareas abiertas o con contexto visual poco claro.
- El uso comercial esta permitido por la licencia Apache 2.0, pero se exige mantener el NOTICE y atribuir correctamente al modelo base Qwen/Qwen3.5-2B.
- Requiere Linux, compilacion de dx-open-runtime con cargo, driver dxm1-open y firmware especifico (2.8.1 en las mediciones); la dependencia de hardware y versiones complica el mantenimiento.
- El proyecto es independiente del fabricante DEEPX; no hay soporte oficial de la marca y la marca DX-M1 pertenece a DEEPX Co., Ltd.
- Las cifras de rendimiento dependen de la version del firmware y del runtime; series anteriores muestran TTFT de 828 ms, por lo que la reproducibilidad puede variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DX-M1
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Documento de benchmarks: BENCHMARKS.md dentro del repositorio (no se proporciona URL directa)
- Licencia: LICENSE en el repositorio (no se proporciona URL directa)
- Aviso de marcas: NOTICE en el repositorio (no se proporciona URL directa)

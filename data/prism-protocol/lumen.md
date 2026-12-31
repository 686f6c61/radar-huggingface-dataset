# prism-protocol/lumen

## Resumen

Lumen es un modelo de lenguaje a nivel de caracter, de tipo GPT decoder, desarrollado por PRISM (prism-protocol) y publicado bajo licencia MIT. Con tan solo 293.744 parametros, 3 capas, ancho 88 y 4 cabezas de atencion, su proposito es escribir historias infantiles cortas y simples en ingles. No es un asistente general: es una demostracion tecnica de un modelo que reside on-chain y produce exactamente las mismas palabras en cualquier maquina.

Su relevancia actual radica en la combinacion de tres factores: un tamano minusculo que permite ejecutarlo en el navegador con JavaScript y aritmetica de doble precision, un almacenamiento descentralizado en PRISM Chain (una Layer 1 resistente a computacion cuantica con firmas ML-DSA-44), y una version int8 de 315 KB verificable byte a byte mediante huella keccak-256. El modelo se entreno desde cero sobre el split de validacion de TinyStories durante 12.000 pasos en CPU con AdamW y un schedule coseno, alcanzando una perdida de validacion de 0,936 nats por caracter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-style decoder, character level |
| Parametros totales | 293.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | float32 (completo) e int8 con una escala float32 por fila |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 1,18 MB) y binario int8 propio (315 KB) |
| Capas | 3 |
| Ancho | 88 |
| Cabezas de atencion | 4 |
| Vocabulario | 65 caracteres (vocab.json); el caracter \u0003 marca fin de historia |
| Activacion | ReLU, con LayerNorm y embeddings de entrada/salida atados |
| Datos de entrenamiento | Split de validacion de roneneldan/TinyStories |
| Entrenamiento | 12.000 pasos en CPU, AdamW, schedule coseno |
| Perdida de validacion | 0,936 nats por caracter |

## Arquitectura y entrenamiento

Lumen es un transformer decoder de estilo GPT, a nivel de caracter, con 3 capas, dimension de modelo 88 y 4 cabezas de atencion. Emplea activacion ReLU, LayerNorm y embeddings de entrada y salida atados (tied), lo que reduce el numero de parametros. El diseno busca deliberadamente operaciones simples (ReLU, LayerNorm, softmax) para que un runtime en JavaScript pueda reproducir la inferencia de forma exacta con matematicas de doble precision.

El entrenamiento se realizo desde cero sobre el split de validacion del dataset TinyStories, con 12.000 pasos en CPU, optimizador AdamW y schedule coseno. No se menciona RLHF, DPO ni ningun ajuste por preferencias. La cuantizacion a int8 se realizo con una escala float32 por fila, reduciendo el peso de 1,18 MB (float32) a 315 KB (int8) con una perdida practicamente nula: 0,9322 frente a 0,9317 nats por caracter en 655.360 caracteres de validacion no vistos (el ultimo 3% del texto).

## Capacidades

- Generacion de texto a nivel de caracter en ingles, orientada a historias infantiles cortas y simples.
- Reproduccion determinista: con temperatura 0,6, top-k 6 y semilla derivada del prompt, produce la misma salida en cualquier dispositivo.
- Ejecucion en navegador mediante un runtime JavaScript (lumen.js) que lee el peso int8 directamente de la cadena y verifica su huella.
- Ejecucion en Python con PyTorch y safetensors mediante model.py y su funcion generate().
- Verificacion de integridad: la huella keccak-256 del int8 en el repositorio coincide con la de las piezas almacenadas on-chain.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio, capacidades de agentes ni ajuste por instrucciones.
- Capacidad multilingue: no, solo ingles y solo los 65 caracteres de vocab.json.

## Casos de uso

- Demostracion de modelos on-chain: verificar que el archivo int8 del repositorio coincide byte a byte con las 16 piezas almacenadas en el contrato 0x48f8e1a30e118533f6285df29aad7e18ba196890 de PRISM Chain mediante fingerprint().
- Educacion y divulgacion: mostrar en un aula o articulo como funciona un transformer de 293.744 parametros ejecutandose integramente en el navegador con lumen.js, sin dependencias de servidor.
- Generacion de historias infantiles de ejemplo: producir relatos cortos de una frase o dos a partir de un prompt de hasta 64 caracteres, con salida reproducible en cualquier dispositivo.
- Verificacion de integridad de pesos: usar la comprobacion keccak-256 de la pagina prismprotocol.tech/mind para auditar que el modelo ejecutado es exactamente el almacenado en cadena.
- Pruebas de cuantizacion int8: comparar la perdida en 655.360 caracteres de validacion entre model.safetensors (0,9317 nats/char) y lumen-int8.bin (0,9322 nats/char) como caso de estudio de cuantizacion con escala por fila.
- Benchmarking de runtimes: medir y comparar la fidelidad de una reimplementacion en JavaScript frente a la version PyTorch, aprovechando que el modelo solo usa ReLU, LayerNorm y softmax.
- Prototipado de infraestructura descentralizada: integrar un contrato que almacena y sirve pesos de modelo como prueba de concepto para pipelines de distribucion de modelos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son la perdida de validacion y los bits por caracter medidos en 655.360 caracteres reservados:

| Version | Tamano de archivo | Perdida en validacion (nats/char) | Bits por caracter |
|---|---|---|---|
| model.safetensors (float32) | 1,18 MB | 0,9317 | 1,344 |
| lumen-int8.bin (int8, on-chain) | 315 KB | 0,9322 | 1,345 |

La version int8 reduce el tamano aproximadamente 3,7 veces con un coste de calidad minimo (0,0005 nats/char).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 293.744 parametros el peso int8 ocupa 315 KB y el float32 1,18 MB, por lo que cabe incluso en memoria de un telefono o en el heap de un navegador.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en CPU y la inferencia puede ejecutarse en CPU con PyTorch o en el navegador con JavaScript.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo (e incluso en GPU integradas) y tambien en CPU sin dificultad.
- Opciones de despliegue: PyTorch (model.py) con safetensors; runtime JavaScript propio (lumen.js, en Node o etiqueta script); demo Space en Hugging Face (huggingface.co/spaces/prism-protocol/lumen); lectura directa on-chain desde prismprotocol.tech/mind. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen (PRISM) | 293.744 | 64 caracteres | 0,936 nats/char en validacion (TinyStories) | MIT | HF + PRISM Chain + navegador |
| GPT-2 small | 124M | 1024 tokens | No disponible | MIT | HF |
| TinyStories modelos de referencia (Ronen Eldan y Yuanzhi Li) | Hasta decenas de millones | no disponible | Benchmark en el paper 2305.07759; no disponible para comparacion directa | CDLA-Sharing-1.0 (dataset) | Dataset en HF |

Los modelos TinyStories de referencia se citan en el paper 2305.07759 y son la linea base natural para un modelo entrenado sobre ese dataset; sus resultados concretos no estan disponibles en la informacion proporcionada. Frente a GPT-2 small, Lumen es aproximadamente 400 veces menor en parametros y no soporta tokenizacion BPE ni contexto en tokens, pero ofrece reproducibilidad determinista y ejecucion en navegador, caracteristicas no orientadas al mismo caso de uso.

## Limitaciones y advertencias

- Solo conoce lo contenido en historias infantiles cortas; tiende a repetirse y a perder coherencia narrativa.
- No tiene hechos factuales, no sigue instrucciones y no dispone de ajuste de seguridad.
- El contexto maximo es de 64 caracteres, lo que limita severamente cualquier aplicacion conversacional.
- Solo ingles y solo los 65 caracteres de vocab.json; cualquier caracter fuera del vocabulario no es procesado.
- Advertencia explicita del autor: no usar para nada que importe.
- La licencia MIT es permisiva y permite uso comercial, pero el modelo no esta pensado para aplicaciones de produccion.
- El ejemplo de la model card muestra gramatica correcta pero logica narrativa frecuentemente incoherente, propio de un modelo de 300.000 pesos.
- Los datos de entrenamiento provienen de TinyStories (CDLA-Sharing-1.0); conviene revisar las condiciones de esa licencia para derivados del dataset.
- Riesgo de alucinacion: no existe mecanismo de grounding; cualquier salida puede ser inventada.

## Enlaces

- Hugging Face: https://huggingface.co/prism-protocol/lumen
- Demo Space: https://huggingface.co/spaces/prism-protocol/lumen
- Website: https://prismprotocol.tech
- Demo en navegador: https://prismprotocol.tech/mind/
- Codigo: https://github.com/prismprotocol-tech/prism
- X: https://x.com/prismprotocolhq
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Contrato on-chain: 0x48f8e1a30e118533f6285df29aad7e18ba196890 (PRISM Chain mainnet)
- Huella keccak-256 del modelo: 0x84d6858f945875c6a9bd2ff042bf5880f39ef6dadb6de30b2b1b49158539b900

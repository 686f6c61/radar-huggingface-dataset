# tjamescouch/kindera-lily-84m

## Resumen

Kindera Golden Lily 84M (`v1`) es un checkpoint de transformer causal con arquitectura BPE de 84.288.768 parametros, desarrollado por tjamescouch dentro del proyecto Kindera, un motor de transformers para navegador basado en WebGPU que permite inferencia y actualizacion online de pesos (`ΔW`) en una pestana estatica. El checkpoint se distribuye en formato `.npz` (91 tensores `float32`, 337 MB) junto con el vocabulario BPE de 4096 tokens y las ecuaciones de entrenamiento e inferencia escritas en Selection Calculus (`.sel`).

El modelo resuelve un nicho concreto: ejecutar y entrenar un transformer pequeño directamente en el navegador mediante WebGPU, sin backend servidor, con compilacion ahead-of-time de las ecuaciones `.sel` a shaders WGSL (`sel2metal emit --target wgsl`). Su relevancia actual es experimental: demuestra un flujo completo de definicion declarativa de arquitectura, entrenamiento distribuido y despliegue in-browser en un unico repositorio.

La arquitectura es un transformer decoder-only clasico con normalizacion previa a atencion y FFN, 11 capas, dimension de modelo 768, 12 cabezas de atencion de 64 dimensiones y FFN de 3072. El horizonte posicional base es de 128 tokens. La procedencia del checkpoint es un entrenamiento DiLoCo con dos workers (ronda 25, 6.553.600 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (attention multi-cabeza + FFN ReLU, pre-norm), definido en Selection Calculus (`.sel`) |
| Parametros totales | 84.288.768 (91 tensores `float32`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (horizonte posicional base, `L=128`) |
| Tipos de cuantizacion | No disponible (checkpoint en `float32`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy, 337 MB) + definiciones `.sel` + `bpe.json` + `manifest.json` |
| Capas (`NL`) | 11 |
| Dimension de modelo (`DM`) | 768 |
| Cabezas de atencion (`NH x DK`) | 12 x 64 |
| FFN oculto (`DH`) | 3072 |
| Vocabulario (`V`) | 4096 tokens BPE byte-level |
| Libreria | `kindera` |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la ecuacion `net = embed(V, DM) >> posenc(L, DM) >> (block(DM, DK, NH, DH) ** NL) >> out(DM, V)`, donde cada bloque combina una atencion multi-cabeza con normalizacion y residual (`attn(dm, dk, nh)`) y una FFN con activacion ReLU, normalizacion y residual (`ffn(dm, dh)`). La atencion usa `Wq`, `Wk`, `Wv` y `Wo` por cabeza, con normalizacion aplicada a las entradas de proyeccion. El step de decodificacion con cache KV se define aparte en `bpe_step.sel` y se compila a WGSL para WebGPU.

El entrenamiento se realizo con DiLoCo de dos workers en la ronda 25, sobre 6.553.600 tokens. No se documenta composicion del dataset, uso de RLHF/DPO ni otras tecnicas de alineamiento. La innovacion tecnica destacable no es tanto la arquitectura (transformer convencional) como el stack: definicion de la red y del objetivo en Selection Calculus, compilacion ahead-of-time a shaders WGSL y actualizacion de pesos (`ΔW`) en vivo dentro de una pestana de navegador con persistencia en IndexedDB.

## Capacidades

- Generacion de texto autoregresiva en ingles con un transformer causal de 84M parametros.
- Decodificacion incremental con cache KV mediante las ecuaciones de `bpe_step.sel`.
- Inferencia y actualizacion de pesos en el navegador sobre WebGPU, con persistencia en IndexedDB.
- Carga del checkpoint por streaming directo desde el repositorio de Hugging Face a WebGPU.
- Tokenizacion BPE byte-level con vocabulario de 4096 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Demos educativas de transformers en el navegador: cargar el checkpoint con el boton de carga de 84M y observar generacion token a token en WebGPU sin instalar nada en el cliente.
- Prototipado de arquitecturas en Selection Calculus: usar `bpe.sel` como referencia para definir y compilar redes propias con `sel2metal emit --target wgsl`.
- Investigacion sobre entrenamiento descentralizado: el checkpoint procede de DiLoCo con dos workers, por lo que sirve como punto de partida reproducible para experimentos de sincronizacion de pesos.
- Experimentos de aprendizaje online en cliente: la actualizacion de pesos (`ΔW`) en la pestana permite probar ajuste ligero sobre datos locales sin servidor.
- Pruebas de compilacion WebGPU/WGSL: el repositorio incluye las ecuaciones y el compilador, util como banco de pruebas de shaders de atencion y FFN.
- Evaluacion de limites de contexto cortos: con 128 tokens de horizonte posicional, es adecuado para tareas de continuacion de texto o clasificacion de fragmentos muy breves en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `float32` ocupan 337 MB; en una GPU sin cuantizacion disponible se debe asumir ese orden de magnitud mas el coste de activaciones y cache KV para 128 tokens.
- GPU recomendadas: cualquier GPU con soporte WebGPU y suficiente memoria para 337 MB de pesos; no se especifican modelos concretos en la documentacion.
- GPU de consumo: cabe en GPU integradas y dedicadas modernas con WebGPU, dado el tamano reducido del checkpoint; no hay datos de compatibilidad por modelo.
- Opciones de despliegue: motor Kindera en navegador (WebGPU + IndexedDB). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kindera Golden Lily 84M | 84,3M | 128 tokens | `.npz` + `.sel` | MIT | WebGPU in-browser |
| GPT-2 small | 124M | 1024 tokens | safetensors / GGUF | MIT | Servidor, llama.cpp, Transformers |
| DistilGPT-2 | 82M | 1024 tokens | safetensors / GGUF | MIT | Servidor, llama.cpp, Transformers |

La comparativa se limita a modelos de tamano equivalente; no se dispone de datos de rendimiento del modelo Kindera para contrastar metricas. Frente a GPT-2 small o DistilGPT-2, Golden Lily reduce contexto a 128 tokens y vocabulario a 4096 tokens, pero anade inferencia y actualizacion de pesos en navegador con WebGPU, algo que ninguno de los dos ofrece de serie. No hay benchmarks publicados de Kindera que permitan comparar calidad.

## Limitaciones y advertencias

- Contexto muy corto (128 tokens) frente a los 1024 o 2048 de alternativas similares; no es apto para conversaciones largas ni documentos extensos.
- Vocabulario reducido (4096 tokens), lo que penaliza eficiencia y cobertura fuera de ingles.
- Solo ingles; no se documenta soporte multilingue.
- Entrenado con 6,55 millones de tokens, muy por debajo de los volumenes habituales para modelos de este tamano; riesgo alto de alucinacion y de texto incoherente en produccion.
- No se documentan sesgos ni evaluaciones de seguridad; al ser un checkpoint de investigacion, no se recomienda uso en produccion sin evaluacion propia.
- Licencia MIT permisiva para uso comercial, pero sin garantias ni soporte.
- Depende del ecosistema Kindera y de WebGPU; la portabilidad a otros motores (Transformers, llama.cpp) no esta documentada.
- Repositorio recien creado (0 descargas, 0 likes) y con autor unico; no hay evidencia externa de validacion del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjamescouch/kindera-lily-84m
- Repositorio de codigo: https://github.com/tjamescouch/kindera
- Demo en navegador: https://tjamescouch.github.io/kindera/

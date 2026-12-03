# ray0rf1re/hyperNix.4-nano

## Resumen

hyperNix.4-nano es un modelo de lenguaje de tipo chat desarrollado por ray0rf1re, con tan solo 3.481.172 parametros (3,48M) y embeddings atados. Se trata de un ajuste fino (SFT) del modelo base `ray0rf1re/hyperNix.4-nano-core`, entrenado durante 100 millones de tokens sobre conversaciones de smoltalk2 con perdida calculada unicamente sobre los tokens del asistente, mezclado con una repeticion de los datos de preentrenamiento para limitar el olvido catastrofico. El modelo emplea una arquitectura propia y experimental denominada HyperNix0xV3, que sustituye la atencion completa por dos mecanismos: atencion Tidepool (ventana exacta de 128 tokens mas un resumen agrupado por saliencia cada 64 tokens) y un estado Keel de 8 ranuras latentes que se reescribe una vez por fragmento.

La relevancia de este modelo no reside en su rendimiento, sino en su caracter de prueba de concepto: demuestra que es posible entrenar un modelo de lenguaje desde cero en una unica GPU de consumo (una NVIDIA GTX 1080 de 8 GB, arquitectura Pascal) con precision fp32 y sin precision mixta, usando el optimizador propio PressureCookerV7. La longitud de contexto es de 1664 tokens y el vocabulario es un BPE a nivel de byte de 8192 entradas.

Los resultados cualitativos publicados por el propio autor en la model card muestran una coherencia muy limitada: las muestras sin editar incluyen repeticiones y texto incoherente, lo que es esperable en un modelo de 3,48M de parametros. La licencia es "other" (no estandar), el unico idioma declarado es el ingles y el modelo no es compatible con la libreria `transformers`, sino que requiere la libreria `hypernix`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (experimental): 4 bloques de Tidepool -> Keel -> SwiGLU con residuales con compuerta |
| Parametros totales | 3.481.172 (3,48M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | other (no estandar; consultar terminos del autor) |
| Formato de pesos | safetensors (fp32) |
| Dimension del modelo (d_model) | 192 |
| Dimension FFN (d_ff) | 512 |
| Cabezas de atencion | 4 de consulta / 2 KV (head_dim 48) |
| RoPE theta | 10000 |
| Ventana Tidepool | 128 exactos, resumen por fragmento de 64 |
| Estado Keel | 8 ranuras x 64 dimensiones, reescritas una vez por fragmento |
| Vocabulario | 8192 BPE a nivel de byte (`tokenizer.json`) |
| Tokens especiales | `<\|endoftext\|>`, `<\|im_start\|>`, `<\|im_end\|>` |
| Precision | fp32 en pesos y entrenamiento (sin precision mixta) |
| Perdida final en held-out | 4,172 (perplejidad 64,8) |
| Libreria | hypernix (no compatible con transformers) |

## Arquitectura y entrenamiento

HyperNix0xV3 reemplaza la atencion completa por dos capas que dividen su funcion. La atencion Tidepool hace que cada consulta atienda, en un unico softmax, a los ultimos 128 tokens de forma exacta (claves RoPE) y a un resumen agrupado por saliencia por cada fragmento completo de 64 tokens mas atras, de modo que el coste por consulta crece con `ventana + T/fragmento` en lugar de con `T`. El estado Keel mantiene 8 ranuras latentes que persisten a lo largo de la secuencia: los tokens las leen mediante atencion cruzada y, al final de cada fragmento, las ranuras se reescriben mediante una compuerta aprendida. La recurrencia se ejecuta una vez por fragmento, lo que permite paralelizar el entrenamiento dentro de cada fragmento. Cada bloque sigue el esquema `RMSNorm -> Tidepool -> RMSNorm -> Keel -> RMSNorm -> SwiGLU` con residuales con compuerta. El autor advierte explicitamente de que la arquitectura es experimental y que su documentacion original no afirma que supere al diseno V2.

El ajuste fino se realizo sobre 100,0M tokens en total, compuestos por 60,0M de smoltalk2 (subconjuntos en ingles `no_think`, formato ChatML, perdida solo en tokens del asistente), 25,9M de fineweb-edu (`sample-10BT`), 0,7M de AO3-2020 (fan fiction, con limpieza adicional de HTML, URL y espacios), 9,6M de Stack v3 en Python y 3,2M en Shell (solo fragmentos parquet, descartando archivos duplicados y minificados) y 0,5M de Nemotron-Pretraining-SFT-v1 (carpetas General, Code y Math intercaladas). Las filas de repeticion reutilizan las fuentes de preentrenamiento en sus proporciones originales, rebarajadas. El entrenamiento se ejecuto en una unica GTX 1080 de 8 GB, con longitud de secuencia 1664, documentos empaquetados y separados por `<|endoftext|>`, 212.992 tokens por paso de optimizador, 438 pasos, LR pico de 0,0006 con warmup, meseta y enfriamiento coseno hasta 6e-05 (planificador PressureCookerV7), weight decay de 0,1 en matrices (no en embeddings, normas ni compuertas), recorte de norma de gradiente de 0,65 y semilla 1338. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato ChatML, con perdida entrenada especificamente sobre tokens del asistente.
- Razonamiento basico y generacion de codigo (Python y Shell) a nivel muy elemental, derivado de los datos de Stack v3 y Nemotron incluidos en el entrenamiento.
- Capacidad muy limitada de resumen y parafrasis, segun las muestras publicadas por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- No dispone de cache KV en la implementacion de referencia: `generate` recalcula la secuencia completa en cada paso.

## Casos de uso

- Investigacion sobre arquitecturas alternativas a la atencion completa: el modelo sirve como banco de pruebas reproducible para estudiar los mecanismos Tidepool y Keel en un entorno de un solo GPU de consumo, comparando perdida y perplejidad frente a variantes.
- Docencia y divulgacion de entrenamiento desde cero: permite ilustrar el ciclo completo (tokenizador BPE, empaquetado de datos, planificador de LR, perdida solo en asistente) con un coste de computo minimo y en hardware asequible.
- Pruebas de integracion de la libreria `hypernix`: util para validar la carga de safetensors, la configuracion `HyperNix0xV3Config` y el pipeline de generacion antes de escalar a variantes mayores.
- Experimentos de ajuste fino a muy pequeña escala: su tamaño de 3,48M parametros y su contexto de 1664 tokens permiten iterar rapidamente sobre recetas de SFT y medir el olvido catastrofico con la mezcla de repeticion incluida.
- Generacion de texto creativo muy acotada (fragmentos cortos, continuaciones de fan fiction) en entornos de demostracion donde la coherencia no es un requisito critico y se acepta un alto indice de repeticion.
- Benchmarking de eficiencia de atencion: comparar el coste por consulta de Tidepool (ventana + T/fragmento) frente a atencion completa en secuencias de hasta 1664 tokens en GPUs antiguas como la GTX 1080.
- Prototipado de chatbots de juguete para validar interfaces de chat (formato `<|im_start|>` / `<|im_end|>`) sin incurrir en costes de inferencia de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida final en held-out de 4,172 (perplejidad 64,8) sobre bloques reservados de la mezcla de entrenamiento. Las muestras sin editar incluidas en la model card muestran repeticiones y texto incoherente en las tres peticiones de ejemplo (haiku, explicacion de funciones en Python y resumen de una frase).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado que los pesos ocupan aproximadamente 13,9 MB (3,48M parametros x 4 bytes). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor entreno en una GTX 1080 de 8 GB. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la implementacion de referencia usa `hypernix` con `safetensors` y `tokenizers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al no ser una arquitectura `transformers`, estas herramientas no son compatibles sin portar la arquitectura.
- Latencia y throughput estimados: no disponibles. La implementacion de referencia no usa cache KV y recalcula la secuencia completa en cada paso, lo que penaliza la generacion aunque el tamaño del modelo lo compensa parcialmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| hyperNix.4-nano | 3,48M | 1664 | other | hypernix | Arquitectura experimental Tidepool + Keel |
| TinyStories-style (p. ej. modelos de 1-10M) | 1-10M | variable | variable | transformers | Entrenados en corpus sinteticos; no disponibles los datos concretos en esta ficha |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | transformers | Modelo pequeno de referencia de HuggingFace; no disponible en la informacion proporcionada para comparacion directa |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | transformers | Modelo pequeno multilingue; no disponible en la informacion proporcionada para comparacion directa |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que no se han publicado benchmarks de hyperNix.4-nano. En terminos de tamaño, hyperNix.4-nano es entre 40 y 140 veces menor que los modelos pequenos de referencia habituales, por lo que no es un sustituto funcional de estos en tareas reales.

## Limitaciones y advertencias

- Coherencia muy limitada: con 3,48M parametros, las muestras publicadas muestran repeticiones, texto incoherente y respuestas que no siguen la instruccion. No es apto para tareas de produccion que requieran respuestas correctas.
- Riesgo elevado de alucinacion y de degeneracion en la generacion, especialmente con temperaturas bajas o secuencias largas.
- Contexto reducido de 1664 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles declarado; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Licencia "other" no estandar: es imprescindible revisar los terminos del autor antes de cualquier uso comercial; no se especifican permisos ni restricciones en la informacion disponible.
- Arquitectura experimental y no compatible con `transformers`: requiere la libreria `hypernix`, lo que limita la integracion con el ecosistema habitual (vLLM, TGI, llama.cpp, Ollama).
- Sin cache KV en la implementacion de referencia: la generacion es lenta en secuencias largas pese al reducido tamaño del modelo.
- El autor no reclama que la arquitectura HyperNix0xV3 supere a la V2; el modelo no prueba esa afirmacion.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos presentes en fineweb-edu, AO3-2020, Stack v3 y smoltalk2.
- El repositorio tiene 0,0 GB de tamaño reportado y 265 descargas, con 0 likes, lo que sugiere una adopcion muy limitada y ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Paper, blog, repositorio o demo de la arquitectura HyperNix0xV3: no disponible en la informacion proporcionada.

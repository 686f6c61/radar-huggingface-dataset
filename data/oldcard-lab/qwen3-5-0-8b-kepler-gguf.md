# oldcard-lab/Qwen3.5-0.8B-Kepler-GGUF

## Resumen

Qwen3.5-0.8B-Kepler-GGUF es una requantizacion del modelo Qwen3.5-0.8B de Alibaba Qwen, publicada por el laboratorio independiente oldcard-lab. El modelo original es un transformer decoder-only de 752.393.024 parametros (aproximadamente 0,8 mil millones), y esta version concreta se distribuye en formato GGUF cuantizado a Q4_K_M partiendo de un Q8_0 previo de Unsloth.

El proposito declarado de esta publicacion no es ofrecer un modelo nuevo, sino servir como banco de pruebas para los kernels de generacion Kepler del proyecto llama-cuda102 de oldcard-lab, que adapta llama.cpp para GPUs antiguas con CUDA 10.2. De ahi las etiquetas "kepler" y "cuda10.2": el modelo se valida sobre tarjetas como la GTX 650 Ti (1 GB) y la GTX 680 (2 GB).

Su relevancia es por tanto instrumental: demuestra que un modelo de 0,8B cuantizado a Q4_K_M (529.297.664 bytes) puede ejecutarse en hardware grafico de hace mas de una decada. No aporta innovaciones de arquitectura ni de entrenamiento respecto al modelo base, y la model card no documenta contexto, idiomas ni resultados de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (requantizado desde Q8_0 de Unsloth); se menciona imatrix en las etiquetas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer decoder-only de la familia Qwen3.5 de Alibaba Qwen, con 752.393.024 parametros. La informacion proporcionada no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del modelo base.

La intervencion de oldcard-lab se limita a la requantizacion: parte del fichero Q8_0 publicado por Unsloth y lo convierte a Q4_K_M, presumiblemente con una matriz de importancias (imatrix), para reducir el peso a unos 529 MB. El resultado se valida con los kernels de generacion Kepler del repositorio llama-cuda102, que recompila llama.cpp contra CUDA 10.2 para dar soporte a GPUs Maxwell y Kepler antiguas. La model card incluye el SHA-256 del fichero para verificar la integridad de la descarga.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" y la tarea text-generation declarada.
- Razonamiento y codigo: capacidades presumibles del modelo base Qwen3.5-0.8B, aunque no verificadas ni documentadas en esta publicacion.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere uso a traves de la Inference API de Hugging Face.
- Ejecucion en llama.cpp: soporta el flujo estandar de llama-cli con parametros de offload a GPU (-ngl), batch (-ub) y contexto (-c).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Pruebas de humo de kernels CUDA: el escenario principal para el que se publica. Sirve para verificar que los kernels de generacion Kepler de llama-cuda102 producen texto coherente antes de pasar la puerta de release completa.
- Validacion de builds en GPUs antiguas: permite comprobar compilaciones de llama.cpp con CUDA 10.2 en tarjetas como la GTX 650 Ti o la GTX 680, con comandos de referencia ya documentados.
- Referencia de rendimiento comparativa: al fijar cuantizacion, contexto (1024), batch (128) y temperatura (0), sirve como carga de trabajo reproducible para comparar throughput entre versiones de los kernels.
- Prototipado de asistentes conversacionales en hardware minimo: con unos 529 MB de pesos, cabe en sistemas con poca VRAM y permite experimentar con generacion de texto sin infraestructura dedicada.
- Pruebas de integracion en pipelines CI: el SHA-256 publicado y el tamano fijo del fichero facilitan usar el modelo como artefacto determinista en tests automatizados de inferencia.
- Educacion y demostraciones: util para ilustrar el funcionamiento de la cuantizacion GGUF y del offload de capas a GPU en equipos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card enlaza a resultados de rendimiento del proyecto llama-cuda102 (throughput y latencia de los kernels), pero esos datos corresponden al motor de inferencia, no a la calidad del modelo, y no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el fichero Q4_K_M (529.297.664 bytes) mas overhead de contexto y buffers; con contexto de 1024 y batch de 128 cabe holgadamente en 1 GB.
- GPUs validadas: GTX 650 Ti (1 GB) y GTX 680 (2 GB), tanto en Linux como en Windows 11, segun la model card.
- GPU de consumo: si, en tarjetas antiguas de gama baja; tambien deberia ejecutarse en cualquier GPU moderna con suficiente VRAM, aunque no se documenta.
- Opciones de despliegue: binarios de llama-cuda102 (llama.cpp con CUDA 10.2); al ser GGUF, es compatible en principio con llama.cpp, Ollama y otros runners GGUF, aunque solo se valida con el build enlazado.
- Parametros de referencia: `-ngl 99 -fa off -c 1024 -ub 128 -n 32 --temp 0`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a RESULTS.md del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Kepler-GGUF (este) | 752.393.024 | no disponible | GGUF Q4_K_M | Apache 2.0 | Requantizacion para pruebas de kernels Kepler |
| Qwen3.5-0.8B (base) | 752.393.024 | no disponible | safetensors | Apache 2.0 | Modelo original de Alibaba Qwen |
| Qwen3.5-0.8B-GGUF (Unsloth) | 752.393.024 | no disponible | GGUF Q8_0 | Apache 2.0 | Entrada exacta de la requantizacion |

No se dispone de datos de rendimiento para establecer comparaciones de calidad con alternativas de tamano similar.

## Limitaciones y advertencias

- La publicacion es un artefacto de pruebas de infraestructura, no un modelo afinado ni optimizado para produccion; su calidad es la del modelo base, sin evaluacion publicada.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al Q8_0 original; no se documenta el impacto medido en perplejidad o calidad.
- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los del modelo base Qwen3.5-0.8B.
- Riesgo de alucinacion: propio de un modelo de 0,8B, presumiblemente alto en tareas de conocimiento factual, aunque no hay mediciones.
- Idiomas y longitud de contexto: no disponibles; no debe asumirse soporte multilingue ni ventanas largas sin verificar contra el modelo base.
- Compatibilidad: el flujo validado depende de los binarios de llama-cuda102 con CUDA 10.2 y de parametros concretos (`-fa off`, contexto 1024); otros runners o configuraciones no estan verificados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y de la fuente Q8_0 de Unsloth.
- El repositorio tiene pocas descargas (508) y cero likes, y su fecha de creacion es reciente; no hay comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcard-lab/Qwen3.5-0.8B-Kepler-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GGUF Q8_0 de entrada (Unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF/blob/e524882462b3f2a9fe83be967c654c4322abb2f6/Qwen3.5-0.8B-Q8_0.gguf
- Repositorio llama-cuda102: https://github.com/oldcard-lab/llama-cuda102
- Instrucciones de compilacion y pruebas: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
- GTX 680 en Linux: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-linux-2026-12-02
- GTX 680 en Windows 11: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-windows-11-2026-12-02

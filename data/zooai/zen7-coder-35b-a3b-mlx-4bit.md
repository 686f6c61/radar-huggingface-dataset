# zooai/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es un modelo especializado en generacion de codigo y "agentic coding", distribuido por zooai como edicion de la Zoo Labs Foundation a partir del paquete canonico zenlm/zen7-coder-35b-a3b-mlx-4bit. El modelo pertenece a la familia Zen 7 y se presenta como el especialista en codigo de esa familia. La nomenclatura "35B-A3B" indica un modelo de mezcla de expertos (MoE) con un total de 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, y el sufijo "MLX 4-bit" indica que los pesos estan cuantizados a 4 bits para su uso con el framework MLX de Apple Silicon.

El paquete se distribuye en formato safetensors con 2.271 tensores repartidos en 7 shards, con un total de 31.391.799.519 bytes en el indice, mas 24.549.824 bytes adicionales de pesos de recurrencia ("loop weights"). La configuracion clasifica 586 modulos en 4 bits y 76 modulos en 8 bits, todos con grupos de cuantizacion de 64 elementos. La arquitectura es hibrida MoE de 40 capas, con 8 expertos enrutados por token de un total de 256 y una ventana de posiciones de 1.048.576.

Es relevante ahora porque propone un modelo de codigo agentico de gran tamano ejecutable localmente en hardware Apple Silicon gracias a la cuantizacion 4-bit en MLX, con licencia Apache-2.0. No obstante, el autor advierte de que el paquete no incluye informe de benchmarks y de que el manifiesto de release no coincide con los checksums actuales de config.json y tokenizer_config.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido, 40 capas, 8 expertos enrutados por token de 256; `ple_layer_ids = [2]` |
| Parametros totales | 35B nominales (denominacion del modelo); no disponible el recuento verificado |
| Parametros activos | ~3B nominales (denominacion "A3B"); no disponible el recuento verificado |
| Longitud de contexto | 1.048.576 posiciones (1M) segun config.json |
| Tipos de cuantizacion | 4-bit y 8-bit agrupada (group size 64): 586 modulos en 4 bits, 76 modulos en 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 2.271 tensores, 31.391.799.519 bytes en el indice; `extras/zen7_loop_weights.safetensors` con 24.549.824 bytes |

Datos adicionales del paquete: 57 tensores fusionados; el total de archivos del repositorio es de 8 y 31.416.349.343 bytes; el indice incluye 284.655 bytes de cabeceras de shard, por lo que los tensores ocupan 31.391.514.864 bytes.

## Arquitectura y entrenamiento

El modelo es un MoE hibrido de 40 capas con enrutamiento a 8 expertos por token sobre un total de 256, y una configuracion de "loop" (pesos de recurrencia en `extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) que sugiere mecanismos de reutilizacion de bloques entre capas. La configuracion incluye `ple_layer_ids = [2]`, un parametro de capa de embedding posicional o de proyeccion en la capa 2. El limite de posiciones es de 1.048.576, aunque la propia model card advierte que ese limite no garantiza calidad de recuperacion sobre esa longitud.

El paquete es una distribucion derivada: el modelo base declarado es zenlm/zen7-35b-a3b (via zenlm/zen7-coder-35b-a3b-mlx-4bit, relacion "finetune"), identificado con el release `v20261222-v2g-hardortho-a085`. La cuantizacion se aplica en MLX con 586 modulos en 4 bits y 76 en 8 bits, con grupos de 64, lo que implica que una parte de las capas (probablemente las mas sensibles, como embeddings o proyecciones) se mantienen a mayor precision. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. No se ha publicado informacion sobre tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a codigo, etiquetada como "code" y "agentic-coding".
- Generacion de codigo en produccion y asistencia de programacion multi-lenguaje (sin lista explicita de lenguajes en la informacion disponible).
- Capacidades agenticas y de razonamiento multi-paso, segun los tags "agentic-coding".
- Conversacional (tag "conversational", pipeline text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible soporte de otros idiomas.
- Capacidades de vision o audio: no disponible.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en equipos Apple Silicon: el paquete esta disenado para MLX en Apple Silicon, por lo que se usaria como asistente de codigo offline en macOS, con 4 bits de cuantizacion para reducir el uso de memoria frente a un modelo 35B en precision completa.
- Agentes de codigo multi-paso: orientado a "agentic-coding", puede integrarse en flujos donde el modelo propone cambios, ejecuta herramientas y revisa resultados, siempre que se implemente el mecanismo de tool calling en la capa de aplicacion (no confirmado por la model card).
- Revision de codigo y generacion de tests: uso conversacional con prompts de contexto amplio, aprovechando una ventana declarada de hasta 1.048.576 posiciones, aunque el autor advierte que no hay garantia de calidad de recuperacion a esa longitud.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse como servicio de inferencia en MLX y usarse para sugerencias de parches o reescritura de funciones en pull requests.
- Investigacion distribuida y evolucion federada en Zoo Network: la edicion esta pensada para investigacion colectiva y evolucion federada, por lo que encaja en estudios de fine-tuning distribuido y desarrollo abierto.
- Prototipado de modelos MoE para investigacion: la disponibilidad de pesos de recurrencia separados y una configuracion que documenta 586 modulos en 4 bits y 76 en 8 bits lo hace util para estudiar sensiblemente la cuantizacion mixta de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no acompana a los pesos ningun informe de benchmarks.

## Requisitos de hardware

- VRAM/unified memory: el paquete ocupa 31.391.799.519 bytes en tensores (mas 24.549.824 bytes de pesos de recurrencia), unos 31,4 GB en disco; como el modelo corre en MLX sobre memoria unificada, se necesita al menos la memoria suficiente para cargar los 7 shards mas el estado de activacion, lo que apunta a equipos con 48 GB o 64 GB de memoria unificada. Para un ejemplo concreto de memoria se requiere calcularlo en el equipo destino; el autor no publica cifras de memoria en inferencia.
- GPU recomendadas: Apple Silicon con MLX; no se especifican modelos concretos (M1/M2/M3/M4 Max/Ultra). No aplica CUDA ni GPU NVIDIA porque el paquete es MLX 4-bit.
- Cabe en GPU de consumo: en hardware Apple Silicon de gama alta (Ultra, y presumiblemente Max con 64 GB o mas) podria caber, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: MLX (libreria declarada); no disponible informacion sobre vLLM, llama.cpp, Ollama o TGI, que no son compatibles de forma directa con pesos MLX sin conversion.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Integridad de carga: el indice reporta 31.391.799.519 bytes incluyendo 284.655 bytes de cabeceras de shard; un loader que compare el indice solo contra los bytes de los tensores puede rechazar esta revision.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, y el autor no publica comparativas ni benchmarks.

## Limitaciones y advertencias

- No hay benchmarks publicados que validen el rendimiento del paquete; cualquier decision de uso en produccion debe basarse en evaluaciones propias.
- El manifiesto de release (`zen_release_manifest.json`) no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados a ese sello de release.
- La verificacion "paired-format certification" permanece sin verificar segun la propia model card.
- El modelo solo declara ingles; no hay informacion sobre otros idiomas.
- La ventana de 1.048.576 posiciones es un limite de configuracion: el autor advierte que no implica calidad de recuperacion sobre esa longitud, con riesgo de alucinacion en contextos muy largos.
- Los recuentos de parametros son nominales y no estan verificados por el autor; no deben usarse para inferir tamano de pesos ni VRAM.
- El indice y los tensores tienen una diferencia de 284.655 bytes por cabeceras; herramientas de carga que validen estrictamente pueden fallar.
- Licencia Apache-2.0: permite uso comercial, pero el paquete deriva del base model zenlm/zen7-coder-35b-a3b-mlx-4bit; conviene revisar la licencia del modelo base (no disponible en la informacion proporcionada).
- La model card no detalla sesgos conocidos; al ser un modelo de codigo en ingles, se puede esperar sesgo hacia convenciones y ecosistemas angloparlantes, aunque no esta cuantificado en la documentacion.
- No hay informacion sobre tool calling real ni sobre un modo "thinking"; usarlo como agente requiere implementar la orquestacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-coder-35b-a3b-mlx-4bit
- Modelo base canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base de la familia: https://huggingface.co/zenlm/zen7-35b-a3b
- SHA256SUMS: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/NOTICE
- Zoo Network: https://zoo.network
- Zoo Labs Foundation: https://zoo.ngo
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai

# unNyx/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX

## Resumen

Qwen 3.8 Flash Next 177B Uncensored es una distribucion comunitaria del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario unNyx en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una build derivada ("uncensored", con tecnicas de abliteration) cuantizada y empaquetada en formatos GGUF y MLX para su ejecucion local en GPU y en Apple Silicon. El repositorio se presenta como una distribucion de un modelo de familia MoE (mezcla de expertos) de gran tamano, con 179.551.050.368 parametros segun los metadatos del Hub, y con soporte de vision (pipeline image-text-to-text).

Su relevancia actual radica en que permite ejecutar un modelo de escala cercana a los 180.000 millones de parametros en hardware de consumo o de gama profesional mediante cuantizaciones agresivas (IQ1_M, IQ3_M, Q3_K_XL, Q5_K_XL), con requisitos de 80-128 GB de VRAM o de memoria unificada en Mac. Ademas, el autor publica un segundo conjunto de artefactos, denominado Strata, pensado para colocar pesos de forma jerarquica entre VRAM, RAM y NVMe, lo que reduce la necesidad de mantener el modelo completamente residente.

El modelo se distribuye bajo la licencia qwen-community-1.0 (etiquetada como "other" en el Hub) y acumula 37.123 descargas y 7 likes en el momento de la consulta. El repositorio ocupa 1.273,5 GB y fue creado el 13 de diciembre de 2026, con ultima actualizacion el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun las etiquetas del repositorio; el autor remite a los archivos de configuracion del checkpoint para el detalle exacto |
| Parametros totales | 179.551.050.368 (metadatos del Hub); 176.943.899.520 en el modelo BF16 usado para construir las cuantizaciones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso con Strata emplea --max-context 16384) |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16. MLX: IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (campo license: other, license_name: qwen-community-1.0) |
| Formato de pesos | GGUF, MLX, safetensors (BF16 de referencia) |

## Arquitectura y entrenamiento

La model card describe el modelo como una build comunitaria de la familia Qwen3.8 Flash Next, con etiquetas que apuntan a una arquitectura MoE. No se proporcionan detalles verificados sobre el numero de capas, el numero de expertos, la dimension oculta ni el numero de parametros activos por token; el propio autor indica que para la arquitectura exacta, el conteo de parametros activos, la longitud de contexto y los detalles del tokenizador hay que consultar los archivos de configuracion y del tokenizador incluidos en el checkpoint. La ilustracion de flujo incluida en la model card se describe explicitamente como un esquema conceptual de alto nivel, no como un diagrama verificado capa por capa.

No se documentan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF, DPO u otras fases de post-entrenamiento), aunque las etiquetas del repositorio mencionan "reasoning", "efficient-thinking", "token-efficient", "post-training", "huihui", "unsloth", "gsq" y "rco" como palabras clave asociadas al modelo. La innovacion tecnica mas destacable y verificable es el proceso de cuantizacion: las variantes IQ1_M e IQ3_M son hibridos estrictos de clases 1/3/5 construidos con llama.cpp a partir del archivo BF16 del repositorio, usando su propio imatrix, con excepciones forzadas por la forma de los tensores (los expertos down y el experto compartido down en IQ4_NL por tener 640 columnas, la tabla PLE en Q4_0 por tener 160 columnas, ple_conv1d en F16, una capa con ple_key en IQ3_S y normas/routers en F32). La build incorpora mecanismos propios de la familia Qwen, como tablas PLE (n-gram) y componentes Engram empaquetados por separado en el directorio strata.

El modelo tambien incorpora un proyector multimodal (mmproj) de 0,9 GB en BF16 para el uso con vision (pipeline image-text-to-text), y la etiqueta "abliterated" indica que ha sufrido un proceso de eliminacion de direcciones de rechazo, lo que explica la denominacion "Uncensored".

## Capacidades

- Generacion de texto conversacional multi-turno (la etiqueta "conversational" figura en el repositorio).
- Razonamiento y modos de pensamiento eficiente: las etiquetas "reasoning", "efficient-thinking" y "token-efficient" apuntan a un comportamiento de razonamiento optimizado en consumo de tokens. La model card no menciona etiquetas think en el texto disponible.
- Procesamiento de imagen y texto (pipeline image-text-to-text), mediante el proyector mmproj de 0,9 GB en BF16.
- Cuantizacion y ejecucion local mediante llama.cpp (GGUF) y MLX (Apple Silicon).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Colocacion jerarquica de pesos con el formato Strata (VRAM + RAM + NVMe), con modo generacion y especulacion por sufijo (--spec 2); el paquete no incluye bloque NextN/MTP, por lo que no se pueden construir paquetes de drafting MTP para modo servidor.
- Modo "uncensored": reduccion de rechazos mediante abliteration.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o agentes multi-paso: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Inferencia local de gran escala en GPU profesional: con las variantes IQ1_M (82,8 GB, 3,74 bpw) o IQ3_M (85,0 GB, 3,84 bpw) el modelo cabe en una GPU de 80-96 GB de VRAM, lo que permite desplegar un MoE de ~180.000 millones de parametros en una sola maquina en lugar de un cluster.
- Despliegue en Apple Silicon: las variantes MLX3 (81,6 GB) y MLX5 (125,8 GB) permiten ejecutar el modelo en Macs con 96-128 GB de memoria unificada, un escenario atractivo para desarrolladores que trabajan en local sin GPU dedicada.
- Aplicaciones multimodales de imagen y texto: gracias al proyector mmproj de 0,9 GB, el modelo puede recibir imagenes junto a texto, por ejemplo para describir capturas, transcribir pantallas o analizar documentos escaneados en entornos locales.
- Despliegue con memoria limitada mediante Strata: los paquetes en strata/ permiten colocar el modelo entre VRAM, RAM y NVMe (con un archivo Engram compartido q8_0 de 54,4 GB y un expert-profile.bin por modelo), de modo que se puede servir un modelo de este tamano en equipos sin 128 GB de VRAM a costa de mayor latencia.
- Experimentacion en investigacion sobre alineacion y abliteration: la build "Uncensored" permite estudiar el comportamiento de un MoE grande tras eliminar direcciones de rechazo, comparando con el modelo base Qwen/Qwen3.8-Flash-Next.
- Generacion conversacional con razonamiento token-eficiente: las etiquetas "efficient-thinking" y "token-efficient" sugieren un uso orientado a tareas donde el coste por token importa, como asistentes de codigo o analisis de documentos extensos ejecutados en local.
- Evaluacion de cuantizaciones agresivas: las variantes IQ1_M e IQ3_M documentan bpw efectivos (3,23 y 3,84) y excepciones de forma de tensor, lo que las convierte en material de referencia para quienes estudian perdida de calidad en cuantizacion sub-4 bpw sobre modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones de vision, y tampoco se encontraron resultados en los materiales de busqueda proporcionados.

## Requisitos de hardware

- VRAM para inferencia (carga completa en GPU, pesos mas computo y KV en contexto moderado), segun la tabla del autor:

| Cuantizacion | Tamano | BPW (modelo / base) | Requisito |
|---|---:|---:|---|
| IQ1_M · GGUF | 82,8 GB | 3,74 / 1,75 | 80 GB VRAM |
| IQ3_M · GGUF | 85,0 GB | 3,84 / 3,06 | 96 GB VRAM |
| Q3_K_XL · GGUF | 93,1 GB | 4,21 / 3,50 | 96 GB VRAM |
| Q5_K_XL · GGUF | 127,0 GB | 5,74 / 5,54 | 128 GB VRAM |
| MLX3 · MLX | 81,6 GB | 3,69 / 3,50 | 96 GB Mac |
| MLX5 · MLX | 125,8 GB | 5,69 / 5,50 | 128 GB Mac |

- El archivo iq1_m del directorio raiz ocupa 71,4 GB con 3,23 bpw efectivos (con PLE embebido), y el iq3_m ocupa 85,0 GB con 3,84 bpw.
- Vision: requiere cargar ademas el proyector mmproj-qwen3.8-flash-next-177b-uncensored-bf16.gguf (0,9 GB).
- GPU recomendadas: tarjetas de 80 GB (A100 80 GB, H100 80 GB) para IQ1_M; tarjetas de 96-128 GB (H100 NVL, H200, B200 o configuraciones multi-GPU) para IQ3_M, Q3_K_XL y Q5_K_XL.
- Cabe en GPU de consumo: no directamente en una RTX 4090 (24 GB); el autor indica que la descarga parcial reduce la VRAM necesaria a cambio de aumentar la RAM del sistema.
- En Apple Silicon: requiere Macs con 96 GB o 128 GB de memoria unificada (MLX3 y MLX5 respectivamente).
- Opciones de despliegue: llama.cpp (GGUF), runtime MLX en macOS, y la herramienta Strata para colocacion jerarquica VRAM/RAM/NVMe. No se menciona compatibilidad con vLLM, Ollama ni TGI en la informacion disponible.
- Modo Strata: el ejemplo de lanzamiento usa --spec 2 (drafting por sufijo), --prefill 4096, --expert-cache auto y --max-context 16384.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 3.8 Flash Next 177B Uncensored (unNyx) | 179,5 B totales (metadatos); 176,9 B en BF16 | no disponible | GGUF, MLX, safetensors | qwen-community-1.0 | Hugging Face, 37.123 descargas |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base_model) |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (mismo tamano o misma tarea) ni con otras distribuciones cuantizadas del mismo modelo base; la informacion proporcionada solo identifica el modelo base Qwen/Qwen3.8-Flash-Next.

## Limitaciones y advertencias

- El autor no documenta la arquitectura exacta, el numero de parametros activos, la longitud de contexto ni el tokenizador; remite a los archivos de configuracion del checkpoint. Cualquier dato de arquitectura distinto de los metadatos del Hub debe verificarse en esos archivos.
- La build es "uncensored" (abliterated): se ha eliminado o reducido el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o de seguir instrucciones problemáticas en produccion. Requiere filtros y politicas de uso adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en cuantizaciones de 3-5 bpw sobre un MoE grande puede aumentar la perdida de fidelidad respecto al BF16.
- No se han publicado benchmarks ni evaluaciones de calidad por cuantizacion, por lo que la degradacion real de IQ1_M o IQ3_M frente a Q5_K_XL o BF16 es desconocida.
- Idiomas soportados: no disponibles. No se documenta cobertura multilingue.
- Licencia qwen-community-1.0: no se detallan en la informacion proporcionada las restricciones de uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de un despliegue en produccion.
- Repositorio de 1.273,5 GB: el almacenamiento y la descarga son costosos, y la carga requiere hardware especifico (80-128 GB de VRAM o memoria unificada).
- El paquete Strata no contiene bloque NextN/MTP, por lo que no admite drafting MTP en modo servidor; solo especulacion por sufijo (--spec 2).
- El modelo base pertenece a la familia Qwen3.8 Flash Next; los nombres de familia y designacion de parametros (177B) son los usados por esta build y pueden no coincidir con los oficiales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unNyx/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Discord de la comunidad (segun la model card): https://discord.gg/nW6XkHmd3W
- YouTube del autor (segun la model card): https://www.youtube.com/@frozennorthproductions
- Licencia del repositorio: archivo LICENSE incluido en el propio repositorio de Hugging Face
- Resultado de busqueda web sin relacion con el modelo: https://www.flashvocab.com/blog/how-to-learn-french/

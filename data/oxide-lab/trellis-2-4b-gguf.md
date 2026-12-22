# oxide-lab/TRELLIS.2-4B-GGUF

## Resumen

TRELLIS.2-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo de generacion de mallas 3D a partir de imagenes TRELLIS.2-4B, desarrollado originalmente por Microsoft y empaquetado por oxide-lab para la libreria Lux3D. El modelo resuelve el problema de image-to-3D: a partir de una imagen de entrada produce una malla 3D con estructura dispersa, textura y, opcionalmente, colores PBR por vertice.

La arquitectura combina un condicionador DINOv3 con cinco flow transformers (DiT) que operan sobre representaciones SLAT dispersas, mas decodificadores VAE dispersos y un decoder de estructura densa. El paquete GGUF incluye 4.549 tensores (los 4.265 del paquete canonico mas 284 tensores del shape encoder) y se distribuye tanto en ficheros monoliticos como en paquetes fragmentados en cuatro shards. La cuantizacion se aplica unicamente a las matrices lineales de los cinco DiT; DINOv3, los VAE y los kernels de convolucion permanecen en F16.

La relevancia actual radica en que permite ejecutar un modelo de 4B parametros para generacion 3D en hardware mas modesto gracias a cuantizaciones desde F16 (15,16 GiB) hasta Q4_K (6,52 GiB), con licencia MIT y soporte de multiples pipelines de resolucion (512, 1024, 1024_cascade y 1536_cascade).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 (condicionador) + cinco flow DiT (ss_flow, shape_dit_512, shape_dit_1024, tex_dit_512, tex_dit_1024) + sparse VAE (shape_dec, tex_dec) + decoder de estructura densa (ss_dec) + shape encoder |
| Parametros totales | 8.140.926.854 (metadatos del Hub); el nombre comercial indica 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K (solo matrices DiT; resto en F16) |
| Idiomas soportados | no disponible (modelo image-to-3D, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | GGUF (monolitico y fragmentado en 4 shards) |

## Arquitectura y entrenamiento

TRELLIS.2-4B es un modelo image-to-3D que encadena varias etapas. La imagen de entrada se procesa con un condicionador DINOv3 (`image_cond`), que alimenta un flow transformer de estructura dispersa (`ss_flow`) y su decoder (`ss_dec`). A continuacion, los DiT de forma y textura operan sobre representaciones SLAT (Sparse Latent) a distintas resoluciones: `shape_dit_512` y `tex_dit_512` para 512, y `shape_dit_1024` y `tex_dit_1024` para 1024 y 1536. La salida se decodifica mediante VAE dispersos (`shape_dec`, `tex_dec`) hacia una malla de doble rejilla O-Voxel, con textura SLAT opcional y colores PBR por vertice. El shape encoder (`shape_enc`, 284 tensores en F16) se usa para el modo `--texture-mesh`.

La cuantizacion GGUF solo afecta a las matrices `*.weight` de rango 2 bajo los cinco prefijos DiT, que se cargan mediante `nn_blocks::Linear` con `QMatMul`. En Q8_0 se cuantizan 1.074 de las 1.075 matrices lineales DiT (`ss_flow.input_layer.weight` tiene longitud de fila 8 y no es divisible en bloques de 32); en Q6_K, Q5_K y Q4_K se cuantizan 1.070 matrices (los bloques K de 256 omiten las cuatro matrices `input_layer` con longitud de fila 32/64). DINOv3, los VAE, los kernels de convolucion 3D (rango 5, almacenados como vectores planos), las normas, biases y embeddings permanecen en F16. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de mallas 3D a partir de una imagen (image-to-3D) en resoluciones 512, 1024 y 1536.
- Pipelines disponibles: `512`, `1024`, `1024_cascade` (por defecto) y `1536_cascade`.
- Texturizacion de malla mediante `--texture-mesh` con resolucion de textura 512, 1024 o 1536.
- Colores PBR por vertice como salida opcional.
- Representacion de forma mediante estructura dispersa y malla O-Voxel de doble rejilla.
- Empaquetado autocontenido: `resolved_config.json` embebido en los metadatos GGUF, sin necesidad de `manifest.json`, `checksums.json` ni safetensors hermanos.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes, al ser un modelo exclusivamente image-to-3D.

## Casos de uso

- Prototipado rapido de assets 3D: a partir de una imagen de referencia, generar una malla texturizada en resolucion 512 o 1024 para iterar sobre diseno de producto o personajes antes de pasar a modelado manual.
- Generacion de activos para videojuegos y realidad aumentada: usar el pipeline `1024_cascade` para obtener mallas con textura PBR por vertice que se integran directamente en motores como Unity o Unreal, reduciendo el tiempo de creacion de props.
- Reconstruccion de objetos para comercio electronico: convertir fotografias de producto en modelos 3D texturizados con `--texture-mesh --texture-resolution 1024`, utiles para visores web o configuradores.
- Digitalizacion de patrimonio o prototipos fisicos: emplear `1536_cascade` cuando se necesita mayor detalle geometrico en la malla final, reutilizando los DiT de 1024 sin checkpoint adicional.
- Despliegue en entornos con VRAM limitada: usar la variante Q4_K (6,52 GiB) o Q5_K (7,27 GiB) para ejecutar el pipeline `512` en GPUs de consumo, cargando solo los shards 1 y 2.
- Integracion en pipelines automatizados de generacion de contenido: el formato GGUF monolitico permite apuntar `--model-path` directamente al fichero, facilitando contenedores reproducibles con Lux3D y validacion de integridad mediante `checksums.json`.
- Evaluacion comparativa de cuantizaciones: los paquetes F16, Q8_0, Q6_K, Q5_K y Q4_K permiten medir el impacto de la cuantizacion en calidad de malla y textura manteniendo el resto de tensores en F16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de los ficheros GGUF: F16 15,16 GiB; Q8_0 9,53 GiB; Q6_K 8,07 GiB; Q5_K 7,27 GiB; Q4_K 6,52 GiB. A esto hay que sumar la memoria de activaciones y del pipeline, no cuantificada en la informacion disponible.
- En paquetes fragmentados, el shard 1 es obligatorio siempre (3,75 GiB en Q8_0, 4,88 GiB en F16); los shards 2 y 3 anaden los DiT de 512 y 1024/1536 respectivamente, y el shard 4 (0,66 GiB en F16) solo es necesario para `--texture-mesh`.
- GPU recomendadas: no disponibles de forma explicita en la informacion proporcionada. Por tamano de pesos, las variantes Q4_K y Q5_K son las unicas compatibles con GPUs de consumo de 8-12 GB de VRAM para el pipeline `512`; Q8_0 y F16 requieren GPUs de mayor capacidad (por ejemplo, clase A100/H100 o RTX 4090 para Q8_0).
- Opciones de despliegue: libreria Lux3D (requerida por el formato GGUF especifico con `resolved_config.json` embebido y plan de shards). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TRELLIS.2-4B-GGUF (este) | 8.140.926.854 (metadatos) | no disponible | GGUF monolitico y 4 shards | MIT | Cuantizaciones F16 a Q4_K, solo DiT cuantizados |
| microsoft/TRELLIS.2-4B | 4B (segun nombre) | no disponible | safetensors (paquete canonico 15,07 GiB) | MIT | Modelo base original, sin cuantizar |
| Otras alternativas image-to-3D | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion solo afecta a las matrices lineales DiT; el resto de componentes (DINOv3, VAE, kernels de convolucion, normas, biases, embeddings) permanece en F16, por lo que el ahorro de memoria es menor que en una cuantizacion completa.
- En Q6_K, Q5_K y Q4_K se omiten cuatro matrices `input_layer` con longitud de fila 32/64 por incompatibilidad con bloques K de 256; en Q8_0 se omite una matriz con longitud de fila 8. Esto puede afectar ligeramente la fidelidad frente a F16.
- Los kernels de convolucion 3D se almacenan como vectores planos en el GGUF y requieren que los loaders de Lux3D los reorganicen tras la dequantizacion; no son compatibles con runtimes GGUF genericos.
- Los shards 2, 3 y 4 no pueden pasarse directamente a `--model-path`: debe apuntarse al directorio o al primer split, y un shard requerido ausente provoca fallo antes del preprocesamiento.
- El modelo no procesa texto ni mantiene conversaciones; no dispone de ventana de contexto en el sentido de los LLM.
- No se dispone de informacion sobre sesgos, tasas de alucinacion geometrica, calidad de malla en objetos fuera de dominio ni comportamiento multilingue.
- La licencia MIT permite uso comercial, pero el modelo base es de Microsoft y conviene verificar los terminos del paquete canonico `microsoft/TRELLIS.2-4B`.
- El repo ocupa 143,6 GB en total al incluir todas las variantes monoliticas y fragmentadas; el despliegue en produccion debe seleccionar solo la cuantizacion necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/oxide-lab/TRELLIS.2-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Libreria Lux3D: https://github.com/oxide-lab/Lux3d

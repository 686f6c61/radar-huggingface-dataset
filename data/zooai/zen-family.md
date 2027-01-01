# zooai/zen-family

## Resumen

Zen Family es el catalogo canonico de modelos de pesos abiertos de la organizacion zenlm, distribuido en esta ficha por zooai como edicion de investigacion derivada de `zenlm/zen-family` bajo el marco de Zoo Labs Foundation (organizacion 501(c)(3)) y Hanzo AI, Inc. El catalogo agrupa ocho generaciones de modelos (Zen 1 a Zen 8) e incluye, ademas, familias de especialistas permanentes de vision, imagen y audio. El modelo base declarado es `zenlm/zen-family` y la relacion con este repositorio es de fine-tuning segun los metadatos de la model card.

El catalogo cubre varios niveles de tamano: modelos Nano densos (0,8B a 9B), una familia Mini basada en cuantizacion ternaria verdadera `PTQ1_0` (`W_ij = d_g · t_ij`, `t_ij ∈ {-1, 0, +1}`, 1,75 bits por peso, tipo GGML 143), modelos insignia de uso general (hasta 80B-A3B en Zen 4 y 35B-A3B en Zen 7) y especialistas de codigo y ciberseguridad defensiva. La generacion mas reciente publicada, Zen 8, se ofrece como investigacion viva en BF16 y MLX 4-bit con evolucion federada opcional en zoo.network.

Su relevancia inmediata esta en la combinacion de formatos de despliegue amplios (BF16, NVFP4 para Blackwell, MLX 4/8-bit para Apple Silicon, GGUF Q4_K_M y Q8_0, y GGUF ternario `PTQ1_0` con motor nativo hanzo-engine para CUDA, Metal, ROCm y Vulkan) con una licencia Apache-2.0 que facilita el uso comercial. No obstante, el repositorio no publica datos de parametros concretos por variante salvo el desglose de Zen 7, ni tampoco longitudes de contexto, idiomas o resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con variantes densas (tiers Nano e insignia) y MoE dispersa en Zen 4 (80B-A3B) y Zen 7 (35B-A3B, 256 expertos con 8 activos); Zen 7 incorpora Per-Layer Embedding (PLE) y un codificador de vision de ~1,3B |
| Parametros totales | Variable segun variante del catalogo; rangos declarados de 0,8B a 80B. Zen 7: 56,82B (113,65 GB en BF16) |
| Parametros activos | Zen 4: ~3B; Zen 7: ~3B activos en el nucleo MoE; Zen 7 suma 20,50B de parametros PLE auxiliares y ~1,3B de vision |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NVFP4 (grupo 16), MLX 4-bit y 8-bit (grupo 64; tambien 6-bit y 3-bit en Zen 7), GGUF Q4_K_M y Q8_0, GGUF ternario `PTQ1_0` (1,75 bpw, tipo GGML 143) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16 y NVFP4), MLX, GGUF y LoRA (adaptadores Ternary Loop y Loop LoRA en Zen 7) |

## Arquitectura y entrenamiento

La familia abarca varias arquitecturas y escalas. Los tiers Nano son modelos densos compactos pensados para inferencia local en memoria reducida; el tier Mini emplea cuantizacion ternaria verdadera en formato GGUF `PTQ1_0`, con pesos factorizados como `W_ij = d_g · t_ij` donde `t_ij` toma valores en {-1, 0, +1}, un factor de escala por grupo y 1,75 bits por peso. Las generaciones insignia combinan modelos densos con moe dispersos: Zen 4 es un 80B-A3B y Zen 7 un 35B-A3B con 256 expertos y 8 activos, al que se anaden 20,50B de parametros auxiliares de Per-Layer Embedding (20,48B de tabla de n-gramas y 0,02B de proyecciones y normas, con `ple_layer_ids=[2]`) junto a un codificador de vision de ~1,3B.

No se publica informacion sobre el numero de tokens de entrenamiento, composicion del dataset, o si se aplicaron tecnicas de alineamiento como RLHF, DPO o instruccion supervisada. Si se documenta el uso de adaptadores LoRA especificos (Ternary Loop, Coder Loop, Cyber Loop) para Zen 7 y un mecanismo de evolucion federada opcional en zoo.network para Zen 8. El motor de inferencia nativo declarado es hanzo-engine, con soporte CUDA, Metal, ROCm, Vulkan y CPU, y compatibilidad habitual con formatos GGUF y MLX.

## Capacidades

- Generacion de texto y modelos de proposito general en el tier insignia.
- Especialistas de ingenieria de software (tier Coder) y de ciberseguridad defensiva (tier Cyber) en Zen 7, con variantes NVFP4 y MLX 4-bit.
- Vision e imagen: familia permanente Zen Image (base, Fast, SSD, Edit), Zen Designer 235B-A22B en variantes Instruct y Thinking, y codificador de vision integrado en Zen 7.
- Audio y voz: especialista Zen ASR 0,6B dentro de la familia Speech & Audio.
- Modo de razonamiento explicito en el especialista Zen Designer Thinking (segun la nomenclatura del catalogo).
- Cuantizacion ternaria `PTQ1_0` con motor nativo multi-hardware para despliegues de bajo consumo.
- Adaptadores LoRA (Ternary Loop y Loop LoRA) para ajuste sobre los pesos base de Zen 7.
- Capacidades de tool calling, function calling, uso de agentes y modo multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion federada en pesos abiertos: Zen 8 (BF16 Genesis y MLX 4-bit) se publica como investigacion viva con evolucion federada opt-in en zoo.network, adecuado para grupos de investigacion que quieran entrenar y compartir variantes derivadas sin depender de un proveedor central.
- Inferencia local en portatiles y equipos domésticos: el tier Nano de Zen 6 (0,8B a 9B en MLX 4/8-bit o GGUF) permite ejecutar modelos de uso general en Apple Silicon o CPU con requisitos de memoria muy bajos.
- Despliegues con restricciones extremas de memoria: la variante Mini basada en GGUF ternario `PTQ1_0` (1,75 bpw) esta pensada para hardware limitado, con motor nativo hanzo-engine en CUDA, Metal, ROCm, Vulkan y CPU.
- Servicio de asistente general en produccion: Zen 7 35B-A3B aporta una arquitectura MoE con solo ~3B de parametros activos, lo que reduce el coste computacional por token respecto a densos de tamano equivalente; admite BF16, NVFP4 (Blackwell) y MLX 4-bit para adaptarse al parque de GPUs disponible.
- Revision de codigo y tareas DevOps asistidas: el especialista Coder de Zen 7 esta disponible en NVFP4, MLX 4-bit y LoRA, util para entornos con requisitos de seguridad y trazabilidad en modelos on-premise bajo licencia Apache-2.0.
- Analisis defensivo de seguridad: el especialista Cyber de Zen 7, tambien en NVFP4, MLX 4-bit y LoRA, orientado a tareas de deteccion y respuesta sin envio de datos a terceros.
- Transcripcion de audio a escala: Zen ASR 0,6B ofrece un modelo de reconocimiento de voz pequeno y ligero para pipelines de transcripcion en local.
- Generacion y edicion de imagen en entornos sin servicios gestionados: la familia Zen Image, Zen Image Edit y Zen Designer 235B-A22B cubre texto-a-imagen, edicion y variantes con modo Thinking y GGUF Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- Memoria de inferencia segun variante: Zen 7 en BF16 requiere ~113,65 GB solo para los pesos maestros, por lo que necesita hardware de multiplicacion con memoria alta (H100 80GB en configuracion tensor-parallel, o Blackwell para la version NVFP4). Las variantes ternarias `PTQ1_0` (1,75 bpw) y las cuantizaciones GGUF Q4_K_M reducen drasticamente la huella de memoria.
- GPUs recomendadas del catalogo: NVIDIA Blackwell para NVFP4; Apple Silicon para MLX 4/8-bit; CUDA, ROCm, Vulkan y CPU para GGUF con hanzo-engine.
- Modelos Nano (0,8B, 2B y hasta 9B): aptos para GPUs de consumo; la variante de 0,8B puede ejecutarse incluso en portatil con Metal o en CPU. Los modelos de tier insignia de decenas de miles de millones de parametros no caben en GPUs de consumo en BF16.
- Opciones de despliegue declaradas: hanzo-engine (CUDA, Metal, ROCm, Vulkan y CPU), formatos GGUF para llama.cpp/Ollama y derivados, MLX para Apple Silicon y formatos de servidor estandar para BF16/NVFP4 (vLLM o TGI son compatibles por formato, aunque no se documentan explicitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria ni cifras que permitan una comparativa fiable.

## Limitaciones y advertencias

- La model card no detalla la composicion del dataset, por lo que no pueden evaluarse sesgos conocidos ni riesgo de alucinacion con datos concretos.
- No se especifican idiomas soportados; es necesario asumir un sesgo potencial hacia el ingles hasta validar con pruebas propias.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas sin verificacion adicional.
- Zen 8 esta marcada como investigacion viva con evolucion federada opt-in en zoo.network; su comportamiento puede no ser estable para uso en produccion.
- La cuantizacion ternaria `PTQ1_0` conlleva una perdida de precision frente al maestro BF16 y requiere el motor hanzo-engine o un runtime compatible con el tipo GGML 143; algunos tokens de ecosistema (llama.cpp, Ollama) pueden no soportarlo.
- El repositorio declara 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que la ficha es reciente y que el ecosistema de la comunidad aun no la ha validado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar por separado las licencias de los modelos base (`zenlm/*`) a los que apunta el catalogo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen-family
- Modelo base: https://huggingface.co/zenlm/zen-family
- Sitio web del proyecto: https://zenlm.io
- Catalogo de modelos: https://zenlm.io/models
- Colecciones en Hugging Face: https://huggingface.co/zenlm/collections
- Articulos de investigacion: https://papers.hanzo.ai
- Red federada: https://zoo.network
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo

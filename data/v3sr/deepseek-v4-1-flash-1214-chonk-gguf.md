# V3sr/DeepSeek-V4.1-Flash-1214-chonk-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-chonk-GGUF es un paquete de cuantizaciones GGUF en formato "compact-trunk Q6p" creado por el usuario V3sr a partir de los pesos base de deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522). El modelo subyacente es un transformer MoE multimodal con capacidad image-text-to-text y 196.613.849.600 parámetros en los metadatos del Hub. El objetivo del paquete es hacer viable la inferencia de un MoE de ese calibre en un único equipo con memoria limitada, combinando cuantización agresiva de los expertos enrutados con un tronco protegido de mayor precisión y una tabla Engram compartida mapeada desde NVMe.

El pack está pensado para chonk.cpp (runtime del propio autor) y llama.cpp estándar. Incluye cuatro shards del modelo principal (IQ2_XS-Q6p, 163,20 GiB en total), una tabla Engram Q8_0 aislada de 194,56 GiB que se pasa mediante `--ple`, dos variantes de un drafter DSpark (MXFP4 y Q4_K_M) para decodificación especulativa, dos proyectores de visión (mmproj BF16 y Q8_0) y una imatrix regularizada EB. El repositorio completo ocupa 403,9 GB.

La relevancia ahora es de tipo prácticas: es una de las pocas vías documentadas para ejecutar localmente un MoE multimodal de ~196,6 B de parámetros sin GPU de 8 ejes, a costa de degradar fuertemente la precisión de los expertos (IQ2_XS/IQ2_S/IQ3_XXS con un uplift 5-de-40) y de depender de almacenamiento rápido para la tabla Engram. El autor no ha medido aún la divergencia KL frente a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con Engram y DSpark integrados; detalles de capas y expertos no disponibles |
| Parametros totales | 196.613.849.600 (~196,6 B) |
| Parametros activos | no disponible (el pack menciona enrutado 5-de-40, sin dato oficial de parámetros activos) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_XS-Q6p (expertos IQ2_XS / IQ3_XXS / IQ2_S), IQ2_M-Q6p, capas de atencion y Embeddings en Q6_K/Q8_0/F32; drafter en MXFP4 y Q4_K_M; Engram en Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multishard, con archivos mmproj e imatrix separados) |

## Arquitectura y entrenamiento

El paquete cuantiza un modelo base de arquitectura transformer con mezcla de expertos (MoE) y entrada multimodal de imagen y texto, según los tags `moe` e `image-text-to-text`. El esquema de cuantización es heterogéneo y está diseñado a mano: la capa 0 usa Q4_K; las capas 1 y 39, junto con 14 y 28, usan IQ3_S / IQ3_XXS; el resto de expertos enrutados baja a IQ2_XS (variante IQ2_XS-Q6p) o IQ2_S/IQ3_XXS (variante IQ2_M-Q6p). Se aplica un "uplift 5-of-40" en los expertos para preservar parcialmente la precisión, pero la degradación en las capas de experto es notable.

El tronco compacto protegido mantiene en F32 las normas, los routers (`ffn_gate_inp`, `exp_probs_b.bias`), indexadores, `hc_*`, `attn_sinks` y `engram_gate`; `output.weight`, `attn_kv`, `attn_compressor_kv` y `engram_kv` van en Q8_0; `token_embd` y las proyecciones densas de atencion y de expertos compartidos, en Q6_K. La tabla Engram (`per_layer_token_embd.weight`, Q8_0, 194,56 GiB) se separa del archivo principal para mapearla en perezoso desde NVMe y compartirla entre niveles de cuantización. El drafter DSpark (`--spec-type draft-dspark`) proporciona decodificación especulativa. No hay datos publicados de tokens de entrenamiento, composición del dataset ni si el base usó RLHF o DPO. Todos los GGUF pasaron un lint de esquema Gate-5 (`lint_gguf_schema.py`), pero la KLD cuantizado vs. referencia no está medida.

## Capacidades

- Generación de texto multimodal (entrada de imagen + texto mediante los proyectores mmproj BF16 o Q8_0).
- Razonamiento y conversación multiturno con contexto configurable (el ejemplo oficial usa 32 768 tokens).
- Decodificación especulativa mediante el drafter DSpark embebido (`--spec-type draft-dspark`), separado en MXFP4 o Q4_K_M.
- Uso compartido de la tabla Engram entre niveles de cuantización con `--ple` y mapeo en perezoso desde NVMe.
- Ejecución con caché de MoE en memoria (`-cmoe --moe-cache-mib 12288`) y descarga completa de capas a GPU (`-ngl 99`).
- Compatible con chonk.cpp y llama.cpp estándar; el pack figura como `endpoints_compatible`.
- Capacidades multilingües y de tool calling/agentes: no disponibles en la información proporcionada.

## Casos de uso

- **Inferencia local de un MoE de ~196,6 B en un único equipo**: el pack Q6p de 163,20 GiB repartido en cuatro shards permite cargar el modelo en un servidor con VRAM+NVRAM suficiente y mapear la tabla Engram desde NVMe, evitando depender de API externa para investigar el base DeepSeek-V4.1-Flash-1214.
- **Evaluación de cuantizaciones extremas para MoE**: los pares IQ2_XS-Q6p e IQ2_M-Q6p permiten comparar dos configuraciones de expertos enrutados con tronco protegido idéntico, útil para medir la pérdida de calidad típica de IQ2 frente a IQ3.
- **Investigación de decodificación especulativa con DSpark**: el drafter MXFP4 (7,92 GiB) o Q4_K_M (7,59 GiB) permite medir la aceleración de generación sobre el modelo grande en distintos niveles de cuantización.
- **Análisis de atención multimodal**: los proyectores mmproj BF16 y Q8_0, junto con el pipeline image-text-to-text, permiten explorar tareas de visión-lenguaje en local sin levantar un stack de GPU grande.
- **Desarrollo de software para runtimes MoE**: el patrón `--ple` (tabla Engram compartida en NVMe) y `--moe-cache-mib 12288` sirve de plantilla para implementar y probar optimizaciones de memoria en llama.cpp o chonk.cpp.
- **Servidores de inferencia en endpoints compatibles**: al estar etiquetado como `endpoints_compatible`, puede desplegarse en infraestructura con un endpoint estilo chat completions para pruebas internas de pipelines de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la KLD cuantizado vs. referencia no está medida; solo se verificó el lint de esquema Gate-5 de los GGUF.

## Requisitos de hardware

- La suma de los cuatro shards IQ2_XS-Q6p es ~163,20 GiB; añadiendo la tabla Engram Q8_0 (194,56 GiB, que puede mapearse desde NVMe con `--ple`) y el drafter (~7,6 GiB), el conjunto se acerca a los 365 GiB en disco y RAM/VRAM según el patrón de carga.
- Se requiere un equipo con al menos ~163 GiB de espacio libre donde se mapeen los shards y ~195 GiB más de almacenamiento rápido (NVMe) para la tabla Engram; la guía recomienda NVMe para el mapeo perezoso.
- GPU recomendadas: no disponibles en la información; por tamaño del tronco, el pack apunta a servidores con múltiples GPU (A100/H100 80 GB o superiores) o a configuraciones con offload parcial y caché de MoE en RAM (`--moe-cache-mib 12288`).
- No cabe en GPU de consumo (RTX 4090 24 GB o similares) sin un esquema de offload muy agresivo; no hay datos verificados de desempeño en ese escenario.
- Opciones de despliegue: chonk.cpp (runtime del autor, con releases en GitHub) y llama.cpp estándar; el ejemplo usa `llama-server` con `-ngl 99 -c 32768`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos equivalentes de la misma categoría. Se indica "no disponible" en todos los campos, con la siguiente referencia genérica:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-chonk-GGUF | ~196,6 B | no disponible | MIT | GGUF, llama.cpp / chonk.cpp |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización en IQ2_XS/IQ2_S/IQ3_XXS sobre expertos enrutados implica pérdida de calidad significativa; la KLD frente a la referencia no ha sido medida, por lo que no hay evidencia de cuánto se degrada el rendimiento real.
- La tabla Engram es de ~194,56 GiB y debe mapearse desde NVMe; sin almacenamiento rápido y espacio suficiente, la inferencia puede volverse inviable o muy lenta.
- El pack está declarado para chonk.cpp y llama.cpp; el autor no garantiza compatibilidad con otros runtimes (vLLM, TGI, Ollama, etc.) ni con todas las versiones de llama.cpp.
- No se documentan idiomas, sesgos ni riesgos de alucinación del modelo base en esta ficha; se deben consultar en la model card del base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Licencia MIT del pack; los pesos upstream y su licencia pertenecen al proyecto DeepSeek, por lo que los términos finales pueden diferir respecto a los de este repositorio.
- Los archivos mmproj (BF16/Q8_0) y el drafter DSpark son componentes separados; la ausencia de cualquiera de ellos desactiva la multimodalidad o la decodificación especulativa.
- Los checksums SHA-256 están publicados; úselos para verificar la integridad tras la descarga, dado el tamaño del repositorio (403,9 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/DeepSeek-V4.1-Flash-1214-chonk-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime chonk.cpp (releases): https://github.com/V3sr/chonk.cpp/releases
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusión asociada: https://github.com/V3sr/chonk.cpp/discussions/18
- Colección de packs verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Contacto del autor: andy@v3sr.ca

# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-QAT-g256

## Resumen

Muse-Glimmer-1.5-30B-B-Line-QAT-g256 es un paquete de pesos cuantizados en INT4 con entrenamiento consciente de la cuantización (QAT) preparado por el usuario nxtlvltech para el runtime B-Line sobre GPUs Intel Arc Pro B70. No se trata de un modelo entrenado desde cero, sino de un reempaquetado byte a byte de los pesos QAT oficiales de `meta-models/Muse-Glimmer-1.5-30B-INT4` (Meta Superintelligence Labs, licencia Apache-2.0) en un formato optimizado para el camino XMX de oneDNN con multiplicación `s8 × s4` y agrupación de 256 elementos (g256).

El paquete contiene 52 capas (`qat/layer-000.bin` a `qat/layer-051.bin`), más `head.bin`, `embed.bin`, `norms.bin` y un fichero `SHA256SUMS` de verificación de integridad. El repositorio ocupa 14,4 GB. Su relevancia radica en que permite ejecutar un modelo de 30.000 millones de parámetros en cuantización de 4 bits sobre hardware Intel Arc con aceleración XMX, con decodificación especulativa mediante el drafter Muse DBlaze y contexto de hasta 131.072 tokens por ranura.

El modelo base emplea una arquitectura híbrida con 39 capas de atención deslizante y 13 capas globales, y dispone de una torre de visión ViT-G/14 de 50 capas empaquetada por separado. El paquete está pensado exclusivamente para el servidor `xenithium-server` de B-Line (fork de Xenithium de Niluthon), por lo que no es un formato portable a otros motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 39 capas de atención deslizante y 13 capas globales; torre de visión ViT-G/14 de 50 capas (paquete separado) |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens por ranura en la configuración de ejemplo; el KV cache de 128K ocupa ~526 MB en int4 y ~965 MB en int8 |
| Tipos de cuantizacion | INT4 QAT con agrupación g256; multiplicación `s8 × s4` para XMX oneDNN; KV cache en int4 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros binarios propietarios de B-Line (`qat/layer-*.bin`, `head.bin`, `embed.bin`, `norms.bin`) con `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B emplea una arquitectura transformer híbrida en la que la mayoría de las capas (39) usan atención deslizante y solo 13 son globales, lo que reduce el coste del KV cache en contextos largos. Según los datos del paquete, el modelo base fue sometido a cuantización consciente del entrenamiento (QAT) en INT4 por parte de Meta, y este repositorio reempaqueta esos pesos sin recuantizar ("zero re-quantization, zero quality loss"), adaptando el layout a la ruta XMX de oneDNN con multiplicación `s8 × s4` y grupo de 256.

El paquete no incluye información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es el soporte de decodificación especulativa con el drafter Muse DBlaze (DFlash-2, entrenado con política on-policy a `temp=1.0` en VRAM de Intel B70) y el uso de KV cache rotado en int4, que reduce el consumo de VRAM un 45,5 % respecto a int8 con paridad reportada en 4/4 pruebas de needle en contexto largo y 20/20 en GSM8K.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana configurable de hasta 131.072 tokens por ranura.
- Capacidad multimodal de visión mediante el paquete separado `Vision-Q8` (ViT-G/14 de 50 capas), con 22/22 aciertos reportados en preguntas visuales.
- Decodificación especulativa con drafter Muse DBlaze, con árboles de borrador configurables (`--drafter-tree 7`, `--drafter-tree-wide 15`).
- Modo de copia sin pérdida (`--copy-lookup 1`) orientado a edición de código, con hasta 1.781 tok/s reportados.
- Servidor HTTP compatible con streaming SSE de OpenAI, con 8 ranuras concurrentes (`--slots 8`).
- Multi-usuario con contexto de hasta 1M tokens por usuario (3,69 GiB por usuario en 2× B70).
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia de modelos de 30B en hardware Intel Arc Pro B70: el paquete está optimizado para la ruta XMX de oneDNN con `s8 × s4`, lo que permite ejecutar el modelo en 1, 2 o 4 tarjetas B70 con velocidades de 164,7 a 317,9 tok/s en decodificación especulativa.
- Servicio HTTP multi-usuario: con `--slots 8` y KV cache int4, el servidor mantiene 8 usuarios concurrentes con contextos de hasta 1M tokens en 48,4 GiB (2 tarjetas) o 20,4 GiB por tarjeta (4 tarjetas).
- Edición de código asistida: el modo `--copy-lookup 1` permite copiar fragmentos existentes sin coste matemático, alcanzando 1.165–1.781 tok/s en tareas de edición de código con 0,00 GiB de VRAM adicional.
- Preguntas y respuestas sobre imágenes: con el paquete `Vision-Q8` y `--vision 1`, el modelo procesa imágenes en 64 ms en GPU o en CPU con 0 GB de VRAM, con 22/22 aciertos reportados.
- Evaluación de modelos en contexto largo: el KV cache int4 de ~526 MB por 128K tokens permite pruebas de needle-in-a-haystack y razonamiento sobre documentos extensos con 4/4 aciertos reportados.
- Despliegue en entornos con VRAM limitada: la variante IQ4-XS (14,83 GB) está pensada para tarjetas Arc Pro B60 de 24 GB, y el paquete QAT g256 (14,4 GB) cabe en configuraciones de una sola B70.
- Integración en pipelines de streaming compatibles con OpenAI: el servidor expone SSE de OpenAI, lo que facilita conectar clientes existentes sin adaptar el protocolo.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento (throughput) medidos por el autor sobre 20 prompts retenidos de GSM8K, no de precisión en benchmarks académicos.

| Configuración | Muestreo | 1× B70 Med | 2× B70 Med | 4× B70 Med | Notas |
|---|---|---:|---:|---:|---|
| B-Line + Muse DBlaze (`tw15`, K=15) | temp=1.0, p=0.95, k=64 | 164,7 tok/s | 243,6 tok/s | 317,9 tok/s | Servidor HTTP de 600 tokens (pico 413,6 en 4×) |
| B-Line + Muse DBlaze (`tw23`, árbol de 24 filas) | temp=1.0, p=0.95, k=64 | 170,3 tok/s | 249,1 tok/s | 302,4 tok/s | Árbol ancho óptimo en 1×/2× B70 |
| B-Line + Muse DBlaze (servidor HTTP) | temp=0.0 (greedy) | 193,9–200,2 tok/s | 294,8–298,9 tok/s | 399,4 tok/s | Streaming SSE de OpenAI |
| B-Line + Muse DBlaze (CLI directo, 256 tok) | temp=0.0 (greedy) | — | 385,3 (pico 524) | 471,9 (pico 683) | Buzón PCIe INT8 fusionado |
| Multi-usuario (`--slots 8`, temp=1.0) | temp=1.0 | — | 507,8 (8K) / 323,1 (128K) | 277,4 agregado | 8 × 1M activos en 48,4 GiB (2×) / 20,4 GiB por tarjeta (4×) |
| Copy lookup (`--copy-lookup 1`) | temp=1.0 / 0.0 | — | 1.165 / 1.781 tok/s | 33,2 tok/paso | Edición de código, 0,00 GiB de VRAM |
| Muse Vision (`--vision 1` / `--vision-cpu 1`) | GPU / CPU | 64 ms / 0 GB | 64 ms / 0 GB | 64 ms / 0 GB | 22/22 (100 %) en Q&A visual, 0,0 % de caída en decodificación de texto |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K exactitud) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete QAT g256 ocupa 14,4 GB en disco; el KV cache de 128K por usuario consume ~526 MB en int4 o ~965 MB en int8. En configuraciones de 2× B70 con 8 ranuras y contexto de 1M se reportan 48,4 GiB totales; en 4× B70, 20,4 GiB por tarjeta.
- GPU recomendadas: Intel Arc Pro B70 (1, 2 o 4 tarjetas en configuración de tensor parallel `--tp 2`). La variante IQ4-XS (14,83 GB) está indicada para Intel Arc Pro B60 de 24 GB.
- Cabe en consumer GPU: no se documenta compatibilidad con GPUs de consumo NVIDIA o AMD; el paquete está diseñado para la ruta XMX de oneDNN en Intel Arc.
- Opciones de despliegue: servidor `xenithium-server` de B-Line v1.4.0-rc1 (fork de Xenithium), con variables de entorno `XEN_MUSE_QAT_DIR`, `XEN_MUSE_QAT_ONEDNN=1`, `XEN_MUSE_QAT_FULL=1`, `XEN_MUSE_QAT_HEAD=1`, `XEN_MUSE_WIRE_I8=1`, `XEN_MUSE_LOC_SPLIT=1`, `XEN_MUSE_GRAPHS=1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 164,7–317,9 tok/s en decodificación especulativa con muestreo; 193,9–399,4 tok/s en greedy sobre servidor HTTP; 471,9 tok/s en CLI directo con 4× B70; 64 ms de latencia de visión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-QAT-g256 | 30B (INT4 QAT g256) | 131.072 tokens/ranura | 164,7–399,4 tok/s en B70 | Apache-2.0 | Hugging Face, solo runtime B-Line |
| Muse-Glimmer-1.5-30B-INT4 (base) | 30B (INT4) | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos oficiales Meta |
| Muse-Glimmer-1.5-30B-B-Line-W4-g32 | 30B (W4 g32) | 131.072 tokens/ranura | Base para overlay QAT | Apache-2.0 | Hugging Face, 16,13 GB |
| Muse-Glimmer-1.5-30B-B-Line-Mix-B22 | 30B (Q8_0/Q5_K) | 131.072 tokens/ranura | KL 0,00189 vs BF16 | Apache-2.0 | Hugging Face, 21,85 GB |
| Muse-Glimmer-1.5-30B-B-Line-IQ4-XS | 30B (4 bits) | 131.072 tokens/ranura | no disponible | Apache-2.0 | Hugging Face, 14,83 GB |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El paquete está diseñado exclusivamente para el runtime B-Line (fork de Xenithium) sobre Intel Arc Pro B70 con oneDNN XMX; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- El formato de pesos es propietario (`qat/layer-*.bin`, `head.bin`, `embed.bin`, `norms.bin`) y requiere el servidor `xenithium-server` para su carga.
- La cuantización INT4 g256 introduce pérdida de precisión respecto a BF16; no se publican métricas de KL ni de exactitud en benchmarks académicos para este paquete concreto.
- El drafter Muse DBlaze (`DBlaze-P7`) y el paquete de visión (`Vision-Q8`) son repositorios separados; sin ellos se pierden las ventajas de decodificación especulativa y de visión.
- Los parámetros de árbol de borrador (`--drafter-wide 15 --drafter-tree-wide 15`) están ajustados para este overlay QAT; en el paquete `W4-g32` sin `XEN_MUSE_QAT_DIR` deben usarse valores menores (`--drafter-tree 7`).
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la integridad de los pesos más allá del fichero `SHA256SUMS`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-QAT-g256
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Runtime B-Line (release v1.4.0-rc1): https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.0-rc1
- Script de empaquetado QAT: https://github.com/nxtlvlyt/b-line/blob/release/v1.4.0-rc1/scripts/muse/build_qat_pack.py
- Colección B-Line Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Colección B-Line Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Colección B-Line W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Colección B-Line IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Paquete de visión Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7

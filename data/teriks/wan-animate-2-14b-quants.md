# Teriks/Wan-Animate-2-14B-quants

## Resumen

Teriks/Wan-Animate-2-14B-quants es un repositorio de cuantizaciones del modelo Wan-AI/Wan2.2-Animate-2-14B-Diffusers, un modelo de difusion de 14B parametros orientado a la animacion y generacion de video. El autor, Teriks, no entrena el modelo base: produce versiones comprimidas de su componente `transformer` para que pueda ejecutarse en hardware con VRAM limitada, empleando la herramienta dgenerate 6.0.0.

El repositorio ofrece doce formatos GGUF (desde Q2_K hasta IQ4_XS) y dos cuantizaciones safetensors para ComfyUI (float8_e4m3fn e int8_tensorwise). Los tensores siguen el layout de ComfyUI (`--comfy`), de modo que los ficheros estan pensados para cargarse junto al repositorio original como modelo base, no de forma autonoma.

Es relevante porque reduce el peso del transformer desde los aproximadamente 16.394 millones de parametros del modelo original hasta ficheros de entre 5,0 GB (Q2_K) y 16,2 GB (Q8_0), lo que acerca la animacion por difusion a GPUs de consumo. El repositorio acumula cerca de 9.877 descargas desde su creacion el 20 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion; el repositorio solo cuantiza el componente `transformer`) |
| Parametros totales | 16.394.878.784 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K, Q4_0, Q4_1, Q4_K, Q5_0, Q5_1, Q5_K, Q6_K, Q8_0, IQ4_NL, IQ4_XS; safetensors ComfyUI: float8_e4m3fn, int8_tensorwise |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se indica que aplica la licencia del modelo de origen) |
| Formato de pesos | GGUF y safetensors (ComfyUI) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un artefacto de cuantizacion. El modelo base es Wan-AI/Wan2.2-Animate-2-14B-Diffusers, un modelo de difusion de 14B parametros para animacion de video, del que aqui solo se procesa el submodulo `transformer`. La ficha del autor no detalla la arquitectura interna (tipo de bloques, atencion, mecanismo de difusion) ni los datos de entrenamiento del modelo original.

La innovacion tecnica del repositorio es el proceso de cuantizacion realizado con dgenerate 6.0.0, que genera los tensores con la nomenclatura de ComfyUI (opcion `--comfy`). Un detalle relevante: la normalizacion de atencion cruzada de cada bloque se almacena como `blocks.<N>.norm3`, y las copias descargadas antes del 30 de noviembre de 2026 guardaban ese peso como `blocks.<N>.norm2`, por lo que deben sustituirse por los ficheros actuales. ComfyUI y ComfyUI-GGUF cargan los ficheros que disponen de key map para la arquitectura; un componente sin key map se considera error.

## Capacidades

- Animacion y generacion de video por difusion a partir del modelo base Wan2.2-Animate-2-14B (la cuantizacion conserva las capacidades del original en la medida en que la compresion lo permita).
- Carga en ComfyUI mediante ComfyUI-GGUF o mediante los safetensors float8/int8.
- Uso como pesos cuantizados del componente `transformer` junto al repositorio original como modelo base.
- Compatibilidad con el ecosistema dgenerate.
- No se documentan capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es un modelo de difusion, no un LLM.

## Casos de uso

- Animacion de personajes en ComfyUI: cargar el GGUF Q8_0 o Q6_K junto al repositorio base para generar animaciones con calidad cercana al original en GPUs de 24 GB.
- Prototipado en GPU de consumo: usar Q4_K (8,6 GB) o IQ4_XS (8,1 GB) para iterar rapidamente en una RTX 4090 o similar, sacrificando algo de fidelidad a cambio de menor VRAM.
- Pruebas en hardware muy limitado: Q2_K (5,0 GB) permite validar pipelines y flujos de trabajo en GPUs con poca memoria antes de escalar a cuantizaciones mayores.
- Despliegue en produccion con ComfyUI: los safetensors float8_e4m3fn e int8_tensorwise (15,3 GB cada uno) ofrecen una via de precision reducida integrada en el cargador nativo de ComfyUI.
- Integracion en pipelines automatizados con dgenerate: el mismo conjunto de pesos puede invocarse desde scripts de generacion por lotes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes GGUF, lo que permite medir el impacto de cada nivel de compresion sobre la calidad de la animacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer cuantizado: aproximadamente 5,0 GB (Q2_K), 6,6 GB (Q3_K), 8,1-8,6 GB (IQ4_XS, IQ4_NL, Q4_0, Q4_K), 9,6 GB (Q4_1), 10,5 GB (Q5_0, Q5_K), 11,5 GB (Q5_1), 12,5 GB (Q6_K), 15,3 GB (float8_e4m3fn, int8_tensorwise) y 16,2 GB (Q8_0). Hay que sumar la memoria de los demas componentes del pipeline de difusion, no incluidos en este repositorio.
- GPU recomendadas: no especificadas por el autor. Por tamano, las variantes Q4 y Q5 encajan en GPUs de 16-24 GB (RTX 4090, RTX 4080, A5000); Q8_0 y los safetensors requieren 24 GB o mas (RTX 4090, A100, H100).
- GPU de consumo: si, las cuantizaciones Q2_K a Q5_K caben en tarjetas de 8-16 GB segun la variante y el resto del pipeline.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (GGUF), ComfyUI con safetensors nativos (float8/int8) y dgenerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Teriks/Wan-Animate-2-14B-quants | 16.394.878.784 | GGUF, safetensors | No disponible | La del modelo base (no disponible) | Cuantizacion del transformer de Wan2.2-Animate-2-14B |
| Wan-AI/Wan2.2-Animate-2-14B-Diffusers | 14B (segun nombre) | Diffusers/safetensors | No disponible | No disponible | Modelo base sin cuantizar; mayor VRAM |
| Otras cuantizaciones GGUF de Wan2.2-Animate | No disponible | GGUF | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto al modelo original; las variantes Q2_K y Q3_K son las mas agresivas y pueden degradar la fidelidad de la animacion.
- Los ficheros no son autonomos: deben usarse junto al repositorio Wan-AI/Wan2.2-Animate-2-14B-Diffusers, del que se toma la configuracion.
- Las copias descargadas antes del 30 de noviembre de 2026 contienen el peso `blocks.<N>.norm2` en lugar de `blocks.<N>.norm3` y deben reemplazarse.
- La licencia no se especifica en el repositorio; se indica que aplica la del modelo de origen, por lo que el uso comercial depende de los terminos de Wan-AI/Wan2.2-Animate-2-14B-Diffusers.
- No se documentan sesgos, idiomas ni riesgos de alucinacion, al no ser un modelo de lenguaje.
- El repositorio ocupa 315,7 GB en total por acumular todas las variantes; la descarga selectiva de un solo fichero es lo recomendable.
- No hay garantias de compatibilidad fuera de ComfyUI y dgenerate segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Teriks/Wan-Animate-2-14B-quants
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B-Diffusers
- Herramienta de cuantizacion dgenerate: https://github.com/Teriks/dgenerate

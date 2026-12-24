# NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-IQ3R-MTP-DFlash2-R9700

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-IQ3R-MTP-DFlash2-R9700 es un paquete de tres builds cuantizados en formato Radiance (`.rad`) del modelo `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, una version "abliterated" (sin rechazos de censura) del `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. Lo publica el usuario NeuralNotwerk, y el objetivo es ofrecer variantes calibradas en 8, 4 y 3 bits optimizadas para su despliegue en dos GPU AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4, ROCm).

El modelo es un Mixture of Experts (MoE) de 95B parametros totales con 7B activos por token, segun indica su nombre. Cada archivo `.rad` incluye el modelo completo mas dos drafters de decodificacion especulativa: la cabeza MTP propia de Mistral y el DFlash2 de `tlwu`. La cuantizacion se aplica por capas (expertos enrutados, atencion, capas densas, `lm_head`, embeddings y torre de vision), con calibracion en todas las capas cuantizadas y no simple redondeo.

Su relevancia actual radica en que demuestra el despliegue de un MoE de 95B con contexto de hasta 1.048.576 tokens sobre hardware AMD consumer/prosumer (dos R9700), con tasas medidas de hasta 250 tok/s en decodificacion y 800 tok/s agregados con 24 peticiones concurrentes. Es, sin embargo, un artefacto con muy poca traccion (6 descargas, 0 likes) y orientado a un nicho muy concreto: ROCm + R9700 + Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con torre de vision; derivado de Mistral NemoChonk Nano 95B A7B Preview |
| Parametros totales | 95B (segun denominacion del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1.048.576 tokens (1M) segun la model card; 3-bit soporta la longitud completa en dos R9700 |
| Tipos de cuantizacion | IQ8R (8-bit), IQ4R-V4 (4-bit trellis, GPTQ), IQ3R-V4 (3-bit trellis, GPTQ); expertos originales MXFP4 en la variante 8-bit; activaciones int8 o FP8 en KV cache |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como "other") |
| Formato de pesos | Radiance `.rad` (requiere Radiance 2.12.0 y plugin proporcionado en el repo) |

Tamanos de archivo: 8-bit 59,9 GB (55,8 GiB); 4-bit 59,4 GB (55,3 GiB); 3-bit 47,7 GB (44,4 GiB). El repositorio completo ocupa 167,0 GB.

## Arquitectura y entrenamiento

Arquitectura Mixture of Experts: el modelo tiene 95B parametros totales con 7B activos por token, e incluye una torre de vision (embeddings y torre de vision en BF16 en los tres builds). Los expertos enrutados representan 49,6 GB de los 63,3 GB del fuente, y Mistral ya los distribuye en 4-bit MXFP4. En la variante 8-bit esos expertos se copian sin cambios (MXFP4) con activaciones en float de 8 bits; en la 4-bit se recuantizan a trellis IQ4R-V4 con GPTQ y activaciones int8; en la 3-bit a trellis IQ3R-V4 con GPTQ e int8.

El resto de capas (atencion, capas densas, expertos compartidos, proyecciones latentes y `lm_head`) se cuantizan a int8 con GPTQ en los tres builds; la cabeza MTP se cuantiza a 2-bit GPTQ y el drafter DFlash2 a int8 GPTQ. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el detalle de RLHF/DPO del modelo base. El sufijo "Heretic" indica que es una version abliterated del modelo de Mistral (intervencion de pesos para eliminar comportamientos de rechazo). Cada archivo integra dos mecanismos de decodificacion especulativa seleccionables por configuracion: la cabeza MTP de Mistral y DFlash2 de `tlwu/NemoChonk-Nano-95B-A7B-DFlash2`. El despliegue requiere Radiance 2.12.0 con el plugin incluido en `plugin/`, ya que el plugin nativo de NemoChonk en Radiance no reconoce archivos con dos drafters.

## Capacidades

- Generacion de texto y capacidades imagen-texto (pipeline `image-text-to-text`, torre de vision incluida).
- Razonamiento con modo "thinking" activado (la model card lo menciona en los tests de velocidad).
- Codigo y documentacion tecnica: los tests de rendimiento usan como entrada documentacion y codigo fuente de Radiance, y el modelo redacta un informe tecnico.
- Recuperacion de informacion en contextos muy largos: localiza claves distribuidas a lo largo de hasta 989.000 tokens (test longneedle con 5 codigos en posiciones 5%, 25%, 50%, 75% y 95%).
- Decodificacion especulativa con dos drafters intercambiables (MTP y DFlash2).
- Modo "uncensored"/abliterated (ausencia de rechazos por politica).
- No se confirma en la informacion disponible el soporte de tool calling, funcion calling o agentes multi-paso. El soporte multilingue no esta detallado (idiomas: no disponible).

## Casos de uso

- Analisis de codebases completas: con hasta 1M tokens de contexto, el modelo puede ingerir un repositorio entero (documentacion y codigo fuente) y generar un informe tecnico, tal como se evalua en la propia model card.
- Revision de documentos extensos con citas cruzadas: la capacidad verificada de localizar informacion distribuida a lo largo de 989.000 tokens permite buscar referencias dispersas en contratos, manuales o normativas.
- Despliegue en estaciones de trabajo con GPU AMD: con dos Radeon AI PRO R9700 (32 GB cada una) y ROCm, el 3-bit soporta el contexto completo de 1M tokens (1.508.000 tokens de capacidad estimada compartida), lo que lo hace adecuado para entornos sin NVIDIA.
- Servicio de inferencia multiusuario sobre hardware prosumer: con 24-32 peticiones concurrentes alcanza 800-859 tok/s agregados en MTP, aprovechable para chat interno o generacion de documentacion en equipos pequenos.
- Redaccion tecnica asistida con decodificacion especulativa: 150-250 tok/s en un solo flujo permiten flujos de auto-completado o generacion larga con baja latencia percibida.
- Informes con imagenes: el pipeline `image-text-to-text` y la torre de vision en BF16 permiten tareas de descripcion o extraccion sobre entradas visuales, aunque no se documentan evaluaciones especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si aporta mediciones de velocidad propias: dos Radeon AI PRO R9700 32 GB a 210 W cada una (limite de potencia reducido; el valor por defecto es 300 W), tensor parallel 2, PCIe 5.0 x16, KV cache fp8, sin cache de prompt, con thinking activado.

**Unico prompt, 1.024 tokens de salida (tok/s de salida):**

| Prompt tokens | 8-bit MTP | 4-bit MTP | 3-bit MTP | 8-bit DFlash2 | 4-bit DFlash2 | Prompt tok/s (8b/4b/3b) |
|---:|---:|---:|---:|---:|---:|---:|
| 5k | 215 | 230 | 250 | 188 | 175 | 10.900 / 10.700 / 10.500 |
| 10k | 232 | 201 | 227 | 158 | 159 | 11.500 / 10.900 / 10.100 |
| 25k | 228 | 199 | 174 | 151 | 158 | 11.300 / 10.800 / 10.900 |
| 50k | 195 | 197 | 194 | 160 | 148 | 11.100 / 10.700 / 10.700 |
| 100k | 191 | 186 | 201 | 153 | 140 | 10.800 / 10.400 / 10.400 |
| 250k | 187 | 181 | 183 | 145 | 165 | 9.400 / 9.100 / 9.100 |
| 500k | 169 | 154 | 155 | 145 | 124 | 7.200 / 7.000 / 7.000 |

A 500k el primer token tarda 70 s (8-bit) u 72 s (4-bit y 3-bit). A ~1M (3-bit, MTP): 991.000 tokens de prompt en 200 s (4.900 tok/s) y salida a 118 tok/s; encontro las 5 claves enterradas en un texto de 989.000 tokens.

**Concurrencia (10k tokens de entrada y 2.048 de salida cada peticion, tok/s totales):**

| Peticiones | 8-bit MTP | 4-bit MTP | 3-bit MTP | 8-bit DFlash2 | 4-bit DFlash2 |
|---:|---:|---:|---:|---:|---:|
| 1 | 189 | 216 | 209 | 144 | 142 |
| 4 | 399 | 417 | 434 | 344 | 339 |
| 8 | 543 | 541 | 562 | 468 | 449 |
| 16 | 670 | 672 | 684 | 584 | 583 |
| 24 | 800 | 754 | 797 | 673 | 653 |
| 32 | 859 | 831 | 832 | 736 | 718 |

Tiempo medio al primer token con 8-bit MTP: 0,9 s (1 peticion), 3,7 s (4), 7,4 s (8), 24,5 s (32). La tabla de rendimiento "en regimen" con 16 peticiones queda truncada en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo declarado: dos AMD Radeon AI PRO R9700 de 32 GB (RDNA4) con ROCm (la libreria es Radiance 2.12.0 mas el plugin del repo).
- VRAM: los propios pesos ocupan 55,8 GiB (8-bit), 55,3 GiB (4-bit) y 44,4 GiB (3-bit); con dos tarjetas de 32 GB queda espacio para contexto. Capacidad estimada compartida entre peticiones: 445.000 tokens (8-bit), 600.000 (4-bit) y 1.508.000 (3-bit).
- No es desplegable en una GPU consumer unica (los propios pesos superan 32 GB). Con dos tarjetas de 32 GB es viable; el 3-bit es la unica variante que admite el contexto completo de 1M en dos tarjetas.
- No hay datos de VRAM para NVIDIA ni de despliegue con vLLM, llama.cpp, Ollama o TGI: el formato `.rad` y la libreria Radiance son especificos; la informacion disponible solo cubre ROCm/RDNA4.
- Potencia: las mediciones se hicieron con limite de 210 W por tarjeta; con el valor por defecto de 300 W el autor estima "aproximadamente 10-25% mas" (es una estimacion no medida).
- Throughput medido: 118-250 tok/s por peticion segun longitud de contexto y build; 800-859 tok/s agregados con 24-32 peticiones; lectura de prompts a 4.900-11.500 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic Radiance (este) | 95B / 7B activos | 1.048.576 | 215-250 tok/s por peticion; 800-859 tok/s agregados (2x R9700, 210 W) | mistral-5-ecosystem-open-weight-license | `.rad` (Radiance 2.12.0) |
| `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` | 95B / 7B activos | no disponible | no disponible | no disponible | safetensors (inferido, no confirmado) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B activos | no disponible | no disponible | licencia Mistral (link no disponible) | no disponible |
| `tlwu/NemoChonk-Nano-95B-A7B-DFlash2` | 95B / 7B activos | no disponible | no disponible | no disponible | no disponible |

Las filas de modelos base se incluyen por relacion directa de origen; no hay en la informacion proporcionada datos de rendimiento, contexto ni licencia de esas variantes para un cotejo numerico.

## Limitaciones y advertencias

- Modelo "abliterated"/"heretic": los mecanismos de rechazo se han eliminado por intervencion en pesos, por lo que puede generar contenido sensible o inapropiado sin filtros; no es apto para aplicaciones públicas sin moderacion externa.
- La cuantizacion 3-bit "se aleja aproximadamente el doble del original" que las variantes 8 y 4-bit segun el autor (sin metrica objetiva), e incluso las variantes superiores introducen error por cuantizacion en capas calibradas.
- Las pruebas de 1M tokens son un test de localizacion (lookup), no evidencia de razonamiento sobre 1M de tokens.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada "other"): las condiciones de uso comercial no estan detalladas en la informacion disponible; consultar `LICENSE.md` antes de un uso productivo.
- Requiere plugin propio: el plugin nativo de NemoChonk en Radiance no reconoce el archivo con dos drafters; sin el plugin, el modelo no carga correctamente.
- Soporte de hardware restringido: el flujo esta probado solo en dos Radeon AI PRO R9700 con ROCm; no hay datos de portabilidad a NVIDIA ni a otros motores de inferencia.
- Los diferenciales pequenos de rendimiento entre variantes 4-bit y 3-bit son ruido segun el autor (habia otras tareas en la maquina durante las pruebas).
- Traccion muy baja: 6 descargas y 0 likes; no hay benchmarks de calidad publicados ni idiomas confirmados.
- Advertencia de consistencia: el 8-bit y el 4-bit ocupan practicamente lo mismo (59,9 GB frente a 59,4 GB) porque los expertos se mantienen en 4-bit; la etiqueta de bits describe solo las capas cuantizadas, no la anchura efectiva global.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-IQ3R-MTP-DFlash2-R9700
- Modelo base (abliterated): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter DFlash2: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- Script de test de contexto largo (mencionado en la model card): `scripts/longneedle.py` dentro del repositorio.

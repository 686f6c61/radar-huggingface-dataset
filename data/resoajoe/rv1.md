# resoajoe/rv1

## Resumen

RV1 (Resoa-V1) es un códec de vídeo neuronal de investigación desarrollado por Joe Cox, publicado como pesos de referencia del decodificador junto con un preprint. No es un modelo de lenguaje ni un transformer generativo: es un sistema de compresión de vídeo que combina una transformada wavelet de lifting LeGall 5/3 de dos niveles, un pequeño decodificador neuronal que opera únicamente sobre la banda base a resolución reducida (un cuarto de la original), codificación entrópica rANS de 32 bits, intercambio de claves con ML-KEM-768 mediante cifrado selectivo y una firma ML-DSA-65 embebida en los coeficientes wavelet cuantizados usando códigos syndrome-trellis de papel húmedo.

El repositorio contiene exclusivamente los pesos del decodificador de referencia: 123.728 parámetros en FP16, 247.456 bytes, distribuidos en 23 tensores. El códec completo entrenado (encoder, modelo de entropía y movimiento) no se ha publicado, por lo que la tabla de rate-distortion del paper no puede reproducirse a partir de este repositorio. Todos los resultados publicados se midieron sobre clips generados sintéticamente en un Apple M3 Max; no hay evaluación sobre metraje real ni mediciones en Jetson o CUDA.

Su relevancia es acotada y de carácter investigador: sirve para estudiar de extremo a extremo un códec neuronal condicionado por wavelets sin bloques, para experimentar con cifrado selectivo compatible con el formato y para explorar la inserción de firmas en bandas de detalle wavelet cuantizadas. En rate-distortion está muy por detrás de SVT-AV1, con un rango de calidad que ni siquiera solapa con el de AV1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal de vídeo con wavelet de lifting LeGall 5/3 de 2 niveles, decodificador neuronal sobre banda base a 1/4 de resolución, entropía rANS de 32 bits |
| Parametros totales | 123.728 (solo decodificador de referencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos de referencia); cuantización de coeficientes wavelet en el bitstream |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-rv1-patent-non-assertion-covenant |
| Formato de pesos | buffer plano FP16 (`.bin`) con manifiesto JSON de tensores, formas y offsets |

## Arquitectura y entrenamiento

RV1 separa cada fotograma mediante una transformada wavelet de lifting LeGall 5/3 de dos niveles. El decodificador neuronal, de tamaño muy reducido, trabaja exclusivamente sobre la banda base a un cuarto de resolución; las bandas de detalle se codifican sin pasar por la red. La codificación entrópica emplea rANS de 32 bits. La capa de seguridad combina ML-KEM-768 para el intercambio de claves con un cifrado selectivo del flujo, y ML-DSA-65 para firmar, con la firma embebida en los coeficientes wavelet cuantizados mediante códigos syndrome-trellis (STC) de papel húmedo.

El entrenamiento se realizó sobre clips sintéticos de textura 1/f generados con `python/rv1_dataset.py`: 128 clips y aproximadamente 10 minutos de entrenamiento en un único M3 Max, según el preprint. No se especifica el número de tokens ni una composición de dataset de vídeo real, y no se documenta RLHF, DPO ni ajuste por preferencias, algo esperable en un códec. La innovación técnica principal es el diseño libre de bloques con condicionamiento wavelet y la integración nativa de primitivas post-cuánticas en el propio formato de bitstream, con un cifrado selectivo que no altera el tamaño del flujo rANS (14.073 bytes en texto plano y cifrado).

## Capacidades

- Compresión y descompresión de vídeo en resolución 1080p, 4K y 8K mediante decodificador neuronal sobre banda base wavelet.
- Decodificación de referencia en FP16 con 23 tensores cargables desde un manifiesto JSON.
- Cifrado selectivo del flujo compatible con el formato, con ML-KEM-768 para encapsulación y desencapsulación de claves.
- Firma digital ML-DSA-65 embebida en coeficientes wavelet cuantizados mediante STC, con verificación de integridad.
- Ejecución en WebGPU mediante el reproductor `runtime/webgpu/rv1_player.js`.
- Referencia en PyTorch (`python/rv1_core.py`) y exportador a WebGPU (`python/export_webgpu.py`).
- Entrenamiento de checkpoints propios mediante `python/rv1_train.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación académica sobre códecs neuronales: permite leer de extremo a extremo un códec wavelet sin bloques y analizar cómo el decodificador neuronal opera solo sobre la banda base, con el código de referencia y la especificación del bitstream disponibles.
- Docencia en compresión de vídeo: la separación explícita entre transformada wavelet, cuantización, entropía rANS y decodificador neuronal facilita explicar cada etapa con un ejemplo ejecutable de 123.728 parámetros.
- Experimentación con cifrado selectivo post-cuántico: el repositorio permite medir el coste de ML-KEM-768 (0,031 ms de encapsulación, 0,0863 ms de desencapsulación) y verificar que el flujo cifrado conserva el tamaño del original.
- Estudio de esteganografía en dominios transformados: la inserción de firmas ML-DSA-65 de 3.309 bytes en una banda de detalle de un fotograma 4K con cero errores de bit y un coste de 0,3699 dB frente a 0,69227 dB del LSB ingenuo sirve como caso de referencia para técnicas STC.
- Prototipado de reproductores WebGPU: el player en JavaScript y el exportador permiten evaluar la viabilidad de decodificar en navegador con aceleración por GPU.
- Pruebas de robustez criptográfica: la decodificación con clave incorrecta produce 6,18 dB de PSNR y MS-SSIM de 0,0952 sin errores de parseo, lo que resulta útil para validar pipelines de cifrado selectivo.
- Reproducción de experimentos de escalado en silicio: las mediciones de 182,9 fps a 1080p, 52,5 fps a 4K y 12,9 fps a 8K en M3 Max permiten contrastar modelos de coste de memoria y cómputo.

## Benchmarks y rendimiento

Rate-distortion sobre 2 clips generados de 1024x576 con 16 fotogramas cada uno (`exp1_rd_comparison`):

| Punto del códec | Bits por píxel | PSNR dB | MS-SSIM | VMAF |
|---|---|---|---|---|
| RV1 q0_low | 0,3026 | 30,47 | 0,9398 | 34,9 |
| RV1 q1_medlow | 0,4545 | 30,98 | 0,9492 | 40,8 |
| RV1 q2_medhigh | 0,5994 | 31,28 | 0,9530 | 44,1 |
| RV1 q3_high | 0,8142 | 31,44 | 0,9557 | 46,0 |
| SVT-AV1 CRF 48 | 0,0183 | 34,83 | 0,9852 | 89,3 |
| SVT-AV1 CRF 24 | 0,0614 | 36,51 | 0,9944 | 96,8 |
| x265 CRF 37 | 0,0109 | 32,42 | 0,9651 | 73,7 |
| x265 CRF 22 | 0,0536 | 36,17 | 0,9927 | 95,8 |

El rango de calidad de RV1 no solapa con el de AV1, por lo que el BD-rate frente a AV1 es NaN en `results.json`.

Rendimiento del decodificador en Apple M3 Max (`exp2_silicon_scaling`), medido con decodificador no entrenado, latente aleatorio y bandas de detalle a cero, excluyendo la decodificación entrópica:

| Resolución | Activaciones FP16 | Síntesis + DWT inversa | fps |
|---|---|---|---|
| 1080p | 46,01 MB | 5,47 ms | 182,9 |
| 4K | 173,82 MB | 19,06 ms | 52,5 |
| 8K | 695,27 MB | 77,44 ms | 12,9 |

Seguridad y procedencia (`exp3_pqc_overhead`, `exp4_security_audit`, `exp5_stc_ablation_4k`):

| Medición | Valor |
|---|---|
| ML-KEM-768 encaps / decaps | 0,031 ms / 0,0863 ms |
| ML-DSA-65 sign / verify, tamaño de firma | 0,5331 ms / 0,0916 ms, 3.309 B |
| Bytes rANS, texto plano vs cifrado selectivo | 14.073 vs 14.073 |
| Decodificación autorizada | 30,26 dB, MS-SSIM 0,9542 |
| Decodificación con clave incorrecta | 6,18 dB, MS-SSIM 0,0952, 0 errores de parseo |
| Firma de 3.309 B en un fotograma 4K generado: errores de bit | 0 |
| Coste en PSNR, STC vs LSB ingenuo | 0,3699 dB vs 0,69227 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medición; las activaciones FP16 del decodificador son 46,01 MB a 1080p, 173,82 MB a 4K y 695,27 MB a 8K, calculadas por fórmula, no medidas.
- GPU recomendadas: Apple M3 Max es la única plataforma medida; no hay mediciones en A100, H100, RTX 4090, Jetson ni CUDA.
- Cabe en GPU de consumo: presumiblemente sí por el tamaño del decodificador (123.728 parámetros, 247.456 bytes en FP16), pero no hay medición publicada que lo confirme.
- Opciones de despliegue: runtime WebGPU (`runtime/webgpu/rv1_player.js`) y referencia en PyTorch (`python/rv1_core.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 5,47 ms por fotograma a 1080p, 19,06 ms a 4K y 77,44 ms a 8K en M3 Max, excluyendo la decodificación entrópica.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | PSNR / VMAF de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RV1 | Códec neuronal wavelet + post-cuántico | 123.728 (decodificador) | no aplica | 31,44 dB / 46,0 a 0,8142 bpp | apache-2.0-with-rv1-patent-non-assertion-covenant | Solo decodificador de referencia |
| SVT-AV1 | Códec clásico AV1 | no aplica | no aplica | 36,51 dB / 96,8 a 0,0614 bpp | BSD-3-Clause (no indicada en la información) | Producción |
| x265 | Códec clásico HEVC | no aplica | no aplica | 36,17 dB / 95,8 a 0,0536 bpp | GPL (no indicada en la información) | Producción |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre clips sintéticos de textura 1/f; no hay evaluación sobre metraje real.
- La compresión está un orden de magnitud por detrás de SVT-AV1 en la tabla publicada, y el rango de calidad no solapa con el de AV1.
- El repositorio solo incluye los pesos del decodificador; el códec completo entrenado (encoder, modelo de entropía, movimiento) no se ha publicado y la tabla de rate-distortion del paper no es reproducible desde aquí.
- Los ahorros por layer-drop en SFU (58,0 % a 73,0 %) usan un PSNR solo de banda base medido en el fotograma 0 contra una referencia submuestreada a 2x, por lo que no son comparables con el PSNR a resolución completa.
- `train_summary.json` y `results.json` listan puntos operativos distintos y no se incluye ningún checkpoint entrenado.
- No hay mediciones en Jetson ni CUDA; solo Apple M3 Max.
- El diseño persigue la evitación de patentes, pero no se realizó un análisis de libertad de operación; no constituye asesoramiento legal.
- Los tests del repositorio no se ejecutaron al preparar la model card: se listan, no se certifican.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- El cifrado selectivo y la firma embebida son mecanismos de investigación; no hay auditoría de seguridad externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/rv1
- Repositorio GitHub (código, tests, SPEC, shaders WebGPU): https://github.com/resoajoe/rv1
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24963985
- Nota de campo sobre qué mide y qué no mide el benchmark: https://www.vibescientist.com/field-notes/sixteen-times-by-construction
- Preprint: `paper/RV1_Paper_Preprint.pdf` dentro del repositorio

# XformAI-india/Sana-Edit-V2-xrt

## Resumen

Sana-Edit-V2-xrt es un paquete de pesos cuantizados en formato `.xrt` para el runtime XRT, publicado por XformAI-india. No es un modelo entrenado desde cero, sino una reempaquetación de Sana Edit V2 (un modelo de edición de imagen que redibuja una fotografía en estilo dibujo animado en seis pasos) junto con el codificador y decodificador de imagen DC-AE de NVIDIA para Sana 1.1, todo unido en un único archivo por anchura de bits. El repositorio ocupa 11,8 GB e incluye seis variantes (`q16`, `q8`, `q6`, `q5`, `q4` y `q3`), donde cada archivo contiene el denoiser, el encoder, el decoder, la instrucción precalculada y la configuración del sampler.

La relevancia de este paquete es de despliegue en dispositivo: el archivo `Sana-Edit-q8.xrt` se ejecuta en un móvil Dimensity 1200 y redibuja una fotografía en 52,7 s por línea de comandos (44,7 s desde la app, 6 pasos, pico de memoria de 2,9 GB). El denoiser es un fine-tune de Sana 600M a 512 px, y el encoder/decoder provienen del checkpoint completo de DC-AE f32c32 de NVIDIA, cuantizado a distintas anchuras. La licencia es "other" y cada modelo fuente conserva la licencia de su editor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen (denoiser Sana 600M 512px fine-tune) + autoencoder DC-AE (encoder y decoder) |
| Parametros totales | No disponible de forma explicita; el denoiser es un fine-tune de Sana 600M. Tamanos de archivo: denoiser 891 MB a 8 bits, encoder 159 MB y decoder 165 MB a 8 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (por archivo `.xrt`); el denoiser solo existe a 8 bits o menos |
| Idiomas soportados | No disponibles |
| Licencia | other (cada modelo fuente mantiene la licencia de su editor) |
| Formato de pesos | `.xrt` (runtime XRT), un archivo por anchura con partes `prompt`, `denoiser`, `decoder`, `encoder` y `sampler` |

## Arquitectura y entrenamiento

El paquete combina dos componentes. Por un lado, el denoiser de Sana Edit V2, un fine-tune de NVIDIA Sana 600M a 512 px publicado por taobao-mnn en `taobao-mnn/MNN-Sana-Edit-V2`; sus pesos solo se publicaron ya redondeados a 8 bits, por lo que no existe un denoiser de 16 bits y las variantes de 6, 5, 4 y 3 bits se obtuvieron redondeando desde el de 8 bits el 2026-12-07. Por otro, el encoder y el decoder de imagen provienen del checkpoint de precisión completa `mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers` de NVIDIA, verificándose que las 793 capas del encoder y las 799 del decoder coinciden con ese checkpoint (correlación mínima de 0,998). Las variantes de 6, 5, 4 y 3 bits se derivaron de los valores de 16 bits, almacenando más estrechas solo las 72 y 78 capas grandes.

La instrucción de edición está fija y precalculada con los pesos publicados de Qwen3-0.6B. El paquete se ejecuta en seis pasos de muestreo y produce una versión en estilo dibujo animado de una fotografía de entrada. No se dispone de datos de entrenamiento, composición del dataset ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Edición de imagen: redibuja una fotografía en estilo dibujo animado en seis pasos de muestreo.
- Entrada y salida de imagen a 512x512 píxeles.
- Instrucción de edición fija y precalculada (no requiere un modelo de lenguaje en tiempo de inferencia).
- Ejecución en dispositivo (móvil Dimensity 1200) y en portátil mediante el runtime XRT.
- Selección de anchura de cuantización por archivo (de 16 a 3 bits) para equilibrar calidad y memoria.
- No se documentan capacidades de generación de texto, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Filtro de estilo en app móvil: usar `Sana-Edit-q8.xrt` en un Dimensity 1200 para convertir una foto del usuario en dibujo animado en unos 45 s desde la app con 2,9 GB de pico de memoria, adecuado para dispositivos de gama media sin GPU dedicada.
- Procesado por lotes en portátil: emplear `Sana-Edit-q6.xrt` o `q5.xrt` en un portátil para redibujar fotografías a 512x512 con calidad visual equivalente al 8 bits (41 dB y 34 dB frente al denoiser de 8 bits) y menor huella de memoria.
- Prototipado de pipelines de edición de imagen: integrar el runtime XRT y abrir las partes (`Sana-Edit-q8.xrt#denoiser`, `#encoder`, `#decoder`) para experimentar con el denoiser y el autoencoder por separado antes de unir el paquete.
- Despliegue en entornos con memoria muy restringida: usar `Sana-Edit-q4.xrt` (102 + 106 MB de encoder y decoder, denoiser de 563 MB) cuando no haya espacio para las variantes superiores, asumiendo ligero emborronado en bordes en móvil.
- Evaluación comparativa de cuantización: aprovechar las seis anchuras publicadas con métricas de PSNR frente a la pareja original para estudiar el impacto de la cuantización en un pipeline de difusión real.
- Generación de avatares o ilustraciones estilizadas: aplicar el modelo a retratos o fotos de producto para obtener versiones cartoon de 512x512 en seis pasos, con la instrucción ya fijada y sin necesidad de cargar un LLM adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de fidelidad (PSNR) y tiempos de ejecución por anchura de bits frente a la pareja encoder/decoder publicada previamente:

| Archivo | Bits | Tamano encoder + decoder | Portatil: tiempo, PSNR | Movil: tiempo, pico memoria, PSNR |
|---|---|---|---|---|
| `Sana-Edit-q16.xrt` | 16 | 310 + 322 MB | 126 s, 38 dB | 227 s, 2,29 GB, 38 dB |
| `Sana-Edit-q8.xrt` | 8 | 159 + 165 MB | 125 s, 39 dB | 194 s, 1,87 GB, 36 dB |
| `Sana-Edit-q6.xrt` | 6 | 139 + 145 MB | 134 s, 41 dB | 244 s, 2,29 GB, 39 dB |
| `Sana-Edit-q5.xrt` | 5 | 121 + 125 MB | 130 s, 39 dB | 193 s, 2,05 GB, 37 dB |
| `Sana-Edit-q4.xrt` | 4 | 102 + 106 MB | 111 s, 33 dB | 248 s, 2,34 GB, 28 dB |
| `Sana-Edit-q3.xrt` | 3 | 83 + 86 MB | 100 s, 23 dB | 192 s, 2,30 GB, 23 dB |

Rendimiento del denoiser por anchura (frente al denoiser de 8 bits, misma semilla):

| Denoiser en | Tamano | PSNR frente al de 8 bits | Valoracion visual |
|---|---|---|---|
| `Sana-Edit-q6.xrt` | 780 MB | 41 dB | igual |
| `Sana-Edit-q5.xrt` | 671 MB | 34 dB | igual |
| `Sana-Edit-q4.xrt` | 563 MB | 28 dB | pequenos cambios en contorno y sombreado |
| `Sana-Edit-q3.xrt` | 454 MB | 21 dB | misma escena, colores mas apagados y contorno alterado |

## Requisitos de hardware

- VRAM/pico de memoria en móvil Dimensity 1200: entre 1,72 GB (pareja previa) y 2,34 GB según anchura; `q8` en la app usa 2,9 GB de pico.
- Portátil: tiempos de 100 a 134 s por imagen de 512x512 según anchura, sin datos de VRAM explícitos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en móvil de gama media (Dimensity 1200) y en portátil; no se especifican GPU de escritorio concretas.
- Despliegue: runtime XRT (archivos `.xrt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: 52,7 s por línea de comandos en móvil y 44,7 s en la app con `q8` (6 pasos); 100-134 s en portátil según anchura.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoría en la información proporcionada. Los únicos puntos de referencia citados son los modelos fuente:

| Modelo | Rol | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sana-Edit-V2-xrt (este) | Paquete unido denoiser + DC-AE en `.xrt` | 16 a 3 bits | other | Hugging Face |
| taobao-mnn/MNN-Sana-Edit-V2 | Denoiser Sana Edit V2 (fine-tune de Sana 600M 512px) | 8 bits | la de su editor | Hugging Face |
| mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers | Encoder y decoder DC-AE de NVIDIA | 16 bits | la de su editor | Hugging Face |

## Limitaciones y advertencias

- El denoiser solo existe a 8 bits o menos: no hay versión de 16 bits y las anchuras menores se obtuvieron por redondeo sucesivo, con pérdida de calidad acumulada.
- La variante de 3 bits produce imágenes visiblemente peores (23 dB en encoder/decoder; contornos perdidos y color irregular); se recomienda 4 bits o más cuando haya margen.
- El encoder de 3 bits se rehízo el 2026-12-07 manteniendo las 33 primeras capas a 4 bits; aun así sigue siendo la anchura más débil (28,0 dB frente a 37,6 dB del de 4 bits).
- Las variantes de denoiser de 6, 5, 4 y 3 bits solo se han probado en portátil, no en móvil ni en la app.
- La instrucción de edición es fija y está precalculada; no se documenta flexibilidad para otras instrucciones.
- La licencia es "other" y cada modelo fuente mantiene la licencia de su editor (NVIDIA y taobao-mnn); es necesario revisar ambas antes de uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación (es un modelo de imagen, no de texto).
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-11-30; no hay señales de adopción ni mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Sana-Edit-V2-xrt
- Denoiser fuente: https://huggingface.co/taobao-mnn/MNN-Sana-Edit-V2
- Encoder/decoder fuente: https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers
- Wikipedia (resultado de búsqueda sin relación con el modelo): https://es.wikipedia.org/wiki/Main_Page

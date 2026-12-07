# thomasdekerf/bbdm-hemit

## Resumen

bbdm-hemit es una adaptación ejecutable y compacta del modelo BBDM (Brownian Bridge Diffusion Models) aplicada a la tarea de virtual staining o tinción virtual de imágenes histológicas. El modelo transforma imágenes RGB de tejido teñido con H&E (hematoxilina-eosina) en una salida numérica multicanal que representa tres marcadores: DAPI (núcleos), CD3 (linfocitos T) y panCK (citoqueratinas). Lo publica el usuario thomasdekerf como parte de un benchmark de tinción virtual, no como un producto clínico.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con 138,29 millones de parámetros, entrenado sobre el dataset hemit_dataset, con métricas de validación publicadas (LPIPS 0,424127, SSIM 0,683815, PSNR 25,4207 dB sobre n=630) pero sin validez clínica establecida. Su interés está en servir como referencia reproducible de la arquitectura BBDM para image-to-image translation en el dominio de patología computacional.

Arquitectónicamente es un modelo de difusión basado en puente browniano (Brownian bridge diffusion), con un sampler determinista de 200 pasos, semilla 1042 y eta 1, sin atajos de muestreo ni cuantización. Se distribuye en safetensors y se ejecuta mediante un CLI en PyTorch (CPU por defecto, CUDA opcional).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BBDM (Brownian Bridge Diffusion Model), difusión image-to-image |
| Parametros totales | 138.291.923 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (no se usa cuantización; el autor indica que no hay modelo latente ni quantización) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | BSD-3-Clause (pesos y loader/CLI); código de arquitectura conserva sus términos originales |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BBDM publicada en CVPR 2023 (Li et al., "BBDM: Image-to-Image Translation with Brownian Bridge Diffusion Models"). Se trata de un modelo de difusión que modela la transición entre dominio de entrada (H&E RGB) y dominio de salida (canales numéricos de marcadores) mediante un puente browniano, en lugar de un proceso de difusión estándar desde ruido puro. El checkpoint preserva el sampler completo de 200 pasos con semilla 1042 y eta 1, así como el estado EMA exacto evaluado, sin atajos de muestreo.

El entrenamiento se realizó sobre el dataset hemit_dataset (DAPI, CD3, panCK), disponible en Mendeley Data bajo CC BY 4.0. El preprocesado nativo congela el recorte central de 256×256 píxeles sobre la imagen RGB H&E normalizada a uint8/255, sin reescalado de píxeles nativos. No se distribuyen imágenes fuente, identificadores de caso o portaobjetos, manifiestos, optimizador ni scheduler. La evaluación completa se realizó sobre n=630 con validación nativa y schedule completo; los resultados de TEST son solo informativos y no participaron en la selección del checkpoint.

## Capacidades

- Traducción image-to-image de H&E RGB a salida numérica de tres canales (DAPI, CD3, panCK).
- Generación de salida en formato float32 HWC `.npy` recortada a [0,1], más un `.raw.npy` sin modificar.
- Generación de metadatos de geometría y una previsualización RGB de composición de canales a escala fija.
- Ejecución en CPU por defecto y en GPU CUDA compatible mediante `--device cuda`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo thinking, visión general, audio ni otras capacidades fuera de la traducción de imágenes histológicas.

## Casos de uso

- Investigación en tinción virtual: reproducción de la línea base BBDM sobre hemit_dataset para comparar arquitecturas de difusión en image-to-image histológico, usando el CLI y las métricas de validación publicadas.
- Benchmark reproducible: integración del checkpoint en pipelines de evaluación con LPIPS, SSIM y PSNR sobre recortes 256×256, gracias a que el autor preserva el sampler y el estado EMA exactos.
- Docencia y formación técnica: demostración práctica de modelos de difusión con puente browniano aplicados a imágenes biomédicas, ejecutable en CPU sin infraestructura GPU.
- Prototipado de preprocesado: generación de salidas numéricas multicanal para experimentar con composiciones de canales y análisis posteriores en investigación, no en diagnóstico.
- Validación de pipelines de imagen médica: uso del `.npy` float32 y los metadatos de geometría para probar cadenas de procesado downstream en entornos de investigación.
- Comparación de marcadores: análisis exploratorio de la predicción de DAPI, CD3 y panCK sobre recortes de H&E, teniendo en cuenta que los pesos de distintos marcadores no son intercambiables.

## Benchmarks y rendimiento

| Metrica | Valor (validacion n=630) |
|---|---|
| LPIPS | 0,424127 |
| SSIM | 0,683815 |
| PSNR | 25,4207 dB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Los resultados de TEST son solo informativos y no se usaron para seleccionar el checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 138,29 M de parámetros en FP32 el peso ronda los 0,55 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; el autor no detalla requisitos mínimos.
- Opciones de despliegue: CLI propio (`predict.py`) en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El sampler es de 200 pasos, lo que condiciona el coste por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bbdm-hemit | 138,29 M | no aplica | Tinción virtual H&E a DAPI/CD3/panCK | BSD-3-Clause | Hugging Face |
| BBDM original (xuekt98/BBDM) | no disponible | no aplica | Image-to-image general | según repo original | GitHub |
| Otras alternativas de tinción virtual | no disponible | no aplica | Tinción virtual | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se establece validez clínica ni precisión de grado marcador; el modelo es de investigación.
- La previsualización RGB es una composición numérica de canales, no una calibración de fluorescencia física ni una tinción química.
- Los pesos de distintos marcadores no son intercambiables.
- El preprocesado impone recorte central de 256×256 sin reescalado; imágenes de otra geometría requieren adaptación.
- No se distribuyen imágenes fuente, identificadores de caso o portaobjetos, manifiestos, optimizador ni scheduler, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo generativo sobre datos histológicos, las salidas pueden no corresponder a la realidad biológica.
- Restricciones de licencia: BSD-3-Clause para pesos y loader/CLI; el código de arquitectura conserva sus términos originales, que no anulan las condiciones de pesos ni del dataset (CC BY 4.0).
- Uso comercial: permitido por BSD-3-Clause, pero sin garantías clínicas; no debe usarse en producción diagnóstica.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/bbdm-hemit
- Paper BBDM (CVPR 2023): https://openaccess.thecvf.com/content/CVPR2023/html/Li_BBDM_Image-to-Image_Translation_With_Brownian_Bridge_Diffusion_Models_CVPR_2023_paper.html
- Repositorio original BBDM: https://github.com/xuekt98/BBDM
- Dataset hemit_dataset (Mendeley Data): https://data.mendeley.com/datasets/3gx53zm49d/1
- Benchmark de tinción virtual: https://thomasdekerf.github.io/virtual-staining-benchmark/

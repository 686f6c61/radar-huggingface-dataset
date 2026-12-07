# thomasdekerf/nafnet-finland-he

## Resumen

NAFNet finland / H&E es una adaptación compacta y ejecutable del modelo NAFNet (Nonlinear Activation Free Network), publicada por el usuario thomasdekerf, orientada a la tarea de tinción virtual (*virtual staining*): transformar imágenes de microscopía de campo claro de tejido sin teñir (RGB, uint8) en imágenes equivalentes de hematoxilina-eosina (H&E). Se trata de un modelo de investigación, no de un producto clínico, que sirve como referencia reproducible dentro de un benchmark de tinción virtual.

El modelo emplea la arquitectura NAFNet original (descrita en el paper arXiv 2204.04676), una red convolucional de restauración de imágenes que elimina las funciones de activación no lineales para reducir coste computacional manteniendo calidad. En esta versión concreta los pesos suman 17.111.907 parámetros y el repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero y apto para ejecución en CPU.

Su relevancia es limitada y acotada al ámbito de la investigación en patología computacional: proporciona un punto de comparación reproducible con métricas de validación publicadas (LPIPS 0,318, SSIM 0,776, PSNR 25,9 dB sobre 5.979 muestras), pero no establece validez clínica ni precisión de grado diagnóstico. Es un artefacto de benchmark, no un modelo listo para producción hospitalaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (red convolucional sin funciones de activación no lineales, U-Net con bloques NAFBlock) |
| Parametros totales | 17.111.907 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada 256x256 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de imagen; no procesa texto) |
| Licencia | BSD-3-Clause (pesos); el código de arquitectura conserva sus términos originales en `model_code/` |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es NAFNet, presentada en el paper "Simple Baselines for Image Restoration" (arXiv 2204.04676) por el equipo de Megvii Research. Se trata de una red U-Net jerárquica en la que los bloques NAFBlock sustituyen las activaciones no lineales tradicionales (ReLU, GELU) por una combinación de normalización por capas simplificada y puertas multiplicativas, lo que reduce el coste de cómputo y memoria sin sacrificar capacidad de restauración. Es un modelo puramente convolucional, sin atención ni mecanismos de transformer.

Los detalles de entrenamiento no están documentados en la información disponible: no se especifica el número de tokens o muestras de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (irrelevantes en un modelo de imagen). La model card indica que no se distribuyen imágenes fuente, identificadores de caso o portaobjetos, manifiestos, optimizador ni scheduler, y que la validación completa se realizó sobre n=5.979 muestras. El dataset de referencia es el publicado en Etsin (Fairdata Finlandia) bajo CC BY 4.0. El checkpoint se seleccionó por validación, no por resultados de test.

## Capacidades

- Traducción de imágenes de microscopía de campo claro de tejido sin teñir (RGB, uint8 normalizado a /255) a imágenes sintéticas de H&E en orden de canales R, G, B.
- Procesamiento de recortes centrales de 256x256 píxeles sin reescalado de los píxeles nativos.
- Salida en float32 en formato HWC `.npy` recortado a [0,1], más un `.raw.npy` sin modificar, metadatos de geometría y una vista previa RGB de escala fija.
- Ejecución en CPU por defecto y en GPU CUDA compatible mediante `--device cuda`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen, no de lenguaje).
- No dispone de modo de razonamiento, visión general, audio ni otras capacidades multimodales más allá de la traducción imagen-a-imagen.

## Casos de uso

- Investigación en tinción virtual: servir como referencia reproducible y ligera para comparar nuevas propuestas de traducción sin teñir a H&E dentro del benchmark publicado por el autor.
- Reproducción de experimentos: el script `predict.py` permite ejecutar el modelo con un comando y generar salidas deterministas en FP32, útil para verificar resultados de terceros.
- Docencia y divulgación en patología computacional: demostrar el concepto de tinción virtual con un modelo de 17 M de parámetros que corre en CPU sin infraestructura especializada.
- Prototipado de pipelines de imagen médica: integrar la salida `.npy` en flujos de preprocesado o aumento de datos sintéticos para experimentos controlados.
- Evaluación comparativa de arquitecturas de restauración: usar las métricas publicadas (LPIPS, SSIM, PSNR) como línea base frente a alternativas como Restormer o SwinIR en la misma tarea.
- Validación de herramientas de inferencia: probar cargadores, conversores de formato o entornos de despliegue con un modelo pequeño y de licencia permisiva antes de escalar a modelos mayores.
- Análisis de robustez de preprocesado: estudiar cómo afectan el recorte central, la normalización uint8 y el orden de canales a la calidad de la tinción sintética.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (n=5.979):

| Metrica | Valor |
|---|---|
| LPIPS | 0,318370 |
| SSIM | 0,775709 |
| PSNR | 25,9067 dB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Los resultados de test son solo informativos y no se usaron para seleccionar el checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17 M de parámetros en FP32 los pesos ocupan aproximadamente 68 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch; no requiere A100 ni H100. Una RTX 4090 o una GPU de gama media (GTX 1650, RTX 3050) son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte CUDA de al menos 2 GB de VRAM; también funciona en CPU (opción por defecto).
- Opciones de despliegue: PyTorch nativo mediante el script `predict.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet finland / H&E | 17,1 M | 256x256 px | Tinción virtual sin teñir a H&E | BSD-3-Clause | Hugging Face |
| NAFNet original (Megvii) | no disponible | no disponible | Restauración de imagen general | no disponible | GitHub |
| Restormer | no disponible | no disponible | Restauración de imagen | no disponible | no disponible |
| SwinIR | no disponible | no disponible | Restauración de imagen | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a la categoría y la tarea.

## Limitaciones y advertencias

- No se establece validez clínica ni precisión de grado diagnóstico; el propio autor lo indica explícitamente.
- Los resultados de test son solo informativos y no se usaron para seleccionar el checkpoint; la adecuación a horizontes nativos posteriores no está afirmada.
- Los pesos de distintos marcadores no son intercambiables; este checkpoint es específico para la tarea finland / H&E.
- No se distribuyen imágenes fuente, identificadores de caso o portaobjetos, manifiestos, optimizador ni scheduler, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación: como modelo generativo de imagen, puede producir estructuras histológicas plausibles pero inexistentes; no debe usarse para interpretación diagnóstica.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un dataset finlandés concreto puede no generalizar a otras poblaciones, tinciones o escáneres.
- Limitaciones de entrada: solo acepta recortes centrales de 256x256 píxeles sin reescalado; imágenes de otro tamaño requieren preprocesado manual.
- Restricciones de licencia: los pesos se liberan bajo BSD-3-Clause, pero el código de arquitectura conserva sus términos originales en `model_code/` y el dataset de origen está bajo CC BY 4.0; verificar compatibilidad antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/nafnet-finland-he
- Paper de arquitectura: https://arxiv.org/abs/2204.04676
- Repositorio original NAFNet: https://github.com/megvii-research/NAFNet
- Dataset (Etsin, Fairdata Finlandia): https://etsin.fairdata.fi/dataset/4be10dd9-b0f8-401a-a74b-7dfe154d0b38
- Benchmark de tinción virtual: https://thomasdekerf.github.io/virtual-staining-benchmark/

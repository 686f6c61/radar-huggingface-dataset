# Shawerma/Vpysano

## Resumen

Vpysano (Вписано) es un conjunto de adaptadores LoRA para edición de texto en escena (scene-text editing) construido sobre el modelo base FLUX.2-klein-base-9B de Black Forest Labs. Lo desarrolla Shawerma (con autores de Nayalaith y colaboradores) y su objetivo es reescribir el texto visible en fotografías de modo que respete la superficie, la iluminación y la perspectiva originales de la imagen. Incluye dos adaptadores independientes: uno para inglés y otro para ruso.

La relevancia de este lanzamiento no reside tanto en el adaptador en sí como en el ecosistema que lo acompaña: una implementación de inferencia de código abierto, un benchmark específico en ruso (Vpysano Russian bench, con 861 imágenes y 1.073 regiones de texto) y evaluaciones comparativas frente a FLUX-Text, AnyText, AnyText2 y Qwen-Image-Edit. Los adaptadores suman solo unos 2,0 GB en el repositorio, mientras que el modelo base de 9B parámetros se distribuye por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre FLUX.2-klein-base-9B, pipeline image-to-image |
| Parámetros totales | no disponible (solo adaptadores LoRA; el base es de 9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT (adaptadores); el base mantiene su propia licencia FLUX.2 Klein |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

Cada checkpoint es un adaptador LoRA entrenado sobre FLUX.2-klein-base-9B. El checkpoint inglés se entrenó durante 20.000 actualizaciones del optimizador y el ruso durante 10.000, ambos con un tamaño de lote efectivo de 256. El entrenamiento inglés empleó 50.000 muestras del dataset público AnyWord-3M; el dataset ruso no se distribuye con esta release.

La función de pérdida combina MSE de flow-matching y MSE sobre regiones enmascaradas, con supervisión perceptual opcional ODM regional adaptada de FLUX-Text. La inferencia construye máscaras, glifos y prompts a partir de anotaciones JSON con strings objetivo y polígonos, y requiere usar el código de inferencia del repositorio (el adaptador no funciona de forma autónoma con un pipeline estándar de FLUX).

## Capacidades

- Edición de texto en escena en imágenes: reescritura de texto sobre fotos respetando la geometría, perspectiva e iluminación.
- Generación de máscaras y referencias de glifos a partir de anotaciones JSON (string objetivo + polígonos).
- Soporte bilingüe: inglés y ruso con adaptadores separados.
- Integración en pipeline image-to-image.
- Inferencia determinista opcional (`--deterministic`) y guardado de visualizaciones de comparación (`--save-inputs`).
- Evaluación reproducible con las métricas Sen.ACC, NED, LPIPS y FID mediante los comandos del repositorio.

## Casos de uso

- Localización de carteles y rótulos: sustituir texto en inglés o ruso por otro texto manteniendo la tipografía implícita y la perspectiva de la superficie.
- Rebranding de fotografías de producto: cambiar el nombre visible en etiquetas o envases sin rehacer la imagen.
- Generación de creatividades publicitarias en ruso: editar el texto de escenas reales para campañas locales.
- Preparación de datasets visuales bilingües: generar variantes en ruso e inglés de una misma imagen a partir de anotaciones.
- Anonimización o desidentificación visual: reemplazar texto identificativo en fotografías (con las cautelas de calidad).
- Prototipado de edición de texto en escena con control de evaluación: usar los scripts de benchmark para medir Sen.ACC y NED frente a líneas base como FLUX-Text.
- Investigación en scene-text editing en ruso, un idioma menos cubierto que el inglés en esta tarea.

## Benchmarks y rendimiento

Resultados en el benchmark ruso de Vpysano:

| Modelo | Sen.ACC ↑ | NED ↑ | LPIPS ↓ | FID ↓ |
|---|---:|---:|---:|---:|
| Vpysano | 0.849 | 0.958 | 0.018 | 6.420 |
| FLUX.2 without LoRA | 0.744 | 0.890 | 0.062 | 15.070 |
| FLUX.3 without LoRA | 0.527 | 0.652 | 0.053 | 11.650 |
| Kandinsky 5.0 I2I Lite SFT | 0.416 | 0.670 | 0.098 | 17.370 |
| FLUX-Text, model_512 | 0.271 | 0.714 | 0.022 | 6.340 |
| Qwen-Image-Edit | 0.035 | 0.136 | 0.073 | 22.360 |

Resultados en AnyText LAION-word (inglés):

| Modelo | Sen.ACC ↑ | NED ↑ | LPIPS ↓ | FID ↓ |
|---|---:|---:|---:|---:|
| Vpysano | 0.864 | 0.946 | 0.069 | 12.224 |
| FLUX-Text, model_512 (reproduced) | 0.845 | 0.940 | 0.072 | 13.920 |
| FLUX-Text (paper) | 0.841 | 0.940 | 0.072 | 13.850 |
| FLUX-Text, full training set (paper) | 0.817 | 0.919 | 0.067 | 12.350 |
| AnyText2 (paper) | 0.791 | 0.910 | 0.173 | 29.760 |
| AnyText (paper) | 0.684 | 0.858 | 0.110 | 21.590 |
| FLUX.2 without LoRA | 0.542 | 0.642 | 0.197 | 33.090 |
| FLUX.1-Fill (paper) | 0.309 | 0.469 | 0.158 | 33.870 |
| Qwen-Image-Edit | 0.012 | 0.027 | 0.251 | 79.170 |

## Requisitos de hardware

- El adaptador suma unos 2,0 GB, pero la inferencia requiere cargar el modelo base FLUX.2-klein-base-9B completo.
- VRAM estimada para el base de 9B: no disponible en la documentación proporcionada; en la práctica requerirá GPU de gama alta, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible. Por tamaño del modelo base (9B), se espera una GPU de datacenter (A100/H100) o una gama alta de consumo, pero la información proporcionada no lo confirma.
- Opciones de despliegue: inferencia mediante el repositorio GitHub del proyecto (`scripts.infer`, configuración YAML para inglés y ruso). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Sen.ACC (ruso) | Sen.ACC (inglés) | Licencia |
|---|---|---:|---:|---:|---|
| Vpysano | LoRA sobre FLUX.2-klein-9B | en, ru | 0.849 | 0.864 | MIT (adaptador) |
| FLUX-Text | Método de edición de texto sobre FLUX | en | 0.271 | 0.841 | no disponible |
| AnyText2 | Modelo específico de scene-text | en | no evaluado | 0.791 | no disponible |
| Qwen-Image-Edit | Modelo de edición de imagen | multivariante | 0.035 | 0.012 | no disponible |

## Limitaciones y advertencias

- No ofrece control explícito sobre fuente, estilo visual ni sombras.
- Puede producir trazos incompletos o caracteres ausentes, incluidos problemas de alineación y completitud en texto vertical.
- El adaptador no es autónomo: exige el código de inferencia del repositorio y anotaciones JSON con polígonos; no funciona con un pipeline genérico de FLUX.
- Existen dos checkpoints separados por idioma; no hay un LoRA bilingüe conjunto (está en desarrollo, según la model card).
- El dataset ruso de entrenamiento no se distribuye, lo que limita la reproducibilidad del checkpoint ruso.
- La licencia MIT del repositorio cubre los adaptadores, pero el modelo base FLUX.2 Klein tiene su propia licencia que debe revisarse antes de uso o redistribución.
- Riesgo de alucinación en glifos y texto pequeño o mal alineado; conviene validar visualmente las salidas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Shawerma/Vpysano
- Página del proyecto: https://nayalaith.github.io/vpysano/
- Código: https://github.com/Nayalaith/vpysano
- Benchmark ruso: https://huggingface.co/datasets/Shawerma/vpysano-russian-bench
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Paper de referencia FLUX-Text: https://arxiv.org/html/2505.03329v1
- Dataset AnyWord-3M: https://modelscope.cn/datasets/iic/AnyWord-3M/summary

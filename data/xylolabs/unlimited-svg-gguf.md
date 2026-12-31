# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la versión cuantizada para llama.cpp del modelo baidu/Unlimited-SVG de Baidu, publicada por Xylolabs. Su tarea es la generación de código SVG a partir de una imagen de entrada (image-text-to-text), es decir, reconstruir en formato vectorial el contenido visual de un gráfico, logotipo o ilustración dada. La cuantización permite ejecutar el modelo en hardware de consumo.

El modelo base es de tipo MoE (mixture-of-experts), con 2.934.734.080 parámetros según los metadatos del Hub. Xylolabs distribuye cinco cuantizaciones GGUF (de IQ4_XS a Q8_0) más dos proyectores de visión, con una importancia matrix (imatrix) reconstruida a partir de los pesos de Baidu del 14 de diciembre de 2026. El repositorio ocupa 13,2 GB y acumula 44.237 descargas.

Su relevancia actual radica en que democratiza la generación automática de SVG desde imágenes en equipos locales: la versión Q8_0 cabe en una GPU de 8 GB con contexto de 32K, y la cuantización Q4_K_M baja el tamaño a 1,91 GB manteniendo 8/8 salidas SVG válidas en las pruebas de Xylolabs. La licencia es MIT, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con proyector de visión; formato GGUF para llama.cpp |
| Parametros totales | 2.934.734.080 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración recomendada de referencia; el modelo no publica contexto máximo oficial en la información disponible) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (pesos); proyectores de visión MMProj en BF16 y Q8_0 |
| Idiomas soportados | no disponible (el pipeline es image-text-to-text y las etiquetas de idioma no constan en el Hub) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo original no distribuidos en este repo) |

Tamaños de cada cuantización: Q8_0 3,13 GB; Q6_K 2,73 GB; Q5_K_M 2,27 GB; Q4_K_M 1,91 GB; IQ4_XS 1,74 GB.

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo multimodal image-text-to-text de arquitectura MoE que toma una imagen sin trocear (untiled) de 2048 × 2048 píxeles y genera código SVG como texto de salida. La versión GGUF no modifica la arquitectura del modelo: Xylolabs aplica cuantización con importancia matrix (imatrix) para minimizar la divergencia KL frente a los pesos BF16 originales, y añade un parche al proyecto llama.cpp (commit `ce94c09`) para soportar el proyector de visión del modelo.

El entrenamiento original de Baidu, la composición de los datos y si hubo RLHF/DPO no están documentados en la información disponible. Sí se documenta el procedimiento de cuantización: las cinco variantes se reconstruyeron el 30 de diciembre de 2026 a partir de los pesos de Baidu del 14 de diciembre, lo que redujo la divergencia KL del Q4_K_M de aproximadamente 0,08 a 0,0187 frente al BF16 nuevo. El modelo incluido en el repo corresponde al commit `63a509cb38` de baidu/Unlimited-SVG.

## Capacidades

- Generación de código SVG a partir de una imagen: reconstruye gráficos, logotipos, ilustraciones o diagramas en formato vectorial.
- Pipeline image-text-to-text con proyector de visión compatible con llama.cpp (`llama-mtmd-cli`).
- Preprocesamiento de imagen incluido: pad a 2048 × 2048 sobre fondo gris y aplanado de transparencia sobre blanco.
- Decodificación greedy (`--temp 0`) con hasta 30.000 tokens de salida y contexto de 32K.
- Conversación en formato chat con plantilla `deepseek-ocr`.
- Salidas verificadas como SVG válido (8/8 imágenes de prueba en todas las cuantizaciones).
- Tool calling, function calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Vectorización automática de logotipos y marcas gráficas: a partir de un PNG o JPEG en formato raster, el modelo genera un SVG editable que se puede ajustar en Illustrator o Inkscape, evitando el redibujado manual.
- Conversión de ilustraciones a vectores para impresión a gran escala: la imagen de entrada se amplía a 2048 × 2048 y el SVG resultante mantiene la calidad al escalar, útil en rotulación, serigrafía o fresado.
- Digitalización de diagramas y esquemas técnicos: planos de proceso, esquemas de arquitectura o circuitos presentes en documentación escaneada se convierten en SVG reutilizables en manuales o wiki corporativas.
- Integración en pipelines de CI/CD para bases de datos de iconos: procesar por lotes activos gráficos y generar sus versiones vectoriales con validación automática de XML a través de `llama-mtmd-cli` y scripting.
- Automatización en estudios de diseño: generar borradores SVG de bocetos a mano alzada (fotografiados con el móvil) que después se refinan manualmente, reduciendo el tiempo de creación de assets.
- Localización y redibujado de material gráfico heredado: digitalizar murales, carteles o gráficos antiguos escaneados para su reuso en web y redes sociales sin conexión a servicios en la nube.
- Prototipado de iconografía a baja escala: ejecutar el Q4_K_M (1,91 GB) en una GPU de consumo de 8 GB para generar iconos a partir de referencias visuales en un flujo de diseño iterativo.

## Benchmarks y rendimiento

Xylolabs publica métricas de fidelidad de cuantización (ignición frente al BF16 original), no benchmarks estándar tipo MMLU o HumanEval. Sí se antes a generar SVG válido.

| Cuantizacion | Tamano | Divergencia KL media | Top-1 agreement | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,13 GB | 0,0024 | 97,5% | 8/8 |
| Xylolabs Q6_K | 2,73 GB | 0,0032 | 97,2% | 8/8 |
| Xylolabs Q5_K_M | 2,27 GB | 0,0057 | 96,3% | 8/8 |
| Xylolabs Q4_K_M | 1,91 GB | 0,0187 | 93,6% | 8/8 |
| Xylolabs IQ4_XS | 1,74 GB | 0,0261 | 91,8% | 8/8 |

Mediciones realizadas en llama.cpp, con bloques de 512 tokens y micro-batch 512, sobre texto SVG retenido. La métrica de SVG válidos cuenta salidas greedy en ocho imágenes retenidas que cierran y se parsean como XML. No se han publicado resultados de benchmarks en la información disponible para tareas estándar (MMLU, HumanEval, GSM8K, etc.), ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: Q8_0 cabe en una GPU de 8 GB con contexto de 32K (dato del autor). Como estimación proporcional, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS deberían ajustarse en GPUs de 8 GB e inferiores según el contexto, aunque el autor solo confirma explícitamente Q8_0 en 8 GB.
- GPU recomendadas: no disponibles de forma explícita; la guía de compilación menciona soporte CUDA (`-DGGML_CUDA=ON`) y la ejecución de ejemplo usa `-ngl 99` (todas las capas en GPU).
- Cabe en consumer GPU: Q8_0 en 8 GB; las variantes inferiores, en tarjetas con menos memoria, sin dato oficial confirmado.
- Despliegue: llama.cpp con el parche `llama.cpp-unlimited-svg.patch` aplicado al commit `ce94c09`; binario `llama-mtmd-cli`; parámetros de ejecución `--chat-template deepseek-ocr --temp 0 -n 30000 -c 32768 --flash-attn off -ngl 99`.
- Proyector de visión obligatorio: `mmproj-Unlimited-SVG-Q8_0.gguf` o `mmproj-Unlimited-SVG-BF16.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Unlimited-SVG GGUF (cuantizado) | 2.934.734.080 (MoE) | 32K recomendado | Imagen a SVG | MIT | Hugging Face, llama.cpp con parche |
| baidu/Unlimited-SVG (modelo base) | 2.934.734.080 (MoE) | no disponible | Imagen a SVG | no disponible en esta ficha | Hugging Face |
| Otros modelos de imagen a SVG | no disponible | no disponible | Imagen a SVG | no disponible | no disponible |

No se dispone de modelos comparables con datos verificables en la información proporcionada. La única comparación posible es frente al propio modelo base BF16: las cuantizaciones GGUF permiten ejecución local en 8 GB con pérdida de fidelidad medida entre 0,0024 (Q8_0) y 0,0261 (IQ4_XS) de divergencia KL.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: el KL de Q4_K_M (0,0187) y de IQ4_XS (0,0261) es de un orden de magnitud mayor que el de Q8_0 (0,0024), lo que puede afectar a la precisión del código SVG generado.
- Requiere aplicar un parche específico a llama.cpp (`ce94c09`); no funciona en versiones sin parchear ni en implementaciones que no soporten el proyector de visión del modelo.
- Entrada de imagen rígida: debe rellenarse a 2048 × 2048 sobre fondo gris con transparencia aplanada a blanco; otras resoluciones o formatos de entrada pueden degradar la salida.
- El prompt debe ser literalmente ` SVG:` (con espacio inicial y `<image>` inyectado por `llama-mtmd-cli`), y la plantilla de chat debe ser `deepseek-ocr`.
- Contexto recomendado de 32.768 tokens con `--flash-attn off`; activar flash attention puede no estar validado.
- No hay información sobre sesgos, idiomas soportados ni alucinación de código SVG semánticamente incorrecto (el SVG puede ser válido en XML pero no representar fielmente la imagen).
- Riesgo de salida truncada si el SVG supera el límite de 30.000 tokens de salida.
- Licencia MIT del repositorio de cuantización; las condiciones del modelo base de Baidu no se detallan en la información disponible y conviene verificarlas antes de uso comercial.
- Los pesos del repositorio se regeneraron el 30 de diciembre de 2026; descargas anteriores a esa fecha contienen cuantizaciones con mayor divergencia (KL ~0,08 en Q4_K_M con los pesos antiguos).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche para llama.cpp: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/llama.cpp-unlimited-svg.patch
- Benchmarks y archivos: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/LICENSE
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la conversión y cuantización al formato GGUF del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en generar código SVG a partir de una imagen de entrada. Lo desarrolla Xylolabs, que actúa como distribuidor del modelo original de Baidu, y su propósito es hacer accesible la inferencia local del modelo mediante llama.cpp sin necesidad de infraestructura de servidor dedicada. La relevancia actual radica en que permite vectorizar imágenes, diagramas, gráficos y fotografías a SVG ejecutando el modelo en hardware de consumo con cuantizaciones que van desde 1,64 GB hasta 5,88 GB.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 2.934.734.080 parámetros totales, según los pesos en safetensors del modelo original. El repositorio GGUF ocupa 18,8 GB e incluye múltiples cuantizaciones, el proyector multimodal (mmproj) y un parche específico para llama.cpp que añade soporte al tipo de proyector `unlimitedsvg`. La licencia es MIT, lo que facilita su uso comercial y su integración en productos.

La propuesta de valor de esta conversión es doble: por un lado, ofrece cuantizaciones validadas con métricas de divergencia KL y acuerdo top-1 frente al BF16, y por otro, documenta con precisión el procedimiento de inferencia (preprocesado de imagen a 2048×2048, prompt concreto, plantilla de chat y parámetros de muestreo) necesario para obtener SVG válidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (image-text-to-text); pesos convertidos a GGUF |
| Parametros totales | 2.934.734.080 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de `-c` usado en la inferencia documentada) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (texto); mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal separado en mmproj |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos (MoE) que combina un codificador visual con un decodificador de texto. La entrada visual se procesa como una única vista de 2048×2048 sin tiles, siguiendo el código de inferencia de Baidu, y el proyector almacena sus tablas de posición a ese tamaño. El decodificador genera código SVG de forma autorregresiva, con una longitud de salida potencialmente muy larga (la invocación documentada usa `-n 30000`), dado que los SVG complejos pueden superar decenas de miles de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión de Xylolabs sí aporta un detalle técnico relevante: los archivos de texto se cuantizan con una importance matrix (imatrix) calculada sobre texto SVG, lo que preserva mejor la calidad en el dominio objetivo que una cuantización genérica. Además, se incluye un parche de 14 kB para llama.cpp (commit `ce94c09`) que añade el tipo de proyector `unlimitedsvg`; sin él, llama.cpp rechaza el proyector con el error `unknown projector type: unlimitedsvg`.

## Capacidades

- Generación de código SVG a partir de una imagen: vectorización de diagramas, gráficos, planos CAD y fotografías.
- Procesamiento de imagen en una sola vista de 2048×2048, con transparencia aplanada sobre blanco y relleno gris.
- Generación de salidas largas (hasta 30.000 tokens configurados en los ejemplos) para SVG complejos.
- Modo conversacional mediante plantilla de chat (`deepseek-ocr` en CLI, `--jinja` en servidor).
- Control de temperatura recomendado por el autor del modelo base: 0 a 0,3 para diagramas, gráficos y CAD; 0,5 a 0,8 para fotografías.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, audio ni otros idiomas distintos del inglés técnico de los prompts.

## Casos de uso

- Vectorización de logotipos y marcas: se introduce el PNG o JPG del logotipo y el modelo devuelve un SVG editable, útil para manuales de marca y activos web escalables.
- Conversión de diagramas técnicos a SVG: esquemas de arquitectura, diagramas de flujo y planos CAD se transforman en gráficos vectoriales con temperatura baja (0-0,3) para maximizar la fidelidad estructural.
- Digitalización de gráficos y charts: gráficos de barras, líneas o sectores procedentes de informes en PDF o capturas se convierten en SVG con ejes y etiquetas reconstruidos.
- Vectorización de ilustraciones para impresión: fotografías e ilustraciones se transforman en SVG con temperatura más alta (0,5-0,8), adecuada para estilización.
- Pipeline de documentación técnica: integración en flujos que conviertan capturas de pantalla de interfaces o diagramas de red en SVG embebibles en documentación generada.
- Procesamiento por lotes en local: con la cuantización IQ4_XS (1,64 GB) o Q4_K_M (1,95 GB) se puede ejecutar en estaciones de trabajo sin GPU dedicada mediante llama.cpp, procesando carpetas de imágenes de forma desatendida.
- Herramienta de escritorio o plugin: al ser GGUF y MIT, puede empaquetarse dentro de una aplicación de diseño o un plugin de edición vectorial que ofrezca "convertir a SVG" sin enviar datos a la nube.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la fidelidad de la cuantización respecto al BF16, no el rendimiento absoluto del modelo frente a otros. La tabla siguiente reproduce las métricas de divergencia KL media y acuerdo top-1 sobre texto SVG reservado (chunks de 512 tokens en llama.cpp), junto con el número de SVG válidos generados de forma greedy sobre ocho imágenes reservadas.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs BF16 | 5,88 GB | — | — | 8/8 |
| Xylolabs Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Xylolabs Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Xylolabs Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Xylolabs Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| Xylolabs IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el proyector (1,37 GB) y el contexto. Con Q4_K_M (1,95 GB) y mmproj BF16 (1,37 GB) se parte de unos 3,3 GB, más la caché KV para 32.768 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones Q4/IQ4 con contexto moderado; 12-16 GB para Q5_K_M o Q6_K con contexto completo; 24 GB (RTX 4090, A10G) para BF16 o Q8_0 con contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantizaciones Q4_K_M o IQ4_XS; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (obligatorio el commit `ce94c09` más el parche `llama.cpp-unlimited-svg.patch`), `llama-mtmd-cli` para línea de comandos y `llama-server` con `--jinja` para API compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. La generación de SVG largos (hasta 30.000 tokens) implica tiempos de inferencia considerables incluso en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base frente a alternativas, por lo que la comparación se limita a características estructurales y de disponibilidad.

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Unlimited-SVG (Baidu) | 2,93 mil millones | no disponible | safetensors | MIT (via Xylolabs) | Imagen a SVG |
| Xylolabs/Unlimited-SVG-GGUF | 2,93 mil millones | 32.768 (configurado) | GGUF | MIT | Imagen a SVG, local |
| Alternativas de vectorizacion neuronal | no disponible | no disponible | no disponible | no disponible | Imagen a SVG |

No se han identificado en la información disponible modelos comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- Requiere un parche y un commit concreto de llama.cpp; versiones sin parche rechazan el proyector con error. Esto complica el mantenimiento y la actualización del stack.
- El preprocesado de imagen es estricto: una sola vista de 2048×2048, relleno gris y transparencia aplanada sobre blanco; desviarse de este formato degrada la salida.
- La cuantización Q4_K_M produjo 7/8 SVG válidos en las pruebas del autor, frente a 8/8 en el resto; para producción conviene validar la salida XML.
- Riesgo de alucinación en la reconstrucción de texto dentro de las imágenes y en la geometría de diagramas complejos; no se documentan evaluaciones de fidelidad semántica.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base.
- La licencia MIT se aplica a la conversión, pero el modelo original es de Baidu; conviene revisar los términos del modelo base para uso comercial.
- El contexto de 32.768 tokens es el valor usado en los ejemplos, no una especificación confirmada del modelo.
- Temperaturas fuera de los rangos recomendados (0-0,8 según el tipo de imagen) pueden producir SVG inválidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit requerido: https://github.com/ggml-org/llama.cpp/commit/ce94c097bc2e6d8023728ce9f85de8247264d8b7
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq

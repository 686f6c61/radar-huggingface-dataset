# nerun/LFM3-1.7B-BR-GGUF

## Resumen

LFM3-1.7B-BR-GGUF es una colección de cuantizaciones GGUF del modelo LFM3-1.7B-BR, una adaptación al portugués de Brasil del modelo Liquid LFM3 de 1.700 millones de parámetros. El trabajo de cuantización lo publica el usuario nerun, mientras que el modelo base adaptado lo desarrolla fabriciocarraro. El objetivo es ofrecer una versión ligera y ejecutable en hardware de consumo (edge) que mantenga las capacidades conversacionales, de razonamiento y de tool calling del modelo original, pero con dominio del portugués brasileño.

El paquete incluye una matriz de importancia (imatrix) generada con llama.cpp b12977 y un conjunto amplio de cuantizaciones que van desde IQ1_S (unos 487 MB) hasta F16/BF16 (unos 3,5 GB), lo que permite desplegar el modelo en entornos con muy poca memoria. Es relevante para desarrolladores que necesiten un asistente conversacional en pt-BR que quepa en GPUs de consumo, portátiles o incluso dispositivos de borde, sin renunciar a tool calling ni a razonamiento multi-paso.

La ficha describe la variante GGUF; los detalles de entrenamiento, arquitectura interna y benchmarks del modelo original no se incluyen en la información proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Liquid LFM3; arquitectura no detallada en la información) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-Q8_0, BF16, F16 |
| Idiomas soportados | portugués de Brasil (pt-BR) como idioma principal; resto no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); requiere llama.cpp b12343 o superior |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Liquid LFM3. Se sabe que el modelo original pertenece a la familia LFM3 de Liquid y que esta variante BR es una adaptación al portugués de Brasil realizada por fabriciocarraro sobre dicho modelo. El paquete GGUF es una cuantización con matriz de importancia (imatrix) del modelo adaptado, no un reentrenamiento.

El proceso de cuantización, documentado en la model card, consistió en: (1) conversión a BF16 con `convert_hf_to_gguf.py` de llama.cpp b12977; (2) cálculo de la matriz de importancia con `llama-imatrix` sobre una copia BF16, usando el dataset de calibración `calibration_datav3` de bartowski1182; y (3) generación de cada cuantización con `llama-quantize --imatrix`. El script empleado es el "Nerun's Imatrix GGUF Quantizer". No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en portugués de Brasil (etiqueta `conversational`).
- Razonamiento multi-paso (etiqueta `reasoning`).
- Tool calling / function calling (etiqueta `tool-calling`).
- Orientación a despliegue en edge (etiqueta `edge`), gracias a su tamaño reducido y a las cuantizaciones de baja precisión.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües adicionales: no disponibles; el foco declarado es pt-BR.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional en portugués de Brasil para atención al cliente: el modelo puede mantener diálogos multi-turno en pt-BR y desplegarse en servidores modestos usando cuantizaciones Q4_K_M o Q5_K_M (alrededor de 1,1-1,3 GB), lo que reduce costes de infraestructura.
- Agente con tool calling en aplicaciones de negocio: la etiqueta `tool-calling` indica que puede invocar funciones externas, integrándose en flujos de reservas, consultas a bases de datos o automatización de tareas dentro de un backend en pt-BR.
- Despliegue en dispositivos de borde (edge): con cuantizaciones IQ2/IQ3 (en torno a 600-900 MB) puede ejecutarse en portátiles, mini-PC o dispositivos con poca VRAM, habilitando asistentes locales sin conexión.
- Prototipado rápido de chatbots en pt-BR: al ser GGUF y funcionar con llama.cpp, permite levantar un servidor local con `llama-server` en minutos para validar ideas antes de invertir en modelos mayores.
- Razonamiento asistido en entornos con recursos limitados: la etiqueta `reasoning` sugiere uso en tareas de análisis y resolución de problemas en portugués, con la ventaja de un consumo de memoria muy bajo en cuantizaciones Q4.
- Integración en pipelines de CI/CD o herramientas de desarrollo para generar texto y asistencia en portugués: el formato GGUF y la compatibilidad con llama.cpp facilitan su inclusión en contenedores y scripts automatizados.
- Aplicaciones educativas o de accesibilidad en pt-BR: un modelo de 1,7 B cuantizado puede ejecutarse en equipos de bajo coste para tutoría o asistencia lingüística local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~0,5 GB en IQ1_S hasta ~3,5 GB en F16/BF16; las cuantizaciones intermedias más usadas rondan 1,0-1,3 GB (Q4_K_M, Q5_K_M) y 1,7-1,8 GB (Q8_0).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4/Q5; A100 o H100 no son necesarias por el tamaño del modelo, pero pueden usarse para servir múltiples instancias.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas (por ejemplo, GTX 1650 4 GB, RTX 3060 12 GB, RTX 4090) e incluso en iGPU con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (requiere b12343 o superior), `llama-server`; también es compatible con entornos que consumen GGUF (por ejemplo, Ollama o llama.cpp-based servers), aunque la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-BR-GGUF (este) | 1,7 B | no disponible | lfm1.0 | GGUF en HF | Cuantizaciones imatrix, foco pt-BR, tool calling |
| LFM3-1.7B-BR (base) | 1,7 B | no disponible | lfm1.0 | safetensors en HF | Modelo adaptado al pt-BR sin cuantizar |
| Liquid LFM3 (original) | 1,7 B | no disponible | lfm1.0 | HF | Modelo base de Liquid; idioma principal no confirmado |
| Otros modelos pequeños pt-BR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una adaptación al pt-BR, puede heredar sesgos del modelo base y del dataset de adaptación, no documentados aquí.
- Riesgo de alucinación: inherente a modelos de 1,7 B; la cuantización agresiva (IQ1/IQ2) puede degradar la calidad y aumentar errores.
- Limitaciones de contexto o idioma: el foco es pt-BR; el rendimiento en otros idiomas no está documentado. La longitud de contexto no se especifica.
- Restricciones de licencia: licencia lfm1.0 (license: other); es necesario revisar el archivo LICENSE antes de uso comercial, ya que las condiciones no se detallan en la información.
- Caveat de producción: las cuantizaciones requieren llama.cpp b12343 o superior; versiones anteriores pueden fallar al cargar los tensores. Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS) sacrifican calidad y no se recomiendan para tareas sensibles.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerun/LFM3-1.7B-BR-GGUF
- Modelo base adaptado: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Script de cuantización: https://github.com/nerun/imatrix-gguf-quantizer
- Dataset de calibración: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia LFM1.0: archivo LICENSE en el repositorio de Hugging Face

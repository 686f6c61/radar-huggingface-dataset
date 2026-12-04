# nextdoor20250726/zhiyin-acestep

## Resumen

Zhiyin ACEStep es una exportación a ONNX del modelo de generación musical ACE-Step 1.5, publicada por el usuario nextdoor20250726 bajo licencia Apache-2.0. El modelo base, ACE-Step/Ace-Step1.5, es un sistema de síntesis musical de la familia ACE-Step que combina un transformer de difusión (DiT), un modelo de lenguaje y un codificador de condicionamiento para generar audio musical a partir de descripciones textuales. Esta versión concreta está pensada para ejecutarse en el navegador mediante onnxruntime-web, lo que la distingue de las distribuciones habituales en PyTorch o safetensors.

La relevancia de esta ficha es acotada: se trata de una conversión de pesos orientada al despliegue web, no de un modelo nuevo con arquitectura propia. El repositorio ocupa 8,2 GB y contiene pesos cuantizados en distintos formatos (int4 para DiT, LM y codificador de condicionamiento; 8 bits para el codificador de texto; int8 con escalas por fila para las tablas de embeddings), según indica el manifiesto `browser_manifest.json` del autor.

No se dispone de información sobre parámetros totales, longitud de contexto, idiomas ni benchmarks en la documentación proporcionada. La ficha refleja, por tanto, únicamente lo que el autor declara en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) + modelo de lenguaje + codificador de condicionamiento + codificador de texto, exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT/LM/codificador de condicionamiento en int4 (MatMulNBits); codificador de texto en 8 bits; embeddings en int8 con escalas por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (exportación para onnxruntime-web) |

## Arquitectura y entrenamiento

El modelo base ACE-Step 1.5 sigue una arquitectura híbrida para generación musical: un transformer de difusión (DiT) que sintetiza el audio, un modelo de lenguaje que actúa como planificador o condicionador de la estructura musical, y un codificador de condicionamiento que integra las representaciones. Esta exportación conserva esos componentes y añade un codificador de texto para procesar las indicaciones en lenguaje natural. La cuantización aplicada es heterogénea: int4 con MatMulNBits en los bloques principales, 8 bits en el codificador de texto e int8 con escalas por fila en las tablas de embeddings, una configuración pensada para reducir el peso y el coste computacional en el navegador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo base en la documentación proporcionada. Tampoco se detalla si la exportación ONNX introduce cambios funcionales respecto al modelo original más allá de la cuantización.

## Capacidades

- Generación de audio musical a partir de descripciones textuales (texto a música), según la finalidad declarada del modelo base.
- Ejecución en el navegador mediante onnxruntime-web, sin necesidad de backend Python.
- Integración en una interfaz de DAW web (soundweavers-music.github.io/tools/daw/).
- Componentes separados de DiT, modelo de lenguaje y codificadores, lo que permite cierta modularidad en el pipeline.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Herramientas de creación musical en el navegador: el modelo puede integrarse en una DAW web para generar fragmentos musicales a partir de texto sin instalar dependencias locales, gracias a la exportación ONNX y a la cuantización int4/8 bits.
- Prototipado rápido de ideas musicales: un desarrollador puede probar la generación de clips directamente en una página web, reduciendo el ciclo de iteración frente a despliegues con GPU.
- Demos educativas de IA generativa: al ejecutarse en el navegador con onnxruntime-web, sirve para ilustrar pipelines de difusión y modelos de lenguaje en entornos docentes sin infraestructura de servidor.
- Aplicaciones de accesibilidad musical: permite a usuarios sin entorno de desarrollo generar acompañamientos o bocetos musicales desde el navegador.
- Integración en editores de audio web existentes: el manifiesto `browser_manifest.json` con tamaños y hashes SHA-256 facilita la verificación e integración en pipelines de distribución de assets.
- Experimentación con cuantización: sirve como referencia para estudiar el impacto de int4 (MatMulNBits) e int8 por fila en la calidad de audio generado en el navegador.
- Generación de bandas sonoras para prototipos de videojuegos o aplicaciones web, siempre que la licencia Apache-2.0 del modelo base se respete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 8,2 GB en total, pero al ejecutarse en el navegador el consumo depende de la memoria del dispositivo y del backend de onnxruntime-web (WebGPU o WASM).
- GPU recomendadas: no disponibles. Al estar orientado a navegador, el rendimiento depende de la GPU del cliente y del soporte de WebGPU.
- Compatibilidad con GPU de consumo: probable en equipos con WebGPU y memoria suficiente, pero no confirmada por el autor.
- Opciones de despliegue: onnxruntime-web (principal), y potencialmente otros runtimes ONNX en servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyin ACEStep (esta ficha) | no disponible | no disponible | ONNX cuantizado | Apache-2.0 | Hugging Face |
| ACE-Step/Ace-Step1.5 (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face / GitHub |
| Otras exportaciones ONNX de modelos musicales | no disponible | no disponible | ONNX | variable | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una exportación cuantizada de un modelo base; la calidad de audio puede diferir respecto al modelo original en precisión completa.
- La cuantización int4 (MatMulNBits) y int8 por fila puede introducir degradación en pasajes musicales complejos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de validación por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ACE-Step 1.5 y de los datos de entrenamiento originales.
- El autor no publica métricas de calidad, latencia ni comparativas; el uso en producción requiere evaluación propia.
- La ejecución en navegador depende del soporte de WebGPU y de la memoria del dispositivo del usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nextdoor20250726/zhiyin-acestep
- Modelo base: https://huggingface.co/ACE-Music/Ace-Step1.5
- Repositorio del modelo base: https://github.com/ace-step/ACE-Step-1.5
- Demo DAW web: https://soundweavers-music.github.io/tools/daw/
